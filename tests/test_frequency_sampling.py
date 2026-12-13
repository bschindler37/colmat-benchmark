"""Fixed-input tests for per-cell frequency sampling and the evo2 2.85 GHz floor."""
import csv
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

from campaign_toolkit import (
    declarations,
    descriptor,
    frequency,
    publish_report,
    record_run,
    report_run,
    validate_run,
)

ROOT = pathlib.Path(__file__).resolve().parents[1]
EVO2_PROFILE = "evo2-zen5-16c-smt-off"
EVO2_MIN_FREQ_KHZ = 2_850_000


def write_sysfs(root, freqs_khz, temps_mc):
    """Populate a fake sysfs root with scaling_cur_freq and hwmon temp*_input files."""
    root = pathlib.Path(root)
    for cpu, freq in freqs_khz.items():
        if freq is None:
            continue
        p = root / frequency.CPU / f"cpu{cpu}" / "cpufreq" / "scaling_cur_freq"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"{freq}\n")
    for idx, temp_mc in enumerate(temps_mc, start=1):
        p = root / frequency.HWMON / "hwmon0" / f"temp{idx}_input"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"{temp_mc}\n")


class FrequencySamplingTest(unittest.TestCase):
    def evo2_profile(self):
        descriptor.set_root(ROOT)
        profiles = descriptor.current().profiles()
        return next(p for p in profiles if p["name"] == EVO2_PROFILE)

    def test_evo2_profile_declares_2850_mhz_floor_and_validates(self):
        profile = self.evo2_profile()
        self.assertEqual(profile.get("min_freq_khz"), EVO2_MIN_FREQ_KHZ)
        # All campaign declarations (including profiles.yaml with min_freq_khz) remain valid.
        self.assertEqual(declarations.check(ROOT), [])

    def test_recorded_evo2_manifests_without_frequency_still_validate(self):
        # Declaring min_freq_khz on evo2-zen5-16c-smt-off must not retro-fail historical
        # manifests recorded before campaign_toolkit.frequency existed.
        descriptor.set_root(ROOT)
        manifests = sorted((ROOT / "data" / "results" / EVO2_PROFILE).glob("*/*/run.yaml"))
        self.assertTrue(manifests)
        for manifest in manifests:
            with self.subTest(manifest=manifest.relative_to(ROOT)):
                self.assertEqual(validate_run.validate(manifest), [])

    def test_evo2_frequency_observer_stays_off_measured_cores_on_1t_to_8t(self):
        profile = self.evo2_profile()
        expected = {
            1: ("0", set(range(8, 16))),
            4: ("0-3", set(range(8, 16))),
            8: ("0-7", set(range(8, 16))),
            16: ("0-15", set()),
        }
        for threads, (measured, obs_cpus) in expected.items():
            obs = record_run.frequency_observer(profile, threads, measured)
            self.assertEqual(obs["cpus"], obs_cpus, threads)
            measured_set = record_run.parse_cpu_list(measured)
            self.assertEqual(obs["cpus"] & measured_set, set(), threads)

    def test_sampler_sidecar_and_guard_pass_at_or_above_floor(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            sysfs = tmp / "sysfs"
            write_sysfs(sysfs, {0: 2_965_000, 1: 2_988_000, 2: 2_991_000, 3: 3_012_000},
                        [54_200, 57_600])
            ticks = iter([1000.0, 1010.0])
            sampler = frequency.Sampler([0, 1, 2, 3], observer=range(8, 16),
                                        root=sysfs, clock=lambda: next(ticks))
            sampler.take()
            sampler.take()

            sidecar = tmp / "run0-gemm-small-4t.csv.freq.csv"
            frequency.write_samples(sidecar, sampler.samples)
            with open(sidecar, newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 8)
            self.assertEqual(list(rows[0].keys()), list(frequency.SAMPLE_FIELDS))
            self.assertEqual(rows[0]["freq_khz"], "2965000")
            self.assertEqual(rows[0]["temp_max_c"], "57.6")

            stats = frequency.summarise(sampler.samples)
            self.assertEqual(stats["freq_khz"]["min"], 2_965_000)
            self.assertAlmostEqual(stats["freq_khz"]["mean"], 2_989_000.0, places=3)
            self.assertEqual(stats["temp_max_c"], 57.6)
            self.assertEqual(stats["sample_count"], 2)

            status, problems = frequency.guard(EVO2_MIN_FREQ_KHZ, stats, cells=1)
            self.assertEqual((status, problems), ("ok", []))

            manifest = {
                "threads": {
                    "counts": [4],
                    "cpu_sets": {"4": "0-3"},
                    "frequency": {
                        "interval_s": 10.0,
                        "source": frequency.SOURCE,
                        "ok": True,
                        "rows": {
                            "4": {
                                "cpus": "0-3",
                                "observer_cpus": "8-15",
                                "observer_source": "the profile's thread_rows",
                                "unobserved": False,
                                "min_freq_khz": EVO2_MIN_FREQ_KHZ,
                                "samples": [sidecar.name],
                                "cells": 1,
                                **stats,
                                "status": status,
                                "problems": problems,
                            },
                        },
                    },
                },
            }
            self.assertEqual(validate_run.frequency_errors(manifest, tmp), [])

            # Removing the sidecar is caught by validate_run.frequency_errors.
            sidecar.unlink()
            errs = validate_run.frequency_errors(manifest, tmp)
            self.assertTrue(any("not in the run directory" in e for e in errs), errs)

    def test_guard_rejects_below_floor_and_unmeasured_samples(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            below_sysfs = tmp / "below"
            write_sysfs(below_sysfs, {0: 2_849_000, 1: 2_990_000}, [55_000])
            sampler = frequency.Sampler([0, 1], observer=range(8, 16),
                                        root=below_sysfs, clock=lambda: 1000.0)
            sampler.take()
            stats = frequency.summarise(sampler.samples)
            status, problems = frequency.guard(EVO2_MIN_FREQ_KHZ, stats, cells=1)
            self.assertEqual(status, "below_min_freq")
            self.assertEqual(len(problems), 1)
            self.assertIn("2849000", problems[0])
            self.assertIn(str(EVO2_MIN_FREQ_KHZ), problems[0])

            empty_sysfs = tmp / "empty"
            empty_sysfs.mkdir()
            empty_sampler = frequency.Sampler([0, 1], observer=range(8, 16),
                                              root=empty_sysfs, clock=lambda: 1000.0)
            empty_sampler.take()
            empty_stats = frequency.summarise(empty_sampler.samples)
            status, problems = frequency.guard(EVO2_MIN_FREQ_KHZ, empty_stats, cells=1)
            self.assertEqual(status, "unmeasured")
            self.assertEqual(len(problems), 1)
            # A row with no successful cells (cells=0) is not flagged unmeasured.
            self.assertEqual(frequency.guard(EVO2_MIN_FREQ_KHZ, empty_stats, cells=0), ("ok", []))

    def test_no_floor_profile_and_host_without_cpufreq_stay_allowed(self):
        # A profile with no min_freq_khz (e.g. ohtaka-cpu) and a host that exposes no cpufreq
        # sysfs must remain allowed, never infer a floor, and report frequency as unreadable.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            empty_sysfs = tmp / "no-cpufreq"
            empty_sysfs.mkdir()
            sampler = frequency.Sampler([0, 1], observer=range(4, 16),
                                        root=empty_sysfs, clock=lambda: 1000.0)
            sampler.take()
            sidecar = tmp / "run0-gemm-small-2t.csv.freq.csv"
            frequency.write_samples(sidecar, sampler.samples)
            stats = frequency.summarise(sampler.samples)
            self.assertIsNone(stats["freq_khz"])

            status, problems = frequency.guard(None, stats, cells=1)
            self.assertEqual((status, problems), ("ok", []))

            manifest = {
                "threads": {
                    "counts": [2],
                    "cpu_sets": {"2": "0-1"},
                    "frequency": {
                        "interval_s": 10.0,
                        "source": frequency.SOURCE,
                        "ok": True,
                        "rows": {
                            "2": {
                                "cpus": "0-1",
                                "observer_cpus": "4-15",
                                "observer_source": "the profile's thread_rows",
                                "unobserved": False,
                                "min_freq_khz": None,
                                "samples": [sidecar.name],
                                "cells": 1,
                                **stats,
                                "status": status,
                                "problems": problems,
                            },
                        },
                    },
                },
            }
            self.assertEqual(validate_run.frequency_errors(manifest, tmp), [])
            lines = "\n".join(report_run.frequency_lines(manifest))
            self.assertIn("frequency not readable (null)", lines)
            self.assertIn("no frequency floor declared", lines)

    def test_below_floor_run_is_refused_for_publication(self):
        # A run whose threads.frequency.ok is false is recorded on disk beside its sidecar, then
        # refused for publication with the failing row and problem named.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            run_dir = tmp / "below-floor-run"
            run_dir.mkdir()
            # The sidecar the manifest names is written, so the refusal asserted here is the floor
            # gate and not a missing sidecar (#255 review n6).
            sysfs = tmp / "below-floor-sysfs"
            write_sysfs(sysfs, {0: 2_849_000, 1: 2_851_000}, [55_000])
            sampler = frequency.Sampler([0, 1], observer=range(8, 16), root=sysfs,
                                        clock=lambda: 1000.0)
            sampler.take()
            sidecar = run_dir / "run0.csv.freq.csv"
            frequency.write_samples(sidecar, sampler.samples)
            stats = frequency.summarise(sampler.samples)
            status, problems = frequency.guard(EVO2_MIN_FREQ_KHZ, stats, cells=1)
            self.assertEqual(status, "below_min_freq")
            manifest = {
                "suite_id": "colmat-kernels",
                "target_profile": EVO2_PROFILE,
                "threads": {
                    "counts": [4],
                    "cpu_sets": {"4": "0-3"},
                    "frequency": {
                        "interval_s": 10.0,
                        "source": frequency.SOURCE,
                        "ok": False,
                        "rows": {
                            "4": {
                                "cpus": "0-3",
                                "observer_cpus": "8-15",
                                "observer_source": "the profile's thread_rows",
                                "unobserved": False,
                                "min_freq_khz": EVO2_MIN_FREQ_KHZ,
                                "samples": [sidecar.name],
                                "cells": 1,
                                **stats,
                                "status": status,
                                "problems": problems,
                            },
                        },
                    },
                },
            }
            (run_dir / "run.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False))
            descriptor.set_root(ROOT)
            self.assertEqual(validate_run.frequency_errors(manifest, run_dir), [])
            with self.assertRaises(SystemExit) as refused:
                publish_report.publish(run_dir)
            msg = str(refused.exception)
            self.assertIn("min_freq_khz", msg)
            self.assertIn("2849000", msg)

            # The campaign's shim is the route publication actually takes: its failed-cell guard
            # runs on the run directory first and finds nothing to refuse, then the toolkit's
            # floor gate refuses it. Exercised here so the guard path cannot rot unnoticed.
            shim = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "publish_report.py"), str(run_dir)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(shim.returncode, 0)
            self.assertIn("min_freq_khz", shim.stdout + shim.stderr)
            self.assertIn("2849000", shim.stdout + shim.stderr)


if __name__ == "__main__":
    unittest.main()
