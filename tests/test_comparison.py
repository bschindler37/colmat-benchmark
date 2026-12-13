"""The joined two-arm page: what it divides by, and which runs it refuses to join.

No build and no measurement is run: the runs are small manifest-plus-CSV fixtures in the shape
`record_run.py` writes, and the assertions are about the page that joins them.
"""
import csv
import contextlib
import io
import re
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import gen_comparison  # noqa: E402

FIELDS = ['regime', 'family', 'dtype', 'order', 'm', 'n', 'k', 'batch', 'row', 'threads',
          'total_ms', 'per_item_us', 'status', 'note', 'samples_ms', 'rayon_threads',
          'vendor_threads']

POWER = {'cpufreq_boost': '0', 'amd_pstate_status': 'active', 'governor': 'performance',
         'energy_performance_preference': 'performance', 'scaling_max_freq_khz': '2000000'}
HOST = {'hostname': 'EVO-X2', 'cpu': 'AMD RYZEN AI MAX+ 395', 'os': 'Linux 6.17',
        'arch': 'x86_64', 'logical_cpus': 32, 'power': dict(POWER)}
COMMIT = '2b87010cb82efbe0a90eceeb51931a833e1de8e6'
UPSTREAM = '0539947ffb757a739d7e703a7d2fa0c792a909c1'
# The harness of the recording this change answers (#74).
PRE_FAIR_HARNESS = '7bb8105cae25186ef3108745cc7a626532d8981d'


def manifest(vendor, host=None, result_files=(), **overrides):
    block = {
        'schema_version': 1,
        'target_profile': 'zen5-cpu',
        'suite_id': 'faer-kernels',
        'timestamp': '2026-11-07T09:00:00Z',
        'result_files': list(result_files),
        'library': {'url': 'https://github.com/tensor4all/faer', 'commit': COMMIT,
                    'version': '0.31.0', 'dirty': False},
        'upstream': {'commit': UPSTREAM, 'ref': 'faer-v0.24.4', 'version': '0.24.4'},
        'vendor': {'name': vendor, 'linkage': 'shared',
                   'version': {'mkl': '2026.2', 'aocl': '6.0.0'}.get(vendor, '0.3.32')},
        # The fixture's default harness is the one that first charged both sides of a vendor ratio
        # the same contract, so a test that says nothing about the harness sees ratios. A test about
        # withdrawal overrides it with a pre-fair revision.
        'harness': {'commit': gen_comparison.FAIR_HARNESS, 'dirty': False},
        'toolkit': {'commit': 'c2e98df904d3987888c0d66353c18c095fbcbd35', 'dirty': False},
        'host': dict(host or HOST),
        'threads': {'cpu_sets': {'1': '8', '8': '8-15'},
                    'observer': {'affinity': 'cpu_set 8-15'}},
        'timing_policy': {'version': 2, 'repetitions': 5, 'statistic': 'median',
                          'minimum_untimed_priming_ms': 250},
        'guards': {'idle_window_seconds': 3, 'max_busy_percent': 5.0, 'attempts': 3,
                   'sibling_aware': True},
    }
    block.update(overrides)
    return block


