"""Tests for the stage 1 tuning harness (colmat-benchmark#152):
grid parsing, record/manifest schema, pairing rule, analysis on a fixture JSONL,
and runner integration with correctness-drop handling.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import tune_analyze  # noqa: E402
import tune_sweep  # noqa: E402

GRID_PATH = ROOT / "benchmarks" / "tuning" / "gemm-f64.yaml"
FIXTURE_JSONL = ROOT / "tests" / "fixtures" / "tuning_gemm_f64_fixture.jsonl"


class TestGridParsing(unittest.TestCase):
    def test_declared_gemm_f64_grid_parses_and_expands(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        self.assertEqual(grid["schema_version"], 1)
        self.assertEqual(grid["id"], "gemm-f64")
        self.assertEqual(grid["primitive"], "gemm")
        self.assertEqual(grid["dtype"], "f64")
        self.assertEqual(grid["team_widths"], [1, 2, 4, 8])
        self.assertEqual([o["order"] for o in grid["orders"]], ["f", "c"])
        self.assertEqual([c["name"] for c in grid["candidates"]], ["team-1", "team-2", "team-4", "team-8"])
        groups = {s["group"] for s in grid["shapes"]}
        self.assertEqual(groups, {"square-small", "square-cliff", "skinny-m", "skinny-n"})

        cells = tune_sweep.expand_cells(grid)
        # 22 shapes x 2 orders x 4 widths = 176 cells
        self.assertEqual(len(cells), len(grid["shapes"]) * 2 * 4)
        by_w = {w: [c for c in cells if c["width_requested"] == w] for w in (1, 2, 4, 8)}
        self.assertEqual([c["name"] for c in by_w[1][0]["candidates"]], ["team-1"])
        self.assertEqual([c["name"] for c in by_w[2][0]["candidates"]], ["team-1", "team-2"])
        self.assertEqual([c["name"] for c in by_w[4][0]["candidates"]], ["team-1", "team-2", "team-4"])
        self.assertEqual(
            [c["name"] for c in by_w[8][0]["candidates"]], ["team-1", "team-2", "team-4", "team-8"]
        )
        # Never oversubscribes
        for cell in cells:
            for cand in cell["candidates"]:
                self.assertLessEqual(cand["width_effective"], cell["width_requested"])

    def test_undeclared_filters_are_refused(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, widths=[16])
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, groups=["nonexistent"])
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, orders=["k"])

    def test_malformed_grids_are_rejected(self):
        base = yaml.safe_load(GRID_PATH.read_text(encoding="utf-8"))
        bad_cases = [
            ("missing_key", lambda d: d.pop("noise_rule")),
            ("bad_schema", lambda d: d.__setitem__("schema_version", 99)),
            ("bad_primitive", lambda d: d.__setitem__("primitive", "lu")),
            ("bad_order", lambda d: d.__setitem__("orders", ["x"])),
            ("neg_pad", lambda d: d.__setitem__("orders", [{"name": "f", "order": "f", "ld_pad": -1}])),
            ("dup_width", lambda d: d.__setitem__("team_widths", [1, 4, 4])),
            ("zero_sets", lambda d: d["repetitions"].__setitem__("sets", 0)),
            ("zero_tol", lambda d: d["correctness"].__setitem__("tol", 0.0)),
            ("dup_cand", lambda d: d["candidates"].append(dict(d["candidates"][0]))),
            ("dup_shape", lambda d: d["shapes"]["square-small"].append({"m": 32, "n": 32, "k": 32})),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, mutate in bad_cases:
                data = yaml.safe_load(yaml.safe_dump(base))
                mutate(data)
                p = pathlib.Path(tmp) / f"{label}.yaml"
                p.write_text(yaml.safe_dump(data), encoding="utf-8")
                with self.subTest(label=label):
                    with self.assertRaises(tune_sweep.GridError):
                        tune_sweep.load_grid(p)

    def test_candidate_build_kind_and_dead_keys_are_refused(self):
        base = yaml.safe_load(GRID_PATH.read_text(encoding="utf-8"))
        bad_cases = [
            (
                "candidate_build_kind",
                lambda d: d["candidates"].append(
                    {
                        "name": "no-tile-split",
                        "kind": "candidate_build",
                        "forced_width": 8,
                        "checkout": "/tmp/colmat-alt",
                        "extra_features": "no-tile-split",
                    }
                ),
            ),
            (
                "unknown_kind",
                lambda d: d["candidates"].append({"name": "mystery", "kind": "custom_build", "forced_width": 4}),
            ),
            (
                "forced_width_with_checkout_key",
                lambda d: d["candidates"][0].__setitem__("checkout", "/tmp/colmat-alt"),
            ),
            (
                "forced_width_with_extra_features_key",
                lambda d: d["candidates"][0].__setitem__("extra_features", "avx512"),
            ),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, mutate in bad_cases:
                data = yaml.safe_load(yaml.safe_dump(base))
                mutate(data)
                p = pathlib.Path(tmp) / f"{label}.yaml"
                p.write_text(yaml.safe_dump(data), encoding="utf-8")
                with self.subTest(label=label):
                    with self.assertRaises(tune_sweep.GridError) as ctx:
                        tune_sweep.load_grid(p)
                    self.assertIn("forced_width", str(ctx.exception))

    def test_unimplemented_noise_rule_and_correctness_values_are_refused(self):
        base = yaml.safe_load(GRID_PATH.read_text(encoding="utf-8"))
        refusal_cases = [
            ("noise_rule.rule", lambda d: d["noise_rule"].__setitem__("rule", "bootstrap_v2"), "pair_feature_arms_v1"),
            ("noise_rule.rule_case", lambda d: d["noise_rule"].__setitem__("rule", "PAIR_FEATURE_ARMS_V1"), "pair_feature_arms_v1"),
            ("noise_rule.spread", lambda d: d["noise_rule"].__setitem__("spread", "iqr_over_median"), "range_over_median"),
            ("noise_rule.set_statistic", lambda d: d["noise_rule"].__setitem__("set_statistic", "mean"), "median"),
            ("noise_rule.set_statistic_case", lambda d: d["noise_rule"].__setitem__("set_statistic", "MEDIAN"), "median"),
            ("noise_rule.non_overlap_str", lambda d: d["noise_rule"].__setitem__("require_non_overlapping_ranges", "false"), "boolean"),
            ("noise_rule.min_sets_zero", lambda d: d["noise_rule"].__setitem__("min_sets", 0), "min_sets"),
            ("noise_rule.min_sets_bool", lambda d: d["noise_rule"].__setitem__("min_sets", True), "min_sets"),
            ("noise_rule.min_ratio_margin_neg", lambda d: d["noise_rule"].__setitem__("min_ratio_margin", -0.05), "min_ratio_margin"),
            ("noise_rule.min_ratio_margin_bool", lambda d: d["noise_rule"].__setitem__("min_ratio_margin", False), "min_ratio_margin"),
            ("correctness.reference", lambda d: d["correctness"].__setitem__("reference", "openblas_dgemm"), "naive_f64_gemm"),
            (
                "correctness.tolerance_formula",
                lambda d: d["correctness"].__setitem__("tolerance_formula", "tol * frob(c_ref)"),
                "tol * max(m, n, k) * max(frob(c_ref), 1.0)",
            ),
            ("correctness.tol_bool", lambda d: d["correctness"].__setitem__("tol", True), "tol"),
            ("correctness.on_failure", lambda d: d["correctness"].__setitem__("on_failure", "fail_run"), "drop_candidate_from_cell"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, mutate, expected_needle in refusal_cases:
                data = yaml.safe_load(yaml.safe_dump(base))
                mutate(data)
                p = pathlib.Path(tmp) / f"{label}.yaml"
                p.write_text(yaml.safe_dump(data), encoding="utf-8")
                with self.subTest(label=label):
                    with self.assertRaises(tune_sweep.GridError) as ctx:
                        tune_sweep.load_grid(p)
                    self.assertIn(expected_needle, str(ctx.exception))

            # Surrounding whitespace and implemented options ('min', False) are accepted and normalized.
            ok_data = yaml.safe_load(yaml.safe_dump(base))
            ok_data["noise_rule"]["rule"] = "  pair_feature_arms_v1  "
            ok_data["noise_rule"]["set_statistic"] = " min "
            ok_data["noise_rule"]["spread"] = " range_over_median "
            ok_data["noise_rule"]["require_non_overlapping_ranges"] = False
            ok_data["correctness"]["reference"] = " naive_f64_gemm "
            ok_data["correctness"]["tolerance_formula"] = "  tol * max(m, n, k) * max(frob(c_ref), 1.0)  "
            ok_data["correctness"]["on_failure"] = " drop_candidate_from_cell "
            ok_path = pathlib.Path(tmp) / "ok_whitespace.yaml"
            ok_path.write_text(yaml.safe_dump(ok_data), encoding="utf-8")
            parsed = tune_sweep.load_grid(ok_path)
            self.assertEqual(parsed["noise_rule"]["rule"], "pair_feature_arms_v1")
            self.assertEqual(parsed["noise_rule"]["set_statistic"], "min")
            self.assertEqual(parsed["noise_rule"]["spread"], "range_over_median")
            self.assertFalse(parsed["noise_rule"]["require_non_overlapping_ranges"])
            self.assertEqual(parsed["correctness"]["reference"], "naive_f64_gemm")
            self.assertEqual(
                parsed["correctness"]["tolerance_formula"],
                "tol * max(m, n, k) * max(frob(c_ref), 1.0)",
            )
            self.assertEqual(parsed["correctness"]["on_failure"], "drop_candidate_from_cell")

    def test_cpu_sets_resolve_for_declared_profiles(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        sets_evo2, placement_evo2, _ = tune_sweep.resolve_profile_cpu_sets(
            "evo2-zen5-16c", [1, 2, 4, 8], grid=grid, root=ROOT
        )
        self.assertEqual(placement_evo2, "declared")
        self.assertEqual(sets_evo2["1"]["measured"], "0")
        self.assertEqual(sets_evo2["2"]["measured"], "0-1")
        self.assertEqual(sets_evo2["4"]["measured"], "0-3")
        self.assertEqual(sets_evo2["8"]["measured"], "0-7")

        sets_mini, placement_mini, _ = tune_sweep.resolve_profile_cpu_sets(
            "minisforum-p-core", [1, 2, 4, 8], grid=grid, root=ROOT
        )
        self.assertEqual(placement_mini, "declared")
        self.assertEqual(sets_mini["2"]["measured"], "0-1")
        self.assertEqual(sets_mini["4"]["measured"], "0-3")
        self.assertEqual(sets_mini["8"]["measured"], "0-7")
        self.assertEqual(sets_mini["8"]["observer"], "8-23")

    def test_candidate_interleaving_modes(self):
        cands = [{"name": "a"}, {"name": "b"}, {"name": "c"}]
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 0, "rotate")], ["a", "b", "c"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "rotate")], ["b", "c", "a"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 2, "rotate")], ["c", "a", "b"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "abba")], ["c", "b", "a"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "fixed")], ["a", "b", "c"])


class TestRecordSchema(unittest.TestCase):
    def test_fixture_records_satisfy_schema(self):
        lines = [ln for ln in FIXTURE_JSONL.read_text(encoding="utf-8").splitlines() if ln.strip()]
        self.assertGreater(len(lines), 10)
        for i, line in enumerate(lines, 1):
            rec = json.loads(line)
            errs = tune_sweep.validate_sample_record(rec)
            self.assertEqual(errs, [], f"line {i} invalid: {errs}")

    def test_invalid_records_are_flagged(self):
        valid = json.loads(FIXTURE_JSONL.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(tune_sweep.validate_sample_record(valid), [])

        bad_oversub = dict(valid, width_requested=2, width_effective=4)
        self.assertTrue(any("width_effective" in e for e in tune_sweep.validate_sample_record(bad_oversub)))

        bad_rev = dict(valid, revisions={"colmat": "abc"})
        self.assertTrue(any("revisions" in e for e in tune_sweep.validate_sample_record(bad_rev)))

        bad_strides = dict(valid, strides={"a": [1, 32], "b": [1, 32]})
        self.assertTrue(any("strides" in e for e in tune_sweep.validate_sample_record(bad_strides)))

        bad_scratch = dict(valid, scratch_bytes=-1)
        self.assertTrue(any("scratch_bytes" in e for e in tune_sweep.validate_sample_record(bad_scratch)))

        good_scratch = dict(valid, scratch_bytes=4096)
        self.assertEqual(tune_sweep.validate_sample_record(good_scratch), [])

        good_bsha = dict(valid, binary_sha256="a" * 64)
        self.assertEqual(tune_sweep.validate_sample_record(good_bsha), [])
        bad_bsha = dict(valid, binary_sha256="not-a-sha")
        self.assertTrue(any("binary_sha256" in e for e in tune_sweep.validate_sample_record(bad_bsha)))

    def test_stride_cross_checks_against_shape_order_and_padding(self):
        valid = json.loads(FIXTURE_JSONL.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(tune_sweep.validate_sample_record(valid), [])

        # Valid padded C-order rectangular record passes.
        padded_c = dict(
            valid,
            m=4,
            n=16,
            k=8,
            row_stride=19,
            col_stride=1,
            strides={"a": [11, 1], "b": [19, 1], "c": [19, 1]},
            flags=dict(valid["flags"], order="c", ld_pad=3),
        )
        self.assertEqual(tune_sweep.validate_sample_record(padded_c), [])

        # Mismatched top-level col_stride vs (m=32, order='f', ld_pad=0) is flagged.
        bad_top = dict(valid, col_stride=64)
        self.assertTrue(any("col_stride" in e for e in tune_sweep.validate_sample_record(bad_top)))

        # Mismatched strides.a vs (m, k, order, ld_pad) is flagged.
        bad_a = dict(valid, strides={"a": [1, 40], "b": [1, 32], "c": [1, 32]})
        self.assertTrue(any("strides.a" in e for e in tune_sweep.validate_sample_record(bad_a)))

        # Mismatched ld_pad vs strides is flagged.
        bad_pad = dict(valid, flags=dict(valid["flags"], ld_pad=4))
        errs = tune_sweep.validate_sample_record(bad_pad)
        self.assertTrue(any("strides.c" in e for e in errs))
        self.assertTrue(any("col_stride" in e for e in errs))

    def test_validate_manifest_refuses_unsupported_kind_build_id_and_unknown_pin_match(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        base_manifest = {
            "schema": tune_sweep.SCHEMA_MANIFEST,
            "timestamp_utc": "2026-12-12T00:00:00Z",
            "grid": grid,
            "grid_sha256": "a" * 64,
            "host": {"hostname": "test-host"},
            "binaries": {"pinned": {"sha256": "b" * 64}},
            "revisions": {
                "colmat": {"commit": "7b9ad9af145a" + "0" * 28, "matches_pin": True},
                "harness": {"commit": "c" * 40},
            },
            "candidates": [
                {"name": "team-1", "kind": "forced_width", "forced_width": 1, "build_id": "pinned"},
            ],
            "counts": {"cells_declared": 1, "sets": 1, "samples_written": 1, "dropped_events": 0},
        }
        self.assertEqual(tune_sweep.validate_manifest(base_manifest), [])

        bad_kind = json.loads(json.dumps(base_manifest))
        bad_kind["candidates"][0]["kind"] = "candidate_build"
        errs_kind = tune_sweep.validate_manifest(bad_kind)
        self.assertTrue(any("candidate_build" in e and "forced_width" in e for e in errs_kind), errs_kind)

        bad_build = json.loads(json.dumps(base_manifest))
        bad_build["candidates"][0]["build_id"] = "other"
        errs_build = tune_sweep.validate_manifest(bad_build)
        self.assertTrue(any("build_id='other'" in e and "pinned" in e for e in errs_build), errs_build)

        bad_unknown_pin = json.loads(json.dumps(base_manifest))
        bad_unknown_pin["revisions"]["colmat"] = {"commit": "unknown", "matches_pin": True}
        errs_unknown = tune_sweep.validate_manifest(bad_unknown_pin)
        self.assertTrue(any("matches_pin" in e and "unknown" in e for e in errs_unknown), errs_unknown)


class TestPairingRule(unittest.TestCase):
    def test_decisive_win_clears_both_spreads_and_non_overlapping(self):
        # A median=100 spread=0.04 [98,102]; B median=120 spread=0.05 [117,123]
        # ratio(B/A) = 1.20 -> gain 0.20 > max(0.04, 0.05) and 102 < 117
        res = tune_analyze.compare_pair([98.0, 100.0, 102.0], [117.0, 120.0, 123.0])
        self.assertEqual(res["verdict"], "a_wins")
        self.assertEqual(res["winner"], "a")
        self.assertFalse(res["ranges_overlap"])

        rev = tune_analyze.compare_pair([117.0, 120.0, 123.0], [98.0, 100.0, 102.0])
        self.assertEqual(rev["verdict"], "b_wins")
        self.assertEqual(rev["winner"], "b")

    def test_overlapping_ranges_are_flat(self):
        # Touching endpoints [90, 100] and [100, 120] overlap -> flat
        touch = tune_analyze.compare_pair([90.0, 95.0, 100.0], [100.0, 115.0, 120.0])
        self.assertTrue(touch["ranges_overlap"])
        self.assertEqual(touch["verdict"], "flat")
        self.assertIsNone(touch["winner"])

        # Clear overlap even with distinct medians -> flat
        overlap = tune_analyze.compare_pair([80.0, 90.0, 110.0], [105.0, 130.0, 140.0])
        self.assertTrue(overlap["ranges_overlap"])
        self.assertEqual(overlap["verdict"], "flat")

    def test_non_overlapping_but_within_spread_is_flat(self):
        # A: [100, 110, 120] -> median=110, spread = 20/110 = 0.1818
        # B: [121, 125, 129] -> median=125, spread = 8/125 = 0.064
        # Non-overlapping (120 < 121), but ratio = 125/110 = 1.136 -> gain 0.136 <= 0.1818 -> flat!
        res = tune_analyze.compare_pair([100.0, 110.0, 120.0], [121.0, 125.0, 129.0])
        self.assertFalse(res["ranges_overlap"])
        self.assertEqual(res["verdict"], "flat")
        self.assertIsNone(res["winner"])

    def test_insufficient_sets_reported(self):
        res = tune_analyze.compare_pair([100.0], [200.0, 205.0], min_sets=2)
        self.assertEqual(res["verdict"], "insufficient")
        self.assertIsNone(res["winner"])

    def test_judge_cell_excludes_dropped_and_detects_ties(self):
        meta = {
            "primitive": "gemm",
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": 64,
            "order": "f",
            "ld_pad": 0,
            "width_requested": 8,
            "shape_group": "square-small",
        }
        # Fastest ("bad") is dropped -> "team-4" must win cleanly over "team-8".
        by_cand = {
            "bad": {0: [10.0], 1: [10.0], 2: [10.0]},
            "team-4": {0: [100.0], 1: [101.0], 2: [102.0]},
            "team-8": {0: [150.0], 1: [152.0], 2: [151.0]},
        }
        out = tune_analyze.judge_cell(
            meta, by_cand, {"bad": 2, "team-4": 4, "team-8": 8}, dropped_candidates=["bad"]
        )
        self.assertEqual(out["status"], "win")
        self.assertEqual(out["winner"], "team-4")
        self.assertEqual(out["dropped_candidates"], ["bad"])
        self.assertNotIn("bad", out["candidates"])

        # Top two tie -> cell is flat even though third is slower.
        by_cand_tie = {
            "team-1": {0: [100.0], 1: [105.0], 2: [102.0]},
            "team-2": {0: [104.0], 1: [106.0], 2: [103.0]},
            "team-8": {0: [200.0], 1: [202.0], 2: [201.0]},
        }
        out_tie = tune_analyze.judge_cell(meta, by_cand_tie, {"team-1": 1, "team-2": 2, "team-8": 8})
        self.assertEqual(out_tie["status"], "flat")
        self.assertIsNone(out_tie["winner"])
        self.assertEqual(out_tie["contenders"], ["team-1", "team-2"])


class TestAnalysisFixture(unittest.TestCase):
    def test_fixture_finds_expected_winners_and_crossovers_per_axis(self):
        provenance = tune_analyze.load_run_provenance(FIXTURE_JSONL)
        self.assertEqual(provenance.status, "missing")
        samples, dropped = tune_analyze.load_run_data(FIXTURE_JSONL)
        self.assertEqual(dropped, [])
        analysis = tune_analyze.analyze_records(samples, provenance=provenance)
        self.assertEqual(analysis["provenance"]["status"], "missing")
        self.assertIsNone(analysis["provenance"]["revisions"])

        winners = {
            (c["m"], c["n"], c["k"], c["order"], c["width_requested"]): (c["status"], c["winner"])
            for c in analysis["cells"]
        }
        self.assertEqual(winners[(32, 32, 32, "f", 8)], ("win", "team-1"))
        self.assertEqual(winners[(64, 64, 64, "f", 8)], ("flat", None))
        self.assertEqual(winners[(96, 96, 96, "f", 8)], ("win", "team-4"))
        self.assertEqual(winners[(96, 96, 96, "c", 8)], ("win", "team-8"))
        self.assertEqual(winners[(128, 128, 128, "f", 4)], ("win", "team-4"))
        self.assertEqual(winners[(128, 128, 128, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(480, 480, 480, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(512, 512, 512, "f", 8)], ("win", "team-4"))
        self.assertEqual(winners[(544, 544, 544, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(4, 512, 512, "f", 8)], ("win", "team-1"))
        self.assertEqual(winners[(16, 512, 512, "f", 8)], ("win", "team-8"))

        xos = analysis["crossovers"]
        sq_xos = [x for x in xos if x["axis"] == "square_n"]
        self.assertEqual(
            [(x["from_candidate"], x["to_candidate"], x["from_value"], x["to_value"]) for x in sq_xos],
            [
                ("team-1", "team-4", 32, 96),
                ("team-4", "team-8", 96, 128),
                ("team-8", "team-4", 480, 512),
                ("team-4", "team-8", 512, 544),
            ],
        )
        # First square crossover records the intervening flat 64x64x64 cell and both deciding cells.
        self.assertEqual([g["m"] for g in sq_xos[0]["intervening_cells"]], [64])
        self.assertEqual([d["m"] for d in sq_xos[0]["deciding_cells"]], [32, 96])

        m_xos = [x for x in xos if x["axis"] == "m"]
        self.assertEqual(
            [(x["from_candidate"], x["to_candidate"], x["from_value"], x["to_value"]) for x in m_xos],
            [
                ("team-1", "team-8", 4, 16),
                ("team-8", "team-4", 16, 512),
            ],
        )

        w_xos = [x for x in xos if x["axis"] == "width_requested"]
        self.assertEqual(len(w_xos), 1)
        self.assertEqual((w_xos[0]["from_candidate"], w_xos[0]["to_candidate"]), ("team-4", "team-8"))

        o_xos = [x for x in xos if x["axis"] == "order"]
        self.assertEqual(len(o_xos), 1)
        self.assertEqual((o_xos[0]["from_candidate"], o_xos[0]["to_candidate"]), ("team-4", "team-8"))

    def test_analyser_validates_samples_strides_and_run_identity(self):
        samples, dropped = tune_analyze.load_run_data(FIXTURE_JSONL)
        self.assertEqual(dropped, [])
        key = tune_analyze.cell_key_from_record(samples[0])
        # Cell key carries (revisions.colmat, isa, toolchain, binary_sha256).
        self.assertEqual(
            key[-4:],
            (samples[0]["revisions"]["colmat"], samples[0]["isa"], samples[0]["toolchain"], None),
        )
        key_with_sha = tune_analyze.cell_key_from_record(samples[0], binary_sha256="a" * 64)
        self.assertEqual(
            key_with_sha[-4:],
            (samples[0]["revisions"]["colmat"], samples[0]["isa"], samples[0]["toolchain"], "a" * 64),
        )

        # Accepted path: unmodified fixture analyzes cleanly.
        ok_analysis = tune_analyze.analyze_records(samples)
        self.assertEqual(ok_analysis["summary"]["crossovers"], 8)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)

            # Refusal 1: stride mismatch in samples.jsonl is rejected by both load_run_data and analyze_records.
            bad_stride_samples = [json.loads(json.dumps(r)) for r in samples]
            bad_stride_samples[0]["strides"]["c"] = [1, 999]
            bad_stride_path = tmp_path / "bad_stride.jsonl"
            bad_stride_path.write_text(
                "\n".join(json.dumps(r) for r in bad_stride_samples) + "\n", encoding="utf-8"
            )
            with self.assertRaises(tune_analyze.SampleValidationError):
                tune_analyze.load_run_data(bad_stride_path)
            with self.assertRaises(tune_analyze.SampleValidationError):
                tune_analyze.analyze_records(bad_stride_samples)

            # Refusal 2: records from different runs (revisions.colmat / isa / toolchain) are refused.
            for label, mutate in (
                ("mixed_colmat_rev", lambda r: r["revisions"].__setitem__("colmat", "deadbeef" * 5)),
                ("mixed_isa", lambda r: r.__setitem__("isa", "x86_64+avx2+fma")),
                ("mixed_toolchain", lambda r: r.__setitem__("toolchain", "rustc 1.99.0")),
            ):
                mixed = [json.loads(json.dumps(r)) for r in samples]
                mutate(mixed[-1])
                with self.subTest(label=label):
                    with self.assertRaises(tune_analyze.SampleValidationError):
                        tune_analyze.analyze_records(mixed)

    def test_legacy_partial_drop_identity_raises_validation_error_not_typeerror(self):
        samples, _ = tune_analyze.load_run_data(FIXTURE_JSONL)
        first = samples[0]
        # Pre-PR drop record carries `revisions` but omits `isa` and `toolchain` -> (rev, None, None, None).
        legacy_drop = {
            "schema": tune_sweep.SCHEMA_DROP,
            "primitive": first["primitive"],
            "dtype": first["dtype"],
            "m": first["m"],
            "n": first["n"],
            "k": first["k"],
            "shape_group": first["shape_group"],
            "strides": first["strides"],
            "flags": first["flags"],
            "candidate": "team-2",
            "width_requested": first["width_requested"],
            "width_effective": 2,
            "revisions": dict(first["revisions"]),
            "rep": 0,
            "residual": 0.5,
            "tolerance": 1e-9,
            "non_finite": False,
            "reason": "legacy drop without isa/toolchain",
        }
        self.assertEqual(tune_sweep.validate_drop_record(legacy_drop), [])
        with self.assertRaises(tune_analyze.SampleValidationError) as ctx:
            tune_analyze.analyze_records(samples, dropped=[legacy_drop])
        msg = str(ctx.exception)
        self.assertIn("mixed run identities", msg)
        self.assertIn("refusing to combine", msg)

    def test_analyser_validates_correctness_explicitly(self):
        samples, _ = tune_analyze.load_run_data(FIXTURE_JSONL)
        grid = tune_sweep.load_grid(GRID_PATH)
        valid_prov = tune_analyze.RunProvenance(
            status="valid",
            manifest_path="/tmp/manifest.json",
            noise_rule=grid["noise_rule"],
            correctness=grid["correctness"],
            binaries={"pinned": {"sha256": "a" * 64}},
        )
        ok = tune_analyze.analyze_records(samples, provenance=valid_prov)
        self.assertEqual(ok["correctness"]["reference"], "naive_f64_gemm")

        for label, bad_corr, needle in (
            ("bad_reference", dict(grid["correctness"], reference="openblas_dgemm"), "naive_f64_gemm"),
            ("bad_formula", dict(grid["correctness"], tolerance_formula="tol * frob(c_ref)"), "max(m, n, k)"),
            ("bad_tol", dict(grid["correctness"], tol=0.0), "correctness.tol"),
            ("bad_on_failure", dict(grid["correctness"], on_failure="fail_run"), "drop_candidate_from_cell"),
        ):
            bad_prov = tune_analyze.RunProvenance(
                status="valid",
                manifest_path="/tmp/manifest.json",
                noise_rule=grid["noise_rule"],
                correctness=bad_corr,
                binaries={"pinned": {"sha256": "a" * 64}},
            )
            with self.subTest(label=label):
                with self.assertRaises(tune_sweep.GridError) as ctx:
                    tune_analyze.analyze_records(samples, provenance=bad_prov)
                self.assertIn(needle, str(ctx.exception))

    def test_binary_sha256_folded_into_run_identity_and_multi_binary_or_unknown_refused(self):
        samples, _ = tune_analyze.load_run_data(FIXTURE_JSONL)
        unknown_samples = [json.loads(json.dumps(r)) for r in samples]
        for r in unknown_samples:
            r["revisions"]["colmat"] = "unknown"

        # 1. Without a binary sha256 from valid provenance, `unknown` revision runs are refused
        #    so two different `--binary` builds cannot silently merge.
        with self.assertRaises(tune_analyze.SampleValidationError) as ctx:
            tune_analyze.analyze_records(unknown_samples)
        self.assertIn("unknown", str(ctx.exception))
        self.assertIn("binaries.pinned.sha256", str(ctx.exception))

        # 2. With valid provenance naming a single pinned binary sha256, `unknown` analyzes cleanly
        #    and folds the binary sha256 into the cell key and cell metadata (distinguishing two binaries).
        sha_a = "1" * 64
        sha_b = "2" * 64
        prov_a = tune_analyze.RunProvenance(
            status="valid",
            manifest_path="/tmp/a/manifest.json",
            binaries={"pinned": {"sha256": sha_a}},
        )
        prov_b = tune_analyze.RunProvenance(
            status="valid",
            manifest_path="/tmp/b/manifest.json",
            binaries={"pinned": {"sha256": sha_b}},
        )
        res_a = tune_analyze.analyze_records(unknown_samples, provenance=prov_a)
        res_b = tune_analyze.analyze_records(unknown_samples, provenance=prov_b)
        self.assertEqual(res_a["cells"][0]["binary_sha256"], sha_a)
        self.assertEqual(res_b["cells"][0]["binary_sha256"], sha_b)
        self.assertNotEqual(
            tune_analyze.cell_key_from_record(unknown_samples[0], binary_sha256=sha_a),
            tune_analyze.cell_key_from_record(unknown_samples[0], binary_sha256=sha_b),
        )

        # 3. Provenance naming more than one binary is refused.
        prov_multi = tune_analyze.RunProvenance(
            status="valid",
            manifest_path="/tmp/multi/manifest.json",
            binaries={"pinned": {"sha256": sha_a}, "candidate_b": {"sha256": sha_b}},
        )
        with self.assertRaises(tune_analyze.SampleValidationError) as ctx_multi:
            tune_analyze.analyze_records(unknown_samples, provenance=prov_multi)
        self.assertIn("multiple binaries", str(ctx_multi.exception))

        # 4. Two records with the same `"unknown"` commit and different `binary_sha256` are refused
        #    as mixed run identity (even without provenance), while a single consistent `binary_sha256`
        #    on `"unknown"` records analyzes cleanly.
        per_rec_ok = [json.loads(json.dumps(r)) for r in unknown_samples]
        for r in per_rec_ok:
            r["binary_sha256"] = sha_a
        ok_from_rec_sha = tune_analyze.analyze_records(per_rec_ok)
        self.assertEqual(ok_from_rec_sha["cells"][0]["binary_sha256"], sha_a)

        mixed_unknown_bins = [json.loads(json.dumps(r)) for r in per_rec_ok]
        mixed_unknown_bins[-1]["binary_sha256"] = sha_b
        with self.assertRaises(tune_analyze.SampleValidationError) as ctx_mixed_bin:
            tune_analyze.analyze_records(mixed_unknown_bins)
        self.assertIn("mixed run identities", str(ctx_mixed_bin.exception))

        # 5. A sample carrying a conflicting `binary_sha256` against provenance is refused.
        conflict = [json.loads(json.dumps(r)) for r in unknown_samples]
        conflict[0]["binary_sha256"] = sha_b
        with self.assertRaises(tune_analyze.SampleValidationError) as ctx_conflict:
            tune_analyze.analyze_records(conflict, provenance=prov_a)
        self.assertIn("binary_sha256", str(ctx_conflict.exception))

    def test_missing_dropped_jsonl_with_manifest_drops_emits_warning_to_stderr_and_report(self):
        samples, _ = tune_analyze.load_run_data(FIXTURE_JSONL)
        grid = tune_sweep.load_grid(GRID_PATH)
        first = samples[0]
        drop_entry = {
            "schema": tune_sweep.SCHEMA_DROP,
            "primitive": first["primitive"],
            "dtype": first["dtype"],
            "m": first["m"],
            "n": first["n"],
            "k": first["k"],
            "shape_group": first["shape_group"],
            "strides": first["strides"],
            "flags": first["flags"],
            "candidate": "team-2",
            "width_requested": first["width_requested"],
            "width_effective": 2,
            "isa": first["isa"],
            "toolchain": first["toolchain"],
            "revisions": dict(first["revisions"]),
            "rep": 0,
            "residual": 0.5,
            "tolerance": 1e-9,
            "non_finite": False,
            "reason": "synthetic drop",
        }
        manifest = {
            "schema": tune_sweep.SCHEMA_MANIFEST,
            "timestamp_utc": "2026-12-12T00:00:00Z",
            "grid": grid,
            "grid_sha256": "a" * 64,
            "host": {"hostname": "test-host"},
            "binaries": {"pinned": {"sha256": "b" * 64}},
            "revisions": {
                "colmat": {"commit": first["revisions"]["colmat"], "matches_pin": True},
                "harness": {"commit": first["revisions"]["harness"]},
            },
            "candidates": [
                {"name": "team-1", "kind": "forced_width", "forced_width": 1, "build_id": "pinned"},
            ],
            "counts": {"cells_declared": 1, "sets": 1, "samples_written": len(samples), "dropped_events": 1},
            "dropped_candidates": [drop_entry],
        }
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp) / "run_missing_drops"
            run_dir.mkdir()
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(FIXTURE_JSONL.read_text(encoding="utf-8"), encoding="utf-8")
            # Intentionally omit `dropped.jsonl`.

            prov = tune_analyze.load_run_provenance(run_dir)
            self.assertEqual(prov.status, "valid")
            self.assertEqual(prov.dropped_candidates_count, 1)
            self.assertEqual(len(prov.dropped_candidates), 1)
            self.assertEqual(prov.dropped_candidates[0]["candidate"], "team-2")
            loaded_samples, loaded_dropped = tune_analyze.load_run_data(run_dir)
            self.assertEqual(loaded_dropped, [])

            stderr_buf = io.StringIO()
            with contextlib.redirect_stderr(stderr_buf):
                analysis = tune_analyze.analyze_records(loaded_samples, dropped=loaded_dropped, provenance=prov)
            self.assertEqual(len(analysis["provenance"]["dropped_candidates"]), 1)
            self.assertEqual(analysis["provenance"]["dropped_candidates"][0]["candidate"], "team-2")
            self.assertEqual(len(analysis["warnings"]), 1)
            self.assertIn("manifest.dropped_candidates", analysis["warnings"][0])
            self.assertIn("dropped.jsonl", analysis["warnings"][0])
            self.assertIn("WARNING:", stderr_buf.getvalue())
            self.assertIn("manifest.dropped_candidates", stderr_buf.getvalue())
            report_text = tune_analyze.format_report(analysis)
            self.assertIn("manifest_dropped_candidates=1", report_text)
            self.assertIn("team-2@", report_text)
            self.assertIn("WARNING:", report_text)
            self.assertIn("manifest.dropped_candidates", report_text)

            # CLI path also emits warning to stderr, stdout report, and JSON `warnings` field.
            json_out = pathlib.Path(tmp) / "out.json"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "tune_analyze.py"), str(run_dir), "--json", str(json_out)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("WARNING:", proc.stderr)
            self.assertIn("manifest.dropped_candidates", proc.stderr)
            self.assertIn("WARNING:", proc.stdout)
            cli_data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(len(cli_data["warnings"]), 1)

            # Once `dropped.jsonl` exists and is loaded, no warning is emitted.
            (run_dir / "dropped.jsonl").write_text(json.dumps(drop_entry) + "\n", encoding="utf-8")
            loaded_samples2, loaded_dropped2 = tune_analyze.load_run_data(run_dir)
            stderr_buf2 = io.StringIO()
            with contextlib.redirect_stderr(stderr_buf2):
                analysis2 = tune_analyze.analyze_records(loaded_samples2, dropped=loaded_dropped2, provenance=prov)
            self.assertEqual(analysis2["warnings"], [])
            self.assertEqual(stderr_buf2.getvalue(), "")

    def test_provenance_separated_from_samples_and_reports_missing_or_invalid_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            run_dir = tmp_path / "run_no_manifest"
            run_dir.mkdir()
            (run_dir / "samples.jsonl").write_text(FIXTURE_JSONL.read_text(encoding="utf-8"), encoding="utf-8")

            # Missing manifest: load_run_data succeeds; load_run_provenance explicitly reports missing;
            # analysis provenance does NOT take revisions/toolchain/host from sample records.
            samples, dropped = tune_analyze.load_run_data(run_dir)
            self.assertEqual(len(samples), 75)
            self.assertEqual(dropped, [])
            prov_missing = tune_analyze.load_run_provenance(run_dir)
            self.assertEqual(prov_missing.status, "missing")
            self.assertIsNone(prov_missing.revisions)
            self.assertIsNone(prov_missing.host)
            self.assertIsNone(prov_missing.binaries)
            analysis_missing = tune_analyze.analyze_records(samples, dropped=dropped, provenance=prov_missing)
            self.assertEqual(analysis_missing["provenance"]["status"], "missing")
            self.assertIsNone(analysis_missing["provenance"]["revisions"])
            self.assertIsNone(analysis_missing["provenance"]["toolchain"])
            report_missing = tune_analyze.format_report(analysis_missing)
            self.assertIn("provenance=missing", report_missing)

            # Invalid manifest (corrupt JSON): load_run_data still loads samples cleanly (decoupled),
            # while load_run_provenance explicitly reports invalid with errors and zero inferred fields.
            (run_dir / "manifest.json").write_text("{not-json", encoding="utf-8")
            samples2, _ = tune_analyze.load_run_data(run_dir)
            self.assertEqual(len(samples2), 75)
            prov_corrupt = tune_analyze.load_run_provenance(run_dir)
            self.assertEqual(prov_corrupt.status, "invalid")
            self.assertTrue(prov_corrupt.errors)
            self.assertIsNone(prov_corrupt.revisions)

            # Invalid manifest (schema/fields missing): explicitly reported as invalid.
            (run_dir / "manifest.json").write_text(json.dumps({"schema": "wrong/0"}), encoding="utf-8")
            prov_bad_schema = tune_analyze.load_run_provenance(run_dir)
            self.assertEqual(prov_bad_schema.status, "invalid")
            self.assertTrue(any("schema" in e for e in prov_bad_schema.errors))
            analysis_invalid = tune_analyze.analyze_records(samples2, provenance=prov_bad_schema)
            self.assertEqual(analysis_invalid["provenance"]["status"], "invalid")
            self.assertIsNone(analysis_invalid["provenance"]["revisions"])
            self.assertIn("provenance=invalid", tune_analyze.format_report(analysis_invalid))

    def test_analyze_cli_reproduces_from_saved_data_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_out = pathlib.Path(tmp) / "analysis.json"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "tune_analyze.py"), str(FIXTURE_JSONL), "--json", str(json_out)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("provenance=missing", proc.stdout)
            self.assertIn("Axis: square_n", proc.stdout)
            self.assertIn("team-1 -> team-4 between square_n=32 and square_n=96", proc.stdout)
            self.assertIn("deciding before:", proc.stdout)
            self.assertIn("deciding after:", proc.stdout)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(data["summary"]["crossovers"], 8)
            self.assertEqual(data["provenance"]["status"], "missing")
            self.assertIsNone(data["provenance"]["revisions"])


class TestRunnerCorrectnessDropAndManifest(unittest.TestCase):
    def test_runner_records_manifest_binary_hash_and_dropped_candidate(self):
        stub_code = f"""#!{sys.executable}
