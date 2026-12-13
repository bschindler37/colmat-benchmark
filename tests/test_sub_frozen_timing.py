"""A sub-frozen timing budget is recorded on purpose or not at all (#151).

The campaign froze `--prime-ms 250 --reps 5` for the v2 timing policy (docs/protocol-v2-baseline.md)
because too little priming reads a few percent fast -- the size of the ratios a page calls faster or
slower. Runs recorded below it were published anyway (the 2026-11-22 ohtaka-fat pages: 100 ms, 3
reps, `median of 3 reps, priming 100 ms` in the header and "not comparable" in the index), so the
recorder refuses the budget unless the operator says `--allow-sub-frozen`, and the index calls such
a row `sub-frozen` rather than leaving it to a sentence.
"""
import io
import pathlib
import sys
import unittest
from contextlib import redirect_stderr
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import gen_index  # noqa: E402
import record_run  # noqa: E402
from campaign_toolkit import descriptor  # noqa: E402
from campaign_toolkit.campaign import below_timing_baseline, load  # noqa: E402

BASELINE = {'prime_ms': 250, 'reps': 5, 'min_verdict_ratio': 1.10}


class SubFrozenRefusalTest(unittest.TestCase):
    """The recorder's half: the budget it would record, judged before anything is written."""

    def test_too_little_priming_is_refused_naming_both_numbers(self):
        with self.assertRaises(SystemExit) as caught:
            record_run.frozen_gate(['--prime-ms', '100'], baseline=BASELINE)
        message = str(caught.exception.code)
        self.assertIn('--prime-ms 100 < 250', message)
        self.assertIn('--allow-sub-frozen', message)
        self.assertIn('priming', message)
        self.assertIn('Nothing was written', message)

    def test_too_few_reps_is_refused_naming_both_numbers(self):
        with self.assertRaises(SystemExit) as caught:
            record_run.frozen_gate(['--reps', '3'], baseline=BASELINE)
        message = str(caught.exception.code)
        self.assertIn('--reps 3 < 5', message)
        self.assertIn('--allow-sub-frozen', message)
        self.assertIn('sub-frozen', message)

    def test_both_at_once_are_named_in_one_refusal(self):
        with self.assertRaises(SystemExit) as caught:
            record_run.frozen_gate(['--reps', '3', '--prime-ms', '100'], baseline=BASELINE)
        message = str(caught.exception.code)
        self.assertIn('--reps 3 < 5', message)
        self.assertIn('--prime-ms 100 < 250', message)

    def test_the_frozen_settings_and_more_are_accepted(self):
        self.assertEqual(record_run.frozen_gate(['--reps', '5', '--prime-ms', '250'],
                                                baseline=BASELINE),
                         ['--reps', '5', '--prime-ms', '250'])
        self.assertEqual(record_run.frozen_gate(['--prime-ms', '1000'], baseline=BASELINE),
                         ['--prime-ms', '1000'])

    def test_an_omitted_flag_is_judged_on_the_value_the_run_would_use(self):
        # Neither flag given: the recorder's own defaults (5 reps, 500 ms) are above the frozen
        # settings, so this is not a sub-frozen run and nothing is refused.
        self.assertEqual(record_run.frozen_gate([], baseline=BASELINE), [])

    def test_allow_sub_frozen_records_a_warning_and_strips_its_own_flag(self):
        err = io.StringIO()
        with redirect_stderr(err):
            argv = record_run.frozen_gate(['--reps', '3', '--allow-sub-frozen'], baseline=BASELINE)
        # The toolkit would refuse the shim's own flag as unknown, so it never reaches it.
        self.assertEqual(argv, ['--reps', '3'])
        self.assertIn('sub-frozen timing budget recorded on purpose', err.getvalue())
        self.assertIn('--reps 3 < 5', err.getvalue())

    def test_an_equal_sign_is_read_as_the_flag_is(self):
        with self.assertRaises(SystemExit):
            record_run.frozen_gate(['--prime-ms=100'], baseline=BASELINE)

    def test_the_frozen_values_come_from_the_campaign_descriptor(self):
        descriptor.set_root(ROOT)
        frozen = descriptor.current().timing_baseline
        self.assertEqual((frozen['prime_ms'], frozen['reps']), (250, 5))
        with self.assertRaises(SystemExit):
            record_run.frozen_gate(['--reps', '2'])

    def test_omitted_flags_derive_defaults_from_the_descriptor_timing_block(self):
        # If campaign.yaml sets timing.reps or timing.prime_ms below timing.baseline, omitting
        # the CLI flag must be judged on that descriptor default rather than hardcoded (5, 500).
        fake = mock.Mock()
        fake.timing_baseline = BASELINE
        fake.get.side_effect = lambda key, default=None: (
            {'reps': 3, 'prime_ms': 100} if key == 'timing' else default)
        with mock.patch.object(record_run.descriptor, 'current', return_value=fake):
            with self.assertRaises(SystemExit) as caught:
                record_run.frozen_gate([])
        message = str(caught.exception.code)
        self.assertIn('--reps 3 < 5', message)
        self.assertIn('--prime-ms 100 < 250', message)

    def test_partial_baseline_still_checks_other_frozen_knobs(self):
        # A descriptor freezing only prime_ms (not reps) must not return early on reps and skip
        # checking --prime-ms.
        with self.assertRaises(SystemExit) as caught:
            record_run.frozen_gate(['--prime-ms', '100'], baseline={'prime_ms': 250})
        self.assertIn('--prime-ms 100 < 250', str(caught.exception.code))
        with self.assertRaises(SystemExit) as caught:
            record_run.frozen_gate(['--reps', '2'], baseline={'reps': 5})
        self.assertIn('--reps 2 < 5', str(caught.exception.code))
        self.assertEqual(record_run.frozen_gate(['--prime-ms', '250'], baseline={'prime_ms': 250}),
                         ['--prime-ms', '250'])


