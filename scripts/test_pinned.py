"""Guard artifact checks with fake programs; no real pinning, sleeping or timing."""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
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
if name == 'python3' and sys.argv[2:3] == ['who']:
    print('idle_cpus: running on cpus ' + sys.argv[3] + ': FAKE-WHO ' + ' '.join(sys.argv[4:]), file=sys.stderr)
    sys.exit(0)
if name == 'python3':
    n = count('checks')
    (root / ('check%d.argv' % n)).write_text(' '.join(sys.argv[1:]))
    bad = str(n) in os.environ.get('FAIL_CHECKS','').split(',')
    print('cpu4 busy=0.00\ncpu16 busy=' + ('0.20' if bad else '0.00') + ' (cache peer)',file=sys.stderr)
    sys.exit(1 if bad else 0)
if name == 'taskset':
    (root / 'taskset').write_text(' '.join(sys.argv[1:3]))
    os.execv(sys.argv[3],sys.argv[3:])
if name == 'srun':
    (root / 'srun').write_text(' '.join(a for a in sys.argv[1:] if a.startswith('--')))
    rest = [a for a in sys.argv[1:] if not a.startswith('--')]
    os.execv(rest[0], rest)
if name == 'mktemp':
    if '-d' in sys.argv and os.environ.get('FAIL_ARCHIVE') == 'mkdir':
        sys.exit(1)
    os.execv(os.environ['REAL_MKTEMP'],[os.environ['REAL_MKTEMP'],*sys.argv[1:]])
if name == 'cp':
    if sys.argv[-1].endswith('result.csv') and os.environ.get('FAIL_ARCHIVE') == 'copy':
        sys.exit(1)
    os.execv(os.environ['REAL_CP'],[os.environ['REAL_CP'],*sys.argv[1:]])
if name == 'journalctl':
    (root / 'journalctl.args').write_text(' '.join(sys.argv[1:]))
    print(os.environ.get('JOURNAL_OUT', ''))
    sys.exit(int(os.environ.get('JOURNAL_RC', '1')))
if name == 'dmesg':
    print(os.environ.get('DMESG_OUT', ''))
    sys.exit(int(os.environ.get('DMESG_RC', '1')))
if name == 'writer':
    n = count('commands')
    if os.environ.get('BUMP_EVENTS'):
        Path(os.environ['BUMP_EVENTS']).write_text('oom 1\noom_kill 3\n')
    (root / 'placement').write_text(os.environ.get('FBENCH_PLACEMENT', '<unset>'))
    args = sys.argv[1:]
    paths = [args[i+1] for i,arg in enumerate(args) if arg == '--csv']
    if paths and not os.environ.get('OMIT_CSV'):
        Path(paths[-1]).write_text(f'fake,{n}\n')
    print(f'sample={n}')
    if os.environ.get('WRITER_STDERR'):
        print(os.environ['WRITER_STDERR'], file=sys.stderr)
    if os.environ.get('WAIT_FOR_SIGNAL'):
        sys.stdout.flush()
        sys.stderr.flush()
        (root / 'writer.started').write_text(str(os.getpid()))
        import time
        time.sleep(30)
    if os.environ.get('KILL_SELF'):
        os.kill(os.getpid(), int(os.environ['KILL_SELF']))
    sys.exit(int(os.environ.get('COMMAND_STATUS','0')))
