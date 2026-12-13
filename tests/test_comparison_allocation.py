"""#172: the page prints the CPU set the measured process reported, not only the declared one.

No build and no measurement: the manifests are dicts in the shape `record_run.py` writes, and the
assertions are about the two readings the page makes - the record `threads.allocation` (written by
the recorder from each cell's `<csv>.affinity` sidecar) and what the page does with it.
"""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import gen_comparison  # noqa: E402


def manifest(allocation, declared=None):
    """A manifest whose thread block is the recorder's, with or without an allocation record."""
    threads = {'counts': ['16', '32'], 'pinned': True,
               'cpu_sets': declared or {'16': '0-15', '32': '0-31'}}
    if allocation is not None:
        threads['allocation'] = allocation
    return {'threads': threads, 'target_profile': 'ohtaka-fat'}


def record(rows, ok=True):
    return {'source': 'Cpus_allowed_list of /proc/self/status, read inside the measured process '
                      '(the harness\'s <csv>.affinity sidecar)',
            'required_placement': 'allocated', 'ok': ok, 'rows': rows}


def row(declared, recorded, placement='allocated', problems=(), matches=None, nodes=None):
    return {'placement': placement, 'declared': declared, 'recorded': recorded,
            'recorded_count': len(recorded.split(',')),
            'nodes': nodes, 'cells': 15,
            'matches_declaration': declared == recorded if matches is None else matches,
            'symmetric': not problems, 'problems': list(problems)}


def arm(name, allocation, declared=None):
    return {'label': name, 'manifest': manifest(allocation, declared), 'cells': {}, 'skips': []}


class RecordedAllocationTest(unittest.TestCase):
    def test_a_run_that_read_its_affinity_back_carries_the_record(self):
        block = record({'16': row('0-15', '0-15')})
        self.assertIs(gen_comparison.recorded_allocation(manifest(block)), block)

    def test_a_run_recorded_before_the_harness_read_it_back_has_none(self):
        # The field is optional: an older recording still renders, and the page must not pretend
        # the declared sets are the observed ones.
        self.assertIsNone(gen_comparison.recorded_allocation(manifest(None)))
        self.assertIsNone(gen_comparison.recorded_allocation({'threads': {'allocation': {'ok': True}}}))
        self.assertIsNone(gen_comparison.recorded_allocation({}))

    def test_an_ok_false_record_with_no_rows_is_a_record_not_a_missing_one(self):
        # #234 review: `rows: {}` used to hide the refusal the recorder had already written.
        block = record({}, ok=False)
        self.assertIs(gen_comparison.recorded_allocation(manifest(block)), block)


class AllocationLineTest(unittest.TestCase):
    def test_the_line_names_the_set_the_placement_and_the_source(self):
        line = gen_comparison.allocation_line(
            arm('mkl', record({'16': row('0-15', '0-15', nodes='6/5/5/0/0/0/0/0')})))
        self.assertIn('16T -&gt; <code>0-15</code> (allocated, per NUMA node 6/5/5/0/0/0/0/0)', line)
        self.assertIn('mkl arm', line)
        self.assertIn('/proc/self/status', line)
        self.assertIn('Cpus_allowed_list of /proc/self/status', line)

    def test_a_declared_row_says_so_rather_than_claiming_the_scheduler_placed_it(self):
        line = gen_comparison.allocation_line(
            arm('mkl', record({'16': row('0-15', '0-15', placement='declared')})))
        self.assertIn('(declared)', line)
        self.assertNotIn('(allocated)', line)

    def test_a_missing_record_is_said_out_loud(self):
        line = gen_comparison.allocation_line(arm('openblas', None))
        self.assertIn('not recorded', line)
        self.assertIn('declared, not read back', line)

    def test_a_non_numeric_thread_key_is_rendered_instead_of_raising(self):
        # #234 review: `int(kv[0])` used to crash the page line on a malformed row key.
        line = gen_comparison.allocation_line(
            arm('mkl', record({'16': row('0-15', '0-15'), 'all': row('0-15', '0-15')})))
        self.assertIn('allT -&gt; <code>0-15</code>', line)


class AllocationLinesTest(unittest.TestCase):
    def test_no_arms_has_no_allocation_line(self):
        # #238 review: `arms[0]` raised IndexError on a page with no arms.
        self.assertEqual(gen_comparison.allocation_lines([]), '')

    def test_every_unrecorded_arm_is_named(self):
        # #234 review: two arms that both predate the sidecar printed one line naming only MKL.
        lines = gen_comparison.allocation_lines(
            [arm('mkl', None), arm('openblas', None), arm('aocl', None)])
        for label in ('mkl', 'openblas', 'aocl'):
            self.assertIn(f'{label} arm', lines)

    def test_only_the_arms_whose_record_differs_get_a_line(self):
        same = record({'16': row('0-15', '0-15')})
        lines = gen_comparison.allocation_lines(
            [arm('mkl', same), arm('openblas', record({'16': row('0-15', '0-15')}))])
        self.assertIn('mkl arm', lines)
        self.assertNotIn('openblas arm', lines)


class RequireRecordedAllocationTest(unittest.TestCase):
    def refused(self, arms):
        with self.assertRaises(SystemExit) as caught:
            gen_comparison.require_recorded_allocation(arms)
        # `sys.exit(str)` is this repository's way of refusing: the message is the exit code, and
        # the interpreter prints it and leaves a non-zero status.
        return str(caught.exception.code)

    def test_a_matching_symmetric_record_is_accepted(self):
        self.assertIsNone(gen_comparison.require_recorded_allocation(
            [arm('mkl', record({'16': row('0-15', '0-15')})), arm('openblas', None)]))

    def test_a_row_that_measured_another_set_is_refused(self):
        # `srun` may bind differently or refuse a subset: the run is not published, and a page that
        # printed the declaration here would state a CPU set the process did not run on.
        said = self.refused([arm('mkl', record({'16': row('0-15', '0-7'),
                                                '32': row('0-31', '0-31')}, ok=False)),
                             arm('openblas', None)])
        self.assertIn('ERROR: the mkl arm measured something other than its labels', said)
        self.assertIn('16T: 0-7 recorded, 0-15 declared', said)
        self.assertNotIn('32T:', said)

    def test_an_asymmetric_allocation_is_refused_with_the_checkers_reason(self):
        bad = row('6/5/5/0', '0-15', problems=['per-node counts 16/0/0/0 differ by more than one'])
        said = self.refused([arm('mkl', record({'16': bad}, ok=False))])
        self.assertIn('per-node counts 16/0/0/0 differ by more than one', said)

    def test_an_ok_false_record_without_rows_is_refused(self):
        # #234 review: the refusal must not be hidden just because the record carries no rows.
        said = self.refused([arm('mkl', record({}, ok=False))])
        self.assertIn('the recorder marked the allocation not ok', said)

    def test_a_non_numeric_thread_key_is_reported_instead_of_crashing(self):
        # #234 review: `int(kv[0])` in the refusal raised on a malformed row key.
        bad = row('0-15', '0-7', problems=['per-node counts differ'])
        said = self.refused([arm('mkl', record({'16': row('0-15', '0-15'), 'all': bad}, ok=False))])
        self.assertIn('allT:', said)


if __name__ == '__main__':
    unittest.main()
