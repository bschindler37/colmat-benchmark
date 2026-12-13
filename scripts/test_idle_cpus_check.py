"""#231: the idle verdict must not be decided by the run's own process tree.

A row whose measured CPU set is every online CPU has no CPU left to put the observer on, so the
recorder, the wrapper and the guard checker share the measured set. Their own CPU time used to be
counted as busy, which rejected `gemm-tall 16T` on evo2 three times in a row (`own tree (1)
[67703 python3]; foreign (0) []`) and left the run directory without a `run.yaml`.

The fake here is a `/proc` in a temporary directory: `/proc/stat` before and after a window that
never sleeps, and thread stats for the recorder, the checker and, in the rejecting cases, a foreign
process. Nothing about the host is read, so the test says the same thing on any machine.
"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'benchmarks/scripts'))
import idle_cpus  # noqa: E402

ONLINE = 16        # a full-width row on an SMT-off host: the measured set is every online CPU
WINDOW = 300       # jiffies in the window (3 s at USER_HZ=100)
THRESHOLD = 0.05


def stat_text(total: int, busy_by_cpu: dict[int, int]) -> str:
    """`proc/stat` after `total` jiffies, `busy_by_cpu` of them busy on each named CPU."""
    lines = [f'cpu{cpu} {busy_by_cpu.get(cpu, 0)} 0 0 {total - busy_by_cpu.get(cpu, 0)} 0 0 0 0 0 0\n'
             for cpu in range(ONLINE)]
    return 'cpu 0 0 0 0 0 0 0 0 0 0\n' + ''.join(lines)


def thread(root: Path, pid: int, tid: int, comm: str, state: str, ppid: int, cpu: int, ticks: int) -> None:
    """One `proc/<pid>/task/<tid>/stat`, and `proc/<pid>/stat` for the group leader."""
    f = ['0'] * 50
    f[0], f[1], f[11], f[36] = state, str(ppid), str(ticks), str(cpu)   # state, ppid, utime, processor
    text = f'{tid} ({comm}) ' + ' '.join(f) + '\n'
    d = root / 'proc' / str(pid) / 'task' / str(tid)
    d.mkdir(parents=True, exist_ok=True)
    (d / 'stat').write_text(text)
    if tid == pid:
        (root / 'proc' / str(pid) / 'stat').write_text(text)


class CheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='idle check ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'proc').mkdir()

    def check(self, before_busy, after_busy, before=(), after=(), own=(100, 200)):
        """Run `idle_cpus.py check` on the full online set; the window flips the fake /proc."""
        self.root.joinpath('proc/stat').write_text(stat_text(0, before_busy))
        for record in before:
            thread(self.root, *record)

        def sleep(_seconds):
            for record in after:
                thread(self.root, *record)
            self.root.joinpath('proc/stat').write_text(stat_text(WINDOW, after_busy))

        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = idle_cpus.main(['check', f'0-{ONLINE - 1}', '--seconds', '0',
                                 '--max-busy', str(THRESHOLD)]
                                + [arg for pid in own for arg in ('--own', str(pid))],
                                root=self.root, sleep=sleep)
        self.guard = err.getvalue()
        return rc

    def test_a_full_width_row_is_accepted_when_only_its_own_tree_is_present(self):
        # The recorder (100) and the checker it started (300, below the wrapper 200) used 120 of the
        # 120 busy jiffies on cpu 3 and cpu 11: that is the observing side, never foreign load.
        before = [(100, 100, 'record_run.py', 'S', 1, 3, 1000),
                  (200, 200, 'pinned.sh', 'S', 100, 3, 500),
                  (300, 300, 'python3', 'S', 200, 3, 40)]
        after = [(100, 100, 'record_run.py', 'S', 1, 3, 1090),          # +90 jiffies on cpu 3
                 (200, 200, 'pinned.sh', 'S', 100, 11, 520),            # +20 jiffies on cpu 11
                 (300, 300, 'python3', 'R', 200, 11, 50)]               # +10 jiffies on cpu 11
        rc = self.check({}, {3: 90, 11: 30}, before, after)
        self.assertEqual(rc, 0, self.guard)
        self.assertIn('cpu3 busy=0.300 own=0.300', self.guard)
        self.assertIn('excluded this run\'s own tree from the verdict (#231)', self.guard)
        self.assertNotIn('busy CPUs', self.guard)

    def test_a_foreign_process_on_a_measured_cpu_still_rejects_the_row(self):
        # The own tree is idle; the busy jiffies on cpu 3 belong to a process nobody asked for.
        before = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                  (900, 900, 'stress-ng', 'R', 1, 3, 0)]
        after = [(100, 100, 'record_run.py', 'S', 1, 11, 1000),
                 (900, 900, 'stress-ng', 'R', 1, 3, 90)]
        rc = self.check({}, {3: 90}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('cpu3 busy=0.300', self.guard)
        self.assertIn('idle_cpus: busy CPUs [3]', self.guard)

    def test_the_exclusion_is_per_cpu_and_does_not_cover_a_foreign_neighbour(self):
        # Own time on cpu 3 is explained; the same load on cpu 5 is not.
        before = [(100, 100, 'record_run.py', 'S', 1, 3, 1000)]
        after = [(100, 100, 'record_run.py', 'S', 1, 3, 1090)]
        rc = self.check({}, {3: 90, 5: 200}, before, after)
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('cpu3 busy=0.300 own=0.300', self.guard)
        self.assertIn('cpu5 busy=0.667', self.guard)
        self.assertIn('idle_cpus: busy CPUs [5]', self.guard)

    def test_load_nobody_accounts_for_is_still_busy(self):
        # No thread at all changed during the window, yet the CPU was busy: not this run's doing.
        rc = self.check({}, {7: 60}, [(100, 100, 'record_run.py', 'S', 1, 11, 1000)],
                        [(100, 100, 'record_run.py', 'S', 1, 11, 1000)])
        self.assertEqual(rc, 1, self.guard)
        self.assertIn('idle_cpus: busy CPUs [7]', self.guard)

    def test_own_time_is_never_subtracted_beyond_what_the_cpu_was_busy(self):
        # A thread charged to a CPU it barely touched (migration) cannot drive the reading negative
        # and hide a neighbour on another CPU.
        before = [(100, 100, 'record_run.py', 'S', 1, 2, 1000),
                  (100, 101, 'rayon', 'S', 2, 9, 1000)]
        after = [(100, 100, 'record_run.py', 'S', 1, 2, 1090),
                 (100, 101, 'rayon', 'S', 2, 9, 1500)]                   # +500: more than cpu 9's 0
        rc = self.check({}, {2: 90, 9: 10}, before, after)
        self.assertEqual(rc, 0, self.guard)
        self.assertIn('cpu2 busy=0.300 own=0.300', self.guard)
        self.assertIn('cpu9 busy=0.033 own=0.033', self.guard)

    def test_a_narrow_row_keeps_its_verdict(self):
        # Nothing changes for a row with room outside: a busy cache peer still rejects it.
        (self.root / 'sys/devices/system/cpu/cpu4/cache').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu4/cache/index3').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu5/cache').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu5/cache/index3').mkdir(parents=True)
        (self.root / 'sys/devices/system/cpu/cpu4/cache/index3/shared_cpu_list').write_text('4-5\n')
        (self.root / 'sys/devices/system/cpu/cpu5/cache/index3/shared_cpu_list').write_text('4-5\n')
        self.root.joinpath('proc/stat').write_text(stat_text(0, {}))
        err = io.StringIO()

        def sleep(_seconds):
            self.root.joinpath('proc/stat').write_text(stat_text(WINDOW, {5: 60}))

        with contextlib.redirect_stderr(err):
            rc = idle_cpus.main(['check', '4', '--seconds', '0', '--max-busy', str(THRESHOLD),
                                 '--own', '100'], root=self.root, sleep=sleep)
        self.assertEqual(rc, 1, err.getvalue())
        self.assertIn('cpu5 busy=0.200 (cache peer)', err.getvalue())


if __name__ == '__main__':
    unittest.main()
