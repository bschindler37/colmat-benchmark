"""Contract checks for the colmat-kernels-ql-polar suite (colmat-benchmark#84)."""
import pathlib
import re
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_suite(name):
    return yaml.safe_load((ROOT / 'benchmarks/suites' / f'{name}.yaml').read_text())


def parse_shape(text):
    parts = [int(p) for p in str(text).split('x')]
    if len(parts) == 1:
        return parts[0], parts[0]
    if len(parts) == 2:
        return parts[0], parts[1]
    raise AssertionError(f'unexpected linalg shape {text!r}')


class QlPolarSuiteTest(unittest.TestCase):
    def setUp(self):
        self.suite = load_suite('colmat-kernels-ql-polar')
        self.base = load_suite('colmat-kernels')

    def test_declares_all_requested_workloads_and_qr_lq_references(self):
        groups = self.suite['family_groups']
        all_families = {f for members in groups.values() for f in members}
        for name in ('ql', 'rq', 'lq', 'qr', 'qp3', 'polar_svd', 'polar_qdwh'):
            self.assertIn(name, all_families)
        # QL/RQ share their exact shape populations with QR/LQ so the reversed-view cost shows up.
        for pop in self.suite['runs'][0]['populations']:
            pop_families = {f for g in pop['groups'] for f in groups[g]}
            if 'ql' in pop_families:
                self.assertIn('qr', pop_families)
            if 'rq' in pop_families:
                self.assertIn('lq', pop_families)

    def test_grid_matches_axes_and_thread_widths(self):
        run = self.suite['runs'][0]
        base_run = self.base['runs'][0]
        self.assertEqual(run['dtypes'], ['f64', 'c64'])
        self.assertEqual(run['order'], ['c', 'f'])
        self.assertEqual(run['threads'], base_run['threads'])
        self.assertEqual(run['profile_threads'], base_run['profile_threads'])
        self.assertEqual(run['cpu_sets'], base_run['cpu_sets'])
        self.assertEqual(run['engines'], base_run['engines'])
        self.assertEqual(self.suite['required_profiles'], [])
        self.assertEqual(self.suite['optional_profiles'], self.base['optional_profiles'])

    def test_all_shapes_are_square_or_tall_and_both_are_present(self):
        has_square = False
        has_tall = False
        for pop in self.suite['runs'][0]['populations']:
            for shape in pop['n']:
                m, n = parse_shape(shape)
                self.assertGreaterEqual(m, n, f'{shape} violates m >= n')
                if m == n:
                    has_square = True
                else:
                    has_tall = True
        self.assertTrue(has_square, 'suite must include square shapes')
        self.assertTrue(has_tall, 'suite must include tall (m > n) shapes')

    def test_harness_all_families_covers_every_suite_family(self):
        main_rs = (ROOT / 'fbench/src/main.rs').read_text()
        match = re.search(r'const ALL_FAMILIES:\s*&\[&str\]\s*=\s*&\[(.*?)\];', main_rs, re.S)
        self.assertIsNotNone(match)
        known = set(re.findall(r'"([^"]+)"', match.group(1)))
        declared = {f for members in self.suite['family_groups'].values() for f in members}
        self.assertTrue(declared <= known, f'missing in ALL_FAMILIES: {sorted(declared - known)}')


if __name__ == '__main__':
    unittest.main()