import contextlib
import io
import json, pathlib, sys
args = sys.argv[1:]
assert args[0] == "sweep"
opts = {{}}
i = 1
while i < len(args):
    opts[args[i]] = args[i + 1]
    i += 2
cells = []
for line in pathlib.Path(opts["--cells-file"]).read_text().splitlines():
    if line.strip():
        m, n, k, order, ld_pad, group = line.split("\\t")
        cells.append((int(m), int(n), int(k), order, int(ld_pad), group))
cands = [(item.split(":")[0], int(item.split(":")[1])) for item in opts["--candidates"].split(",")]
width_req = int(opts["--width-requested"])
rep = int(opts["--rep"])
pathlib.Path(opts["--affinity-out"]).write_text(
    f"observed_cpus: 0-3\\nwidth_requested: {{width_req}}\\nplacement: unpinned\\n"
)
with open(opts["--out"], "a") as fout, open(opts["--dropped-out"], "a") as fdrop:
    for m, n, k, order, ld_pad, group in cells:
        strides = {{"a": [1, m + ld_pad], "b": [1, k + ld_pad], "c": [1, m + ld_pad]}} if order == "f" else {{"a": [k + ld_pad, 1], "b": [n + ld_pad, 1], "c": [n + ld_pad, 1]}}
        for cname, weff in cands:
            if cname == "team-2" and m == 32:
                fdrop.write(json.dumps({{
                    "schema": "colmat-tune-drop/1",
                    "primitive": "gemm", "dtype": "f64", "m": m, "n": n, "k": k, "shape_group": group,
                    "strides": strides,
                    "flags": {{"order": order, "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": ld_pad}},
                    "candidate": cname, "width_requested": width_req, "width_effective": weff,
                    "isa": "x86_64+avx2+fma", "toolchain": opts["--toolchain"],
                    "binary_sha256": opts.get("--binary-sha256"),
                    "revisions": {{
                        "colmat": opts["--colmat-rev"], "colmat_dirty": False,
                        "harness": opts["--harness-rev"], "harness_dirty": False,
                    }},
                    "rep": rep, "residual": 0.5, "tolerance": 3.2e-9, "non_finite": False,
                    "reason": "synthetic correctness failure",
                }}) + "\\n")
                continue
            base_ns = 1000 if cname == "team-1" else 2000
            for s in range(int(opts["--samples"])):
                fout.write(json.dumps({{
                    "schema": "colmat-tune/1",
                    "primitive": "gemm", "dtype": "f64", "m": m, "n": n, "k": k, "shape_group": group,
                    "row_stride": strides["c"][0], "col_stride": strides["c"][1], "strides": strides,
                    "flags": {{"order": order, "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": ld_pad}},
                    "candidate": cname, "width_requested": width_req, "width_effective": weff,
                    "isa": "x86_64+avx2+fma", "toolchain": opts["--toolchain"],
                    "binary_sha256": opts.get("--binary-sha256"),
                    "revisions": {{
                        "colmat": opts["--colmat-rev"], "colmat_dirty": False,
                        "harness": opts["--harness-rev"], "harness_dirty": False,
                    }},
                    "scratch_bytes": None, "residual": 1e-15, "rep": rep, "sample": s,
                    "ns": base_ns + rep * 10 + s,
                }}) + "\\n")
