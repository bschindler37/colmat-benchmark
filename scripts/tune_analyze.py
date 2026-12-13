#!/usr/bin/env python3
"""Analyze saved stage-1 tuning-harness data (colmat-benchmark#152).

Reads ONLY the saved files (`manifest.json` + `samples.jsonl` + optional `dropped.jsonl`, or a
standalone `samples.jsonl` file) — never re-measures anything.

For each cell `(primitive, dtype, m, n, k, order, ld_pad, width_requested)`, picks the winning
candidate under the pairing rule of `scripts/pair_feature_arms.py`:

  - Per candidate, each outer set (`rep`) is reduced to one representative time (`set_statistic`,
    default `median` of its inner samples).
  - `spread = (max - min) / median` across the candidate's sets.
  - Candidate A decisively beats candidate B iff:
      1. their set ranges `[min, max]` do not overlap (`max(A) < min(B)`), AND
      2. `median(B) / median(A) - 1 > max(spread(A), spread(B))` (and `>= min_ratio_margin`).
  - A candidate wins a cell only if it decisively beats every other surviving candidate in that cell;
    otherwise the cell is `flat` (or `single` / `insufficient` / `all_dropped`).

Then scans each axis (`square_n`, `m`, `n`, `k`, `width_requested`, `order`) and prints every
crossover together with its deciding cells.
"""
from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass
import json
import math
import pathlib
import statistics
import sys
from typing import Any

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import tune_sweep  # noqa: E402


class SampleValidationError(ValueError):
    """Raised when sample/drop records fail schema, stride, or run-identity validation."""


@dataclass(frozen=True)
class RunProvenance:
    """Run provenance loaded exclusively from `manifest.json` (never inferred from samples)."""

    status: str  # "valid", "missing", or "invalid"
    manifest_path: str | None
    errors: tuple[str, ...] = ()
    grid_id: str | None = None
    grid_sha256: str | None = None
    profile: str | None = None
    placement: str | None = None
    timestamp_utc: str | None = None
    host: dict[str, Any] | None = None
    revisions: dict[str, Any] | None = None
    toolchain: dict[str, Any] | None = None
    binaries: dict[str, Any] | None = None
    noise_rule: dict[str, Any] | None = None
    correctness: dict[str, Any] | None = None
    dropped_candidates: tuple[dict[str, Any], ...] = ()

    @property
    def dropped_candidates_count(self) -> int:
        return len(self.dropped_candidates)

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "manifest_path": self.manifest_path,
            "errors": list(self.errors),
            "grid_id": self.grid_id,
            "grid_sha256": self.grid_sha256,
            "profile": self.profile,
            "placement": self.placement,
            "timestamp_utc": self.timestamp_utc,
            "host": self.host,
            "revisions": self.revisions,
            "toolchain": self.toolchain,
            "binaries": self.binaries,
            "dropped_candidates": list(self.dropped_candidates),
            "dropped_candidates_count": len(self.dropped_candidates),
        }


def _reduce_samples(values: list[float], stat: str) -> float:
    if not values:
        raise ValueError("cannot reduce an empty sample list")
    if stat == "median":
        return float(statistics.median(values))
    if stat == "min":
        return float(min(values))
    raise ValueError(f"unsupported set_statistic {stat!r}; expected 'median' or 'min'")


