"""Guard artifact checks with fake programs; no real pinning, sleeping or timing."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PINNED = Path(__file__).resolve().parents[1] / 'benchmarks/scripts/pinned.sh'
FAKE = r'''
import os
from pathlib import Path
import sys
name = Path(sys.argv[0]).name
root = Path(os.environ['SIM_ROOT'])
def count(kind):
    path = root / kind
    value = int(path.read_text())+1 if path.exists() else 1
    path.write_text(str(value))
    return value
if name == 'python3':
    n = count('checks')
    bad = str(n) in os.environ.get('FAIL_CHECKS','').split(',')
    print('cpu4 busy=0.00\ncpu16 busy=' + ('0.20' if bad else '0.00') + ' (cache peer)',file=sys.stderr)
    sys.exit(1 if bad else 0)
if name == 'taskset':
    (root / 'taskset').write_text(' '.join(sys.argv[1:3]))
    os.execv(sys.argv[3],sys.argv[3:])
if name == 'mktemp':
    if '-d' in sys.argv and os.environ.get('FAIL_ARCHIVE') == 'mkdir':
        sys.exit(1)
    os.execv(os.environ['REAL_MKTEMP'],[os.environ['REAL_MKTEMP'],*sys.argv[1:]])
if name == 'cp':
    if sys.argv[-1].endswith('result.csv') and os.environ.get('FAIL_ARCHIVE') == 'copy':
        sys.exit(1)
    os.execv(os.environ['REAL_CP'],[os.environ['REAL_CP'],*sys.argv[1:]])
if name == 'writer':
    n = count('commands')
    (root / 'placement').write_text(os.environ.get('FBENCH_PLACEMENT', '<unset>'))
    args = sys.argv[1:]
    paths = [args[i+1] for i,arg in enumerate(args) if arg == '--csv']
    if paths and not os.environ.get('OMIT_CSV'):
        Path(paths[-1]).write_text(f'fake,{n}\n')
    print(f'sample={n}')
    if os.environ.get('WRITER_STDERR'):
        print(os.environ['WRITER_STDERR'], file=sys.stderr)
    if os.environ.get('KILL_SELF'):
        os.kill(os.getpid(), int(os.environ['KILL_SELF']))
    sys.exit(int(os.environ.get('COMMAND_STATUS','0')))
raise RuntimeError(name)
'''


@unittest.skipUnless(sys.platform.startswith('linux') and Path('/proc/stat').exists(), 'Linux guard branch')
class PinnedTest(unittest.TestCase):
    def test_rejected_evidence_and_failure_paths(self):
        cases = [
            ('reject_accept', '2', 2, 0, 2, 1, {}),
            ('two_rejections', '2,4', 3, 0, 3, 2, {}),
            ('exhausted', '2,4', 2, 75, 2, 2, {}),
            ('precheck_only', '1', 2, 0, 1, 0, {}),
            ('command_failure', '', 2, 76, 1, 0, {'COMMAND_STATUS':'42'}),
            ('mkdir_failure', '2', 2, 1, 1, 0, {'FAIL_ARCHIVE':'mkdir'}),
            ('partial_copy_failure', '2', 2, 1, 1, 1, {'FAIL_ARCHIVE':'copy'}),
            ('missing_declared_csv', '2', 2, 1, 1, 1, {'OMIT_CSV':'1'}),
            ('stdout_only', '2', 2, 0, 2, 1, {'NO_CSV':'1'}),
        ]
        for name, failures, retries, status, commands, archives, extra in cases:
            with self.subTest(name=name), tempfile.TemporaryDirectory(prefix='pinned test ') as tmp:
                root = Path(tmp)
                bindir = root/'bin'
                bindir.mkdir()
                script = bindir/'fake.py'
                script.write_text(f'#!{sys.executable}\n'+FAKE)
                script.chmod(0o755)
                for program in ('python3','taskset','mktemp','cp','writer'):
                    (bindir/program).symlink_to(script)
                scratch = root/'scratch'
                scratch.mkdir()
                csv = root/'effective output.csv'
                ignored = root/'ignored.csv'
                ignored.write_text('unchanged')
                env = dict({k: v for k, v in os.environ.items() if not k.startswith(('SLURM_', 'PINNED_'))}, PATH=str(bindir)+os.pathsep+os.environ['PATH'],
                           SIM_ROOT=str(root),TMPDIR=str(scratch),FAIL_CHECKS=failures,
                           REAL_CP=shutil.which('cp'),REAL_MKTEMP=shutil.which('mktemp'),
                           PINNED_RETRIES=str(retries),PINNED_WAIT='0',PINNED_IDLE_SECONDS='0',
                           PINNED_CSV='' if extra.get('NO_CSV') else str(csv),**extra)
                cmd = ['bash',str(PINNED),'4','--',str(bindir/'writer')]
                if not extra.get('NO_CSV'):
                    # The caller declares the effective last --csv, not a guessed token scan.
                    cmd += ['--csv',str(ignored),'--csv',str(csv)]
                result = subprocess.run(cmd,env=env,text=True,capture_output=True)
                self.assertEqual(result.returncode,status,result.stderr)
                self.assertEqual(int((root/'commands').read_text()),commands)
                self.assertEqual(ignored.read_text(),'unchanged')
                saved = sorted(root.rglob('*.rejected.*'))
                self.assertEqual(len(saved),archives,result.stderr)
                samples = []
                for folder in saved:
                    self.assertTrue(folder.is_dir())
                    samples.append((folder/'command.stdout').read_text().strip())
                    if not extra and name != 'precheck_only':
                        self.assertIn('cpu16 busy=0.20 (cache peer)',(folder/'guard.log').read_text())
                        self.assertIn('fake,',(folder/'result.csv').read_text())
                self.assertEqual(set(samples),{f'sample={i}' for i in range(1,archives+1)})
                if status == 0:
                    self.assertEqual(result.stdout.strip(),f'sample={commands}')
                    if not extra.get('NO_CSV'):
                        self.assertEqual(csv.read_text(),f'fake,{commands}\n')
                if extra.get('FAIL_ARCHIVE') or extra.get('OMIT_CSV'):
                    self.assertIn('evidence retained at',result.stderr)
                    self.assertEqual(len(list(scratch.glob('tmp.*'))),3)
                if name == 'command_failure':
                    self.assertEqual((root/'checks').read_text(),'1')
                    self.assertEqual(len(list(root.rglob('*.failed.*'))),1)
                    self.assertEqual(len(list(scratch.glob('tmp.*'))),0)
                if name == 'precheck_only':
                    self.assertIn('cpu16 busy=0.20 (cache peer)',result.stderr)

    def _run_evidence(self, status, **extra_env):
        tmp = tempfile.TemporaryDirectory(prefix='pinned evidence ')
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        bindir = root/'bin'
        bindir.mkdir()
        script = bindir/'fake.py'
        script.write_text(f'#!{sys.executable}\n'+FAKE)
        script.chmod(0o755)
        for program in ('python3','taskset','writer'):
            (bindir/program).symlink_to(script)
        local = root/'node-local-tmp'
        local.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith(('SLURM_', 'PINNED_'))}
        env.update(PATH=str(bindir)+os.pathsep+os.environ['PATH'], SIM_ROOT=str(root),
                   TMPDIR=str(local), PINNED_WAIT='0',
                   PINNED_IDLE_SECONDS='0', COMMAND_STATUS=str(status), **{'FAIL_CHECKS': '', 'PINNED_RETRIES': '1', **extra_env})
        result = subprocess.run(['bash',str(PINNED),'4','--',str(bindir/'writer')],
                                env=env,text=True,capture_output=True,cwd=root)
        return root, local, result

    def test_placement_is_declared_by_default_and_the_harness_is_told(self):
        # #172: the command is pinned with taskset and the harness learns the CPUs were declared.
        root, local, result = self._run_evidence(0, FBENCH_PLACEMENT='ambient-guess')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((root/'taskset').read_text(), '-c 4')
        self.assertEqual((root/'placement').read_text(), 'declared')
        self.assertIn('cpus=4 placement=declared', result.stderr)

    def test_an_allocated_placement_does_not_pin_and_says_so(self):
        # #172: the scheduler's binding is what is measured; the CPUS argument is only what the idle
        # guard watches and what the recorder compares the recorded allocation with.
        root, local, result = self._run_evidence(0, PINNED_PLACEMENT='allocated')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((root/'taskset').exists(), 'allocated: this script must not pin the command')
        self.assertEqual((root/'placement').read_text(), 'allocated')
        self.assertEqual((root/'checks').read_text(), '2', 'the idle guard still runs before and after')
        self.assertIn('placement=allocated: not pinning', result.stderr)

    def test_an_unknown_placement_is_refused_before_anything_runs(self):
        root, local, result = self._run_evidence(0, PINNED_PLACEMENT='whatever')
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse((root/'commands').exists())
        self.assertIn("neither 'declared' nor 'allocated'", result.stderr)

    def test_failed_command_evidence_goes_to_the_shared_dir_not_tmp(self):
        # #143: on a compute node TMPDIR/tmp is gone after the job; evidence must not live there.
        # #163: the failure is archived (both streams, status, guard) and reported as status 76.
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        for label, env, where in (
            ('explicit', {'PINNED_EVIDENCE_DIR': str(Path(shared.name)/'explicit')}, Path(shared.name)/'explicit'),
            ('slurm', {'SLURM_JOB_ID': '4242', 'SLURM_SUBMIT_DIR': shared.name},
             Path(shared.name)/'failed-evidence'/'4242'),
        ):
            with self.subTest(label=label):
                root, local, result = self._run_evidence(1, WRITER_STDERR='boom: panicked', **env)
                self.assertEqual(result.returncode, 76, result.stderr)
                self.assertEqual(list(local.iterdir()), [], 'nothing may be left only on node-local tmp')
                (archive,) = where.glob('pinned.failed.*')
                self.assertIn('sample=1', (archive/'command.stdout').read_text())
                self.assertIn('boom: panicked', (archive/'command.stderr').read_text())
                self.assertIn('cpu16 busy=0.00', (archive/'guard.log').read_text())
                self.assertIn(f'cell failed: status=1 kind=exit archive={archive}', result.stderr)
                self.assertIn('boom: panicked', result.stderr, 'the child stderr is still echoed')
                self.assertEqual(json.loads((archive/'failure.json').read_text())['status'], 1)

    def test_a_killed_command_is_recorded_as_a_signal_not_an_ordinary_exit(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        where = Path(shared.name)/'ev'
        root, local, result = self._run_evidence(0, PINNED_EVIDENCE_DIR=str(where), KILL_SELF='9')
        self.assertEqual(result.returncode, 76, result.stderr)
        (archive,) = where.glob('pinned.failed.*')
        record = json.loads((archive/'failure.json').read_text())
        self.assertEqual((record['status'], record['kind'], record['signal'], record['signal_name']),
                         (137, 'signal', 9, 'KILL'))
        self.assertIn('kind=signal signal=KILL', result.stderr)

    def test_a_failed_command_is_not_retried_or_post_checked(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        root, local, result = self._run_evidence(3, PINNED_EVIDENCE_DIR=str(Path(shared.name)/'ev'),
                                                 PINNED_RETRIES='3')
        self.assertEqual(result.returncode, 76, result.stderr)
        self.assertEqual((root/'commands').read_text(), '1', 'a failed cell is never silently re-run')
        self.assertEqual((root/'checks').read_text(), '1', 'no post-check after a failure')
        self.assertEqual(len(list(Path(shared.name).rglob('pinned.failed.*'))), 1)

    def test_valid_run_removes_its_evidence(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        where = Path(shared.name)/'ok'
        root, local, result = self._run_evidence(0, PINNED_EVIDENCE_DIR=str(where))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(where.exists(), 'a valid run must not leave its evidence directory behind')

    def test_rejected_attempt_is_archived_on_the_shared_dir(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        where = Path(shared.name)/'ev'
        root, local, result = self._run_evidence(0, PINNED_EVIDENCE_DIR=str(where), FAIL_CHECKS='2')
        self.assertEqual(result.returncode, 75, result.stderr)
        self.assertEqual(list(local.iterdir()), [])
        archives = list(where.glob('pinned.rejected.*'))
        self.assertEqual(len(archives), 1, result.stderr)
        self.assertIn('cpu16 busy=0.20', (archives[0]/'guard.log').read_text())
        self.assertIn('sample=1', (archives[0]/'command.stdout').read_text())

    def test_unusable_evidence_dir_falls_back_without_dying(self):
        root, local, result = self._run_evidence(0, PINNED_EVIDENCE_DIR='/proc/no-such-fs/ev', FAIL_CHECKS='2',
                                                 PINNED_RETRIES='2')
        self.assertIn('cannot create evidence dir', result.stderr)
        self.assertEqual(result.returncode, 0, result.stderr)  # second attempt is valid

    def test_unwritable_evidence_dir_falls_back(self):
        import stat
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        ro = Path(shared.name)/'ro'
        ro.mkdir()
        ro.chmod(stat.S_IRUSR | stat.S_IXUSR)
        self.addCleanup(ro.chmod, stat.S_IRWXU)
        if os.access(ro, os.W_OK):
            self.skipTest('running as a user that ignores directory permissions')
        root, local, result = self._run_evidence(0, PINNED_EVIDENCE_DIR=str(ro))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('cannot create evidence dir', result.stderr)


if __name__ == '__main__':
    unittest.main()