"""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            stub = tmp_path / "stub_tune_gemm.py"
            stub.write_text(stub_code, encoding="utf-8")
            stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
            run_dir = tmp_path / "run"

            rc = tune_sweep.main(
                [
                    "--grid",
                    str(GRID_PATH),
                    "--profile",
                    "evo2-zen5-16c",
                    "--binary",
                    str(stub),
                    "--widths",
                    "4",
                    "--groups",
                    "square-small",
                    "--orders",
                    "f",
                    "--sets",
                    "2",
                    "--samples",
                    "3",
                    "--prime-ms",
                    "0",
                    "--unpinned",
                    "--allow-host-mismatch",
                    "--allow-boost",
                    "--out",
                    str(run_dir),
                ]
            )
            self.assertEqual(rc, 0)
            self.assertEqual(tune_sweep.validate_run_dir(run_dir, check_git=False, root=ROOT), [])

            manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["binaries"]["pinned"]["sha256"], tune_sweep.sha256_file(stub))
            self.assertEqual(manifest["revisions"]["colmat"]["commit"], "unknown")
            self.assertFalse(manifest["revisions"]["colmat"]["matches_pin"])
            self.assertEqual(manifest["binaries"]["pinned"]["colmat_commit"], "unknown")
            self.assertIn("host", manifest)
            self.assertEqual(manifest["counts"]["dropped_events"], 2)

            samples = [
                json.loads(line)
                for line in (run_dir / "samples.jsonl").read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            # Without --colmat-rev/--checkout, prebuilt binary samples carry "unknown", never the pin,
            # and every sample/drop record carries the binary's sha256.
            pin_commit = tune_sweep.read_pin_rev(ROOT / "pins" / "colmat.rev")
            expected_sha = tune_sweep.sha256_file(stub)
            self.assertTrue(all(r["revisions"]["colmat"] == "unknown" for r in samples))
            self.assertTrue(all(r["binary_sha256"] == expected_sha for r in samples))
            self.assertFalse(any(r["revisions"]["colmat"] == pin_commit for r in samples))
            # team-2 was dropped on 32x32x32 -> zero timed samples for it on that cell!
            self.assertFalse(any(r["m"] == 32 and r["candidate"] == "team-2" for r in samples))
            self.assertTrue(any(r["m"] == 48 and r["candidate"] == "team-2" for r in samples))

            # Analyze the saved run dir directly via split sample + provenance loaders.
            prov = tune_analyze.load_run_provenance(run_dir)
            self.assertEqual(prov.status, "valid")
            self.assertEqual(prov.revisions["colmat"]["commit"], "unknown")
            s_loaded, d_loaded = tune_analyze.load_run_data(run_dir)
            analysis = tune_analyze.analyze_records(s_loaded, dropped=d_loaded, provenance=prov)
            self.assertEqual(analysis["provenance"]["status"], "valid")
            self.assertEqual(analysis["provenance"]["binaries"]["pinned"]["sha256"], tune_sweep.sha256_file(stub))
            cell32 = next(c for c in analysis["cells"] if c["m"] == 32)
            self.assertEqual(cell32["dropped_candidates"], ["team-2"])
            self.assertEqual(cell32["status"], "win")
            self.assertEqual(cell32["winner"], "team-1")

    def test_prebuilt_binary_revision_unknown_by_default_and_honors_explicit_rev(self):
        stub_code = f"""#!{sys.executable}