def compare_pair(
    xs: list[float],
    ys: list[float],
    *,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Compare two candidates' per-set timings under the `pair_feature_arms.py` rule.

    Lower time is faster.
    - `ratio = median(xs) / median(ys)` (> 1 means B/`ys` is faster; < 1 means A/`xs` is faster).
    - `winner` is `"a"` when A decisively beats B, `"b"` when B decisively beats A, else `None`.
    """
    if len(xs) < min_sets or len(ys) < min_sets:
        return {
            "n_a": len(xs),
            "n_b": len(ys),
            "median_a": float(statistics.median(xs)) if xs else None,
            "median_b": float(statistics.median(ys)) if ys else None,
            "range_a": [min(xs), max(xs)] if xs else None,
            "range_b": [min(ys), max(ys)] if ys else None,
            "spread_a": None,
            "spread_b": None,
            "max_spread": None,
            "ratio": None,
            "ranges_overlap": None,
            "verdict": "insufficient",
            "winner": None,
        }

    mx = float(statistics.median(xs))
    my = float(statistics.median(ys))
    lo_x, hi_x = float(min(xs)), float(max(xs))
    lo_y, hi_y = float(min(ys)), float(max(ys))
    sx = (hi_x - lo_x) / mx if mx > 0 else math.inf
    sy = (hi_y - lo_y) / my if my > 0 else math.inf
    max_spread = max(sx, sy)
    ranges_overlap = not (lo_y > hi_x or hi_y < lo_x)
    ratio = (mx / my) if my > 0 else math.inf

    verdict = "flat"
    winner: str | None = None
    sep_ok = (not require_non_overlapping) or (not ranges_overlap)

    if sep_ok and mx > 0 and my > 0:
        if my < mx:
            gain = ratio - 1.0
            if gain > max_spread and gain >= min_ratio_margin:
                verdict = "b_wins"
                winner = "b"
        elif mx < my:
            gain = (my / mx) - 1.0
            if gain > max_spread and gain >= min_ratio_margin:
                verdict = "a_wins"
                winner = "a"

    return {
        "n_a": len(xs),
        "n_b": len(ys),
        "median_a": mx,
        "median_b": my,
        "range_a": [lo_x, hi_x],
        "range_b": [lo_y, hi_y],
        "spread_a": sx,
        "spread_b": sy,
        "max_spread": max_spread,
        "ratio": ratio,
        "ranges_overlap": ranges_overlap,
        "verdict": verdict,
        "winner": winner,
    }


def _identity_sort_key(ident: tuple[Any, ...]) -> tuple[tuple[int, str], ...]:
    """None-safe deterministic sort key for run-identity tuples."""
    return tuple((0, "") if x is None else (1, str(x)) for x in ident)


def run_identity_from_record(
    rec: dict[str, Any],
    *,
    binary_sha256: str | None = None,
) -> tuple[str | None, str | None, str | None, str | None]:
    """Return `(revisions.colmat, isa, toolchain, binary_sha256)` identifying the run that produced `rec`."""
    revs = rec.get("revisions")
    colmat_rev = revs.get("colmat") if isinstance(revs, dict) else None
    isa = rec.get("isa")
    toolchain = rec.get("toolchain")
    rec_sha = rec.get("binary_sha256")
    eff_sha = rec_sha if isinstance(rec_sha, str) and rec_sha else binary_sha256
    return (
        colmat_rev if isinstance(colmat_rev, str) and colmat_rev else None,
        isa if isinstance(isa, str) and isa else None,
        toolchain if isinstance(toolchain, str) and toolchain else None,
        eff_sha if isinstance(eff_sha, str) and eff_sha else None,
    )


def cell_key_from_record(
    rec: dict[str, Any],
    *,
    default_run_identity: tuple[str | None, str | None, str | None, str | None] | None = None,
    binary_sha256: str | None = None,
) -> tuple[Any, ...]:
    """Canonical cell identity key from a sample or drop record, including `(colmat_rev, isa, toolchain, binary_sha256)`."""
    flags = rec.get("flags") or {}
    order = flags.get("order", "f")
    ld_pad = int(flags.get("ld_pad", 0))
    run_id = run_identity_from_record(rec, binary_sha256=binary_sha256)
    if all(v is None for v in run_id[:3]) and default_run_identity is not None:
        run_id = default_run_identity
    return (
        rec["primitive"],
        rec["dtype"],
        int(rec["m"]),
        int(rec["n"]),
        int(rec["k"]),
        order,
        ld_pad,
        int(rec["width_requested"]),
        run_id[0],
        run_id[1],
        run_id[2],
        run_id[3],
    )


def format_cell_id(cell: dict[str, Any]) -> str:
    pad = f"+pad{cell['ld_pad']}" if cell["ld_pad"] else ""
    return (
        f"{cell['primitive']}/{cell['dtype']} "
        f"{cell['m']}x{cell['n']}x{cell['k']} "
        f"{cell['order']}{pad} @{cell['width_requested']}T"
    )


def _validate_sample_or_raise(rec: Any, source: str) -> None:
    errs = tune_sweep.validate_sample_record(rec)
    if not errs:
        # Cross-check strides explicitly in the analyser against (m, n, k, order, ld_pad).
        flags = rec["flags"]
        expected = tune_sweep.strides_for(
            rec["m"], rec["n"], rec["k"], flags["order"], flags.get("ld_pad", 0)
        )
        for mat in ("a", "b", "c"):
            if rec["strides"][mat] != expected[mat]:
                errs.append(
                    f"strides.{mat}={rec['strides'][mat]} disagrees with expected {expected[mat]}"
                )
        if [rec["row_stride"], rec["col_stride"]] != expected["c"]:
            errs.append(
                f"(row_stride, col_stride)=({rec['row_stride']}, {rec['col_stride']}) "
                f"disagrees with expected {tuple(expected['c'])}"
            )
    if errs:
        raise SampleValidationError(f"{source}: invalid sample record: {'; '.join(errs)}")


def _validate_drop_or_raise(rec: Any, source: str) -> None:
    errs = tune_sweep.validate_drop_record(rec)
    if not errs:
        flags = rec["flags"]
        expected = tune_sweep.strides_for(
            rec["m"], rec["n"], rec["k"], flags["order"], flags.get("ld_pad", 0)
        )
        for mat in ("a", "b", "c"):
            if rec["strides"][mat] != expected[mat]:
                errs.append(
                    f"strides.{mat}={rec['strides'][mat]} disagrees with expected {expected[mat]}"
                )
    if errs:
        raise SampleValidationError(f"{source}: invalid drop record: {'; '.join(errs)}")


def load_run_provenance(path: pathlib.Path) -> RunProvenance:
    """Load and validate run provenance exclusively from `manifest.json` (never from samples)."""
    path = pathlib.Path(path)
    mpath = (path / "manifest.json") if path.is_dir() else (path.parent / "manifest.json")
    if not mpath.exists():
        return RunProvenance(
            status="missing",
            manifest_path=str(mpath),
            errors=(f"manifest not found: {mpath}",),
        )
    try:
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return RunProvenance(
            status="invalid",
            manifest_path=str(mpath),
            errors=(f"invalid JSON in {mpath}: {exc}",),
        )
    errs = tune_sweep.validate_manifest(manifest)
    if errs:
        return RunProvenance(
            status="invalid",
            manifest_path=str(mpath),
            errors=tuple(errs),
        )
    grid = manifest.get("grid") if isinstance(manifest.get("grid"), dict) else {}
    bins_raw = manifest.get("binaries") if isinstance(manifest.get("binaries"), dict) else {}
    binaries = {
        bid: {
            "path": info.get("path"),
            "sha256": info.get("sha256"),
            "colmat_commit": info.get("colmat_commit"),
            "colmat_dirty": info.get("colmat_dirty"),
            "lock_sha256": info.get("lock_sha256"),
        }
        for bid, info in bins_raw.items()
        if isinstance(info, dict)
    }
    raw_dropped_cands = manifest.get("dropped_candidates")
    dropped_candidates = (
        tuple(entry for entry in raw_dropped_cands if isinstance(entry, dict))
        if isinstance(raw_dropped_cands, list)
        else ()
    )
    return RunProvenance(
        status="valid",
        manifest_path=str(mpath),
        errors=(),
        grid_id=grid.get("id"),
        grid_sha256=manifest.get("grid_sha256"),
        profile=manifest.get("profile"),
        placement=manifest.get("placement"),
        timestamp_utc=manifest.get("timestamp_utc"),
        host=manifest.get("host"),
        revisions=manifest.get("revisions"),
        toolchain=manifest.get("toolchain"),
        binaries=binaries,
        noise_rule=grid.get("noise_rule"),
        correctness=grid.get("correctness"),
        dropped_candidates=dropped_candidates,
    )


def load_run_data(path: pathlib.Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Load and validate `(sample_records, dropped_records)` alone (no manifest/provenance)."""
    path = pathlib.Path(path)
    if path.is_dir():
        samples_path = path / "samples.jsonl"
        dropped_path = path / "dropped.jsonl"
    else:
        samples_path = path
        dropped_path = path.parent / "dropped.jsonl"

    if not samples_path.exists():
        raise FileNotFoundError(f"samples file not found: {samples_path}")

    samples: list[dict[str, Any]] = []
    for lineno, line in enumerate(samples_path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            raise SampleValidationError(f"{samples_path}:{lineno}: invalid JSON: {exc}") from exc
        _validate_sample_or_raise(rec, f"{samples_path}:{lineno}")
        samples.append(rec)

    dropped: list[dict[str, Any]] = []
    if dropped_path.exists():
        for lineno, line in enumerate(dropped_path.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SampleValidationError(f"{dropped_path}:{lineno}: invalid JSON: {exc}") from exc
            _validate_drop_or_raise(rec, f"{dropped_path}:{lineno}")
            dropped.append(rec)

    return samples, dropped


def judge_cell(
    cell_meta: dict[str, Any],
    by_candidate: dict[str, dict[int, list[float]]],
    candidate_widths: dict[str, int],
    *,
    dropped_candidates: list[str] | None = None,
    set_statistic: str = "median",
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Judge one cell across all surviving candidates under the pairing rule."""
    dropped_set = set(dropped_candidates or ())
    cand_stats: dict[str, dict[str, Any]] = {}
    for cand, by_rep in sorted(by_candidate.items()):
        if cand in dropped_set:
            continue
        set_values = [
            _reduce_samples(by_rep[rep], set_statistic)
            for rep in sorted(by_rep)
            if by_rep[rep]
        ]
        if not set_values:
            continue
        med = float(statistics.median(set_values))
        lo, hi = float(min(set_values)), float(max(set_values))
        spread = (hi - lo) / med if med > 0 else math.inf
        cand_stats[cand] = {
            "candidate": cand,
            "width_effective": candidate_widths.get(cand),
            "n_sets": len(set_values),
            "n_samples": sum(len(v) for v in by_rep.values()),
            "median_ns": med,
            "min_set_ns": lo,
            "max_set_ns": hi,
            "spread": spread,
            "set_values_ns": set_values,
        }

    result: dict[str, Any] = {
        **cell_meta,
        "dropped_candidates": sorted(dropped_set),
        "candidates": cand_stats,
        "status": "all_dropped",
        "winner": None,
        "sole_candidate": None,
        "runner_up": None,
        "runner_up_ratio": None,
        "contenders": [],
        "pairwise_vs_fastest": {},
    }

    if not cand_stats:
        return result

    ranked = sorted(cand_stats.values(), key=lambda c: (c["median_ns"], c["candidate"]))
    if len(ranked) == 1:
        result["status"] = "single"
        result["sole_candidate"] = ranked[0]["candidate"]
        return result

    best = ranked[0]
    pairwise: dict[str, dict[str, Any]] = {}
    insufficient = False
    non_beaten: list[str] = []

    for rival in ranked[1:]:
        cmp = compare_pair(
            best["set_values_ns"],
            rival["set_values_ns"],
            min_sets=min_sets,
            require_non_overlapping=require_non_overlapping,
            min_ratio_margin=min_ratio_margin,
        )
        pairwise[rival["candidate"]] = cmp
        if cmp["verdict"] == "insufficient":
            insufficient = True
        elif cmp["winner"] != "a":
            non_beaten.append(rival["candidate"])

    result["pairwise_vs_fastest"] = pairwise
    result["runner_up"] = ranked[1]["candidate"]
    result["runner_up_ratio"] = (
        ranked[1]["median_ns"] / best["median_ns"] if best["median_ns"] > 0 else math.inf
    )

    if insufficient:
        result["status"] = "insufficient"
        result["contenders"] = [best["candidate"]] + non_beaten
    elif not non_beaten:
        result["status"] = "win"
        result["winner"] = best["candidate"]
        result["contenders"] = [best["candidate"]]
    else:
        result["status"] = "flat"
        result["contenders"] = [best["candidate"]] + non_beaten

    return result


def _compact_cell(cell: dict[str, Any]) -> dict[str, Any]:
    winner = cell["winner"]
    w_info = cell["candidates"].get(winner) if winner else None
    r_name = cell["runner_up"]
    r_info = cell["candidates"].get(r_name) if r_name else None
    return {
        "cell_id": format_cell_id(cell),
        "m": cell["m"],
        "n": cell["n"],
        "k": cell["k"],
        "order": cell["order"],
        "ld_pad": cell["ld_pad"],
        "width_requested": cell["width_requested"],
        "status": cell["status"],
        "winner": winner,
        "winner_median_ns": w_info["median_ns"] if w_info else None,
        "winner_spread": w_info["spread"] if w_info else None,
        "runner_up": r_name,
        "runner_up_median_ns": r_info["median_ns"] if r_info else None,
        "runner_up_spread": r_info["spread"] if r_info else None,
        "runner_up_ratio": cell["runner_up_ratio"],
        "contenders": cell["contenders"],
    }


def _scan_ordered_axis(
    axis_name: str,
    slice_meta: dict[str, Any],
    ordered_points: list[tuple[Any, dict[str, Any]]],
) -> list[dict[str, Any]]:
    """Detect decisive-winner transitions along an ordered 1D slice."""
    crossovers: list[dict[str, Any]] = []
    last_val: Any = None
    last_cell: dict[str, Any] | None = None
    gap: list[dict[str, Any]] = []

    for val, cell in ordered_points:
        if cell["status"] == "win":
            if last_cell is not None and cell["winner"] != last_cell["winner"]:
                crossovers.append(
                    {
                        "axis": axis_name,
                        "slice": slice_meta,
                        "from_candidate": last_cell["winner"],
                        "to_candidate": cell["winner"],
                        "from_value": last_val,
                        "to_value": val,
                        "deciding_cells": [_compact_cell(last_cell), _compact_cell(cell)],
                        "intervening_cells": [_compact_cell(g) for g in gap],
                    }
                )
            last_val = val
            last_cell = cell
            gap = []
        elif last_cell is not None:
            gap.append(cell)
    return crossovers


def find_crossovers(cells: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Find winner crossovers across all axes: square_n, m, n, k, width_requested, and order."""
    crossovers: list[dict[str, Any]] = []

    # 1. Square-size axis (m == n == k).
    sq_slices: dict[tuple[Any, ...], list[tuple[int, dict[str, Any]]]] = collections.defaultdict(list)
    for c in cells:
        if c["m"] == c["n"] == c["k"]:
            key = (c["primitive"], c["dtype"], c["order"], c["ld_pad"], c["width_requested"])
            sq_slices[key].append((c["n"], c))
    for key, pts in sorted(sq_slices.items()):
        pts.sort(key=lambda x: x[0])
        if len(pts) >= 2:
            slice_meta = {
                "primitive": key[0],
                "dtype": key[1],
                "order": key[2],
                "ld_pad": key[3],
                "width_requested": key[4],
            }
            crossovers.extend(_scan_ordered_axis("square_n", slice_meta, pts))

    # 2. Individual rectangular dimension axes (m, n, k), excluding slices that are purely square.
    for dim, fixed_dims in (("m", ("n", "k")), ("n", ("m", "k")), ("k", ("m", "n"))):
        dim_slices: dict[tuple[Any, ...], list[tuple[int, dict[str, Any]]]] = collections.defaultdict(list)
        for c in cells:
            key = (
                c["primitive"],
                c["dtype"],
                c["order"],
                c["ld_pad"],
                c["width_requested"],
                c[fixed_dims[0]],
                c[fixed_dims[1]],
            )
            dim_slices[key].append((c[dim], c))
        for key, pts in sorted(dim_slices.items()):
            pts.sort(key=lambda x: x[0])
            if len(pts) < 2:
                continue
            if all(p[1]["m"] == p[1]["n"] == p[1]["k"] for p in pts):
                continue
            slice_meta = {
                "primitive": key[0],
                "dtype": key[1],
                "order": key[2],
                "ld_pad": key[3],
                "width_requested": key[4],
                fixed_dims[0]: key[5],
                fixed_dims[1]: key[6],
            }
            crossovers.extend(_scan_ordered_axis(dim, slice_meta, pts))

    # 3. Requested team-width axis (fixed shape & order).
    w_slices: dict[tuple[Any, ...], list[tuple[int, dict[str, Any]]]] = collections.defaultdict(list)
    for c in cells:
        key = (c["primitive"], c["dtype"], c["order"], c["ld_pad"], c["m"], c["n"], c["k"])
        w_slices[key].append((c["width_requested"], c))
    for key, pts in sorted(w_slices.items()):
        pts.sort(key=lambda x: x[0])
        if len(pts) >= 2:
            slice_meta = {
                "primitive": key[0],
                "dtype": key[1],
                "order": key[2],
                "ld_pad": key[3],
                "m": key[4],
                "n": key[5],
                "k": key[6],
            }
            crossovers.extend(_scan_ordered_axis("width_requested", slice_meta, pts))

    # 4. Layout order axis (f vs c, fixed shape & width_requested).
    o_slices: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = collections.defaultdict(dict)
    for c in cells:
        key = (c["primitive"], c["dtype"], c["ld_pad"], c["m"], c["n"], c["k"], c["width_requested"])
        o_slices[key][c["order"]] = c
    for key, by_order in sorted(o_slices.items()):
        if "f" in by_order and "c" in by_order:
            cf, cc = by_order["f"], by_order["c"]
            if cf["status"] == "win" and cc["status"] == "win" and cf["winner"] != cc["winner"]:
                crossovers.append(
                    {
                        "axis": "order",
                        "slice": {
                            "primitive": key[0],
                            "dtype": key[1],
                            "ld_pad": key[2],
                            "m": key[3],
                            "n": key[4],
                            "k": key[5],
                            "width_requested": key[6],
                        },
                        "from_candidate": cf["winner"],
                        "to_candidate": cc["winner"],
                        "from_value": "f",
                        "to_value": "c",
                        "deciding_cells": [_compact_cell(cf), _compact_cell(cc)],
                        "intervening_cells": [],
                    }
                )

    return crossovers


def analyze_records(
    samples: list[dict[str, Any]],
    *,
    dropped: list[dict[str, Any]] | None = None,
    provenance: RunProvenance | None = None,
    set_statistic: str | None = None,
    min_sets: int | None = None,
    require_non_overlapping: bool | None = None,
    min_ratio_margin: float | None = None,
    allow_mixed_runs: bool = False,
) -> dict[str, Any]:
    """Validate and analyze sample/drop records; attach provenance exclusively from `provenance`."""
    eff_provenance = (
        provenance
        if provenance is not None
        else RunProvenance(
            status="missing",
            manifest_path=None,
            errors=("no manifest/provenance supplied",),
        )
    )

    grid_rule: dict[str, Any] = {}
    if eff_provenance.status == "valid" and eff_provenance.noise_rule is not None:
        grid_rule = tune_sweep._validate_noise_rule(eff_provenance.noise_rule, "provenance.noise_rule")
    grid_correctness: dict[str, Any] | None = None
    if eff_provenance.status == "valid" and eff_provenance.correctness is not None:
        grid_correctness = tune_sweep._validate_correctness(
            eff_provenance.correctness, "provenance.correctness"
        )

    eff_stat = set_statistic if set_statistic is not None else grid_rule.get("set_statistic", "median")
    if eff_stat not in tune_sweep.SUPPORTED_SET_STATS:
        raise ValueError(
            f"unsupported set_statistic {eff_stat!r} (supported: {tune_sweep.SUPPORTED_SET_STATS})"
        )
    eff_min_sets = min_sets if min_sets is not None else int(grid_rule.get("min_sets", 2))
    if isinstance(eff_min_sets, bool) or not isinstance(eff_min_sets, int) or eff_min_sets < 1:
        raise ValueError(f"min_sets must be an integer >= 1, got {eff_min_sets!r}")
    eff_no_overlap = (
        require_non_overlapping
        if require_non_overlapping is not None
        else bool(grid_rule.get("require_non_overlapping_ranges", True))
    )
    eff_margin = (
        min_ratio_margin
        if min_ratio_margin is not None
        else float(grid_rule.get("min_ratio_margin", 0.0))
    )
    if (
        isinstance(eff_margin, bool)
        or not math.isfinite(float(eff_margin))
        or float(eff_margin) < 0.0
    ):
        raise ValueError(f"min_ratio_margin must be a finite number >= 0.0, got {eff_margin!r}")

    pinned_binary_sha256: str | None = None
    if eff_provenance.status == "valid" and isinstance(eff_provenance.binaries, dict):
        bin_entries = eff_provenance.binaries
        distinct_shas = {
            info.get("sha256")
            for info in bin_entries.values()
            if isinstance(info, dict) and isinstance(info.get("sha256"), str) and info.get("sha256")
        }
        if not allow_mixed_runs and (len(bin_entries) > 1 or len(distinct_shas) > 1):
            raise SampleValidationError(
                f"multiple binaries in provenance ({sorted(bin_entries)}, sha256={sorted(distinct_shas)}); "
                "refusing to combine records when more than one binary is in play"
            )
        pinned_info = bin_entries.get("pinned")
        if (
            isinstance(pinned_info, dict)
            and isinstance(pinned_info.get("sha256"), str)
            and pinned_info["sha256"]
        ):
            pinned_binary_sha256 = pinned_info["sha256"]

    dropped_list = list(dropped or [])
    for idx, rec in enumerate(samples):
        _validate_sample_or_raise(rec, f"samples[{idx}]")
    for idx, rec in enumerate(dropped_list):
        _validate_drop_or_raise(rec, f"dropped[{idx}]")

    if not allow_mixed_runs and pinned_binary_sha256 is not None:
        for label, recs in (("sample", samples), ("drop", dropped_list)):
            for rec in recs:
                rec_sha = rec.get("binary_sha256")
                if isinstance(rec_sha, str) and rec_sha and rec_sha != pinned_binary_sha256:
                    raise SampleValidationError(
                        f"{label} binary_sha256={rec_sha!r} disagrees with provenance pinned binary "
                        f"sha256={pinned_binary_sha256!r}"
                    )

    sample_identities = {
        run_identity_from_record(rec, binary_sha256=pinned_binary_sha256) for rec in samples
    }
    drop_identities = set()
    for rec in dropped_list:
        ident = run_identity_from_record(rec, binary_sha256=pinned_binary_sha256)
        if any(v is not None for v in ident[:3]) or (
            isinstance(rec.get("binary_sha256"), str) and bool(rec.get("binary_sha256"))
        ):
            drop_identities.add(ident)
    all_identities = sample_identities | drop_identities
    if not allow_mixed_runs and len(all_identities) > 1:
        ordered_ids = sorted(all_identities, key=_identity_sort_key)
        raise SampleValidationError(
            "mixed run identities (revisions.colmat, isa, toolchain, binary_sha256) across records: "
            f"{ordered_ids}; refusing to combine records from different runs"
        )
    if not allow_mixed_runs:
        for ident in sorted(all_identities, key=_identity_sort_key):
            if ident[0] == tune_sweep.UNKNOWN_REVISION and ident[3] is None:
                raise SampleValidationError(
                    "records carry revisions.colmat='unknown' without a binary sha256 from valid "
                    "provenance (binaries.pinned.sha256); refusing to analyze unidentifiable "
                    "--binary runs that could silently merge different binaries"
                )
    default_run_id = next(iter(sample_identities)) if len(sample_identities) == 1 else None

    warnings: list[str] = []
    if (
        eff_provenance.status == "valid"
        and eff_provenance.dropped_candidates_count > 0
        and not dropped_list
    ):
        if eff_provenance.manifest_path:
            dropped_path = pathlib.Path(eff_provenance.manifest_path).parent / "dropped.jsonl"
            state = "missing" if not dropped_path.exists() else "empty"
            location = f"{dropped_path} is {state}"
        else:
            location = "dropped.jsonl is missing or empty"
        msg = (
            f"manifest.dropped_candidates lists {eff_provenance.dropped_candidates_count} drop event(s), "
            f"but no dropped records were loaded ({location}); "
            "correctness drops may not be excluded from cell judging"
        )
        warnings.append(msg)
        print(f"WARNING: {msg}", file=sys.stderr)

    cell_metas: dict[tuple[Any, ...], dict[str, Any]] = {}
    grouped: dict[tuple[Any, ...], dict[str, dict[int, list[float]]]] = collections.defaultdict(
        lambda: collections.defaultdict(lambda: collections.defaultdict(list))
    )
    cand_widths: dict[tuple[Any, ...], dict[str, int]] = collections.defaultdict(dict)
    dropped_by_cell: dict[tuple[Any, ...], set[str]] = collections.defaultdict(set)

    for rec in dropped_list:
        key = cell_key_from_record(
            rec,
            default_run_identity=default_run_id,
            binary_sha256=pinned_binary_sha256,
        )
        dropped_by_cell[key].add(rec["candidate"])
        if key not in cell_metas:
            cell_metas[key] = {
                "primitive": key[0],
                "dtype": key[1],
                "m": key[2],
                "n": key[3],
                "k": key[4],
                "order": key[5],
                "ld_pad": key[6],
                "width_requested": key[7],
                "shape_group": rec.get("shape_group", ""),
                "binary_sha256": key[11],
            }

    for rec in samples:
        key = cell_key_from_record(rec, binary_sha256=pinned_binary_sha256)
        if key not in cell_metas:
            cell_metas[key] = {
                "primitive": key[0],
                "dtype": key[1],
                "m": key[2],
                "n": key[3],
                "k": key[4],
                "order": key[5],
                "ld_pad": key[6],
                "width_requested": key[7],
                "shape_group": rec.get("shape_group", ""),
                "binary_sha256": key[11],
            }
        cand = rec["candidate"]
        rep = int(rec["rep"])
        grouped[key][cand][rep].append(float(rec["ns"]))
        cand_widths[key][cand] = int(rec["width_effective"])

    cells = []
    cells_by_run_id: dict[tuple[Any, Any, Any, Any], list[dict[str, Any]]] = collections.defaultdict(list)
    for key in sorted(cell_metas, key=lambda k: (k[:8], _identity_sort_key(k[8:]))):
        judged = judge_cell(
            cell_metas[key],
            grouped[key],
            cand_widths[key],
            dropped_candidates=sorted(dropped_by_cell[key]),
            set_statistic=eff_stat,
            min_sets=eff_min_sets,
            require_non_overlapping=eff_no_overlap,
            min_ratio_margin=eff_margin,
        )
        cells.append(judged)
        cells_by_run_id[(key[8], key[9], key[10], key[11])].append(judged)

    crossovers: list[dict[str, Any]] = []
    for run_id in sorted(cells_by_run_id, key=_identity_sort_key):
        crossovers.extend(find_crossovers(cells_by_run_id[run_id]))

    status_counts = collections.Counter(c["status"] for c in cells)
    return {
        "noise_rule": {
            "rule": "pair_feature_arms_v1",
            "set_statistic": eff_stat,
            "spread": "range_over_median",
            "min_sets": eff_min_sets,
            "require_non_overlapping_ranges": eff_no_overlap,
            "min_ratio_margin": eff_margin,
        },
        "correctness": grid_correctness,
        "summary": {
            "samples": len(samples),
            "cells": len(cells),
            "dropped_events": len(dropped_list),
            "status_counts": dict(status_counts),
            "crossovers": len(crossovers),
        },
        "warnings": warnings,
        "provenance": eff_provenance.to_dict(),
        "cells": cells,
        "crossovers": crossovers,
    }


def _fmt_ns(ns: float | None) -> str:
    if ns is None:
        return "-"
    if ns >= 1e6:
        return f"{ns / 1e6:.3f} ms"
    if ns >= 1e3:
        return f"{ns / 1e3:.2f} us"
    return f"{ns:.1f} ns"


def format_report(analysis: dict[str, Any]) -> str:
    """Render a concise, reproducible plain-text report of per-cell winners and crossovers."""
    lines: list[str] = []
    prov = analysis["provenance"]
    rule = analysis["noise_rule"]
    summary = analysis["summary"]

    lines.append("=== Tuning Sweep Analysis ===")
    if prov["status"] == "valid":
        revs = prov.get("revisions") or {}
        colmat_rev = ((revs.get("colmat") or {}).get("commit") or "?")[:12]
        harness_rev = ((revs.get("harness") or {}).get("commit") or "?")[:12]
        lines.append(
            f"provenance=valid grid={prov.get('grid_id')} profile={prov.get('profile')} "
            f"placement={prov.get('placement')} colmat={colmat_rev} harness={harness_rev}"
        )
    else:
        reason = "; ".join(prov.get("errors") or []) or prov["status"]
        lines.append(f"provenance={prov['status']} ({reason})")
    lines.append(
        f"rule={rule['rule']} set_stat={rule['set_statistic']} spread={rule['spread']} "
        f"min_sets={rule['min_sets']} non_overlapping={rule['require_non_overlapping_ranges']} "
        f"min_ratio_margin={rule['min_ratio_margin']}"
    )
    lines.append(
        f"samples={summary['samples']} cells={summary['cells']} "
        f"dropped_events={summary['dropped_events']} statuses={summary['status_counts']} "
        f"crossovers={summary['crossovers']}"
    )
    prov_drops = prov.get("dropped_candidates") or []
    if prov_drops:
        drop_labels = sorted(
            {
                f"{d.get('candidate', '?')}@{d.get('m', '?')}x{d.get('n', '?')}x{d.get('k', '?')}"
                f"/{((d.get('flags') or {}).get('order', '?'))}/{d.get('width_requested', '?')}T"
                for d in prov_drops
                if isinstance(d, dict)
            }
        )
        lines.append(
            f"manifest_dropped_candidates={len(prov_drops)} ({', '.join(drop_labels)})"
        )
    for warning in analysis.get("warnings") or []:
        lines.append(f"WARNING: {warning}")

    lines.append("")
    lines.append("--- Per-cell winners ---")
    lines.append(
        f"{'cell':<36} {'status':<12} {'winner':<20} {'median':>11} {'spread':>7} "
        f"{'runner_up':<10} {'ratio':>7}  candidates"
    )
    for cell in analysis["cells"]:
        cid = format_cell_id(cell)
        status = cell["status"]
        if status == "win":
            w = cell["winner"]
            wi = cell["candidates"][w]
            w_med = _fmt_ns(wi["median_ns"])
            w_sp = f"{wi['spread'] * 100:.1f}%"
            ru = cell["runner_up"] or "-"
            rat = f"{cell['runner_up_ratio']:.3f}x" if cell["runner_up_ratio"] is not None else "-"
            w_label = w
        elif status == "single":
            w = cell["sole_candidate"]
            wi = cell["candidates"][w]
            w_med = _fmt_ns(wi["median_ns"])
            w_sp = f"{wi['spread'] * 100:.1f}%"
            ru = "-"
            rat = "-"
            w_label = f"({w})"
        else:
            w_label = "/".join(cell["contenders"]) if cell["contenders"] else "-"
            w_med = "-"
            w_sp = "-"
            ru = cell["runner_up"] or "-"
            rat = f"{cell['runner_up_ratio']:.3f}x" if cell["runner_up_ratio"] is not None else "-"
        cand_desc = ", ".join(
            f"{c['candidate']}={_fmt_ns(c['median_ns'])}({c['spread']*100:.1f}%,n={c['n_sets']})"
            for c in sorted(cell["candidates"].values(), key=lambda x: x["median_ns"])
        )
        if cell["dropped_candidates"]:
            cand_desc += f" [dropped: {','.join(cell['dropped_candidates'])}]"
        lines.append(
            f"{cid:<36} {status:<12} {w_label:<20} {w_med:>11} {w_sp:>7} {ru:<10} {rat:>7}  {cand_desc}"
        )

    lines.append("")
    lines.append("--- Crossovers per axis ---")
    if not analysis["crossovers"]:
        lines.append("(no decisive crossovers found)")
    else:
        by_axis: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
        for xo in analysis["crossovers"]:
            by_axis[xo["axis"]].append(xo)
        for axis, items in by_axis.items():
            lines.append(f"Axis: {axis} ({len(items)} crossover(s))")
            for xo in items:
                sl = ", ".join(f"{k}={v}" for k, v in xo["slice"].items())
                lines.append(
                    f"  [{sl}] {xo['from_candidate']} -> {xo['to_candidate']} "
                    f"between {axis}={xo['from_value']} and {axis}={xo['to_value']}"
                )
                before, after = xo["deciding_cells"]
                lines.append(
                    f"    deciding before: {before['cell_id']} -> {before['winner']} "
                    f"({_fmt_ns(before['winner_median_ns'])}, spread={before['winner_spread']*100:.1f}%, "
                    f"vs {before['runner_up']} {before['runner_up_ratio']:.3f}x)"
                )
                if xo["intervening_cells"]:
                    mid = ", ".join(
                        f"{g['cell_id']} ({g['status']}: {'/'.join(g['contenders']) or '-'})"
                        for g in xo["intervening_cells"]
                    )
                    lines.append(f"    intervening:     {mid}")
                lines.append(
                    f"    deciding after:  {after['cell_id']} -> {after['winner']} "
                    f"({_fmt_ns(after['winner_median_ns'])}, spread={after['winner_spread']*100:.1f}%, "
                    f"vs {after['runner_up']} {after['runner_up_ratio']:.3f}x)"
                )

    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", type=pathlib.Path, help="run directory (manifest.json + samples.jsonl) or samples.jsonl file")
    ap.add_argument("--set-statistic", choices=("median", "min"), default=None, help="override per-set reduction")
    ap.add_argument("--min-sets", type=int, default=None, help="override minimum outer sets required per candidate")
    ap.add_argument("--min-ratio-margin", type=float, default=None, help="override minimum ratio-1 margin")
    ap.add_argument("--json", dest="json_out", type=pathlib.Path, default=None, help="write full structured JSON output")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    provenance = load_run_provenance(args.input)
    samples, dropped = load_run_data(args.input)
    analysis = analyze_records(
        samples,
        dropped=dropped,
        provenance=provenance,
        set_statistic=args.set_statistic,
        min_sets=args.min_sets,
        min_ratio_margin=args.min_ratio_margin,
    )
    sys.stdout.write(format_report(analysis))
    if args.json_out:
        args.json_out.write_text(json.dumps(analysis, indent=2) + "\n", encoding="utf-8")
    if provenance.status == "invalid":
        print(
            f"WARNING: invalid manifest at {provenance.manifest_path}: {'; '.join(provenance.errors)}",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
