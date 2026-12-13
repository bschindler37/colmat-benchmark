"""The evo2 16T row is profile-scoped, and the shared grid does not move (#137).

`colmat-kernels` and `colmat-kernels-large` declare the grid every profile measures in `threads`
(1/4/8T, and 4/8T for the large suite) and evo2's own rows in `profile_threads` (1/4/8/16T, and
4/8/16T): 16T is one thread per physical core on that machine and no other profile either suite
lists has 16 cores. Widening the shared `threads` would put a 16T row on every profile, which is a
different decision than the one the issue asked for; dropping the scoped entry takes evo2 back to
half its cores.

The row itself landed in #138; these tests are what pins it, so a later edit to either suite
cannot quietly drop it or hand it to a profile that must not have it. `evo2-zen5-16c-smt-off` is
the same machine with BIOS SMT off, so it carries the same 16 physical cores and the same row.

The 1/4/8T arms already recorded on `evo2-zen5-16c` stay: the scoped entry adds a row, it does not
move the rows those runs cover, so a later run adds 16T instead of replacing them. Nothing here is
a measurement, and no number is recorded.

The `zen5-cpu` rows the suites used to declare are retired (`docs/zen5-cpu-retired.md`), so the
row that is checked here is evo2's own. These tests also pin that neither suite gives the retired
profile a row back, because its published pages stay at the revisions they were measured at.
"""
import pathlib
import unittest

import yaml
from campaign_toolkit import campaign, declarations

ROOT = pathlib.Path(__file__).resolve().parents[1]

EVO2_PROFILES = ('evo2-zen5-16c', 'evo2-zen5-16c-smt-off')

# suite -> the shared grid (every profile), evo2's own row, and the CPUs each evo2 row is pinned to
EXPECTED = {
    'colmat-kernels': {
        'threads': [1, 4, 8],
        'evo2_threads': [1, 4, 8, 16],
        'evo2_cpu_sets': ['0', '0-3', '0-7', '0-15'],
    },
    'colmat-kernels-large': {
        'threads': [4, 8],
        'evo2_threads': [4, 8, 16],
        'evo2_cpu_sets': ['0-3', '0-7', '0-15'],
    },
}


def load_suite(name):
    return yaml.safe_load((ROOT / 'benchmarks/suites' / f'{name}.yaml').read_text())


def cpu_set(text):
    """The CPUs one `cpu_sets` entry names, as a set (`"0-3"` -> {0, 1, 2, 3})."""
    cpus = set()
    for part in str(text).split(','):
        if not part.strip():
            continue
        low, _, high = part.partition('-')
        cpus.update(range(int(low), int(high or low) + 1))
    return cpus


class ProfileThreadRowsTest(unittest.TestCase):
    def setUp(self):
        self.suites = {name: load_suite(name) for name in EXPECTED}

    def test_shared_grid_carries_no_16t_row(self):
        for name, expected in EXPECTED.items():
            run = self.suites[name]['runs'][0]
            self.assertEqual(run['threads'], expected['threads'], name)
            self.assertNotIn(16, run['threads'], f'{name}: 16T is evo2\'s row, not a shared one')

    def test_evo2_declares_the_16t_row(self):
        for name, expected in EXPECTED.items():
            suite = self.suites[name]
            run = suite['runs'][0]
            self.assertEqual(sorted(run.get('profile_threads', {})), sorted(EVO2_PROFILES), name)
            for profile in EVO2_PROFILES:
                self.assertEqual(campaign.threads_for(suite, profile), expected['evo2_threads'],
                                 f'{name}: {profile}')
                # The row that was missing is the whole point: it is the last budget and it is 16T.
                self.assertIn(16, campaign.threads_for(suite, profile), f'{name}: {profile}')

    def test_a_profile_the_suite_does_not_scope_keeps_the_shared_grid(self):
        for name, expected in EXPECTED.items():
            suite = self.suites[name]
            others = [p for p in suite['optional_profiles'] + suite['required_profiles']
                      if p not in EVO2_PROFILES]
            # The suites list other machines; if they did not, this test would assert nothing.
            self.assertTrue(others, f'{name}: no profile outside evo2 is listed')
            for profile in others:
                self.assertEqual(campaign.threads_for(suite, profile), expected['threads'],
                                 f'{name}: {profile} inherited evo2\'s grid')

    def test_evo2_cpu_sets_cover_the_scoped_budgets_one_cpu_per_thread(self):
        for name, expected in EXPECTED.items():
            run = self.suites[name]['runs'][0]
            sets = run['cpu_sets']
            self.assertIsInstance(sets, dict, f'{name}: the evo2 rows pin their own CPUs')
            for profile in EVO2_PROFILES:
                self.assertEqual(sets[profile], expected['evo2_cpu_sets'], f'{name}: {profile}')
                self.assertEqual(len(sets[profile]), len(expected['evo2_threads']),
                                 f'{name}: {profile} gives one CPU set per declared budget')
                for threads, declared in zip(expected['evo2_threads'], sets[profile]):
                    # One hardware thread per core on this machine: the row names one CPU per thread.
                    self.assertEqual(len(cpu_set(declared)), threads,
                                     f'{name}: {profile} {threads}T names {declared}')

    def test_the_retired_zen5_profile_has_no_row(self):
        for name in EXPECTED:
            suite = self.suites[name]
            listed = suite['optional_profiles'] + suite['required_profiles']
            self.assertNotIn('zen5-cpu', listed,
                             f'{name}: zen5-cpu is retired (docs/zen5-cpu-retired.md)')
            run = suite['runs'][0]
            self.assertNotIn('zen5-cpu', run.get('profile_threads', {}), name)
            self.assertNotIn('zen5-cpu', run['cpu_sets'], name)

    def test_the_pinned_toolkit_accepts_both_suites(self):
        # `campaign_toolkit.declarations` is the schema-plus-cross-reference check CI runs. A
        # `profile_threads` the pin does not know would be refused there as an unknown field.
        problems = declarations.check(ROOT)
        mine = [p for p in problems
                if 'colmat-kernels.yaml' in p or 'colmat-kernels-large.yaml' in p]
        self.assertEqual(mine, [], f'the suites were refused: {mine}')


if __name__ == '__main__':
    unittest.main()