import contextlib
import io
import json, pathlib, sys
args = sys.argv[1:]
opts = {{args[i]: args[i + 1] for i in range(1, len(args), 2)}}
pathlib.Path(opts["--affinity-out"]).write_text("observed_cpus: 0\\nwidth_requested: 1\\nplacement: unpinned\\n")
with open(opts["--out"], "a") as fout:
    fout.write(json.dumps({{
        "schema": "colmat-tune/1",
        "primitive": "gemm", "dtype": "f64", "m": 32, "n": 32, "k": 32, "shape_group": "square-small",
        "row_stride": 1, "col_stride": 32, "strides": {{"a": [1, 32], "b": [1, 32], "c": [1, 32]}},
        "flags": {{"order": "f", "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": 0}},
        "candidate": "team-1", "width_requested": 1, "width_effective": 1,
        "isa": "x86_64+avx2+fma", "toolchain": opts["--toolchain"],
        "binary_sha256": opts.get("--binary-sha256"),
        "revisions": {{
            "colmat": opts["--colmat-rev"], "colmat_dirty": False,
            "harness": opts["--harness-rev"], "harness_dirty": False,
        }},
        "scratch_bytes": None, "residual": 1e-15, "rep": int(opts["--rep"]), "sample": 0, "ns": 1000,
    }}) + "\\n")
