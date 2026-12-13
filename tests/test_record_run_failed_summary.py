"""#163: a recording that lost a timing cell ends non-zero and names the cell.

The recorder carries a failed cell instead of dying on it, but the run must not report success:
publication refuses it, and a probe (`--no-publish`) never reaches publication, so the shim reads
the manifest back. These tests use a fixed data tree; nothing is recorded or measured.
"""
import os
import pathlib
import sys
import tempfile
import time
import types
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import record_run  # noqa: E402


class FailedCellSummaryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='recorded runs ')
        self.addCleanup(tmp.cleanup)
        self.data = pathlib.Path(tmp.name)

    def run_dir(self, name='20260101T000000Z', failed=True):
        run = self.data / 'zen2-cpu' / 'gemm' / name
        run.mkdir(parents=True)
        doc = {'suite_id': 'gemm', 'target_profile': 'zen2-cpu',
               'run_spec': {'aa': 1, 'populations': [{'regime': 'gemm-square'}],
                            'engines': ['colmat']},
               'threads': {'counts': [4]}}
        if failed:
            doc['failed_cells'] = [{'cell': 'run0-gemm-square-4t', 'regime': 'gemm-square',
                                    'threads': 4, 'repeat': 0, 'status': 137, 'kind': 'signal',
                                    'signal_name': 'KILL', 'archive': 'run0-gemm-square-4t.failed'}]
        (run / 'run.yaml').write_text(yaml.safe_dump(doc))
        return run

    def test_a_manifest_written_during_the_recording_is_found(self):
        started = time.time()
        run = self.run_dir()
        [found] = record_run.failed_cell_summary(self.data, started)
        self.assertEqual(found[0], run)
        self.assertEqual(found[1][0]['cell'], 'run0-gemm-square-4t')

    def test_a_clean_manifest_is_not_reported(self):
        started = time.time()
        self.run_dir(failed=False)
        self.assertEqual(record_run.failed_cell_summary(self.data, started), [])

    def test_a_manifest_from_an_earlier_run_is_not_this_runs(self):
        started = time.time()
        run = self.run_dir()
        old = time.time() - 3600
        os.utime(run / 'run.yaml', (old, old))
        self.assertEqual(record_run.failed_cell_summary(self.data, started), [])

    def test_a_manifest_written_just_before_the_recording_is_not_this_runs(self):
        # The old `- 2` s slack claimed an immediately preceding run and exited 1 for a clean run.
        # Flooring `since` keeps that discrimination: a whole second earlier is still earlier.
        started = 1000.5
        run = self.run_dir()
        os.utime(run / 'run.yaml', (started - 1, started - 1))
        self.assertEqual(record_run.failed_cell_summary(self.data, started), [])

    def test_a_manifest_written_in_the_recordings_own_second_is_found(self):
        # A file's mtime can have whole-second granularity, so a manifest written just after
        # `started` can read below it. Comparing whole seconds still claims the run's own failed
        # cell; the exact comparison dropped it and returned 0 (#163).
        started = 1000.5
        run = self.run_dir()
        os.utime(run / 'run.yaml', (int(started), int(started)))
        [found] = record_run.failed_cell_summary(self.data, started)
        self.assertEqual(found[0], run)
        self.assertEqual(found[1][0]['cell'], 'run0-gemm-square-4t')


class _FakeDescriptor(dict):
    """A toolkit descriptor: mapping access for `timing`, attributes for the rest."""

    def __init__(self, root):
        super().__init__()
        self.timing_baseline = {}
        self.profiles = lambda: []
        self.suites_dir = root
        self.data_dir = root

    def canonical_suite(self, suite):
        return suite


class MainTest(unittest.TestCase):
    """`record_run.main`'s own non-zero return, and that it reads `descriptor.current().data_dir`."""

    BOUNDARY = 1000.5

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='record main ')
        self.addCleanup(tmp.cleanup)
        self.data = pathlib.Path(tmp.name)
        # A dict so `timing_defaults()` can call `desc.get("timing")`, with the attributes the
        # toolkit descriptor exposes; no timing is frozen, so the default budget is used.
        fake = _FakeDescriptor(self.data)
        self.fake = fake

    def run_dir(self, failed=True):
        run = self.data / 'zen2-cpu' / 'gemm' / '20260101T000000Z'
        run.mkdir(parents=True, exist_ok=True)
        doc = {'suite_id': 'gemm', 'target_profile': 'zen2-cpu'}
        if failed:
            doc['failed_cells'] = [{'cell': 'run0-gemm-square-4t', 'status': 137}]
        (run / 'run.yaml').write_text(yaml.safe_dump(doc))
        return run

    def main(self, failed):
        def record(*args, **kwargs):
            run = self.run_dir(failed)    # written after `main` took its `started` boundary
            # Its whole-second mtime reads just below that boundary; `main` must still see the
            # run's own failed cell (#163).
            os.utime(run / 'run.yaml', (int(self.BOUNDARY), int(self.BOUNDARY)))
            return 0
        with mock.patch.object(record_run.descriptor, 'set_root', return_value=self.fake), \
                mock.patch.object(record_run.descriptor, 'current', return_value=self.fake), \
                mock.patch.object(record_run, 'record_run_main', side_effect=record), \
                mock.patch.object(record_run, 'time',
                                  types.SimpleNamespace(time=lambda: self.BOUNDARY)), \
                mock.patch.object(record_run, 'apply_boost_judgement') as boost:
            code = record_run.main([], root=self.data)
        boost.assert_called_once()
        return code

    def test_main_returns_non_zero_when_the_run_lost_a_cell(self):
        self.assertEqual(self.main(failed=True), 1)

    def test_main_returns_the_toolkits_zero_for_a_clean_run(self):
        self.assertEqual(self.main(failed=False), 0)


if __name__ == '__main__':
    unittest.main()
