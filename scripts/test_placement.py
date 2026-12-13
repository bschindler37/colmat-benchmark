"""#176: `measured.require_allocation: true`, a profile's `placement` and the rows' sidecars must agree.

The flag asserted a guarantee that nothing enforced: the toolkit judged the recorded CPU set but accepted
`placement: declared`. Now the profile says which placement its rows have (`allocated`: launched through
`srun -c <threads>`; `declared`: pinned with taskset, the page says "declared set") and the judge refuses a
sidecar that says anything else, so a dataset cannot publish a row that contradicts the flag."""
from pathlib import Path
import os
import sys
import tempfile
import unittest
from unittest import mock

import yaml
from campaign_toolkit import allocation, descriptor

import record_run
import test_pinned

ROOT = Path(__file__).resolve().parents[1]


def measured_profiles():
    """The profiles the recorder uses: descriptor.profiles() resolves the string references (zen2-cpu,
    evo2-zen5-16c, minisforum-p-core) from the toolkit package, which the raw YAML does not show."""
    return [p for p in descriptor.set_root(ROOT).profiles() if not p.get('retired') and p.get('role') == 'measurement']


def required(profile):
    return profile.get('placement', 'allocated')


def verdict(profile, row, placement):
    """allocation.judge on one row of `profile` whose two cells report exactly the declared CPUs."""
    cpus = row['measured']
    numa = {'0': cpus}  # one node: this test is about who placed the set, #171 is tested in test_cpu_sets
    cells = [{'observed_cpus': cpus, 'placement': placement}] * 2
    return allocation.judge({str(row['threads']): cpus}, {row['threads']: cells}, numa, required(profile))


class PlacementAgreesWithTheFlagTest(unittest.TestCase):
    def test_the_campaign_asks_for_allocation(self):
        campaign = yaml.safe_load((ROOT / 'benchmarks/campaign.yaml').read_text())
        self.assertIs(campaign['measured']['require_allocation'], True)

    def test_every_measured_profile_has_a_known_placement(self):
        # absent means allocated (toolkit default); the string-referenced profiles resolve from the package
        # without the field, so their effective placement is allocated until the package declares otherwise
        for p in measured_profiles():
            with self.subTest(profile=p['name']):
                self.assertIn(required(p), allocation.PLACEMENTS)

    def test_a_row_whose_sidecar_contradicts_the_profile_cannot_publish(self):
        for p in measured_profiles():
            for row in p.get('thread_rows') or []:
                wrong = 'declared' if required(p) == 'allocated' else 'allocated'
                with self.subTest(profile=p['name'], threads=row['threads']):
                    bad = verdict(p, row, wrong)
                    self.assertFalse(bad['ok'])
                    self.assertIn(f"requires `placement: {required(p)}`", bad['rows'][str(row['threads'])]['problems'][0])

    def test_a_row_whose_sidecar_agrees_with_the_profile_passes(self):
        for p in measured_profiles():
            for row in p.get('thread_rows') or []:
                with self.subTest(profile=p['name'], threads=row['threads']):
                    good = verdict(p, row, required(p))
                    self.assertTrue(good['ok'], good)

    def test_the_issue_176_sidecar_fails_under_the_ohtaka_cpu_profile(self):
        # observed_cpus 0-15, threads 16, placement: declared: the first ohtaka re-measurement
        p = next(p for p in measured_profiles() if p['name'] == 'ohtaka-cpu')
        row = next(r for r in p['thread_rows'] if r['threads'] == 16)
        self.assertFalse(verdict(p, row, 'declared')['ok'])
        self.assertTrue(verdict(p, row, 'allocated')['ok'])


