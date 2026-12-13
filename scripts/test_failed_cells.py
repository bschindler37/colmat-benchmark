"""The failed-cell guard and bounds, on fixed run directories (#163, #185).

`pinned.sh` archives a failed cell beside its CSV (or in an evidence directory when no CSV was
declared), the recorder carries that archive into the run directory and lists the cell in
`run.yaml`, and publication refuses such a run. These tests pin the four openings the review of
#184 left: the `--run-dir=DIR` spelling, an archive outside the run directory, `all-failed`
counting a verification CSV as a surviving cell, and the clear path that a re-run needs.
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import failed_cells          # noqa: E402
import publish_report        # noqa: E402
import report_run            # noqa: E402

STEM = 'run0-gemm-square-4t'
OTHER = 'run0-gemm-tall-4t'


def archive(directory: Path, stem=STEM, status=137, name=None):
    """A pinned.sh failure archive for `stem` under `directory`."""
    path = Path(directory) / (name or f'{stem}.csv.failed.abc123')
    path.mkdir(parents=True)
    (path / 'failure.json').write_text(json.dumps(
        {'status': status, 'kind': 'signal' if status > 128 else 'exit', 'signal': status - 128,
         'signal_name': 'KILL' if status == 137 else '', 'cpus': '0-3', 'command': 'fbench'}))
    (path / 'command.stdout').write_text('')
    (path / 'command.stderr').write_text('panicked at ...\n')
    return path


def manifest(run: Path, failed=(), regimes=('gemm-square',)):
    """A minimal manifest: one process set, the given populations, one thread count."""
    import yaml
    doc = {'run_spec': {'aa': 1, 'populations': [{'regime': r, 'n': ['32']} for r in regimes]},
           'threads': {'counts': [4]}}
    if failed:
        doc['failed_cells'] = list(failed)
    (Path(run) / 'run.yaml').write_text(yaml.safe_dump(doc))


class RunDir(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='failed cells ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run = self.root / 'run'
        self.run.mkdir()
        # Neither the environment's evidence directory nor a shared TMPDIR may decide these tests.
        env = {k: v for k, v in os.environ.items()
               if k not in ('PINNED_EVIDENCE_DIR', 'SLURM_JOB_ID', 'SLURM_SUBMIT_DIR', 'TMPDIR')}
        patcher = mock.patch.dict(os.environ, env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def quiet(self, fn, *args):
        with contextlib.redirect_stderr(io.StringIO()) as err:
            code = fn(*args)
        return code, err.getvalue()

    def capture(self, fn, *args):
        """(exit code, stdout) of a subcommand driven through `main()`, as a shell would."""
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = fn(*args)
        return code, out.getvalue()

    def shell(self, argv):
        """(exit code, stderr) of `main()` as a shell sees it, SystemExit message included."""
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            try:
                code = failed_cells.main(argv)
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 1
                if not isinstance(exc.code, int):
                    print(exc.code, file=sys.stderr)
        return code, err.getvalue()


class GuardTest(RunDir):
    def test_the_environment_fallback_matches_pinned_sh(self):
        # #234 review: `${SLURM_SUBMIT_DIR:-$PWD}` and `${TMPDIR:-/tmp}`, not only the branch
        # where every variable happens to be set.
        submit = self.root / 'submit'
        self.assertEqual(
            failed_cells.evidence_dirs(
                (), {'SLURM_JOB_ID': '7', 'SLURM_SUBMIT_DIR': str(submit)}),
            [submit / 'failed-evidence' / '7'])
        self.assertEqual(
            failed_cells.evidence_dirs((), {'SLURM_JOB_ID': '7'}),
            [Path(os.getcwd()) / 'failed-evidence' / '7'])
        self.assertEqual(
            failed_cells.evidence_dirs((), {'TMPDIR': str(self.root / 'tmp')}),
            [self.root / 'tmp'])
        self.assertEqual(failed_cells.evidence_dirs((), {}), [Path('/tmp')])
        self.assertEqual(
            failed_cells.evidence_dirs((), {'PINNED_EVIDENCE_DIR': str(self.root / 'e'),
                                            'SLURM_JOB_ID': '7'}),
            [self.root / 'e'])

    def test_every_spelling_of_the_run_dir_is_guarded(self):
        archive(self.run)
        for argv in ([str(self.run)], ['--run-dir', str(self.run)],
                     [f'--run-dir={self.run}']):
            with self.subTest(argv=argv):
                self.assertEqual(publish_report.guarded(argv), 1)

    def test_a_clean_run_is_not_refused(self):
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        for argv in ([str(self.run)], [f'--run-dir={self.run}']):
            self.assertIsNone(publish_report.guarded(argv))

    def test_the_toolkit_is_given_the_positional_spelling(self):
        self.assertEqual(publish_report.toolkit_argv([f'--run-dir={self.run}']), [str(self.run)])
        self.assertEqual(publish_report.toolkit_argv([str(self.run)]), [str(self.run)])
        # `--evidence` belongs to the shim's guard, not to either toolkit entry point.
        self.assertEqual(publish_report.toolkit_argv(['--evidence', '/tmp/e', str(self.run)]),
                         [str(self.run)])
        self.assertEqual(report_run.toolkit_argv(['--run-dir', str(self.run), '--evidence=/tmp/e']),
                         ['--run-dir', str(self.run)])

    def test_an_archive_outside_the_run_dir_is_found(self):
        # #185 item 2: no CSV was declared, so pinned.sh wrote into its own evidence directory.
        evidence = self.root / 'evidence'
        archive(evidence, name='pinned.failed.abc123')
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        self.assertIsNone(publish_report.guarded([str(self.run)]),
                          'an unrelated evidence directory is not this run\'s')
        with mock.patch.dict(os.environ, {'PINNED_EVIDENCE_DIR': str(evidence)}):
            self.assertEqual(publish_report.guarded([str(self.run)]), 1)
            # An explicit --evidence is the caller's whole answer; the environment is not mixed in.
            self.assertIsNone(publish_report.guarded(
                ['--evidence', str(self.root / 'other'), str(self.run)]))
        self.assertEqual(publish_report.guarded(['--evidence', str(evidence), str(self.run)]), 1)

    def test_a_manifest_cell_blocks_even_when_its_archive_is_gone(self):
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.gone'}])
        self.assertEqual(failed_cells.main(['guard', str(self.run)]), 1)


class AllFailedTest(RunDir):
    def test_a_verification_csv_is_not_a_surviving_cell(self):
        # #185 item 3: the run's only CSV is the verification grid, its one timing cell failed.
        manifest(self.run)
        (self.run / 'verify-gemm-square-4t.csv').write_text('fake,1\n')
        archive(self.run)
        code, err = self.quiet(failed_cells.main, ['all-failed', str(self.run)])
        self.assertEqual(code, 1, err)
        self.assertIn('no cell of', err)

    def test_one_surviving_cell_keeps_the_suite_going(self):
        manifest(self.run, regimes=('gemm-square', 'gemm-tall'))
        (self.run / 'run0-gemm-tall-4t.csv').write_text('fake,1\n')
        archive(self.run)
        self.assertEqual(failed_cells.main(['all-failed', str(self.run)]), 0)

    def test_a_manifest_that_declares_no_cells_falls_back_to_the_archive(self):
        # #234 review: `cell_stems` None is not "nothing failed"; use the archive and .guard test.
        (self.run / 'run.yaml').write_text('{"run_spec": {}, "threads": {}}\n')
        archive(self.run)
        code, err = self.quiet(failed_cells.main, ['all-failed', str(self.run)])
        self.assertEqual(code, 1, err)

    def test_a_cell_less_manifest_with_only_a_guard_is_all_failed(self):
        (self.run / 'run.yaml').write_text('{"run_spec": {}, "threads": {}}\n')
        (self.run / f'{STEM}.guard').write_text('cpu3 busy=0.90\n')
        code, err = self.quiet(failed_cells.main, ['all-failed', str(self.run)])
        self.assertEqual(code, 1, err)

    def test_no_csv_at_all_after_the_guard_gave_up_is_the_all_failed_bound(self):
        # A run stopped at exit 75 before any timing cell has no manifest and no archive, only guards.
        (self.run / 'run0-gemm-square-4t.guard').write_text('cpu3 busy=0.90\n')
        code, err = self.quiet(failed_cells.main, ['all-failed', str(self.run)])
        self.assertEqual(code, 1, err)


class ManifestArchiveTest(RunDir):
    """`_manifest_archive` is the single join; pin its three cases directly (#236 review)."""

    def test_a_relative_archive_is_joined_once_and_an_absolute_one_is_left_alone(self):
        self.assertEqual(failed_cells._manifest_archive(self.run, f'{STEM}.failed'),
                         str(self.run / f'{STEM}.failed'))
        absolute = self.root / 'elsewhere' / 'x.failed'
        self.assertEqual(failed_cells._manifest_archive(self.run, str(absolute)), str(absolute))
        for absent in ('', None):
            self.assertEqual(failed_cells._manifest_archive(self.run, absent), '')


class MalformedManifestTest(RunDir):
    def test_a_malformed_manifest_cell_is_flagged_not_dropped(self):
        # #234 review: a non-dict entry or one with no cell used to be skipped, un-flagging the
        # cell it was about. It is now a failed entry of its own and the guard refuses the run.
        (self.run / 'run.yaml').write_text(json.dumps({
            'run_spec': {'aa': 1, 'populations': [{'regime': 'gemm-square'}]},
            'threads': {'counts': [4]},
            'failed_cells': [{'status': 137}, 'not-a-dict']}))
        code, err = self.quiet(failed_cells.main, ['guard', str(self.run)])
        self.assertEqual(code, 1, err)
        self.assertIn('evidence no evidence named', err)
        text = failed_cells.section(self.run)
        self.assertIn('manifest-entry-1', text)
        self.assertIn('manifest-entry-2', text)
        self.assertIn('status malformed', text)
        self.assertIn('evidence no evidence named', text)

    def test_clear_of_a_malformed_entry_says_re_record(self):
        # #238 review: a malformed entry has no CSV to re-run; the refusal must say so.
        manifest(self.run, failed=[{'status': 137}])
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 'not a re-run')
        self.assertIn('Re-record', str(raised.exception))
        self.assertNotIn('Re-run it first', str(raised.exception))


