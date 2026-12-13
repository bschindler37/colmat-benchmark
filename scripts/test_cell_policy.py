"""#189/#190: the suite's declared per-cell caps and omissions reach the harness as written."""
from pathlib import Path
import os
import tempfile
import unittest

import yaml

import record_run

ROOT = Path(__file__).resolve().parents[1]


def write(doc):
    handle = tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False)
    handle.write(yaml.safe_dump(doc))
    handle.close()
    return handle.name


def declared_cells(suite):
    """Every (row, family, shape, threads) the suite's `runs` declare, rows under the harness's names."""
    cells = set()
    for run in suite["runs"]:
        threads = {str(t) for t in run["threads"]}
        for ts in (run.get("profile_threads") or {}).values():
            threads |= {str(t) for t in ts}
        rows = {"colmat" if e == "faer-fork" else "faer" if e == "faer-upstream" else e for e in run["engines"]}
        for pop in run["populations"]:
            for group in pop["groups"]:
                for family in suite["family_groups"][group]:
                    cells |= {(r, family, str(n), t) for r in rows for n in pop["n"] for t in threads}
    return cells


def matches(pattern, actual):
    return actual.startswith(pattern[:-1]) if pattern.endswith("*") else pattern == actual


class CellPolicy(unittest.TestCase):
    def setUp(self):
        # Restore the policy variables a test sets, whatever the test order.
        for name in ("FBENCH_CELL_CAPS", "FBENCH_CELL_OMIT"):
            previous = os.environ.get(name)
            self.addCleanup(lambda n=name, v=previous: os.environ.pop(n, None) if v is None
                            else os.environ.__setitem__(n, v))

    def test_declared_policy_is_exported_as_the_harness_reads_it(self):
        path = write({"s": {"caps": [{"family": "lu", "shape": "8192", "threads": "*", "seconds": 7200}],
                            "omitted": [{"family": "svd_thin", "shape": "8192", "threads": 128,
                                         "reason": "does not fit"}]}})
        self.assertEqual(record_run.cell_policy_env("s", path), ("lu|8192|*=7200", "svd_thin|8192|128=does not fit"))

    def test_a_suite_without_an_entry_has_no_policy(self):
        self.assertEqual(record_run.cell_policy_env("other", write({"s": {}})), ("", ""))

    def test_malformed_entries_stop_the_recorder(self):
        for entry in ({"caps": [{"family": "lu", "shape": "8192", "threads": "*", "seconds": "x"}]},
                      {"caps": [{"family": "lu", "shape": "8|1", "threads": "*", "seconds": 5}]},
                      {"omitted": [{"family": "lu", "shape": "8192", "threads": "*"}]},
                      {"omitted": [{"family": "lu", "shape": "8192", "threads": "*", "reason": "a;b"}]}):
            with self.assertRaises(SystemExit):
                record_run.cell_policy_env("s", write({"s": entry}))

    def test_ambient_values_are_dropped(self):
        os.environ["FBENCH_CELL_CAPS"] = "lu|1|*=1"
        os.environ["FBENCH_CELL_OMIT"] = "lu|1|*=x"
        with tempfile.TemporaryDirectory() as root:
            record_run.apply_cell_policy("s", root)
        self.assertNotIn("FBENCH_CELL_CAPS", os.environ)
        self.assertNotIn("FBENCH_CELL_OMIT", os.environ)

    def test_a_row_axis_is_exported_as_a_fourth_field(self):
        path = write({"s": {"omitted": [{"family": "lu", "shape": "8", "threads": "*", "row": "lapack-*",
                                         "reason": "why"}]}})
        self.assertEqual(record_run.cell_policy_env("s", path), ("", "lu|8|*|lapack-*=why"))
        for bad in ("", "a|b"):
            path = write({"s": {"omitted": [{"family": "lu", "shape": "8", "threads": "*", "row": bad,
                                             "reason": "why"}]}})
            with self.assertRaises(SystemExit):
                record_run.cell_policy_env("s", path)

    def test_invalid_yaml_is_refused_without_a_traceback(self):
        handle = tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False)
        handle.write("s: [unclosed")
        handle.close()
        with self.assertRaises(SystemExit):
            record_run.cell_policy_env("s", handle.name)

    def test_the_ohtaka_large_declaration_is_valid_and_omits_what_it_names(self):
        caps, omit = record_run.cell_policy_env("faer-kernels-ohtaka-large", ROOT / "benchmarks" / "cell_policy.yaml")
        self.assertIn("full_piv_lu|8192|*|lapack-*=", omit)
        self.assertNotIn("colmat", omit)
        self.assertIn("extrapolated, not measured", omit)

    def test_every_cap_fires_inside_the_slice(self):
        """A cap at or above the 1800 s allocation never fires: the wall removes the cell with no row."""
        caps, _ = record_run.cell_policy_env("faer-kernels-ohtaka-large", ROOT / "benchmarks" / "cell_policy.yaml")
        for item in caps.split(";"):
            self.assertLess(int(item.rsplit("=", 1)[1]), 1800, item)

    def test_policy_entries_name_cells_the_suite_declares(self):
        """A typo in family/shape/threads/row would match nothing and stay green."""
        suite = yaml.safe_load((ROOT / "benchmarks" / "suites" / "faer-kernels-ohtaka-large.yaml").read_text())
        cells = declared_cells(suite)
        caps, omit = record_run.cell_policy_env("faer-kernels-ohtaka-large", ROOT / "benchmarks" / "cell_policy.yaml")
        for text in (caps, omit):
            for item in filter(None, text.split(";")):
                key = item.split("=", 1)[0].split("|")
                key += ["*"] * (4 - len(key))
                family, shape, threads, row = key
                self.assertTrue(any(matches(family, c[1]) and matches(shape, c[2]) and matches(threads, c[3])
                                    and matches(row, c[0]) for c in cells), f"matches no declared cell: {item}")

    def test_the_recorder_does_not_pin_a_cell_timeout(self):
        """An explicit --cell-timeout beats a declared cap, so the recorded argv must leave it unset."""
        self.assertNotIn("cell-timeout", (ROOT / "benchmarks" / "campaign.yaml").read_text())

    def test_the_manifest_records_the_policy_variables(self):
        recorded = yaml.safe_load((ROOT / "benchmarks" / "campaign.yaml").read_text())["measured"]["recorded_env"]
        for name in ("FBENCH_CELL_CAPS", "FBENCH_CELL_OMIT"):
            self.assertIn(name, recorded)


if __name__ == "__main__":
    unittest.main()