class SubFrozenIndexStatusTest(unittest.TestCase):
    """The index's half: a sub-frozen page's row says `sub-frozen` (#151)."""

    ROW = ("| `s` | `p` | `mkl` | `a/b` | 0.1.0 | 2026-12-07 | partial | current; "
           "**not comparable with the timing baseline** (2 reps < 5) | [x](x.md) |")
    NOTE = ("A `status` marked **not comparable with the timing baseline** is a page recorded with "
            "less")

    def test_the_toolkits_mark_is_rendered_as_sub_frozen(self):
        text = gen_index.sub_frozen(self.ROW + '\n' + self.NOTE,
                                    [{'below_baseline': ['2 reps < 5']}])
        self.assertIn('current; **sub-frozen** (2 reps < 5)', text)
        self.assertIn('A `status` marked **sub-frozen** is a page recorded with less', text)
        self.assertNotIn('not comparable with the timing baseline', text)

    def test_a_page_at_the_frozen_settings_is_left_alone(self):
        self.assertEqual(gen_index.sub_frozen(self.ROW, [{'below_baseline': []}]), self.ROW)

    def test_an_unmarked_sub_frozen_page_fails_instead_of_printing(self):
        # If the toolkit's wording moves, the mark would silently disappear: the one thing #151 is
        # about. The generator says so instead.
        with self.assertRaises(SystemExit) as caught:
            gen_index.sub_frozen(self.ROW.replace('**not comparable with the timing baseline**',
                                                  'slow'),
                                 [{'below_baseline': ['2 reps < 5']}])
        self.assertIn('scripts/gen_index.py', str(caught.exception.code))

    def test_legend_mark_does_not_mask_a_missing_table_row_mark(self):
        # The legend sentence carries TOOLKIT_MARK too, so counting across the whole document would
        # let one unmarked table row slip past the guard.
        unmarked_row = self.ROW.replace(gen_index.TOOLKIT_MARK, 'slow')
        with self.assertRaises(SystemExit):
            gen_index.sub_frozen(unmarked_row + '\n' + self.NOTE,
                                 [{'below_baseline': ['2 reps < 5']}])
        with self.assertRaises(SystemExit):
            gen_index.sub_frozen('\n'.join([self.ROW, unmarked_row, self.NOTE]),
                                 [{'below_baseline': ['2 reps < 5']},
                                  {'below_baseline': ['100 ms < 250']}])
        # When every below-baseline row is marked, both rows and the legend are renamed.
        renamed = gen_index.sub_frozen('\n'.join([self.ROW, self.ROW, self.NOTE]),
                                       [{'below_baseline': ['2 reps < 5']},
                                        {'below_baseline': ['100 ms < 250']}])
        self.assertEqual(renamed.count('**sub-frozen**'), 3)
        self.assertNotIn(gen_index.TOOLKIT_MARK, renamed)

    def _page(self, name, commit, upstream, below_baseline, timestamp):
        return {
            'suite': 'colmat-kernels', 'profile': 'ohtaka-cpu', 'vendor': 'mkl',
            'required': True, 'commit': commit[:12], 'library_commit': commit,
            'upstream': upstream[:12], 'upstream_commit': upstream, 'upstream_ref': 'faer-v0.24.4',
            'version': '0.34.0', 'upstream_version': '0.24.4', 'date': timestamp[:10],
            'timestamp': timestamp, 'coverage': 'full', 'status': 'current', 'behind': 0,
            'stale_after': 10, 'below_baseline': below_baseline, 'boost_on': False,
            'page': f'result/ohtaka-cpu/colmat-kernels/{name}.md', 'unattributed': False,
            'run_dir': ROOT / 'data/results',
            'sort_key': (timestamp, commit[:12], upstream[:12]),
        }

    def test_history_only_sub_frozen_page_lets_index_render_and_marks_history(self):
        # Re-recording a cell at frozen settings moves its old sub-frozen page into HISTORY.md:
        # INDEX.md legitimately carries no sub-frozen mark and must not fail, while HISTORY.md
        # carries the renamed `**sub-frozen**` mark.
        descriptor.set_root(ROOT)
        pin_lib, pin_up = 'a' * 40, 'b' * 40
        old_lib = 'c' * 40
        declared = [{'suite': 'colmat-kernels', 'profile': 'ohtaka-cpu', 'vendor': 'mkl', 'required': True}]
        references = {'library': pin_lib, 'upstream': pin_up}
        current_ok = self._page('cur', pin_lib, pin_up, [], '2026-12-11T00:00:00Z')
        old_sub = self._page('old', old_lib, pin_up, ['2 reps < 5'], '2026-12-01T00:00:00Z')
        pages = [current_ok, old_sub]

        index_text = gen_index.render(pages, declared, references, '2026-12-11T00:00:00Z', references)
        history_text = gen_index.render_history(pages, declared, references, '2026-12-11T00:00:00Z', references)

        self.assertNotIn('**sub-frozen**', index_text)
        self.assertNotIn(gen_index.TOOLKIT_MARK, index_text)
        self.assertIn('**sub-frozen** (2 reps < 5)', history_text)
        self.assertNotIn(gen_index.TOOLKIT_MARK, history_text)

    def test_current_sub_frozen_page_is_marked_in_index_and_fails_if_mark_missing(self):
        descriptor.set_root(ROOT)
        pin_lib, pin_up = 'a' * 40, 'b' * 40
        old_lib = 'c' * 40
        declared = [{'suite': 'colmat-kernels', 'profile': 'ohtaka-cpu', 'vendor': 'mkl', 'required': True}]
        references = {'library': pin_lib, 'upstream': pin_up}
        current_sub = self._page('cur', pin_lib, pin_up, ['2 reps < 5'], '2026-12-11T00:00:00Z')
        old_ok = self._page('old', old_lib, pin_up, [], '2026-12-01T00:00:00Z')
        pages = [current_sub, old_ok]

        index_text = gen_index.render(pages, declared, references, '2026-12-11T00:00:00Z', references)
        history_text = gen_index.render_history(pages, declared, references, '2026-12-11T00:00:00Z', references)

        self.assertIn('**sub-frozen** (2 reps < 5)', index_text)
        self.assertNotIn(gen_index.TOOLKIT_MARK, index_text)
        self.assertNotIn('**sub-frozen**', history_text)
        # If the toolkit ever dropped/renamed its mark for the current page, INDEX still fails loudly.
        with mock.patch.object(gen_index, '_toolkit_render', return_value='| plain row without mark |'):
            with self.assertRaises(SystemExit):
                gen_index.render(pages, declared, references, '2026-12-11T00:00:00Z', references)

    def test_the_published_index_marks_every_sub_frozen_run_it_lists(self):
        """End to end on the recorded runs: the row of a run below the baseline says `sub-frozen`."""
        descriptor.set_root(ROOT)
        # A page is listed in the index while it is its cell's newest, and in the history before
        # that; both are generated by the same rule, so both must mark it.
        generated = (ROOT / 'result/INDEX.md').read_text() + (ROOT / 'result/HISTORY.md').read_text()
        lines = generated.splitlines()
        below = []
        for manifest in sorted((ROOT / 'data/results').glob('*/*/*/run.yaml')):
            reasons = below_timing_baseline(load(manifest))
            if not reasons:
                continue
            below.append((manifest, reasons))
            page = (manifest.parent / 'report.md')
            self.assertTrue(page.exists(), f'{manifest} is below the baseline but has no page')
            # The timing line of the page names the numbers it was recorded with, always.
            text = page.read_text()
            self.assertRegex(text, r'timing policy: v2, \w+ of \d+ reps, priming \d+ ms')
            timing = yaml.safe_load(manifest.read_text())['timing_policy']
            self.assertIn(f"priming {timing['minimum_untimed_priming_ms']} ms", text)
            self.assertIn(f"{timing['statistic']} of {timing['repetitions']} reps", text)
        if not below:
            self.skipTest('no recorded run is below the frozen settings yet')
        # Every marked row names the numbers it fell short of, and no row is marked the old way.
        marked = [line for line in lines if '**sub-frozen**' in line]
        self.assertTrue(marked, 'the generated index marks no sub-frozen row')
        self.assertNotIn('not comparable with the timing baseline', generated)
        for line in marked:
            if line.startswith('A `status` marked'):
                continue                      # the legend sentence, not a row
            self.assertRegex(line, r'\*\*sub-frozen\*\* \([^)]*(reps|ms <)')
        recorded = {reason for _, reasons in below for reason in reasons}
        self.assertTrue(recorded & {reason for reason in recorded
                                    if any(reason in line for line in marked)},
                        'no sub-frozen row names a number any recorded run fell short of')


if __name__ == '__main__':
    unittest.main()