class ClearTest(RunDir):
    def test_clear_refuses_a_cell_that_was_not_rerun(self):
        # A clear must not hide a failure: without the re-run's CSV there is nothing to publish.
        archive(self.run)
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 'flaky node')
        self.assertIn('has not been re-run', str(raised.exception))
        self.assertTrue(any(self.run.glob('*.failed.*')), 'the archive must stay')

    def test_a_manifest_cannot_mark_itself_external_to_skip_the_csv_guard(self):
        # #238 review: `external` is the scan's note about where an archive was found, not a
        # manifest field. A manifest copy that writes it must still be refused for its missing CSV.
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'external': True}])
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 'not re-run')
        self.assertIn('has not been re-run', str(raised.exception))

    def test_clear_keeps_the_archive_and_unblocks_publication(self):
        archive(self.run)
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.abc123'}])
        (self.run / f'{STEM}.csv').write_text('fake,1\n')          # the re-run's numbers
        entries = failed_cells.clear(self.run, 'node had a foreign job', now='2026-12-11T00:00:00Z')
        self.assertEqual([e['cell'] for e in entries], [STEM])
        self.assertTrue((self.run / f'{STEM}.csv.cleared.abc123').is_dir(), 'kept as evidence')
        self.assertFalse(any(self.run.glob('*.failed.*')))
        doc = json.loads((self.run / 'cleared-cells.json').read_text())
        self.assertEqual(doc['cleared'][0]['reason'], 'node had a foreign job')
        self.assertEqual(doc['cleared'][0]['cleared_at'], '2026-12-11T00:00:00Z')
        self.assertEqual(failed_cells.main(['guard', str(self.run)]), 0)
        self.assertEqual(failed_cells.main(['all-failed', str(self.run)]), 0)
        # A second clear has nothing left to clear.
        with self.assertRaises(SystemExit):
            failed_cells.clear(self.run, 'again')

    def test_clear_handles_the_recorders_own_failed_fallback(self):
        # A protocol script that predates the marker leaves `<stem>.failed`, not `.failed.XXXXXX`.
        archive(self.run, name=f'{STEM}.failed')
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.failed'}])
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        failed_cells.clear(self.run, 're-ran after the node was cleared', now='2026-12-11T00:00:00Z')
        self.assertTrue((self.run / f'{STEM}.cleared').is_dir())
        self.assertFalse((self.run / f'{STEM}.failed').exists())
        self.assertEqual(failed_cells.main(['guard', str(self.run)]), 0)

    def test_clear_needs_a_reason_and_names_the_cell_it_does_not_know(self):
        archive(self.run)
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        with self.assertRaises(SystemExit):
            failed_cells.clear(self.run, '   ')
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 're-ran', cells=['run0-other-8t'])
        self.assertIn('no failed cell', str(raised.exception))

    def test_clear_fails_loudly_when_the_archive_is_not_there(self):
        # The default stays the refusal; --archive-missing is the explicit route past it (#237).
        # The docs promise the archive is renamed and kept, so a record whose archive is gone is an
        # error, not a silent no-op that writes a path nobody can follow (#163 review).
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.gone'}])
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 're-ran')
        self.assertIn('archive', str(raised.exception))
        self.assertIn(str(self.run / f'{STEM}.csv.failed.gone'), str(raised.exception),
                      'the manifest path is joined to the run directory exactly once')
        self.assertIn('--evidence', str(raised.exception), 'name the remedy')
        self.assertIn('re-record', str(raised.exception), 'name the remedy')
        self.assertFalse((self.run / 'cleared-cells.json').exists(), 'nothing may be recorded')

    def test_clear_takes_an_evidence_archive_when_it_is_named(self):
        # #234 review: pinned.sh's no-CSV archive is `<evidence>/pinned.failed.*`; it has no
        # run-dir CSV, so explicit --cell and --evidence are the only way through. The archive is
        # kept.
        evidence = self.root / 'evidence'
        archive(evidence, name='pinned.failed.abc123')
        entries = failed_cells.clear(self.run, 'the probe failed on another node',
                                     cells=['pinned'], evidence=[evidence],
                                     now='2026-12-11T00:00:00Z')
        self.assertEqual([e['cell'] for e in entries], ['pinned'])
        self.assertTrue((evidence / 'pinned.cleared.abc123').is_dir())
        self.assertFalse(any(evidence.glob('*.failed.*')))
        recorded = Path(json.loads(
            (self.run / 'cleared-cells.json').read_text())['cleared'][0]['archive'])
        self.assertTrue(recorded.is_absolute(), 'the record is stable, not CWD-relative')
        self.assertEqual(recorded.resolve(), (evidence / 'pinned.cleared.abc123').resolve())

    def test_an_unnamed_evidence_archive_cannot_be_cleared(self):
        evidence = self.root / 'evidence'
        archive(evidence, name='pinned.failed.abc123')
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 'no cell named', evidence=[evidence])
        self.assertIn('--cell pinned', str(raised.exception))
        self.assertTrue((evidence / 'pinned.failed.abc123').is_dir())

    def test_the_environment_fallback_alone_cannot_clear_an_evidence_archive(self):
        # #238 review: `--cell` alone used to exempt any external archive found through the
        # `${TMPDIR:-/tmp}` fallback, so an unrelated run's archive could be renamed and the guard
        # pass. The explicit `--evidence` directory has to be named too.
        evidence = self.root / 'evidence'
        archive(evidence, name='pinned.failed.abc123')
        manifest(self.run, failed=[{'cell': 'pinned', 'status': 137}])
        with mock.patch.dict(os.environ, {'TMPDIR': str(evidence)}):
            with self.assertRaises(SystemExit) as raised:
                failed_cells.clear(self.run, 'not this run', cells=['pinned'])
        self.assertIn('--evidence', str(raised.exception))
        self.assertTrue((evidence / 'pinned.failed.abc123').is_dir())
        self.assertFalse((self.run / 'cleared-cells.json').exists(),
                         'nothing may be recorded')

    def test_a_cleared_collision_on_the_second_cell_renames_nothing(self):
        # #236 review: the `.cleared.` collision check moved into the pre-flight pass, so the
        # whole clear is refused before the first archive is renamed.
        archive(self.run, stem='cell1')
        archive(self.run, stem='cell2')
        (self.run / 'cell1.csv').write_text('fake,1\n')
        (self.run / 'cell2.csv').write_text('fake,1\n')
        (self.run / 'cell2.csv.cleared.abc123').mkdir()
        with self.assertRaises(SystemExit) as raised:
            failed_cells.clear(self.run, 're-ran both')
        self.assertIn('already exists', str(raised.exception))
        self.assertTrue((self.run / 'cell1.csv.failed.abc123').is_dir())
        self.assertTrue((self.run / 'cell2.csv.failed.abc123').is_dir())
        self.assertFalse((self.run / 'cleared-cells.json').exists())

    def _present_and_gone(self):
        """One archive that is there and one manifest cell whose archive is gone, both re-run."""
        kept = archive(self.run)
        manifest(self.run, failed=[
            {'cell': STEM, 'status': 137, 'kind': 'signal',
             'archive': f'{STEM}.csv.failed.abc123'},
            {'cell': OTHER, 'status': 137, 'kind': 'signal',
             'archive': f'{OTHER}.csv.failed.gone'}])
        for stem in (STEM, OTHER):
            (self.run / f'{stem}.csv').write_text('fake,1\n')
        return kept

    def test_the_refusal_is_what_a_shell_gets_and_renames_nothing(self):
        # The review of #236 asked for the refusal driven through main(): exit status and stderr.
        kept = self._present_and_gone()
        code, err = self.shell(['clear', str(self.run), '--reason', 'node had a foreign job'])
        self.assertNotEqual(code, 0, err)
        self.assertIn('nothing was cleared', err)
        self.assertIn('--archive-missing', err)
        self.assertTrue(kept.is_dir(), 'the present archive is not renamed when the clear refuses')
        self.assertFalse(any(self.run.glob('*.cleared.*')))
        self.assertFalse((self.run / 'cleared-cells.json').exists(), 'no record is written')

    def test_archive_missing_records_the_loss_and_unblocks_publication(self):
        kept = self._present_and_gone()
        code, out = self.capture(
            failed_cells.main,
            ['clear', str(self.run), '--reason', 'node had a foreign job', '--archive-missing'])
        self.assertEqual(code, 0, out)
        cleared = self.run / f'{STEM}.csv.cleared.abc123'
        self.assertTrue(cleared.is_dir(), 'the present archive')
        self.assertFalse(kept.exists())
        self.assertIn(f'cleared {OTHER}: evidence missing', out)
        doc = json.loads((self.run / 'cleared-cells.json').read_text())
        by_cell = {e['cell']: e for e in doc['cleared']}
        self.assertEqual(by_cell[STEM]['archive'], str(cleared))
        self.assertNotIn('archive_missing', by_cell[STEM])
        self.assertIsNone(by_cell[OTHER]['archive'])
        self.assertIs(by_cell[OTHER]['archive_missing'], True)
        self.assertEqual(by_cell[OTHER]['reason'], 'node had a foreign job')
        self.assertTrue(by_cell[OTHER]['cleared_at'])
        # The section names the lost evidence instead of a path that is not there (#237).
        text = failed_cells.section(self.run)
        self.assertIn('evidence missing (cleared with --archive-missing)', text)
        self.assertIn('re-run cleared at', text)
        self.assertNotIn(f'{OTHER}.csv.failed.gone', text)
        self.assertEqual(failed_cells.main(['guard', str(self.run)]), 0)

    def test_a_collision_on_the_second_record_renames_nothing(self):
        first = archive(self.run)
        second = archive(self.run, stem=OTHER)
        manifest(self.run, failed=[
            {'cell': STEM, 'status': 137, 'kind': 'signal',
             'archive': f'{STEM}.csv.failed.abc123'},
            {'cell': OTHER, 'status': 137, 'kind': 'signal',
             'archive': f'{OTHER}.csv.failed.abc123'}])
        for stem in (STEM, OTHER):
            (self.run / f'{stem}.csv').write_text('fake,1\n')
        collision = self.run / f'{OTHER}.csv.cleared.abc123'
        collision.mkdir()
        code, err = self.shell(['clear', str(self.run), '--reason', 'node had a foreign job'])
        self.assertNotEqual(code, 0)
        self.assertIn('already exists', err)
        self.assertTrue(first.is_dir())
        self.assertTrue(second.is_dir())
        self.assertFalse((self.run / f'{STEM}.csv.cleared.abc123').exists(),
                         'the first record is not renamed before the second refusal')
        self.assertFalse((self.run / 'cleared-cells.json').exists())