"""
        pin_commit = tune_sweep.read_pin_rev(ROOT / "pins" / "colmat.rev")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            stub = tmp_path / "stub_rev.py"
            stub.write_text(stub_code, encoding="utf-8")
            stub.chmod(stub.stat().st_mode | stat.S_IXUSR)

            base_argv = [
                "--grid", str(GRID_PATH), "--profile", "evo2-zen5-16c", "--binary", str(stub),
                "--widths", "1", "--groups", "square-small", "--orders", "f",
                "--sets", "1", "--samples", "1", "--prime-ms", "0",
                "--unpinned", "--allow-host-mismatch", "--allow-boost",
            ]

            cases = [
                ("no_rev", [], "unknown", False),
                ("pin_rev", ["--colmat-rev", pin_commit], pin_commit, True),
                ("other_rev", ["--colmat-rev", "deadbeefcafebabe"], "deadbeefcafebabe", False),
            ]
            for label, extra, expected_commit, expected_match in cases:
                run_dir = tmp_path / label
                rc = tune_sweep.main([*base_argv, *extra, "--out", str(run_dir)])
                self.assertEqual(rc, 0)
                manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
                with self.subTest(label=label):
                    self.assertEqual(manifest["revisions"]["colmat"]["commit"], expected_commit)
                    self.assertIs(manifest["revisions"]["colmat"]["matches_pin"], expected_match)
                    samples, _ = tune_analyze.load_run_data(run_dir)
                    self.assertTrue(all(r["revisions"]["colmat"] == expected_commit for r in samples))


if __name__ == "__main__":
    unittest.main()