@unittest.skipUnless(sys.platform.startswith('linux'), 'pinned.sh runs on Linux')
class ProfilePlacementReachesTheRunTest(unittest.TestCase):
    """#178: the profile's `placement` is consumed. Run `record_run.main` (the toolkit recorder mocked) for each
    profile the recorder resolves, take the environment it leaves, run `pinned.sh` under it with fake programs
    and compare what the harness was told, and how it was launched, with what the profile declares. Deleting
    the `apply_placement(profile)` call in `main` turns this red."""

    def environment_left_by_main(self, name, ambient=None, slurm=True):
        seen = {}

        def recorder(argv, root=None):
            seen.update(os.environ)
            return 0
        env = {'PINNED_PLACEMENT': ambient} if ambient else {}
        if slurm:
            env['SLURM_JOB_ID'] = '7'
        with mock.patch.dict(os.environ, env, clear=False), \
                mock.patch.object(record_run, 'record_run_main', recorder), \
                mock.patch.object(record_run, 'require_host'), \
                mock.patch.object(record_run.shutil, 'which', return_value='/usr/bin/srun'):
            if not ambient:
                os.environ.pop('PINNED_PLACEMENT', None)
            if not slurm:
                os.environ.pop('SLURM_JOB_ID', None)
            record_run.main([name], root=ROOT)
        return seen

    def launched_with(self, environ):
        extra = {k: environ[k] for k in ('PINNED_PLACEMENT', 'SLURM_JOB_ID') if k in environ}
        if extra.get('PINNED_PLACEMENT') == 'allocated':
            extra['PINNED_EVIDENCE_DIR'] = str(Path(self.enterContext(tempfile.TemporaryDirectory())))
        root, _, result = test_pinned.run_evidence(self.addCleanup, 0, **extra)
        self.assertEqual(result.returncode, 0, result.stderr)
        return (root / 'placement').read_text(), (root / 'srun').exists(), (root / 'taskset').exists()

    def test_every_measured_profile_runs_with_the_placement_it_declares(self):
        for p in measured_profiles():
            with self.subTest(profile=p['name']):
                environ = self.environment_left_by_main(p['name'])
                used, srun, taskset = self.launched_with(environ)
                self.assertEqual(used, required(p), f"{p['name']} declares {required(p)} but the run used {used}")
                self.assertEqual((srun, taskset), (required(p) == 'allocated', required(p) == 'declared'))

    def test_the_declared_and_allocated_profiles_are_both_covered(self):
        self.assertEqual({required(p) for p in measured_profiles()}, {'allocated', 'declared'})
        self.assertTrue({'zen2-cpu', 'evo2-zen5-16c', 'minisforum-p-core'} <= {p['name'] for p in measured_profiles()})

    def test_a_profile_without_the_field_is_allocated_not_declared(self):
        # the toolkit default; the three string-referenced profiles are in this case today
        environ = {}
        self.assertEqual(record_run.apply_placement({'name': 'x'}, {'SLURM_JOB_ID': '7'}, which=lambda _: 'srun'), 'allocated')
        with self.assertRaises(SystemExit) as raised:
            record_run.apply_placement({'name': 'x'}, {'PINNED_PLACEMENT': 'declared', 'SLURM_JOB_ID': '7'},
                                       which=lambda _: 'srun')
        self.assertIn('absent means allocated', str(raised.exception))
        self.assertEqual(environ, {})

    def test_a_run_that_does_not_set_the_placement_is_pinned_shs_default(self):
        # what pinned.sh does when nothing sets the variable; main() must never leave it to this default
        used, _, _ = self.launched_with({})
        self.assertEqual(used, 'declared')

    def test_a_contradicting_ambient_value_is_refused_by_main(self):
        with self.assertRaises(SystemExit) as raised:
            self.environment_left_by_main('ohtaka-cpu', ambient='declared')
        self.assertIn('contradicts', str(raised.exception))
        with self.assertRaises(SystemExit):
            self.environment_left_by_main('zen2-64-smt-off', ambient='allocated')

    def test_an_agreeing_ambient_value_passes(self):
        self.assertEqual(self.environment_left_by_main('zen2-64-smt-off', ambient='declared')['PINNED_PLACEMENT'], 'declared')

    def test_allocated_outside_a_slurm_job_is_refused_before_the_build(self):
        with self.assertRaises(SystemExit) as raised:
            self.environment_left_by_main('ohtaka-cpu', slurm=False)
        self.assertIn('SLURM_JOB_ID or srun is missing', str(raised.exception))
        self.assertIn('Nothing was written', str(raised.exception))

    def test_a_declared_profile_needs_no_slurm(self):
        self.assertEqual(self.environment_left_by_main('zen2-64-smt-off', slurm=False)['PINNED_PLACEMENT'], 'declared')

    def test_the_variable_is_in_os_environ_for_the_toolkit_verify_subprocess(self):
        # (b): the toolkit snapshots os.environ into the env it hands the verify and timing steps (it overwrites
        # the value from the profile only when the field exists), so the export has to land in os.environ
        self.assertEqual(self.environment_left_by_main('ohtaka-cpu')['PINNED_PLACEMENT'], 'allocated')


if __name__ == '__main__':
    unittest.main()