class SubcommandTest(RunDir):
    """`list` and `clear` through `main()`, which is how the shell and the shims call them."""

    def test_list_names_the_cell_and_its_archive(self):
        kept = archive(self.run)
        code, out = self.capture(failed_cells.main, ['list', str(self.run)])
        self.assertEqual(code, 0)
        self.assertIn(f'- `{STEM}`:', out, 'the cell is spelled as the manifest spells it')
        self.assertIn(str(kept), out)

    def test_clear_renames_the_archive_and_keeps_it(self):
        # Also passes pre-fix for an absolute run dir (`run_dir / abs == abs`): this is `main()`
        # coverage, not the discriminating test - `RelativeRunDirTest` is.
        archive(self.run)
        manifest(self.run, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.abc123'}])
        (self.run / f'{STEM}.csv').write_text('fake,1\n')
        code, out = self.capture(failed_cells.main,
                                 ['clear', str(self.run), '--reason', 'node had a foreign job'])
        self.assertEqual(code, 0, out)
        self.assertIn(f'cleared {STEM}: archive kept at', out)
        self.assertTrue((self.run / f'{STEM}.csv.cleared.abc123').is_dir())
        self.assertFalse(any(self.run.glob('*.failed.*')))
        self.assertEqual(failed_cells.main(['guard', str(self.run)]), 0)


class RelativeRunDirTest(RunDir):
    """The run directory spelled as a shell spells it, relative to the CWD (#163 review)."""

    def setUp(self):
        super().setUp()
        cwd = os.getcwd()
        self.addCleanup(os.chdir, cwd)
        self.run = self.root / 'rel-run'
        self.run.mkdir()
        os.chdir(self.root)
        self.rel = Path('rel-run')

    def test_list_names_a_relative_run_dirs_cell(self):
        kept = archive(self.rel)
        code, out = self.capture(failed_cells.main, ['list', str(self.rel)])
        self.assertEqual(code, 0)
        self.assertIn(f'- `{STEM}`:', out)
        self.assertIn(str(kept), out)

    def test_a_manifest_only_cell_is_joined_to_the_relative_run_dir_once(self):
        # No archive on disk, so the record comes from the manifest: `rel-run/x`, not `x` and not
        # `rel-run/rel-run/x` (#237, #236 review).
        manifest(self.rel, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.gone'}])
        recs = failed_cells.failed(Path('rel-run'))
        self.assertEqual([r['archive'] for r in recs], [f'rel-run/{STEM}.csv.failed.gone'])

    def test_clear_renames_the_archive_once_and_records_a_path_that_is_there(self):
        # The scan's path is already CWD-relative; joining it to the run directory again produced
        # `rel-run/rel-run/...`, so nothing was renamed and the record named a path that was not
        # there - silently, while the docs promised the archive is kept.
        archive(self.rel)
        manifest(self.rel, failed=[{'cell': STEM, 'status': 137, 'kind': 'signal',
                                    'archive': f'{STEM}.csv.failed.abc123'}])
        (self.rel / f'{STEM}.csv').write_text('fake,1\n')
        code, out = self.capture(failed_cells.main,
                                 ['clear', str(self.rel), '--reason', 'node had a foreign job'])
        self.assertEqual(code, 0, out)
        self.assertTrue((self.rel / f'{STEM}.csv.cleared.abc123').is_dir(), 'renamed, once')
        self.assertFalse(any(self.rel.glob('*.failed.*')))
        self.assertIn(f'archive kept at {(self.rel / f"{STEM}.csv.cleared.abc123").resolve()}', out)
        doc = json.loads((self.rel / 'cleared-cells.json').read_text())
        self.assertEqual([e['cell'] for e in doc['cleared']], [STEM])
        recorded = Path(doc['cleared'][0]['archive'])
        self.assertTrue(recorded.is_absolute(), 'the record does not depend on the CWD it was made in')
        self.assertTrue(recorded.exists(), f'{recorded} is a path that is not there (doubled join?)')
        self.assertEqual(recorded.resolve(),
                         (self.run / f'{STEM}.csv.cleared.abc123').resolve())
        self.assertEqual(failed_cells.main(['guard', str(self.rel)]), 0)


class ManifestArchiveTest(unittest.TestCase):
    """The one join of a manifest's archive to the run directory (#237, #236 review)."""

    def test_relative_absolute_and_unnamed(self):
        self.assertEqual(failed_cells._manifest_archive(Path('rel-run'), 'x.csv.failed.abc'),
                         'rel-run/x.csv.failed.abc')
        self.assertEqual(failed_cells._manifest_archive(Path('/tmp/run'), 'x.csv.failed.abc'),
                         '/tmp/run/x.csv.failed.abc')
        self.assertEqual(failed_cells._manifest_archive(Path('/tmp/run'), '/abs/x.failed'),
                         '/abs/x.failed')
        for empty in ('', None):
            with self.subTest(archive=empty):
                self.assertEqual(failed_cells._manifest_archive(Path('/tmp/run'), empty), '')


class ReportSectionTest(RunDir):
    def test_the_shim_names_failed_cells_for_both_run_dir_spellings(self):
        archive(self.run)
        for argv in (['--run-dir', str(self.run)], [f'--run-dir={self.run}']):
            with self.subTest(argv=argv):
                text = report_run.failed_sections(argv)
                self.assertIn('## Failed cells', text)
                self.assertIn(STEM, text)

    def test_the_section_carries_the_archive_and_how_it_ended(self):
        kept = archive(self.run)
        text = failed_cells.section(self.run)
        self.assertIn('status 137 (signal, KILL)', text)
        self.assertIn(str(kept), text)


if __name__ == '__main__':
    unittest.main()