raise RuntimeError(name)
'''


def prepare_evidence_env(add_cleanup, status, **extra_env):
    """Set up fake programs and environment for pinned.sh; returns (root, local, cmd, env)."""
    tmp = tempfile.TemporaryDirectory(prefix='pinned evidence ')
    add_cleanup(tmp.cleanup)
    root = Path(tmp.name)
    bindir = root/'bin'
    bindir.mkdir()
    script = bindir/'fake.py'
    script.write_text(f'#!{sys.executable}\n'+FAKE)
    script.chmod(0o755)
    for program in ('python3','taskset','writer','srun','journalctl','dmesg'):
        (bindir/program).symlink_to(script)
    local = root/'node-local-tmp'
    local.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith(('SLURM_', 'PINNED_'))}
    env.update(PATH=str(bindir)+os.pathsep+os.environ['PATH'], SIM_ROOT=str(root),
           TMPDIR=str(local), PINNED_WAIT='0',
           PINNED_IDLE_SECONDS='0', COMMAND_STATUS=str(status), **{'FAIL_CHECKS': '', 'PINNED_RETRIES': '1', **extra_env})
    cmd = ['bash',str(PINNED),'4','--',str(bindir/'writer')]
    return root, local, cmd, env


def run_evidence(add_cleanup, status, **extra_env):
    """Run pinned.sh with fake programs; `add_cleanup` is a TestCase's addCleanup."""
    root, local, cmd, env = prepare_evidence_env(add_cleanup, status, **extra_env)
    result = subprocess.run(cmd, env=env, text=True, capture_output=True, cwd=root)
    return root, local, result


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
        return run_evidence(self.addCleanup, status, **extra_env)

    def test_exit_75_names_the_run_and_who_the_guard_found(self):
        # Every attempt fails the pre-run check: nothing ran, the verdict is 75 and carries the who-line.
        root, _, result = self._run_evidence(0, FAIL_CHECKS='1,2', PINNED_RETRIES='2')
        self.assertEqual(result.returncode, 75)
        last = result.stderr.strip().splitlines()[-1]
        self.assertEqual(
            last.split(' (exit 75')[0],
            'pinned.sh: no valid run on cpus 4 after 2 attempts of 0s')
        self.assertRegex(last, r"\(exit 75 is the guard's verdict, not a failed cell\); "
                               r'idle_cpus: running on cpus 4: FAKE-WHO --own \d+ --own \d+$')

    def test_the_verdict_knows_which_tree_is_this_runs_own(self):
        # #231: the check that decides the row is told the run's own process tree, so a row measured
        # on every online CPU cannot reject itself; without the pids the guard would judge the
        # observer's own CPU time as foreign load.
        root, _, result = self._run_evidence(0)
        self.assertEqual(result.returncode, 0, result.stderr)
        argv = (root/'check1.argv').read_text().split()
        self.assertTrue(argv[0].endswith('idle_cpus.py'), argv)
        self.assertEqual(argv[1:3], ['check', '4'], argv)
        own = [argv[i+1] for i, arg in enumerate(argv) if arg == '--own']
        self.assertEqual(len(own), 2, argv)
        self.assertTrue(all(pid.isdigit() for pid in own), argv)
        self.assertIn('--seconds', argv)
        self.assertIn('--max-busy', argv)

    def test_a_failed_cell_is_listed_refused_at_publication_and_does_not_stop_the_next_cell(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('failed_cells', Path(__file__).with_name('failed_cells.py'))
        fc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fc)
        tmp = tempfile.TemporaryDirectory(prefix='run ')
        self.addCleanup(tmp.cleanup)
        run = Path(tmp.name)/'run'
        run.mkdir()
        # cell 1: the child exits 1 and is archived beside its CSV; cell 2 (a fresh invocation) still runs.
        _, _, bad = self._run_evidence(1, PINNED_CSV=str(run/'cell1.csv'))
        self.assertEqual(bad.returncode, 76)
        _, _, good = self._run_evidence(0, PINNED_CSV=str(run/'cell2.csv'))
        self.assertEqual(good.returncode, 0)
        (run/'cell2.csv').write_text('fake,1\n')
        [rec] = fc.failed(run)
        self.assertEqual((rec['cell'], rec['status']), ('cell1', 1))
        self.assertTrue((Path(rec['archive'])/'command.stderr').exists())
        self.assertIn('`cell1`: status 1', fc.section(run))
        self.assertEqual(fc.main(['guard', str(run)]), 1)       # publication refuses
        self.assertEqual(fc.main(['all-failed', str(run)]), 0)  # one good cell: keep going
        (run/'cell2.csv').unlink()
        self.assertEqual(fc.main(['all-failed', str(run)]), 1)  # every cell failed: stop

    def test_placement_is_declared_by_default_and_the_harness_is_told(self):
        # #172: the command is pinned with taskset and the harness learns the CPUs were declared.
        root, local, result = self._run_evidence(0, FBENCH_PLACEMENT='ambient-guess')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((root/'taskset').read_text(), '-c 4')
        self.assertEqual((root/'placement').read_text(), 'declared')
        self.assertIn('cpus=4 placement=declared', result.stderr)

    def test_an_allocated_placement_launches_through_srun_with_the_thread_count_and_no_pinning(self):
        # #176: the site places the process: srun asks for the number of CPUs in CPUS (4 -> 1) and passes
        # no --cpu-bind, so Slurm's default binding is what is measured. The idle guard still runs.
        root, local, result = self._run_evidence(0, PINNED_PLACEMENT='allocated', SLURM_JOB_ID='7',
                                                 PINNED_EVIDENCE_DIR=str(Path(tempfile.gettempdir())/'pinned-test-ev'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((root/'taskset').exists(), 'allocated: this script must not pin the command')
        self.assertEqual((root/'srun').read_text(), '--ntasks=1 --cpus-per-task=1 --exact')
        self.assertNotIn('cpu-bind', (root/'srun').read_text())
        self.assertEqual((root/'placement').read_text(), 'allocated')
        self.assertEqual((root/'checks').read_text(), '2', 'the idle guard still runs before and after')
        self.assertIn('placement=allocated: not pinning', result.stderr)

    def test_allocated_without_a_slurm_job_or_srun_is_refused_not_silently_unpinned(self):
        root, local, result = self._run_evidence(0, PINNED_PLACEMENT='allocated')
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse((root/'commands').exists())
        self.assertIn('needs a Slurm job', result.stderr)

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

    def test_a_failed_cell_records_its_exit_path_cgroup_and_kernel_log(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        cg = Path(shared.name)/'cg'
        cg.mkdir()
        (cg/'memory.events').write_text('low 0\nhigh 0\nmax 2\noom 1\noom_kill 1\n')
        klog = Path(shared.name)/'kern.log'
        klog.write_text('Out of memory: Killed process 99 (bench)\n')
        where = Path(shared.name)/'ev'
        root, local, result = self._run_evidence(1, PINNED_EVIDENCE_DIR=str(where), PINNED_CGROUP_DIR=str(cg),
                                                 PINNED_KERNEL_LOG_FILE=str(klog))
        self.assertEqual(result.returncode, 76, result.stderr)
        (archive,) = where.glob('pinned.failed.*')
        text = (archive/'exit-path.txt').read_text()
        self.assertIn(f'cgroup memory.events delta: {cg} oom_kill 1 -> 1 (+0)', text)  # fixed file: no change
        self.assertIn('Out of memory: Killed process 99 (bench)', text)

    def test_exit_path_delta_counts_only_what_happened_during_the_cell(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        cg = Path(shared.name)/'cg'
        cg.mkdir()
        events = cg/'memory.events'
        events.write_text('oom 1\noom_kill 1\n')
        where = Path(shared.name)/'ev'
        # the command itself bumps the counter, so the before-snapshot must be wired in end to end
        root, local, result = self._run_evidence(1, PINNED_EVIDENCE_DIR=str(where), PINNED_CGROUP_DIR=str(cg),
                                                 PINNED_KERNEL_LOG_FILE=str(Path(shared.name)/'missing'),
                                                 BUMP_EVENTS=str(events))
        self.assertEqual(result.returncode, 76, result.stderr)
        (archive,) = where.glob('pinned.failed.*')
        text = (archive/'exit-path.txt').read_text()
        self.assertIn(f'{cg} oom_kill 1 -> 3 (+2)', text)
        self.assertIn(f'{cg} oom 1 -> 1 (+0)', text)
        self.assertIn('kernel log: unavailable: cannot read', text)

    def _exit_path_text(self, **env):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        cg = Path(shared.name)/'cg'
        cg.mkdir()
        (cg/'memory.events').write_text('oom_kill 0\n')
        where = Path(shared.name)/'ev'
        root, _, result = self._run_evidence(1, PINNED_EVIDENCE_DIR=str(where), PINNED_CGROUP_DIR=str(cg), **env)
        self.assertEqual(result.returncode, 76, result.stderr)
        (archive,) = where.glob('pinned.failed.*')
        return root, (archive/'exit-path.txt').read_text()

    def test_journalctl_delta_is_used_with_the_start_epoch(self):
        root, text = self._exit_path_text(JOURNAL_RC='0', JOURNAL_OUT='kernel: Out of memory: Killed process 7')
        self.assertIn('Killed process 7', text)
        self.assertIn('journalctl -k --since @', text)
        self.assertRegex((root/'journalctl.args').read_text(), r'-k --since @\d+')

    def test_silent_journalctl_is_unavailable_not_an_empty_kernel_log(self):
        for out in ('-- No entries --', 'Hint: You are currently not seeing messages from other users', '-- No journal files were opened due to insufficient permissions. --', ''):
            with self.subTest(out=out):
                _, text = self._exit_path_text(JOURNAL_RC='0', JOURNAL_OUT=out)
                self.assertNotIn('kernel log since start', text)
                self.assertIn('kernel log: unavailable', text)

    def test_silent_journalctl_falls_back_to_dmesg_labelled_as_not_a_delta(self):
        _, text = self._exit_path_text(JOURNAL_RC='0', JOURNAL_OUT='-- No entries --', DMESG_RC='0', DMESG_OUT='oom-kill: constraint=CONSTRAINT_MEMCG')
        self.assertIn('NOT a delta', text)
        self.assertIn('oom-kill: constraint', text)

    def test_unreadable_cgroup_is_recorded_as_unavailable_with_a_reason(self):
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        where = Path(shared.name)/'ev'
        empty = Path(shared.name)/'nocg'
        empty.mkdir()
        root, local, result = self._run_evidence(1, PINNED_EVIDENCE_DIR=str(where), PINNED_CGROUP_DIR=str(empty),
                                                 PINNED_KERNEL_LOG_FILE=str(Path(shared.name)/'nolog'))
        self.assertEqual(result.returncode, 76, result.stderr)
        (archive,) = where.glob('pinned.failed.*')
        text = (archive/'exit-path.txt').read_text()
        self.assertIn('cgroup memory.events: unavailable: no readable memory.events', text)
        self.assertIn('kernel log: unavailable', text)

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

    def test_sigterm_and_sigint_retain_shared_evidence_and_log_paths(self):
        # #143: TERM and INT traps run cleanup while keeping the direct-written shared-FS evidence
        # directory and files intact and logging their paths on stderr.
        shared = tempfile.TemporaryDirectory(prefix='shared fs ')
        self.addCleanup(shared.cleanup)
        cases = (
            ('sigterm_slurm', signal.SIGTERM, 143,
             {'SLURM_JOB_ID': '5150', 'SLURM_SUBMIT_DIR': shared.name},
             Path(shared.name)/'failed-evidence'/'5150'),
            ('sigterm_explicit', signal.SIGTERM, 143,
             {'PINNED_EVIDENCE_DIR': str(Path(shared.name)/'term-explicit')},
             Path(shared.name)/'term-explicit'),
            ('sigint_explicit', signal.SIGINT, 130,
             {'PINNED_EVIDENCE_DIR': str(Path(shared.name)/'int-explicit')},
             Path(shared.name)/'int-explicit'),
        )
        for label, sig, expected_rc, extra_env, where in cases:
            with self.subTest(label=label):
                root, local, cmd, env = prepare_evidence_env(
                    self.addCleanup, 0, WAIT_FOR_SIGNAL='1',
                    WRITER_STDERR='in-flight stderr', **extra_env)
                proc = subprocess.Popen(cmd, env=env, text=True,
                                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=root)
                try:
                    deadline = time.monotonic() + 10.0
                    started = root/'writer.started'
                    while not started.exists():
                        if proc.poll() is not None:
                            _, err = proc.communicate(timeout=5)
                            self.fail(f'pinned.sh exited before writer started (rc={proc.returncode}): {err}')
                        if time.monotonic() > deadline:
                            self.fail('timed out waiting for fake writer to start')
                        time.sleep(0.02)
                    proc.send_signal(sig)
                    _, stderr = proc.communicate(timeout=10)
                finally:
                    if proc.poll() is None:
                        proc.kill()
                        proc.wait(timeout=5)
                self.assertEqual(proc.returncode, expected_rc, stderr)
                self.assertEqual(list(local.iterdir()), [], 'nothing may be left on node-local tmp')
                self.assertTrue(where.is_dir(), f'shared evidence dir missing: {where}')
                (out_f,) = where.glob('pinned-stdout.*')
                (err_f,) = where.glob('pinned-stderr.*')
                (guard_f,) = where.glob('pinned-guard.*')
                self.assertIn(f'pinned.sh: evidence retained at {out_f}, {err_f} and {guard_f}', stderr)
                self.assertIn('sample=1', out_f.read_text())
                self.assertIn('in-flight stderr', err_f.read_text())
                self.assertIn('cpu16 busy=0.00', guard_f.read_text())


if __name__ == '__main__':
    unittest.main()