def write_run(directory, vendor, rows=None, host=None, sets=None, workspace_column=False, **overrides):
    """One run directory: `run.yaml` plus one `runN.csv` per process set, all named by the manifest.

    `rows` is the single process set; `sets` several, in the order the recorder wrote them.
    `workspace_column` writes the harness's last column, `vendor_workspace` (a row may then set it);
    the default is the CSV of a run recorded before that column existed.
    """
    fields = FIELDS + (['vendor_workspace'] if workspace_column else [])
    directory = pathlib.Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    sets = sets or [rows]
    (directory / 'run.yaml').write_text(
        yaml.safe_dump(manifest(vendor, host, [f'run{index}.csv' for index in range(len(sets))],
                                **overrides), sort_keys=False))
    for index, set_rows in enumerate(sets):
        with open(directory / f'run{index}.csv', 'w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for row in set_rows:
                writer.writerow(dict({f: '' for f in fields}, **row))
    return directory


def cell(family, row, total_ms, order='c', threads='8', note='', status='ok', shape='1024',
         dtype='f64'):
    return {'regime': 'linalg-mid', 'family': family, 'dtype': dtype, 'order': order,
            'm': shape, 'n': shape, 'k': '', 'batch': '1', 'row': row,
            'threads': threads, 'total_ms': '' if total_ms is None else f'{total_ms:.6f}',
            'status': status, 'note': note}


def mkl_set(fork, upstream, mkl):
    """One process set of the MKL arm: two families in both orders, at the same times."""
    return [cell(family, row, value, order=order)
            for family in ('lu', 'cholesky')
            for order in ('c', 'f')
            for row, value in (('faer-fork', fork), ('faer-upstream', upstream),
                               ('lapack-mkl', mkl))]


class ComparisonTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.out = self.dir / 'out' / 'comparison.html'

    def tearDown(self):
        self.tmp.cleanup()

    def generate(self, mkl_rows, ob_rows, extra=(), harness=None, ob_harness=None, **ob_overrides):
        # `harness` is the revision both arms record unless `ob_harness` names the OpenBLAS arm's; it
        # decides whether this page may print a vendor ratio at all (see gen_comparison.fair_harness).
        overrides = {} if harness is None else {'harness': {'commit': harness}}
        own = {} if ob_harness is None else {'harness': {'commit': ob_harness}}
        mkl = write_run(self.dir / 'mkl', 'mkl', mkl_rows, **overrides)
        ob = write_run(self.dir / 'openblas', 'openblas', ob_rows,
                       **{**overrides, **own, **ob_overrides})
        self.log = io.StringIO()
        with contextlib.redirect_stdout(self.log):
            self.assertEqual(gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob),
                                                  '--out', str(self.out), *extra]), 0)
        self.log = self.log.getvalue()
        return self.out.read_text()

    def test_a_csv_without_the_vendor_workspace_column_reads_as_if_it_were_empty(self):
        # fbench writes `vendor_workspace` as its last column (what a vendor ?trsyl3 cell's workspace
        # query returned, empty on every other row). Runs recorded before it have no such column and
        # stay what they are. The loader must read both the same: a missing column is an empty one, it
        # is not an error, and a populated one is not read into any number.
        rows = [cell('trsyl', 'colmat', 1.0, note='blocked'),
                cell('trsyl', 'lapack-mkl', 2.0, note='blocked'),
                cell('trsyl', 'lapack-mkl', 3.0, note='unblocked'),
                cell('trsyl', 'colmat', None, note='no vendor trsyl3', status='skipped')]
        old = write_run(self.dir / 'old', 'mkl', rows)
        empty = write_run(self.dir / 'empty', 'mkl', rows, workspace_column=True)
        filled_rows = [dict(row, vendor_workspace='ldswork=4;swork_cols=12;iwork=10')
                       if (row['row'], row['note']) == ('lapack-mkl', 'blocked') else row
                       for row in rows]
        filled = write_run(self.dir / 'filled', 'mkl', filled_rows, workspace_column=True)
        _, old_sets, old_skips = gen_comparison.read_sets(old)
        for other in (empty, filled):
            _, sets, skips = gen_comparison.read_sets(other)
            self.assertEqual(sets, old_sets)
            self.assertEqual(skips, old_skips)
        self.assertTrue(old_sets)

    def test_a_joined_page_of_an_old_arm_and_a_new_arm_is_the_page_of_two_old_arms(self):
        # One arm recorded before the column and one after it: the page joins them without a word about
        # the column, and prints exactly what two old-format arms with the same numbers print.
        harness = {'harness': {'commit': gen_comparison.FAIR_HARNESS}}
        mkl_rows = [cell('lu', 'colmat', 10.0), cell('lu', 'faer', 12.0), cell('lu', 'lapack-mkl', 20.0)]
        ob_rows = [cell('lu', 'colmat', 10.0), cell('lu', 'lapack-openblas', 50.0)]
        pages = []
        for name, new_mkl, new_ob in (('old', False, False), ('mixed', True, False),
                                      ('swapped', False, True)):
            mkl = write_run(self.dir / name / 'mkl', 'mkl', mkl_rows, workspace_column=new_mkl, **harness)
            ob = write_run(self.dir / name / 'openblas', 'openblas', ob_rows,
                           workspace_column=new_ob, **harness)
            out = self.dir / name / 'comparison.html'
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob),
                                                      '--out', str(out)]), 0)
            pages.append(out.read_text())
        self.assertEqual(pages[1], pages[0])
        self.assertEqual(pages[2], pages[0])

    def test_an_arm_recorded_under_the_old_engine_names_joins_one_recorded_under_the_new(self):
        # #113 renamed `faer-fork` -> `colmat` and `faer-upstream` -> `faer` without rewriting the
        # recordings. An MKL arm recorded under the new names and an OpenBLAS arm recorded under the
        # old ones are the same rows: the colmat column of each arm is filled, and the ratios divide
        # by it, rather than one arm's rows falling into a column nothing reads.
        page = self.generate([cell('lu', 'colmat', 10.0), cell('lu', 'faer', 12.0),
                              cell('lu', 'lapack-mkl', 20.0)],
                             [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0)],
                             harness=gen_comparison.FAIR_HARNESS)
        row = re.search(r'<tr><td class="k">lu</td>.*?</tr>', page).group(0)
        cells = re.findall(r'<td[^>]*>([^<]*)</td>', row)
        # family, shape, dtype, order, threads, colmat MKL, faer, faer/colmat, colmat OpenBLAS,
        # OpenBLAS, OpenBLAS/colmat, MKL, MKL/colmat
        self.assertEqual(cells[5:], ['10.00', '12.00', '1.200', '10.00', '50.00', '5.000', '20.00', '2.000'])
        self.assertNotIn('faer-fork', page)

    def test_the_ratio_columns_divide_by_the_fork_shown_beside_them(self):
        # The fork is measured in both arms, and the two numbers differ: here the MKL arm's last
        # process set has fork 40 ms while the OpenBLAS arm measured 10 ms for the same cell. A page
        # showing one fork and dividing `OpenBLAS/fork` by the other arm's value prints a ratio whose
        # denominator is nowhere in the row (50/10 = 5.000 that cannot be obtained from 40).
        mkl = write_run(self.dir / 'mkl', 'mkl', sets=[
            mkl_set(10.0, 12.0, 100.0), mkl_set(20.0, 12.0, 100.0), mkl_set(40.0, 12.0, 100.0)])
        ob = write_run(self.dir / 'openblas', 'openblas',
                       [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0)])
        self.assertEqual(gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob),
                                             '--out', str(self.out)]), 0)
        page = self.out.read_text()
        fmt, cls = gen_comparison.fmt, gen_comparison.cls
        self.assertIn('<th>colmat MKL (ms)</th>', page)
        self.assertIn('<th>colmat OpenBLAS (ms)</th>', page)
        # Every number in this sequence is in the row, so each ratio can be checked by hand:
        # upstream/fork = 12/40, OpenBLAS/fork = 50/10, MKL/fork = 100/40.
        self.assertIn(f'<td>{fmt(40.0)}</td><td>{fmt(12.0)}</td><td{cls(0.3)}>{fmt(0.3)}</td>'
                      f'<td>{fmt(10.0)}</td><td>{fmt(50.0)}</td><td{cls(5.0)}>{fmt(5.0)}</td>'
                      f'<td>{fmt(100.0)}</td><td{cls(2.5)}>{fmt(2.5)}</td>', page)

    def test_a_ratio_is_a_dash_when_its_fork_is_missing_from_that_arm(self):
        # The OpenBLAS arm measured the vendor row but not the fork, so there is nothing in the row
        # to divide by: the ratio is a dash rather than the other arm's fork standing in silently.
        page = self.generate([cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-mkl', 100.0)],
                             [cell('lu', 'lapack-openblas', 50.0)])
        fmt = gen_comparison.fmt
        self.assertIn(f'<td>{fmt(10.0)}</td>', page)
        self.assertIn(f'<td>-</td><td>{fmt(50.0)}</td><td>-</td>', page)
        self.assertNotIn(f'>{fmt(5.0)}<', page)

    def test_a_family_the_suite_does_not_ask_the_arm_for_reads_not_measured_never_a_hole(self):
        # #111: the suite narrows the OpenBLAS arm to cholesky/lu/solve/gemm. The MKL arm also
        # measured `qr`; that cell is `n/m` for OpenBLAS -- the suite's declaration -- while an `lu`
        # cell the arm was asked for and did not carry stays a dash. The join must not refuse the pair.
        mkl_rows = [cell(f, r, v) for f in ('lu', 'qr')
                    for r, v in (('faer-fork', 10.0), ('faer-upstream', 12.0), ('lapack-mkl', 100.0))]
        page = self.generate(mkl_rows, [cell('lu', 'faer-fork', 10.0)])
        fmt = gen_comparison.fmt
        nm = gen_comparison.NOT_MEASURED
        self.assertEqual(page.count(nm), 3)                       # qr: fork, vendor row, ratio
        self.assertIn(f'<td>{fmt(10.0)}</td><td>-</td><td>-</td>', page)   # lu: asked, not carried
        self.assertIn('not measured for this arm', page)

    def test_a_focused_run_manifest_cannot_turn_a_hole_into_a_declaration(self):
        # The declared set is the suite's, not the manifest's `run_spec.populations`: a run narrowed
        # to `gemm` still leaves `lu` a dash (asked, not carried), because the suite asks for it.
        pops = {'run_spec': {'populations': [{'regime': 'gemm-small', 'families': ['gemm'],
                                              'n': ['1024'], 'batch': [1]}]}}
        mkl_rows = [cell('lu', r, v)
                    for r, v in (('faer-fork', 10.0), ('faer-upstream', 12.0), ('lapack-mkl', 100.0))]
        page = self.generate(mkl_rows, [cell('gemm', 'faer-fork', 10.0)], **pops)
        self.assertNotIn(gen_comparison.NOT_MEASURED, page)

    def test_a_recorded_row_is_never_replaced_by_not_measured(self):
        # A page recorded under an earlier, wider declaration keeps its numbers for a cell the
        # suite no longer asks the arm for.
        mkl_rows = [cell('qr', r, v)
                    for r, v in (('faer-fork', 10.0), ('faer-upstream', 12.0), ('lapack-mkl', 100.0))]
        page = self.generate(mkl_rows, [cell('qr', 'faer-fork', 10.0), cell('qr', 'lapack-openblas', 50.0)])
        self.assertNotIn(gen_comparison.NOT_MEASURED, page)
        self.assertIn(f'<td>{gen_comparison.fmt(50.0)}</td>', page)

    def test_a_manifest_of_an_undeclared_suite_never_reads_not_measured(self):
        page = self.generate([cell('qr', 'faer-fork', 10.0), cell('qr', 'lapack-mkl', 100.0)],
                             [cell('lu', 'faer-fork', 10.0)], suite_id='no-such-suite')
        self.assertNotIn(gen_comparison.NOT_MEASURED, page)

    def harness_repo(self):
        """A throw-away repository carrying the measured harness paths, at three commits.

        `harness` is the tree the next two commits share, `data_only` adds only recorded data, and
        `changed` edits `fbench/src` -- the two cases the join has to tell apart (#82). A repository
        of its own rather than this campaign's history, so the rule is tested where no commit can be
        squashed away or garbage-collected.
        """
        repo = self.dir / 'harness-repo'
        for path in ('fbench/src', 'benchmarks/suites', 'pins', 'scripts'):
            (repo / path).mkdir(parents=True, exist_ok=True)
        (repo / 'fbench/src/lib.rs').write_text('pub fn f() {}\n')
        (repo / 'fbench/Cargo.toml').write_text('[package]\nname = "fbench"\nversion = "0.1.0"\n')
        (repo / 'Cargo.toml').write_text('[workspace]\n')
        (repo / 'Cargo.lock').write_text('# empty\n')
        (repo / 'pins/t4a-faer.rev').write_text('0' * 40 + '\n')
        (repo / 'benchmarks/suites/faer-kernels.yaml').write_text('suite: faer-kernels\n')
        (repo / 'scripts/build_for_faer_rev.sh').write_text('#!/bin/sh\n')

        def git(*args):
            return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True,
                                  text=True).stdout.strip()

        def commit(message):
            git('add', '-A')
            git('-c', 'user.name=test', '-c', 'user.email=test@example.com', '-c',
                'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null', 'commit', '-qm', message)
            return git('rev-parse', 'HEAD')

        git('init', '-q')
        harness = commit('the measured harness')
        (repo / 'data/results/20260101T000000Z-mkl').mkdir(parents=True)
        (repo / 'data/results/20260101T000000Z-mkl/run0.csv').write_text('cell,total_ms\nlu,1\n')
        data_only = commit('data: one recorded arm')
        (repo / 'fbench/src/lib.rs').write_text('pub fn f() { /* moves a number */ }\n')
        changed = commit('fbench: change the measured code')
        return repo, harness, data_only, changed

    def test_commits_that_differ_only_in_recorded_data_are_one_harness_identity(self):
        # The daily 93da6217 arms of this campaign are recorded either side of a data commit: their
        # harness commits differ, every path the binary is built from is identical. The join asks
        # the same question `candidate_compare.py` asks with HARNESS_PATHS, so it accepts them.
        repo, harness, data_only, _ = self.harness_repo()
        with mock.patch.object(gen_comparison, 'ROOT', repo), \
                contextlib.redirect_stderr(io.StringIO()):
            page = self.generate([cell('lu', 'faer-fork', 10.0), cell('lu', 'faer-upstream', 12.0),
                                  cell('lu', 'lapack-mkl', 20.0)],
                                 [cell('lu', 'faer-fork', 10.0),
                                  cell('lu', 'lapack-openblas', 30.0)],
                                 harness=harness, ob_harness=data_only)
        self.assertIn('<td class="k">lu</td>', page)
        self.assertIn('<th>colmat OpenBLAS (ms)</th>', page)

    def test_a_change_under_a_measured_harness_path_is_still_refused(self):
        # The exemption is the measured paths, not the commit: an `fbench/src` change is a different
        # harness measuring different work, and the pair is refused on `harness.commit` as before.
        repo, harness, _, changed = self.harness_repo()
        with mock.patch.object(gen_comparison, 'ROOT', repo), \
                contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                self.generate([cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-mkl', 20.0)],
                              [cell('lu', 'faer-fork', 10.0),
                               cell('lu', 'lapack-openblas', 30.0)],
                              harness=harness, ob_harness=changed)
        self.assertIn('harness.commit', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_different_idle_guard_is_not_the_same_protocol(self):
        # The review's reproduction: identical fixtures except the AOCL-era arm's `guards`. A run
        # that accepted 100% busy for 0 s is not the peer of one that waited for 5% for 3 s, and
        # the page printed only the MKL arm's guard above both.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          guards={'idle_window_seconds': 0, 'max_busy_percent': 100.0,
                                  'attempts': 1, 'sibling_aware': True})
        message = str(raised.exception)
        for field in ('guards.idle_window_seconds', 'guards.max_busy_percent', 'guards.attempts'):
            self.assertIn(field, message)
        self.assertIn('one protocol', message)
        self.assertFalse(self.out.exists())

    def test_a_measured_thread_budget_without_a_cpu_set_is_refused(self):
        # The review's reproduction: both arms measured an 8-thread cell, but the second arm records
        # no CPU set for 8 threads -- only an unrelated 1-thread entry. Sharing that entry is not
        # evidence about the budget the cell was measured at.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          threads={'cpu_sets': {'1': '8'}, 'observer': {'affinity': 'cpu_set 8-15'}})
        self.assertIn('threads.cpu_sets[8 thread]', str(raised.exception))
        self.assertIn('records no CPU set', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_cells_measured_by_neither_arm_are_counted(self):
        # A cell both arms wrote `skipped` for is a cell the run was asked for and did not produce.
        # It has no row to print, but dropping it silently makes the page describe a smaller run
        # than the manifests do, and the dash rule ("that arm did not carry the cell") does not
        # cover a cell that no arm carried.
        reason = 'eig has no LAPACK route in this harness'
        page = self.generate([cell('lu', 'faer-fork', 3.877), cell('lu', 'lapack-mkl', 3.643),
                              cell('eig', 'faer-fork', None, status='skipped', note=reason)],
                             [cell('lu', 'faer-fork', 10.0),
                              cell('lu', 'lapack-openblas', 50.0),
                              cell('eig', 'faer-fork', None, status='skipped', note=reason)])
        self.assertIn('1 of 2 cells were asked for by at least one arm and measured by neither', page)
        self.assertIn('They are the families <code>eig</code>', page)
        self.assertIn('1 cells were asked for and measured by neither arm', self.log)

    def test_the_openblas_summary_counts_the_cells_that_have_an_openblas_row(self):
        # The summary counted cells by the upstream/fork ratio, so it claimed an OpenBLAS row for
        # every cell the MKL arm carried. On the published page that was 1356 instead of 972, and
        # the median it printed was the upstream one (1.956 instead of 1.230).
        page = self.generate([cell('lu', 'faer-fork', 3.877), cell('lu', 'faer-upstream', 4.0),
                              cell('lu', 'lapack-mkl', 3.643),
                              cell('cholesky', 'lapack-mkl', 2.104)],
                             [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0),
                              cell('cholesky', 'faer-fork', 10.0),
                              cell('cholesky', 'lapack-openblas', 20.0)])
        self.assertIn('2 against <code>lapack-openblas</code>', page)
        self.assertIn('OpenBLAS 3.500', page)   # median of 50/10 and 20/10

    def test_an_arm_handed_to_the_wrong_column_is_refused(self):
        # The page prints `MKL` and `OpenBLAS` column headings, and the row it reads for an arm comes
        # from that arm's own manifest. An OpenBLAS run handed to `--mkl` would therefore put
        # OpenBLAS numbers under the MKL heading -- a mislabelled measurement, which is worse than a
        # refusal.
        mkl = write_run(self.dir / 'mkl', 'mkl', [cell('lu', 'faer-fork', 3.877),
                                                 cell('lu', 'lapack-mkl', 3.643)])
        wrong = write_run(self.dir / 'openblas', 'mkl', [cell('lu', 'faer-fork', 10.0),
                                                         cell('lu', 'lapack-mkl', 50.0)])
        with self.assertRaises(SystemExit) as raised:
            gen_comparison.main(['--mkl', str(mkl), '--openblas', str(wrong),
                                 '--out', str(self.out)])
        self.assertIn("records its vendor as 'mkl'", str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_csv_the_manifest_does_not_name_is_ignored(self):
        # A leftover copy in the run directory must not become the value the page shows: the arm
        # never re-measured the cell, and the manifest names the files that were gated.
        mkl = write_run(self.dir / 'mkl', 'mkl', sets=[
            mkl_set(10.0, 12.0, 100.0), mkl_set(20.0, 12.0, 100.0), mkl_set(40.0, 12.0, 100.0)])
        ob = write_run(self.dir / 'openblas', 'openblas',
                       [cell('lu', 'faer-fork', 30.0), cell('lu', 'lapack-openblas', 50.0)])
        shutil.copy(mkl / 'run0.csv', mkl / 'run9-copy.csv')
        self.assertEqual(gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob),
                                             '--out', str(self.out)]), 0)
        page = self.out.read_text()
        self.assertIn(f'<td>{gen_comparison.fmt(40.0)}</td>', page)
        self.assertNotIn(f'<td>{gen_comparison.fmt(10.0)}</td>', page)

    def test_runs_of_two_protocols_are_refused(self):
        # One host, one revision, but the second arm was recorded under timing policy v1 with one
        # best-of call, on CPUs 0-7, in another year. Joining it would publish two different
        # measurements as one session and print only the MKL arm's protocol. Every differing field
        # has to be named.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          timing_policy={'version': 1, 'repetitions': 1, 'statistic': 'best',
                                         'minimum_untimed_priming_ms': 0},
                          threads={'cpu_sets': {'1': '0', '8': '0-7'},
                                   'observer': {'affinity': 'cpu_set 0-3'}},
                          timestamp='2025-01-01T09:00:00Z')
        message = str(raised.exception)
        for field in ('timing_policy.version', 'timing_policy.repetitions',
                      'timing_policy.statistic', 'timing_policy.minimum_untimed_priming_ms',
                      'threads.cpu_sets', 'threads.observer.affinity'):
            self.assertIn(field, message)
        self.assertIn('one protocol', message)
        self.assertFalse(self.out.exists())

    def test_a_different_timestamp_alone_is_not_a_protocol_difference(self):
        # The arms of a publication are recorded hours apart, so the printed timestamps differ by
        # design; what the join checks is what the numbers depend on, not the wall clock.
        page = self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                              cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                             [cell('cholesky', 'faer-fork', 1.474, order='f'),
                              cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                             timestamp='2025-01-01T09:00:00Z')
        self.assertIn('2025-01-01T09:00:00Z', page)

    def test_a_cell_measured_in_another_dtype_is_refused(self):
        # dtype, threads and shape are the cell identity: an arm measuring the same family in f32
        # never joins the f64 cell, and the dash that would appear is then read as "that arm had no
        # driver for it". That is a different measurement, not a missing one.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f', dtype='f32'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f', dtype='f32')])
        self.assertIn('cell cholesky', str(raised.exception))
        self.assertIn('dtype', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_sibling_blind_guard_is_not_the_same_protocol(self):
        # The guard is stated by the manifest, and `sibling_aware` decides whether the SMT siblings
        # of the measured cores are checked too: a run that let a busy sibling contend is not the
        # peer of one that refused it, which is why the whole guard policy is part of the protocol.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          guards={'idle_window_seconds': 3, 'max_busy_percent': 5.0, 'attempts': 3,
                                  'sibling_aware': False})
        self.assertIn('guards.sibling_aware', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_boosted_host_is_not_the_same_protocol(self):
        # Two arms can share the host block's identity and still be measured under different power
        # states, which docs/protocol-v2-baseline.md calls incomparable.
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          host=dict(HOST, power=dict(POWER, cpufreq_boost='1')))
        self.assertIn('host.power', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_thread_budget_only_one_arm_measured_is_not_a_difference(self):
        # An arm strided to 8T only is a smaller grid, not a different protocol, as long as the
        # budget both measured ran on the same CPUs.
        page = self.generate(
            [cell('cholesky', 'faer-fork', 1.467, order='f'),
             cell('cholesky', 'faer-fork', 1.467, order='f', threads='1'),
             cell('cholesky', 'lapack-mkl', 2.104, order='f'),
             cell('cholesky', 'lapack-mkl', 2.104, order='f', threads='1')],
            [cell('cholesky', 'faer-fork', 1.474, order='f'),
             cell('cholesky', 'lapack-openblas', 0.985, order='f')],
            threads={'cpu_sets': {'8': '8-15'}, 'observer': {'affinity': 'cpu_set 8-15'}})
        self.assertIn('<td class="k">cholesky</td>', page)

    def test_a_thread_budget_only_the_second_arm_measured_is_not_a_difference(self):
        # The same rule in the other direction: the MKL arm was asked for 8T only while the OpenBLAS
        # arm also measured 1T. A partial run is a smaller grid, not a different protocol, and the
        # cell the MKL arm was not asked for is a dash on its side.
        page = self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                              cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                             [cell('cholesky', 'faer-fork', 1.474, order='f'),
                              cell('cholesky', 'faer-fork', 1.474, order='f', threads='1'),
                              cell('cholesky', 'lapack-openblas', 0.985, order='f'),
                              cell('cholesky', 'lapack-openblas', 0.985, order='f', threads='1')],
                             threads={'cpu_sets': {'1': '8', '8': '8-15'},
                                      'observer': {'affinity': 'cpu_set 8-15'}})
        self.assertIn('<td class="k">cholesky</td>', page)

    def test_a_cpu_set_neither_arm_measured_on_is_not_a_protocol_difference(self):
        # Both arms measured 8T only and both measured it on 8-15; their leftover 1T entries differ,
        # and say nothing about a number the page prints.
        page = self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                              cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                             [cell('cholesky', 'faer-fork', 1.474, order='f'),
                              cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                             threads={'cpu_sets': {'1': '0', '8': '8-15'},
                                      'observer': {'affinity': 'cpu_set 8-15'}})
        self.assertIn('<td class="k">cholesky</td>', page)

    def test_one_thread_budget_on_other_cpus_is_refused(self):
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          threads={'cpu_sets': {'1': '8', '8': '0-7'},
                                   'observer': {'affinity': 'cpu_set 8-15'}})
        self.assertIn('threads.cpu_sets[8 thread]', str(raised.exception))
        self.assertNotIn('threads.cpu_sets[1 thread]', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_runs_from_two_hosts_are_refused(self):
        with self.assertRaises(SystemExit) as raised:
            self.generate([cell('cholesky', 'faer-fork', 1.467, order='f'),
                           cell('cholesky', 'lapack-mkl', 2.104, order='f')],
                          [cell('cholesky', 'faer-fork', 1.474, order='f'),
                           cell('cholesky', 'lapack-openblas', 0.985, order='f')],
                          host=dict(HOST, hostname='some-other-host'))
        self.assertIn('one host', str(raised.exception))
        self.assertIn('some-other-host', str(raised.exception))
        self.assertFalse(self.out.exists())

    def test_a_pre_fair_harness_withdraws_the_vendor_ratios_it_could_not_measure_fairly(self):
        # Recorded by a harness that charged the vendor row for a workspace and an output copy the
        # faer row did not: the times stay, the division does not, and the OpenBLAS median is not
        # taken over cells whose two numbers are not one contract.
        page = self.generate(mkl_set(10.0, 12.0, 100.0),
                             [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0),
                              cell('cholesky', 'faer-fork', 10.0, order='f'),
                              cell('cholesky', 'lapack-openblas', 50.0, order='f')],
                             harness=PRE_FAIR_HARNESS)
        self.assertIn('Withdrawn vendor comparison', page)
        self.assertIn('<td class="wd">withdrawn</td>', page)
        self.assertIn('<td>50.00</td>', page)         # the recorded vendor time is kept
        self.assertNotIn('>5.000<', page)             # 50/10 is not printed
        self.assertIn('Median baseline/colmat ratio (above 1.00 means colmat is faster): faer '
                      '1.200, OpenBLAS withdrawn', page)
        self.assertIn('docs/dataset-status.md', page)

    def test_a_pre_fair_harness_keeps_the_families_it_measured_on_one_contract(self):
        # gemm in row order moves no data on either side, so its vendor ratio was already the same
        # contract and the withdrawal is per family, not a blanket silence on the page.
        page = self.generate([cell('gemm', 'faer-fork', 10.0), cell('gemm', 'faer-upstream', 12.0),
                              cell('gemm', 'lapack-mkl', 20.0)],
                             [cell('gemm', 'faer-fork', 10.0),
                              cell('gemm', 'lapack-openblas', 30.0)],
                             harness=PRE_FAIR_HARNESS)
        self.assertNotIn('Withdrawn vendor comparison', page)
        self.assertNotIn('class="wd"', page)
        self.assertIn('>3.000<', page)
        self.assertIn('OpenBLAS 3.000', page)

    def test_a_harness_the_history_cannot_place_is_not_certified(self):
        # A checkout that cannot answer the ancestry question (a shallow clone, an unknown object)
        # withdraws the ratio instead of printing a one-sided one as current.
        page = self.generate(mkl_set(10.0, 12.0, 100.0),
                             [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0)],
                             harness='0' * 40)
        self.assertIn('Withdrawn vendor comparison', page)
        self.assertIn('<td class="wd">withdrawn</td>', page)

    def test_the_certified_harness_is_a_commit_of_this_repository(self):
        # The equality shortcut and the fail-closed fallback mean a mistyped FAIR_HARNESS would
        # withdraw every page and keep this suite green: ask git that the constant resolves, and
        # that the fixture's pre-fair harness sits on the other side of it.
        resolved = subprocess.run(['git', '-C', str(ROOT), 'cat-file', '-e',
                                   gen_comparison.FAIR_HARNESS + '^{commit}'], capture_output=True)
        self.assertEqual(resolved.returncode, 0,
                         f'{gen_comparison.FAIR_HARNESS} is not a commit of this repository')
        self.assertTrue(gen_comparison.fair_harness(gen_comparison.FAIR_HARNESS))
        self.assertFalse(gen_comparison.fair_harness(PRE_FAIR_HARNESS))
        # And that it is on `main`, not only on a branch: #75 landed as a squash, which left the
        # constant pointing at a commit no `main` checkout holds -- the gate then withdraws every
        # page recorded at or after the fairness harness, forever, and keeps saying so on stderr.
        if subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--verify', '--quiet',
                           'origin/main'], capture_output=True).returncode != 0:
            self.skipTest('no origin/main in this checkout to test the constant against')
        landed = subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor',
                                 gen_comparison.FAIR_HARNESS, 'origin/main'], capture_output=True)
        self.assertEqual(landed.returncode, 0,
                         f'{gen_comparison.FAIR_HARNESS} is not on main\'s history; re-pin FAIR_HARNESS '
                         'to the commit that landed')

    def test_an_orphaned_fair_harness_is_said_on_stderr(self):
        # A squash or rebase that drops the fairness commit from main's history leaves nothing to
        # certify against: every vendor ratio is withdrawn, and the log says so with the fix instead
        # of leaving a silently withdrawn site.
        stderr = io.StringIO()
        saved = gen_comparison.FAIR_HARNESS
        gen_comparison.FAIR_HARNESS = '0' * 40
        try:
            with contextlib.redirect_stderr(stderr):
                self.assertFalse(gen_comparison.fair_harness(PRE_FAIR_HARNESS))
        finally:
            gen_comparison.FAIR_HARNESS = saved
        self.assertIn('is not a commit this checkout holds', stderr.getvalue())
        self.assertIn('re-pin FAIR_HARNESS', stderr.getvalue())

    def aocl_page(self, ao_rows, ao_vendor='aocl', **ao_overrides):
        mkl = write_run(self.dir / 'mkl', 'mkl', mkl_set(10.0, 12.0, 100.0))
        ob = write_run(self.dir / 'openblas', 'openblas',
                       [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0)])
        ao = write_run(self.dir / 'aocl', ao_vendor, ao_rows, **ao_overrides)
        self.log = io.StringIO()
        with contextlib.redirect_stdout(self.log):
            gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob), '--aocl', str(ao),
                                 '--out', str(self.out)])
        self.log = self.log.getvalue()
        return self.out.read_text()

    def test_the_aocl_ratio_divides_by_the_fork_the_aocl_arm_measured(self):
        # The AOCL arm measured the fork at 20 ms (the MKL arm at 10 ms): AOCL/fork is 30/20 = 1.500,
        # never 30/10, so the ratio's denominator is the number printed beside it.
        page = self.aocl_page([cell('lu', 'faer-fork', 20.0), cell('lu', 'lapack-aocl', 30.0)])
        self.assertIn('<th>colmat AOCL (ms)</th><th>AOCL (ms)</th><th>AOCL/colmat</th>', page)
        self.assertIn('<td>20.00</td><td>30.00</td><td class="loss">1.500</td></tr>', page)
        self.assertIn('colmat against faer, OpenBLAS, MKL and AOCL', page)
        self.assertIn('AOCL: aocl 6.0.0', page)
        self.assertIn('1 with an AOCL row', self.log)

    def test_an_aocl_cell_the_aocl_arm_did_not_carry_is_a_dash(self):
        page = self.aocl_page([cell('lu', 'faer-fork', 20.0), cell('lu', 'lapack-aocl', 30.0)])
        row = page[page.index('<td class="k">cholesky</td>'):]
        row = row[:row.index('</tr>')]
        self.assertTrue(row.endswith('<td>-</td><td>-</td><td>-</td>'), row)

    def test_a_non_aocl_run_handed_to_the_aocl_column_is_refused(self):
        with self.assertRaises(SystemExit) as raised:
            self.aocl_page([cell('lu', 'faer-fork', 20.0), cell('lu', 'lapack-mkl', 30.0)],
                           ao_vendor='mkl')
        self.assertIn('--aocl records its vendor as', str(raised.exception))

    def test_an_aocl_arm_from_another_host_is_refused(self):
        other = dict(HOST, hostname='elsewhere')
        with self.assertRaises(gen_comparison.PairingRefused) as raised:
            self.aocl_page([cell('lu', 'faer-fork', 20.0), cell('lu', 'lapack-aocl', 30.0)],
                           host=other)
        self.assertIn('aocl arm', str(raised.exception))

    def test_without_an_aocl_arm_the_page_has_no_aocl_columns(self):
        page = self.generate([cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-mkl', 20.0)],
                             [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 20.0)])
        self.assertNotIn('AOCL', page)

    def test_the_table_body_is_pinned(self):
        # The body for the two runs below, byte for byte. It is the guard that a ratio cannot
        # silently become a dash: a test that only asked for "no reference column" passed while
        # every MKL/fork value had been blanked. Regenerate it by rendering the same two run
        # directories, and say in the same commit why the body moved.
        mkl = write_run(self.dir / 'mkl', 'mkl', sets=[
            mkl_set(10.0, 12.0, 100.0), mkl_set(20.0, 12.0, 100.0), mkl_set(40.0, 12.0, 100.0)])
        ob = write_run(self.dir / 'openblas', 'openblas',
                       [cell('lu', 'faer-fork', 10.0), cell('lu', 'lapack-openblas', 50.0),
                        cell('cholesky', 'faer-fork', 10.0, order='f'),
                        cell('cholesky', 'lapack-openblas', 50.0, order='f')])
        self.assertEqual(gen_comparison.main(['--mkl', str(mkl), '--openblas', str(ob),
                                             '--out', str(self.out)]), 0)
        page = self.out.read_text()
        body = page[page.index('<tbody>') + len('<tbody>'):page.index('</tbody>')]
        self.assertEqual(body, (ROOT / 'tests' / 'fixtures' / 'comparison-table.html').read_text())

    def test_skip_keys_are_emitted_in_sorted_order(self):
        # Skip keys returned by read_sets/load are emitted in one fixed sorted order regardless of
        # input CSV row order.
        rows_a = [
            cell('svd_thin', 'lapack-mkl', None, status='skipped', note='c-order skip'),
            cell('cholesky', 'lapack-mkl', None, status='skipped', note='c-order skip'),
            cell('lu', 'lapack-mkl', None, status='skipped', note='c-order skip'),
        ]
        rows_b = list(reversed(rows_a))
        run_a = write_run(self.dir / 'skip-a', 'mkl', rows_a)
        run_b = write_run(self.dir / 'skip-b', 'mkl', rows_b)
        _, _, skips_a = gen_comparison.read_sets(run_a)
        _, _, skips_b = gen_comparison.read_sets(run_b)
        self.assertEqual(list(skips_a.keys()), sorted(skips_a.keys()))
        self.assertEqual(list(skips_a.keys()), list(skips_b.keys()))

    def test_observer_caveat_discloses_sub_full_unavailability(self):
        # When observer unavailability applies to an invocation that includes a full-host row,
        # the comparison header discloses that sub-full rows also ran without an observer.
        self.assertEqual(
            gen_comparison.observer_text({'threads': {'observer': {'affinity': '8-15'}}}),
            'observer 8-15',
        )
        text = gen_comparison.observer_text({
            'host': {'logical_cpus': 16},
            'threads': {
                'counts': [1, 4, 8, 16],
                'cpu_sets': {'1': '0', '4': '0-3', '8': '0-7', '16': '0-15'},
                'observer': {
                    'affinity': '0-15',
                    'caveat': 'observer unavailable: no CPU lies outside the measured L3 domains',
                },
            },
        })
        self.assertIn('observer 0-15 (unavailable:', text)
        self.assertIn('at 1T&ndash;8T the observer is unavailable for the whole invocation, '
                      'so the recorder shared a measured core (weaker guard evidence)', text)

    def test_frequency_evidence_lines_state_not_recorded_observed_and_not_observable(self):
        # Absence of threads.frequency is stated out loud as "not recorded"; presence states
        # that samples came from the observing side off the measured CPUs, or "frequency not
        # observable" when cpufreq sysfs was absent.
        page = self.generate([cell('lu', 'colmat', 10.0), cell('lu', 'lapack-mkl', 20.0)],
                             [cell('lu', 'colmat', 10.0), cell('lu', 'lapack-openblas', 20.0)])
        self.assertIn('CPU frequency evidence (mkl, openblas arms): <strong>not recorded</strong>',
                      page)

        observed = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {
                'threads': {
                    'frequency': {
                        'ok': True,
                        'rows': {
                            '4': {
                                'freq_khz': {'min': 2_965_000, 'mean': 2_989_000.0},
                                'observer_cpus': '8-15',
                                'unobserved': False,
                                'min_freq_khz': 2_850_000,
                            },
                        },
                    },
                },
            },
        })
        self.assertIn('sampled by the observing side off the measured CPUs; '
                      'evidence about the host run, not per-thread frequency', observed)
        self.assertIn('min 2965000 kHz, mean 2989000.0 kHz', observed)
        self.assertIn('floor 2850000 kHz', observed)
        # A passing record states no verdict of its own.
        self.assertNotIn('<strong>', observed)

        unobservable = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {
                'threads': {
                    'frequency': {
                        'ok': True,
                        'rows': {
                            '16': {
                                'freq_khz': None,
                                'observer_cpus': '16-127',
                                'unobserved': False,
                                'min_freq_khz': None,
                            },
                        },
                    },
                },
            },
        })
        self.assertIn('16T: frequency not observable', unobservable)
        # A row with no declared floor says "no floor declared" instead of staying silent: the
        # page never leaves the reader to infer one (#255 review n2).
        self.assertIn('no floor declared', unobservable)

        unobserved = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {
                'threads': {
                    'frequency': {
                        'ok': True,
                        'rows': {
                            '16': {
                                'freq_khz': {'min': 2_970_000, 'mean': 2_975_000.0},
                                'observer_cpus': '',
                                'unobserved': True,
                                'min_freq_khz': 2_850_000,
                            },
                        },
                    },
                },
            },
        })
        # No observer CPU was free, so the sampler read the recorder's own CPUs and the line says
        # that rather than claiming the observing side took the samples (#255 review n5).
        self.assertIn('unobserved (sampled from recorder CPUs)', unobserved)
        self.assertIn('sampled from the recorder CPUs; evidence about the host run, '
                      'not per-thread frequency', unobserved)

        # The record's own verdict is stated, from each row's `status`: `ok: false` is a row below
        # its floor *or* one with no readable sample under it, and only the status says which
        # (#255 review n1).
        below_floor = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {
                'threads': {
                    'frequency': {
                        'ok': False,
                        'rows': {
                            '4': {
                                'freq_khz': {'min': 2_849_000, 'mean': 2_849_000.0},
                                'observer_cpus': '8-15',
                                'unobserved': False,
                                'min_freq_khz': 2_850_000,
                                'status': 'below_min_freq',
                                'problems': ['the measured CPUs fell to 2849000 kHz'],
                            },
                        },
                    },
                },
            },
        })
        self.assertIn('<strong>below declared floor</strong>', below_floor)
        self.assertNotIn('unmeasured', below_floor)
        unmeasured = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {
                'threads': {
                    'frequency': {
                        'ok': False,
                        'rows': {
                            '4': {
                                'freq_khz': None,
                                'observer_cpus': '8-15',
                                'unobserved': False,
                                'min_freq_khz': 2_850_000,
                                'status': 'unmeasured',
                                'problems': ['no readable frequency sample'],
                            },
                        },
                    },
                },
            },
        })
        self.assertIn('<strong>unmeasured (no readable sample under the declared floor)</strong>',
                      unmeasured)
        self.assertNotIn('below declared floor', unmeasured)
        # `ok: false` with no row naming a cause is stated as just that, never as a floor breach.
        cause_unknown = gen_comparison.frequency_line({
            'label': 'mkl',
            'manifest': {'threads': {'frequency': {
                'ok': False,
                'rows': {'4': {'freq_khz': None, 'min_freq_khz': 2_850_000}},
            }}},
        })
        self.assertIn('<strong>recorded as not ok</strong>', cause_unknown)
        self.assertNotIn('below declared floor', cause_unknown)

    def test_frequency_lines_state_one_group_per_shared_record_and_name_every_arm(self):
        # The arms are separate runs: arms whose record is the same share one line, and an arm
        # whose record differs gets its own, so the page never describes one arm by another's
        # record (#255 review n4).
        shown = {
            'ok': True,
            'rows': {'4': {
                'freq_khz': {'min': 2_965_000, 'mean': 2_989_000.0},
                'observer_cpus': '8-15',
                'unobserved': False,
                'min_freq_khz': 2_850_000,
            }},
        }

        def arm(label, record):
            threads = {} if record is None else {'frequency': record}
            return {'label': label, 'manifest': {'threads': threads}}

        grouped = gen_comparison.frequency_lines([
            arm('mkl', None), arm('openblas', None), arm('aocl', None)])
        self.assertIn('CPU frequency evidence (mkl, openblas, aocl arms): '
                      '<strong>not recorded</strong>', grouped)
        self.assertEqual(grouped.count('not recorded'), 1)

        differing = gen_comparison.frequency_lines([
            arm('mkl', shown), arm('openblas', None), arm('aocl', shown)])
        self.assertIn('CPU frequency evidence (mkl, aocl arms), ', differing)
        self.assertIn('CPU frequency evidence (openblas arm): <strong>not recorded</strong>',
                      differing)


if __name__ == '__main__':
    unittest.main()
