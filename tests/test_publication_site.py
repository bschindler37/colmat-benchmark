"""Publication identity checks; no build or measurement is run."""
import contextlib
import html
import io
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import gen_site  # noqa: E402
from campaign_toolkit import pin_recorded, report_run  # noqa: E402
from campaign_toolkit.stack import rev_file_value  # noqa: E402

# The profile the publication at the pin was recorded on: evo2 (SMT off, boost off) since the
# colmat 0.35.0 (7b9ad9af) recording (#218). evo2-zen5-16c keeps its pages at 81560db9, and
# zen5-cpu, ohtaka and keyaki keep their pages at the previous pin, 93da6217, as history.
PUBLISHED = 'evo2-zen5-16c-smt-off'
PREVIOUS_PIN = '93da62172a96260ae3d5ed7481690f440f58d904'
# The arms this publication recorded: both suites on the MKL, OpenBLAS and AOCL arms.
# `benchmarks/campaign.yaml` `figures.runs` declares the same six positions; adding an
# arm here without its run would make this test assert a page that does not exist.
RECORDED = {('colmat-kernels', 'mkl'), ('colmat-kernels', 'openblas'), ('colmat-kernels', 'aocl'),
            ('colmat-kernels-large', 'mkl'), ('colmat-kernels-large', 'openblas'),
            ('colmat-kernels-large', 'aocl')}


def unrecorded_throughput_runs():
    """`run N` labels of the declared throughput runs that have no current page, in order."""
    runs = yaml.safe_load((ROOT / 'benchmarks/campaign.yaml').read_text())['figures']['throughput']['runs']
    return [f'run {i}' for i, r in enumerate(runs) if (r['suite'], r['vendor']) not in RECORDED]


def machine_labels():
    """{profile: hardware label} from the data, as the chart pages read it."""
    order, pages, _ = gen_site.family_matrix.collect()
    return gen_site.machine_names(gen_site.family_matrix.machines(order, pages),
                                 gen_site.family_matrix.unrecorded(order, pages))


def machine_on(profile=PUBLISHED):
    """What a chart page's title prints for the machine: the hardware, the profile id second."""
    return gen_site.machine_on(profile, machine_labels())


def collect():
    gen_site.descriptor.set_root(ROOT)
    return gen_site.gen_index.collect()


def current_pages(profile=PUBLISHED):
    """The current pages (at the pin) of one hardware profile; PUBLISHED is the publication."""
    found = collect()
    current, _ = gen_site.gen_index.split_pages(found['pages'], found['declared'], found['resolved'])
    return [c['page'] for c in current if c['page'] is not None and c['page']['profile'] == profile]


def history_pages(profile):
    """The pages of one profile that sit in the history (not at the pin), newest first."""
    found = collect()
    _, history = gen_site.gen_index.split_pages(found['pages'], found['declared'], found['resolved'])
    return [h for h in history if h['profile'] == profile]


def current_run_dir(suite, vendor):
    """The run directory behind the current (suite, vendor) page, or None."""
    found = collect()
    current, _ = gen_site.gen_index.split_pages(found['pages'], found['declared'], found['resolved'])
    for cell in current:
        if cell['suite'] == suite and cell['vendor'] == vendor and cell['page'] is not None:
            return pathlib.Path(cell['page']['run_dir'])
    return None


class PublicationSiteTest(unittest.TestCase):
    def test_the_pin_is_the_revision_every_current_page_records(self):
        pin = rev_file_value((ROOT / gen_site.PIN).read_text())
        pages = current_pages()
        self.assertEqual({(p['suite'], p['vendor']) for p in pages}, RECORDED)
        self.assertEqual({p['library_commit'] for p in pages}, {pin})
        self.assertRegex(pin, r'^[0-9a-f]{40}$')

    def test_both_arms_of_both_suites_are_the_current_cells(self):
        for page in current_pages():
            self.assertEqual(page['profile'], PUBLISHED)
        self.assertEqual(len({p['upstream_commit'] for p in current_pages()}), 1)

    def test_keyaki_pages_are_their_own_profiles_and_the_64t_one_carries_its_caveat(self):
        # keyaki was measured at the previous pin and is dropped from the campaign (#129): its pages
        # are history now, never current at a pin they were not measured at, and still filed under
        # their own two profiles. Both profiles are retired (docs/keyaki-retired.md) and their suites
        # removed, so the generator files the pages under the suites' recorded names, as `retired`.
        for profile, suite in (('keyaki-64', 'faer-kernels-keyaki'),
                               ('keyaki-64-os-shared', 'faer-kernels-keyaki-os-shared')):
            self.assertEqual(current_pages(profile), [])
            pages = [p for p in history_pages(profile) if p['library_commit'] == PREVIOUS_PIN]
            self.assertEqual({(p['suite'], p['vendor']) for p in pages}, {(suite, 'mkl')})
            self.assertEqual({p['status'] for p in pages}, {'retired'})
        # the 64T cell is os-shared and says so on its page, where a reader of the table sees it
        newest = [p for p in history_pages('keyaki-64-os-shared') if p['library_commit'] == PREVIOUS_PIN][0]
        shared = pathlib.Path(newest['run_dir']) / 'report.md'
        self.assertIn('OS-SHARED, NOT COMPARABLE WITH THE 60T ROW', shared.read_text())

    def test_guard_passes_at_the_pin_and_fails_at_the_unrecorded_release(self):
        found = collect()
        self.assertEqual(pin_recorded.campaign_problems(found), [])
        unrecorded = '0' * 40
        moved = dict(found, resolved=dict(found['resolved'], library=unrecorded),
                     references=dict(found['references'], library=unrecorded))
        problems = pin_recorded.campaign_problems(moved)
        self.assertEqual(len(problems), 1)
        self.assertIn(f'pins/colmat.rev = {unrecorded}', problems[0])
        self.assertIn('no current recording', problems[0])
        # The site refuses to publish in that state rather than saying nothing was recorded.
        with mock.patch.object(gen_site.gen_index, 'collect', return_value=moved), \
             contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(gen_site.main([]), 1)
        self.assertIn('the site is not written', err.getvalue())

    def test_comparison_filename_is_the_measured_commit(self):
        commit = 'a' * 40
        arms = {v: pathlib.Path('/unused') / v for v in ('mkl', 'openblas')}
        with mock.patch.object(gen_site, 'current_arms', return_value=(arms, None)), \
             mock.patch.object(gen_site, 'load', return_value={'library': {'commit': commit}}), \
             mock.patch.object(gen_site.gen_comparison, 'main') as comparison:
            out, refusal = gen_site.write_comparison()
        self.assertIsNone(refusal)
        self.assertEqual(out.name, commit[:12] + '-comparison.html')
        args = comparison.call_args.args[0]
        self.assertEqual(args[args.index('--out') + 1], str(out))

    def test_a_refused_pairing_withholds_the_view_instead_of_the_site(self):
        # The pairing guard is the authority on whether two arms are one session. Its refusal must
        # not abort the landing page: the pages that stand on their own are still published, and the
        # page says the joined view is withheld, naming what the guard objected to.
        commit = 'a' * 40
        arms = {v: pathlib.Path('/unused') / v for v in ('mkl', 'openblas')}
        refusal = 'ERROR: the mkl arm and the openblas arm ... harness.commit: mkl a vs openblas b'
        with mock.patch.object(gen_site, 'current_arms', return_value=(arms, None)), \
             mock.patch.object(gen_site, 'load', return_value={'library': {'commit': commit}}), \
             mock.patch.object(gen_site.gen_comparison, 'main',
                               side_effect=gen_site.gen_comparison.PairingRefused(refusal)):
            out, reported = gen_site.write_comparison()
        self.assertIsNone(out)
        self.assertEqual(reported, refusal)

    def test_each_profile_with_two_arms_gets_its_own_joined_view(self):
        # #114: the joined view is per profile, filed under the machine whose runs were joined, and
        # a profile with one arm has nothing to join instead of borrowing another's.
        runs = pathlib.Path('/runs')
        groups = {(profile, gen_site.SUITE): {v: runs / profile / v
                                              for v in ('mkl', 'openblas')}
                  for profile in ('host-a', 'host-b')}
        groups[('host-c', gen_site.SUITE)] = {'mkl': runs / 'host-c' / 'mkl'}
        with mock.patch.object(gen_site.gen_comparison, 'main') as comparison, \
             mock.patch.object(gen_site, 'load', return_value={'library': {'commit': 'a' * 40}}), \
             mock.patch.object(gen_site, 'control_arm', return_value=None):
            written = gen_site.write_comparisons(groups, history=[])
        self.assertEqual(list(written), ['host-a', 'host-b'])
        self.assertEqual(comparison.call_count, 2)
        for profile, (page, refusal) in written.items():
            self.assertIsNone(refusal)
            self.assertEqual(page.relative_to(ROOT / 'result').parts[:2], (profile, gen_site.SUITE))
            self.assertEqual(page.name, 'a' * 12 + '-comparison.html')

    def test_the_control_arm_is_another_revision_of_the_same_machine(self):
        # The control is the machine's own newest MKL arm of *another* revision. The index keeps a
        # revision as `commit` (12 characters, for display) and `library_commit` (the manifest's
        # full sha, gen_index._row), while the caller passes the full sha from run.yaml -- so
        # comparing the two fields directly excluded nothing and a second page at the pin (a
        # re-run, which the campaign rejects) would be joined as "the unchanged row".
        pin = '81560db94498478e8dd65153739e208391e434b6'
        older = '93da62172a96260ae3d5ed7481690f440f58d904'

        def row(profile, suite, vendor, commit, run_dir):
            return dict(profile=profile, suite=suite, vendor=vendor, commit=commit[:12],
                        library_commit=commit, run_dir=run_dir)

        history = [
            row(PUBLISHED, gen_site.SUITE, 'mkl', pin, '/at/the/pin'),      # a re-run: not a control
            row(PUBLISHED, gen_site.SUITE + '-large', 'mkl', older, '/other/suite'),
            row('some-other-machine', gen_site.SUITE, 'mkl', older, '/other/machine'),
            row(PUBLISHED, gen_site.SUITE, 'openblas', older, '/an/openblas/arm'),
            row(PUBLISHED, gen_site.SUITE, 'mkl', older, '/the/control'),
        ]
        self.assertEqual(gen_site.control_arm(PUBLISHED, gen_site.SUITE, pin, history),
                         '/the/control')
        # Nothing but pages at the pin: no control rather than a re-run.
        self.assertIsNone(gen_site.control_arm(PUBLISHED, gen_site.SUITE, pin, history[:1]))
        # A row that records only the 12-character `commit` is excluded the same way.
        truncated = [dict(history[0], library_commit=None)]
        self.assertIsNone(gen_site.control_arm(PUBLISHED, gen_site.SUITE, pin, truncated))
        # Either side may be the short form: a 12-character revision still matches its page.
        self.assertEqual(gen_site.control_arm(PUBLISHED, gen_site.SUITE, pin[:12], history),
                         '/the/control')

    def test_a_broken_run_still_fails_the_site(self):
        # Only the pairing guard's refusal is published around. A run whose files are missing publishes
        # a page with no numbers in it, so that exit has to abort the deploy instead of being framed as
        # "these arms are not one session".
        arms = {v: pathlib.Path('/unused') / v for v in ('mkl', 'openblas')}
        broken = 'ERROR: the run at /x names no result files in run.yaml'
        with mock.patch.object(gen_site, 'current_arms', return_value=(arms, None)), \
             mock.patch.object(gen_site, 'load', return_value={'library': {'commit': 'a' * 40}}), \
             mock.patch.object(gen_site.gen_comparison, 'main', side_effect=SystemExit(broken)):
            with self.assertRaises(SystemExit) as stopped:
                gen_site.write_comparison()
        self.assertEqual(str(stopped.exception), broken)

    def test_site_shows_the_recordings_as_current_with_the_release_caveat(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gen_site.main([]), 0)
        index = (ROOT / 'result/index.html').read_text()
        # The site names the project it benchmarks (colmat), not the upstream library it measures
        # against, on the landing page's title and heading and in every page's title prefix.
        self.assertIn('<title>colmat benchmark</title>', index)
        self.assertIn('<h1>colmat benchmark</h1>', index)
        # Each recorded machine has a folded provenance section with its run pages; the zen2
        # profiles were never recorded and share one line instead of a section each (#116).
        revision = rev_file_value((ROOT / gen_site.PIN).read_text())
        published = index.split(f'<details class="machine" id="runs-{PUBLISHED}">', 1)[1] \
            .split('<details class="machine"', 1)[0]
        self.assertIn(f'<code>{revision[:12]}</code>', published)
        # zen5-cpu keeps its own section with the pin it was measured at
        zen5 = index.split('<details class="machine" id="runs-zen5-cpu">', 1)[1].split('<details class="machine"', 1)[0]
        self.assertIn(f'<code>{PREVIOUS_PIN[:12]}</code>', zen5)
        line = index.split('Not recorded yet:', 1)[1].split('</p>', 1)[0]
        self.assertIn('<code>zen2-cpu</code>', line)
        self.assertIn('<code>zen2-64-smt-off</code>', line)
        self.assertNotIn('id="runs-zen2-cpu"', index)
        # The publication's section states the suite's own limitation and the provenance of its runs,
        # folded and named for its profile rather than as a site-wide block.
        self.assertIn(html.escape(gen_site.limitation_text()), published)
        self.assertIn(f'<summary>Current {PUBLISHED} recordings: scope and provenance</summary>', published)
        # #248: the pinned commit 7b9ad9af carries release tag v0.35.0, so provenance names the tag
        # rather than claiming "No tag names this revision"; untagged older pins still say untagged.
        self.assertIn('Tag <code>v0.35.0</code> names this revision.', published)
        self.assertNotIn('No tag names this revision', published)
        self.assertIn('No tag names this revision.', zen5)
        # Provenance reports the recorded small-suite thread budgets (1/4/8/16T) and discloses that
        # observer unavailability applied to 1T-8T as well (recorder sharing a measured core).
        self.assertIn('at 1/4/8/16T', published)
        self.assertIn('at 1T&ndash;8T the observer is also unavailable for the whole invocation, '
                      'so the recorder shared a measured core (weaker guard evidence)', published)
        # Historical evo2 manifests predate threads.frequency and state "not recorded" out loud,
        # once per group of arms that share the record (the arms are separate runs).
        self.assertIn('frequency evidence (mkl, aocl, openblas arms): <strong>not recorded</strong>',
                      published)
        self.assertNotIn('joined comparison', zen5)
        self.assertNotIn('<h2>Current', index)
        pages = {(p['suite'], p['vendor']): p for p in current_pages()}
        for suite, vendor in RECORDED:
            # The page file stays where it was recorded (a run recorded before #113 sits under
            # `faer-kernels*`); the link text names the suite by its current id.
            link = pathlib.PurePosixPath(pages[(suite, vendor)]['page']).relative_to('result').with_suffix('.html')
            self.assertEqual(link.name, f'{revision[:12]}-0539947ffb75-{vendor}-timing-v2.html')
            self.assertIn(f'href="{link}"', index)
            # titled by suite and vendor, not by the file name
            label = gen_site.family_matrix.VENDOR_LABELS[vendor]
            self.assertIn(f'href="{link}">{suite} &middot; {label}</a>', published)
            self.assertNotIn(f'>{link.with_suffix(".md").name}<', index)
            self.assertTrue((ROOT / 'result' / link).is_file(), link)
        # The two daily arms of this recording were recorded either side of a data commit: their
        # harness commits differ, the paths the harness is built from do not, so the join is accepted
        # (#82) and the page links the table instead of a refusal.
        comparison = f'{PUBLISHED}/{gen_site.SUITE}/{revision[:12]}-comparison.html'
        self.assertNotIn('The four-way view is withheld', index)
        self.assertIn(f'href="{comparison}"', index)
        joined = (ROOT / 'result' / comparison).read_text()
        for column in ('colmat MKL (ms)', 'colmat OpenBLAS (ms)', 'MKL (ms)', 'OpenBLAS (ms)'):
            self.assertIn(f'<th>{column}</th>', joined)
        self.assertIn('<tr><td class="k">', joined)
        self.assertIn('at 1T&ndash;8T the observer is unavailable for the whole invocation, '
                      'so the recorder shared a measured core (weaker guard evidence)', joined)
        self.assertIn('CPU frequency evidence (mkl, openblas, aocl arms): <strong>not recorded</strong>',
                      joined)
        images = re.findall(r'<img src="([^"]+)"', index)
        self.assertTrue(images)
        for image in images:
            self.assertTrue((ROOT / 'result' / image).is_file(), image)

    def test_both_report_declarations_state_the_measured_revision_and_the_limitation(self):
        # The site repeats these from the declarations instead of restating them, so what is
        # checked is that each declaration states them at all and names the revision it measures.
        pin = rev_file_value((ROOT / gen_site.PIN).read_text())
        for suite in ('colmat-kernels', 'colmat-kernels-large'):
            with self.subTest(suite=suite):
                data = yaml.safe_load((ROOT / 'benchmarks/suites' / (suite + '.yaml')).read_text())
                self.assertIn(pin[:7], data['engines_doc']['colmat']['caveat'])
                self.assertTrue(any(s.startswith(gen_site.LIMITATION_PREFIX)
                                    for s in data['workloads']['known_blind_spots']))
        # One limitation, stated once: the landing page's text is the measured suite's bullet.
        small = yaml.safe_load((ROOT / 'benchmarks/suites/colmat-kernels.yaml').read_text())
        self.assertTrue(any(gen_site.limitation_text() in spot
                            for spot in small['workloads']['known_blind_spots']))

    def test_provenance_states_tag_when_tagged_untagged_when_not_and_silent_without_lookup(self):
        # #248: provenance derives the tag claim from the repository checkout instead of hardcoding
        # "No tag names this revision". Tagged commits state the tag (preferring the tag matching
        # the declared version when a workspace commit carries multiple crate tags), confirmed
        # untagged commits emit the untagged wording, and an unavailable lookup stays silent.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            repo = tmp / 'colmat-repo'
            repo.mkdir()

            def git(*args):
                return subprocess.run(
                    ['git', '-C', str(repo), *args],
                    check=True, capture_output=True, text=True,
                ).stdout.strip()

            git('init', '-q')
            (repo / 'README.md').write_text('v0.35.0\n')
            git('add', 'README.md')
            git('-c', 'user.name=test', '-c', 'user.email=test@example.com',
                '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                'commit', '-qm', 'release 0.35.0')
            tagged_commit = git('rev-parse', 'HEAD')
            git('tag', 'v0.26.0')
            git('tag', 'v0.35.0')

            (repo / 'README.md').write_text('v0.36.0\n')
            git('add', 'README.md')
            git('-c', 'user.name=test', '-c', 'user.email=test@example.com',
                '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                'commit', '-qm', 'release 0.36.0')
            annotated_commit = git('rev-parse', 'HEAD')
            git('-c', 'user.name=test', '-c', 'user.email=test@example.com',
                '-c', 'tag.gpgsign=false', 'tag', '-a', 'v0.36.0', '-m', 'release 0.36.0')

            (repo / 'README.md').write_text('dev head\n')
            git('add', 'README.md')
            git('-c', 'user.name=test', '-c', 'user.email=test@example.com',
                '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                'commit', '-qm', 'untagged dev commit')
            untagged_commit = git('rev-parse', 'HEAD')

            def make_arm(name, commit, version):
                arm = tmp / name
                arm.mkdir()
                manifest = {
                    'target_profile': 'fixture-host',
                    'suite_id': 'colmat-kernels',
                    'suite_file': 'benchmarks/suites/colmat-kernels.yaml',
                    'host': {'hostname': 'fixture', 'cpu': 'AMD EPYC', 'logical_cpus': 16},
                    'library': {
                        'url': 'https://github.com/tensor4all/colmat-rs',
                        'commit': commit,
                        'version': version,
                    },
                    'upstream': {'commit': '0' * 40, 'ref': 'faer-v0.24.4'},
                    'toolkit': {'commit': '1' * 40},
                    'harness': {'commit': '2' * 40},
                    'vendor': {'name': 'mkl', 'version': '2026.2', 'linkage': 'shared'},
                    'threads': {'counts': [1, 4], 'cpu_sets': {'1': '0', '4': '0-3'}},
                    'run_spec': {'dtypes': ['f64']},
                }
                (arm / 'run.yaml').write_text(yaml.safe_dump(manifest, sort_keys=False))
                return {'mkl': arm}

            # 1. Tagged commit with multiple crate tags selects the tag matching library.version.
            tagged_html = gen_site.provenance_html(
                make_arm('tagged', tagged_commit, '0.35.0'), repo=repo)
            self.assertIn('Tag <code>v0.35.0</code> names this revision.', tagged_html)
            self.assertNotIn('No tag names this revision', tagged_html)
            self.assertNotIn('v0.26.0', tagged_html)

            # 2. Annotated tag is resolved the same way.
            annotated_html = gen_site.provenance_html(
                make_arm('annotated', annotated_commit, '0.36.0'), repo=repo)
            self.assertIn('Tag <code>v0.36.0</code> names this revision.', annotated_html)
            self.assertNotIn('No tag names this revision', annotated_html)

            # 3. Confirmed untagged commit emits the untagged wording.
            untagged_html = gen_site.provenance_html(
                make_arm('untagged', untagged_commit, '0.36.0'), repo=repo)
            self.assertIn('No tag names this revision.', untagged_html)
            self.assertIn("is the library's development head, not a release", untagged_html)

            # 4. Unavailable lookup (absent checkout or unknown commit) stays silent.
            missing_repo_html = gen_site.provenance_html(
                make_arm('missing-repo', tagged_commit, '0.35.0'), repo=tmp / 'no-such-repo')
            self.assertNotIn('No tag names this revision', missing_repo_html)
            self.assertNotIn('names this revision', missing_repo_html)

            unknown_commit_html = gen_site.provenance_html(
                make_arm('unknown-commit', 'f' * 40, '0.35.0'), repo=repo)
            self.assertNotIn('No tag names this revision', unknown_commit_html)
            self.assertNotIn('names this revision', unknown_commit_html)

            # 5. Frequency evidence wording: "not recorded" when absent, observer-side wording
            # when present, the row's own floor (or "no floor declared"), and "frequency not
            # observable" when cpufreq sysfs was absent.
            self.assertIn('frequency evidence (mkl arm): <strong>not recorded</strong>', tagged_html)
            obs_arm = make_arm('freq-observed', tagged_commit, '0.35.0')
            obs_manifest = yaml.safe_load((obs_arm['mkl'] / 'run.yaml').read_text())
            obs_manifest['threads']['frequency'] = {
                'ok': True,
                'rows': {
                    '4': {
                        'freq_khz': {'min': 2_965_000, 'mean': 2_989_000.0},
                        'observer_cpus': '8-15',
                        'unobserved': False,
                        'min_freq_khz': 2_850_000,
                    },
                },
            }
            (obs_arm['mkl'] / 'run.yaml').write_text(yaml.safe_dump(obs_manifest, sort_keys=False))
            obs_html = gen_site.provenance_html(obs_arm, repo=repo)
            self.assertIn('sampled by the observing side off the measured CPUs; '
                          'evidence about the host run, not per-thread frequency', obs_html)
            self.assertIn('min 2965000 kHz, mean 2989000.0 kHz', obs_html)
            self.assertIn('floor 2850000 kHz', obs_html)

            no_cpufreq_arm = make_arm('freq-unobservable', tagged_commit, '0.35.0')
            no_cpufreq_manifest = yaml.safe_load((no_cpufreq_arm['mkl'] / 'run.yaml').read_text())
            no_cpufreq_manifest['threads']['frequency'] = {
                'ok': True,
                'rows': {
                    '4': {
                        'freq_khz': None,
                        'observer_cpus': '8-15',
                        'unobserved': False,
                        'min_freq_khz': None,
                    },
                },
            }
            (no_cpufreq_arm['mkl'] / 'run.yaml').write_text(
                yaml.safe_dump(no_cpufreq_manifest, sort_keys=False))
            no_cpufreq_html = gen_site.provenance_html(no_cpufreq_arm, repo=repo)
            self.assertIn('4T: frequency not observable', no_cpufreq_html)
            # A profile with no floor says so; the page never leaves the reader to infer it.
            self.assertIn('no floor declared', no_cpufreq_html)


class ThroughputPagesTest(unittest.TestCase):
    """One page per recorded profile and (dtype, order) dataset, linked from a short index (#114)."""

    PAGES = [('f64', 'f'), ('f64', 'c'), ('c64', 'f'), ('c64', 'c')]

    def page_name(self, variant, profile=PUBLISHED):
        return gen_site.chart_page_name(profile, variant)

    def test_a_profile_without_a_declared_dataset_is_named_but_not_linked(self):
        # A charted profile whose charts are all for a dataset that `benchmarks/throughput.yaml` no
        # longer declares has no page to send a reader to; the machine nav must name it and the
        # deploy must not fail on it.
        self.assertEqual(gen_site.machine_link('a-stray-machine', {}, {}), 'a-stray-machine')
        self.assertEqual(gen_site.machine_link('a-stray-machine', {}, {'a-stray-machine': []}),
                         'a-stray-machine')
        available = {PUBLISHED: [(('f64', 'f'), [{'svg': 'x'}])]}
        self.assertIn(f'href="throughput-{PUBLISHED}-f64-f.html"',
                      gen_site.machine_link(PUBLISHED, {}, available))

    def test_four_dataset_pages_and_a_short_landing_index(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gen_site.main([]), 0)
        index = (ROOT / 'result' / 'index.html').read_text()
        # The landing page links the four dataset pages of the recorded profile in the declared
        # order -- f64 / F, the column-major default view, first -- on one line of the published
        # machine's section, not as a bullet list of its own (#116); no throughput chart is
        # carried inline, only the trend section. The pages name the machine they were drawn
        # from (#114).
        links = re.findall(r'<a href="(throughput-[^"]+\.html)">(\w+ / \w order)</a>', index)
        # the tile and the top nav reach the default view in one click
        self.assertIn(f'<a href="{self.page_name(("f64", "f"))}">Throughput charts &rarr;</a>', index)
        self.assertEqual(links, [(self.page_name(v), f'{v[0]} / {v[1].upper()} order')
                                 for v in self.PAGES])
        self.assertIn('(default view)', index)
        self.assertIn('joined comparison', index)
        inline = re.findall(r'<img src="([^"]+)"', index)
        self.assertTrue(inline)
        for image in inline:
            self.assertTrue((ROOT / 'result' / image).is_file(), image)
            self.assertIn('trend/', image)
        # the trend figures carry a log y axis (charts.log_axis in the toolkit); the caption says so
        self.assertIn('log axis', index)
        self.assertNotIn('linear axis', index)
        # Each dataset page carries its own title, the machine nav and the four-way dataset nav
        # (the current page bold, the others links) and only the charts of its own dataset; the
        # profile's provenance and the suite's limitation follow the charts (#106).
        for dtype, order in self.PAGES:
            name = self.page_name((dtype, order))
            page = (ROOT / 'result' / name).read_text()
            # The title names the hardware the charts describe, not the profile id alone (#114,
            # #116); the id stays in the URL and beside the name.
            title = f'Throughput charts: {dtype} / {order.upper()} order on {machine_on()}'
            self.assertNotEqual(machine_on(), PUBLISHED)
            self.assertIn(PUBLISHED, title)
            self.assertIn(f'<title>{title}</title>', page)
            self.assertIn(f'<h1>{title}</h1>', page)
            self.assertIn(f'<strong>{gen_site.machine_text(PUBLISHED, machine_labels())}</strong>', page)
            self.assertEqual(len(re.findall(r'href="throughput-[^"]+\.html"', page)), 3)
            self.assertIn('<strong>%s / %s order</strong>' % (dtype, order.upper()), page)
            self.assertIn(f'<h2>Current {PUBLISHED} recordings: scope and provenance</h2>', page)
            self.assertIn(html.escape(gen_site.limitation_text()), page)
            missing = unrecorded_throughput_runs()
            if missing:
                self.assertIn('No run was given for ' + ', '.join(missing), page)
            else:
                self.assertNotIn('No run was given for', page)
            images = re.findall(r'<img src="([^"]+)"', page)
            self.assertEqual(len(images), 9, (dtype, order))   # every declared family
            for image in images:
                self.assertTrue((ROOT / 'result' / image).is_file(), image)
                self.assertIn(f'/{PUBLISHED}/{dtype}-{order}/', image)
            # #106: the charts start where the page opens -- title, one line of dataset nav, then
            # the charts -- and everything a reader consults after reading them follows below:
            # the provenance, the limitation, the config's chart notes and the revisions line that
            # states the runs behind the charts (the large-tier arm the daily provenance does not
            # name, and the arm not recorded).
            self.assertLess(page.index('<nav class="muted">dataset:'), page.index('<img src='))
            last_chart = page.rindex('<img src=')
            for below in (f'Current {PUBLISHED} recordings: scope and provenance',
                          html.escape(gen_site.limitation_text()),
                          'Generated by the Pages deploy',   # the notes' own first words
                          'Revisions:'):
                self.assertGreater(page.index(below), last_chart, below)
            # The pre-#114 URL of the same dataset still resolves: it names the old address and
            # points at the machine's own page.
            legacy = (ROOT / 'result' / gen_site.legacy_chart_page((dtype, order))).read_text()
            self.assertEqual(legacy.count(f'href="{name}"'), 1)
            self.assertIn('(moved)', legacy)

    def test_every_charted_profile_gets_its_own_pages_and_nav(self):
        # #114's axis: the chart pages were one set for the one profile the charts were drawn
        # from. Two profiles here, both synthetic, so the assertion is about the code and not
        # about which machines happen to have current runs.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            generated = []
            for profile in ('host-a', 'host-b'):
                for dtype, order in self.PAGES:
                    filed = tmp / 'figures' / 'throughput' / profile / f'{dtype}-{order}'
                    filed.mkdir(parents=True)
                    svg, data = filed / 'throughput-gemm-v2.svg', filed / 'throughput-gemm-v2.md'
                    svg.write_text('<svg/>')
                    data.write_text('| a |\n')
                    generated.append(dict(
                        kind='throughput', dtype=dtype, order=order, revisions='Revisions: two runs.',
                        title=f'{profile} gemm ({dtype}, {order.upper()} order): nominal GFLOP/s vs n',
                        svg=svg, data=data))
            pages = gen_site.write_throughput_pages(generated, {}, site_root=tmp)
            self.assertEqual(len(pages), 8)
            page = (tmp / self.page_name(('f64', 'c'), 'host-b')).read_text()
            self.assertIn('Throughput charts: f64 / C order on host-b', page)
            # the machine nav switches profile, the dataset nav stays on this machine
            self.assertIn(f'<a href="{self.page_name(("f64", "f"), "host-a")}">host-a</a>', page)
            self.assertIn(f'<a href="{self.page_name(("f64", "f"), "host-b")}">f64 / F order</a>', page)
            dataset_nav = page.split('dataset:', 1)[1].split('</nav>', 1)[0]
            self.assertNotIn('host-a', dataset_nav)
            # each page shows only its own profile's chart
            self.assertIn('figures/throughput/host-b/f64-c/', page)
            self.assertNotIn('host-a/f64-c', page)
            # the pre-#114 URL points at the publication's page, not at another machine's
            gen_site.write_legacy_chart_pages(pages, 'host-b', site_root=tmp)
            legacy = (tmp / 'throughput-f64-c.html').read_text()
            self.assertIn(f'href="{self.page_name(("f64", "c"), "host-b")}"', legacy)
            self.assertNotIn(self.page_name(('f64', 'c'), 'host-a'), legacy)

    def test_the_c64_charts_come_from_the_recorded_c64_cells(self):
        # The c64 page is not the f64 page under another name: its plotted numbers are the
        # recorded c64 cells with the complex x4 count, recomputed here from the current
        # large-tier MKL run's own CSV -- an f64 copy, or a forgotten x4, fails this.
        from campaign_toolkit import throughput
        run = current_run_dir('colmat-kernels-large', 'mkl')
        self.assertIsNotNone(run)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gen_site.main([]), 0)
        cells = throughput.load_run(run, dtype='c64', order='c')
        points = dict((n, gflops) for n, gflops, _ in
                      throughput.points(cells, 4, 'gemm', 'colmat', 2.0, complex_dtype=True))
        table = (ROOT / 'result' / 'figures' / 'throughput' / PUBLISHED / 'c64-c'
                 / 'throughput-gemm-v2.md').read_text()
        shown = float(re.search(r'^\| 1024 \| ([0-9.e+-]+) ', table, re.M).group(1))
        self.assertAlmostEqual(shown / points[1024], 1.0, places=2)
        # Where the MKL arm was recorded in c64 (gemm, both orders; the decomposition families
        # in F order only), its column is plotted; in C order the decomposition columns are
        # dots, exactly as recorded.
        for dtype, order, family, has_mkl in (('c64', 'f', 'lu', True), ('c64', 'c', 'lu', False),
                                              ('c64', 'c', 'gemm', True)):
            table = (ROOT / 'result' / 'figures' / 'throughput' / PUBLISHED / f'{dtype}-{order}'
                     / f'throughput-{family}-v2.md').read_text()
            four_t = table.split('## 4T', 1)[1].split('## 8T', 1)[0]
            rows = [line for line in four_t.splitlines() if re.match(r'^\| \d+ \|', line)]
            self.assertTrue(rows, (dtype, order, family))
            self.assertEqual(('. |' in rows[0]), not has_mkl, rows[0])


class LandingPageTest(unittest.TestCase):
    """The landing page is the maintainer's mockup on #116, generated from the data."""

    @classmethod
    def setUpClass(cls):
        with contextlib.redirect_stdout(io.StringIO()):
            assert gen_site.main([]) == 0
        cls.index = (ROOT / 'result' / 'index.html').read_text()
        fm = gen_site.family_matrix
        cls.order, cls.pages, cls.history = fm.collect()
        cls.machines = {m['profile']: m for m in fm.machines(cls.order, cls.pages)}

    def mkl_counted_nothing(self):
        """A synthetic machine whose MKL arm decided no cell and whose OpenBLAS arm did.

        It is built from zen5-cpu's recorded arms and not read from a recording: the case (an arm
        with cells recorded, none counted: older pin, below the timing baseline, one 128T
        full-node row) existed in the recorded data only while ohtaka-cpu had no page at the
        current pin, and ends the moment it has one, so a test that named ohtaka-cpu would pass or
        fail with the publication state rather than with the code it is about."""
        zen5 = self.machines['zen5-cpu']
        zero = {r: 0 for r in zen5['total']}
        mkl = dict(zen5['vendors']['mkl'], families={}, total=zero, threads=[], os_shared=[128],
                   behind=46, below_baseline=['priming 100 ms < 250 ms; 3 reps < 5'], min_ratio=1.10)
        return dict(zen5, profile='uncounted-mkl-host',
                    vendors={'openblas': zen5['vendors']['openblas'], 'mkl': mkl},
                    compared=['openblas'], missing=['aocl'], uncounted=['mkl'],
                    excluded=[], arms=[a for a in zen5['arms'] if a.vendor == 'openblas'])

    def strictest(self):
        """The folded "vs the fastest of all" section."""
        return self.index.split('<details class="strictest" id="vs-fastest">', 1)[1].split('</details>\n', 1)[0]

    def section(self, vendor):
        return self.index.split(f'<section class="vendor" id="vs-{vendor}">', 1)[1].split('</section>', 1)[0]

    def test_the_sections_come_in_the_issues_order(self):
        index = self.index
        # #150 opens with the faer section, then #129's one section per vendor (MKL, OpenBLAS,
        # AOCL), then the strictest view folded
        marks = ['<nav class="tabs"', 'id="vs-faer"', 'id="vs-mkl"', 'id="vs-openblas"',
                 'id="vs-aocl"', 'Not recorded yet:',
                 '<details class="strictest" id="vs-fastest">', '<h2 id="pins">', '<h2 id="method">',
                 '<h2 id="runs">', 'History of published records']
        positions = [index.index(m) for m in marks]
        self.assertEqual(positions, sorted(positions))
        tabs = index.split('<nav class="tabs"', 1)[1].split('</nav>', 1)[0]
        self.assertEqual(re.findall(r'<a href="#([^"]+)">', tabs),
                         ['vs-faer', 'vs-mkl', 'vs-openblas', 'vs-aocl', 'vs-fastest'])
        self.assertEqual(tabs.split('<a href="#vs-faer">', 1)[1].split('</a>', 1)[0], 'vs upstream faer')
        # in the strictest view, one tile and one column per recorded machine, the os-shared run
        # folded into its machine
        self.assertEqual(list(self.machines),
                         ['zen5-cpu', 'evo2-zen5-16c', PUBLISHED, 'ohtaka-cpu', 'keyaki-64', 'ohtaka-fat'])
        strictest = self.strictest()
        head = strictest.split('<table class="share">', 1)[1].split('</thead>', 1)[0]
        self.assertEqual(re.findall(r'<a href="#([^"]+)">', head), list(self.machines))
        self.assertEqual(strictest.count('<div class="tile" id='), 6)
        # in a vendor's section, one tile and one column per machine that measured that arm
        for vendor in ('mkl', 'openblas', 'aocl'):
            measured = [p for p, m in self.machines.items() if vendor in m['vendors']]
            section = self.section(vendor)
            self.assertEqual(re.findall(r'<div class="tile" id="([^"]+)">', section),
                             [f'{vendor}-{p}' for p in measured], vendor)
            head = section.split('<table class="share">', 1)[1].split('</thead>', 1)[0]
            self.assertEqual(re.findall(r'<a href="#([^"]+)">', head), [f'{vendor}-{p}' for p in measured])

    def test_the_headline_names_its_comparison_set(self):
        headline = self.strictest().split('class="headline">', 1)[1].split('</p>', 1)[0]
        fm = gen_site.family_matrix
        for m in self.machines.values():
            split = fm.percentages(m['total'])
            self.assertEqual(sum(split), 100)
            self.assertIn(f'<b>{split[0]}%</b>', headline)
            # the tile prints counts next to "of N cells"; the big number is the percentage split
            self.assertIn(f'{m["total"]["win"]} / {m["total"]["tie"]} / {m["total"]["lose"]} '
                          f'(win / tie / lose', self.index)
            self.assertIn(f"{m['arch']} (vs {gen_site._vendors(m['compared'])}", headline)
        # the denominator is the 13 families the machines recorded, not the 9 any machine compared
        self.assertIn('AMD Zen 5 (vs MKL, OpenBLAS, AOCL, 9 of 13 families compared)', headline)
        self.assertIn('Intel Cascade Lake (vs MKL, 4 of 13 families compared)', headline)
        self.assertIn('<code>lu</code>', headline)
        # the subline states the cell rule comparable() applies: every dimension, not n alone
        self.assertIn('F order, f64/c64, every dimension &ge; 256 &middot;', self.index)

    def test_an_empty_tile_says_the_cells_exist_and_why_none_is_counted(self):
        # A machine against an arm that recorded cells but counted none (older pin, below the
        # timing baseline, no counted thread row): the tile says that, naming the machine's own
        # fields, rather than reading as "nothing was measured".
        m = self.mkl_counted_nothing()
        families = gen_site.family_matrix.universe([m])
        section = gen_site.vendor_section_html('mkl', [m], families, {})
        tile = section.split('<div class="tile" id="mkl-uncounted-mkl-host">', 1)[1].split('<div class="tile"', 1)[0]
        self.assertIn('cells recorded against the MKL arm, none counted: below the timing baseline; '
                      'recorded 46 commits behind the pin; no counted thread row', tile)
        self.assertNotIn('measured, but no cell compared', tile)
        self.assertNotIn('the fastest vendor arm', tile)
        # a machine with counted cells keeps its win share
        counted = self.index.split('<div class="tile" id="mkl-evo2-zen5-16c">', 1)[1].split('<div class="tile"', 1)[0]
        self.assertIn('% <span class="unit">win</span>', counted)
        self.assertNotIn('none counted', counted)

    def test_tiles_carry_counts_vendors_coverage_threads_date_and_pin(self):
        tile = self.index.split('<div class="tile" id="keyaki-64">', 1)[1].split('<div class="tile"', 1)[0]
        m = self.machines['keyaki-64']
        self.assertIn('AMD Zen 2', tile)
        self.assertIn('(AVX2)', tile)
        self.assertIn('EPYC 7702P &middot; 64 cores', tile)
        self.assertIn('vs MKL (OpenBLAS, AOCL not measured)', tile)
        # keyaki was measured at the previous pin: its tile says how far behind, never "current pin"
        self.assertIn('<b>9 of 13 families compared</b> &middot; 16&ndash;60 threads &middot; 2026-11-22 &middot; '
                      '<span class="badge">older pin:', tile)
        self.assertNotIn('current pin', tile)
        published = self.index.split(f'<div class="tile" id="{PUBLISHED}">', 1)[1].split('<div class="tile"', 1)[0]
        self.assertIn('AMD Zen 5', published)
        self.assertIn('Ryzen AI MAX+ 395 &middot; 16 cores', published)
        # the 16T row measures every core: it is listed with the machine and never counted
        self.assertRegex(published, r'<b>\d+ of 13 families compared</b> &middot; 1&ndash;8 threads &middot; '
                                    r'[0-9-]+ &middot; current pin')
        self.assertIn('16T row measures every core (no observing CPU left); listed, not counted', published)
        # the os-shared 64T run is listed with its machine and never counted
        self.assertIn('64T os-shared run listed, not counted', tile)
        self.assertEqual(sorted({t for a in m['arms'] for t in a.manifest['threads']['counts']}), [16, 32, 60])
        ohtaka = self.index.split('<div class="tile" id="ohtaka-fat">', 1)[1].split('</div>\n', 1)[0]
        self.assertIn('vs MKL (OpenBLAS not measured)', ohtaka)      # AOCL is an AMD-host arm
        self.assertIn('<b>4 of 13 families compared</b>', ohtaka)
        self.assertIn('below the timing baseline', ohtaka)
        # the 112T row measures every core: it is listed with the machine and never counted
        self.assertIn('16&ndash;64 threads', ohtaka)
        self.assertIn('112T row measures every core', ohtaka)
        # and the below-baseline margin is the page's own rule, not a footnote
        self.assertIn('ratio beyond 1.10&times;', ohtaka)

    def test_a_full_node_row_is_listed_and_not_counted(self):
        m = self.machines['ohtaka-fat']
        self.assertEqual(m['os_shared'], [112])
        self.assertNotIn(112, m['threads'])
        # no counted cell comes from the os-shared row, and the share counts 24 cells, not 32
        counted = [c for f in m['families'].values() for c in f['cells']]
        self.assertTrue(counted)
        self.assertTrue(all(c['at'][3] != 112 for c in counted))
        self.assertEqual(sum(c['win'] + c['tie'] + c['lose'] for c in m['families'].values()),
                         len(counted))
        evo2 = self.machines[PUBLISHED]
        self.assertEqual(evo2['os_shared'], [16])
        self.assertNotIn(16, evo2['threads'])
        evo2_counted = [c for f in evo2['families'].values() for c in f['cells']]
        self.assertTrue(evo2_counted)
        self.assertTrue(all(c['at'][3] != 16 for c in evo2_counted))

    def test_a_below_baseline_run_applies_the_campaign_margin(self):
        fm = gen_site.family_matrix
        arms = self.machines['ohtaka-fat']['arms']
        arm = next(a for a in arms if a.suite == 'faer-kernels-ohtaka-fat-factor')
        at = ('cholesky', (2048, 2048, ''), 'f64', 16)
        # 1.0666x: inside 1.10, so the page's rule calls it a tie, though it clears the 5% band
        self.assertFalse(arm.verdict(at))
        key, names = arm.cells[at]
        unbounded = report_run.comparison_verdict(
            arm.best, arm.within, key, [names[fm.COLMAT], names[arm.vendor_row]])
        self.assertIsNot(unbounded.get(names[arm.vendor_row]), False)

    def test_provenance_prints_the_order_the_recorded_suite_declares(self):
        m = self.machines['ohtaka-fat']
        suite = m['arms'][0].suite
        manifest = gen_site.load(next(a for a in m['arms'] if a.suite == suite).run_dir / 'run.yaml')
        self.assertEqual(gen_site._declared_orders(manifest), 'F (column-major) order only')
        text = gen_site.provenance_html(
            {a.vendor: a.run_dir for a in m['arms'] if a.suite == suite}, folded=True)
        self.assertIn('F (column-major) order only', text)
        self.assertNotIn('both orders', text)
        zen5 = gen_site.load(self.machines['zen5-cpu']['arms'][0].run_dir / 'run.yaml')
        self.assertEqual(gen_site._declared_orders(zen5), 'both orders')

    def test_an_older_pin_stays_visible_with_its_badge(self):
        m = dict(self.machines['zen5-cpu'], behind=7)
        families = gen_site.family_matrix.family_order(m['families'])
        tile = gen_site.tile_html(m, families, {})
        self.assertIn('<span class="badge">older pin: 7 commits behind</span>', tile)
        # and a profile whose pages all sit in the history still yields a machine
        older = [r for r in self.history if r['profile'] == 'zen5-cpu']
        order, pages, _ = gen_site.family_matrix.collect()
        pages = {'zen5-cpu': []}
        newest = older[0]['library_commit']
        for r in older:
            if r['library_commit'] == newest and not any(c['suite'] == r['suite'] and c['vendor'] == r['vendor']
                                                         for c, _ in pages['zen5-cpu']):
                pages['zen5-cpu'].append(({'suite': r['suite'], 'vendor': r['vendor'], 'profile': 'zen5-cpu'}, r))
        [machine] = gen_site.family_matrix.machines(['zen5-cpu'], pages)
        # never "at the pin"; a count where extern/colmat can place the commit, None where it cannot
        self.assertNotEqual(machine['behind'], 0)
        if machine['behind'] is not None:
            self.assertGreater(machine['behind'], 0)

    def test_an_older_pin_git_cannot_place_says_the_distance_is_unknown(self):
        fm = gen_site.family_matrix
        pin = rev_file_value((ROOT / gen_site.PIN).read_text())
        # a commit extern/colmat does not have (or no extern/colmat at all): no count
        self.assertIsNone(fm.behind_pin('0' * 40, pin))
        self.assertEqual(fm.behind_pin(pin, pin), 0)
        m = dict(self.machines['zen5-cpu'], behind=None, commit='1234567' + '0' * 33)
        tile = gen_site.tile_html(m, fm.universe([m]), {})
        self.assertIn('<span class="badge">older pin: <code>1234567</code>, distance to the pin unknown '
                      '(extern/colmat cannot place it)</span>', tile)
        self.assertNotIn('current pin', tile)

    def test_cells_are_the_recorded_verdicts_and_not_measured_is_white_and_dashed(self):
        index = self.index
        self.assertIn('table.share td.na{background:#fff;border:1px dashed', index)
        # the page-wide matrix: the strictest view's, one column per recorded machine
        body = self.strictest().split('<table class="share">', 1)[1].split('</table>', 1)[0]
        rows = dict(re.findall(r'<th scope="row">([^<]+)</th>(.*?)</tr>', body))
        # every family a machine recorded is a row: the three zen5 and keyaki record without a
        # vendor row are dashed "no vendor cell", not left out of the table
        self.assertEqual(list(rows), list(gen_site.family_matrix.FAMILY_ORDER))
        no_vendor = ('full_piv_lu', 'triangular_solve', 'householder_apply')
        for family, cells in rows.items():
            tds = re.findall(r'<td class="([^"]+)"[^>]*>(?:<a [^>]*>)?([^<]*)<', cells)
            # columns in profile order: zen5, evo2, evo2-smt-off, ohtaka-cpu, keyaki, ohtaka-fat
            for cls, text in (tds[0], tds[4]):
                self.assertEqual((cls, text) == ('na', 'no vendor cell'), family in no_vendor, family)
                self.assertEqual((cls, text) == ('na', 'not measured'), family == 'eig', family)
            # evo2 (81560db9) was recorded with the vendor routes of #133 (getc2, trsm) and without
            # eig, so householder_apply is "no vendor cell" and eig is "not measured"
            self.assertEqual(tds[1] == ('na', 'no vendor cell'), family == 'householder_apply', family)
            self.assertEqual(tds[1] == ('na', 'not measured'), family == 'eig', family)
            # evo2-zen5-16c-smt-off (7b9ad9af) also measured eig, so only householder_apply is dashed
            self.assertEqual(tds[2] == ('na', 'no vendor cell'), family == 'householder_apply', family)
            self.assertNotEqual(tds[2], ('na', 'not measured'), family)
            # ohtaka-fat recorded gemm, lu, cholesky and qr_factor only
            self.assertEqual(tds[5] == ('na', 'not measured'),
                             family not in ('gemm', 'lu', 'cholesky', 'qr_factor'), family)
            # ohtaka-cpu's recordings change as pages are published for it (older pin: those four;
            # the small family at the current pin: more), so its "not measured" cells are the
            # families none of its arms has a row of, read from the recorded rows (`Arm.recorded`)
            recorded = {f for a in self.machines['ohtaka-cpu']['arms'] for f in a.recorded}
            self.assertEqual(tds[3] == ('na', 'not measured'), family not in recorded, family)
        self.assertIn('title="no vendor cell (recorded; no vendor row at the cells colmat recorded)"',
                      rows['full_piv_lu'])
        self.assertIn('no row inside the cell rule', rows['householder_apply'])
        # every coloured cell carries its word as well as its colour
        for cls, word in re.findall(r'<td class="(w|t|l)"><a [^>]*>\d+% &middot; ([a-z ]+)</a>', body):
            self.assertIn(word, {'w': ['mostly win'], 't': ['mixed', 'mostly tie'],
                                 'l': ['mostly lose']}[cls])
        # a counted cell is the page's own verdict: zen5 lu 1024 f64 8T loses to MKL by 1.09x on
        # the large-tier MKL page, and the tally records it as a loss against MKL
        lu = self.machines['zen5-cpu']['families']['lu']['cells']
        [cell] = [c for c in lu if c['at'] == ('lu', (1024, 1024, ''), 'f64', 8)]
        self.assertEqual((cell['vendor'], cell['result']), ('mkl', 'lose'))
        page = (ROOT / cell['page']).read_text()
        # The page gives a family's rows once and puts each thread budget in its own columns
        # (campaign-toolkit#138), so the 8T comparison sits in the same row as the 4T one: locate
        # the f-order `lu` section, its large-tier table, and read that row.
        section = page.split('<summary><code>lu</code>: f64, f order</summary>', 1)[1]
        section = section.split('### lu, linalg-large', 1)[1].split('\n### ', 1)[0]
        row = re.search(r'^\| `lu/n1024/b1` \|([^\n]*)', section, re.M).group(1)
        self.assertIn('slower than `lapack-mkl`', row)

    def test_no_share_outlives_its_evidence(self):
        fm = gen_site.family_matrix
        self.assertEqual(fm.outcome(None), 'no_spread')
        self.assertEqual(fm.outcome(False), 'tie')
        self.assertEqual(fm.outcome((0.8, 0.05)), 'win')
        self.assertEqual(fm.outcome((1.2, 0.05)), 'lose')
        counts = {r: 0 for r in fm.RESULTS}
        self.assertIsNone(fm.share({**counts, 'no_spread': 4, 'withdrawn': 3}))
        self.assertEqual(fm.leaning({**counts, 'win': 3, 'tie': 1, 'lose': 2}), 'mixed')
        self.assertEqual(fm.leaning({**counts, 'win': 4, 'lose': 3}), 'win')
        # a row at n < 256, in C order, or of the api-inclusive route is never a cell
        row = {'status': 'ok', 'dtype': 'f64', 'order': 'f', 'batch': '1', 'note': '', 'm': '512',
               'n': '512', 'k': ''}
        self.assertTrue(fm.comparable(row))
        for change in ({'n': '128'}, {'order': 'c'}, {'note': 'api-inclusive'}, {'dtype': 'f32'}):
            self.assertFalse(fm.comparable({**row, **change}), change)

    def test_a_pin_recorded_below_the_timing_baseline_has_no_share(self):
        # docs/timing-policy.md ("Priming"): a pin recorded below the frozen timing baseline does
        # not contribute to the across-pin win share, whatever its cells decided.
        fm = gen_site.family_matrix
        counts = self.machines['zen5-cpu']['vendors']['mkl']['total']
        self.assertIsNotNone(fm.share(counts))
        point = fm.pin_point('a' * 40, '2026-11-01', counts, ['priming 100 ms < 250 ms; 3 reps < 5'])
        self.assertIsNone(point['counts'])
        self.assertEqual(point['why'], 'recorded below the timing baseline (priming 100 ms < 250 ms; 3 reps < 5)')
        self.assertEqual(fm.pin_point('a' * 40, '2026-11-01', counts)['counts'], counts)
        # through across_pins: an arm's current pin that is below the baseline is not a point with a
        # share (ohtaka-fat's runs of #101 are), and one that is not below it keeps its share
        seen = set()
        for m in self.machines.values():
            across = fm.across_pins(self.history, [m])
            for vendor, v in m['vendors'].items():
                last = across[(m['profile'], vendor)][-1]
                self.assertEqual(last['commit'], v['commit'])
                if v['below_baseline']:
                    self.assertIsNone(last['counts'], (m['profile'], vendor))
                    self.assertIn('below the timing baseline', last['why'])
                    seen.add(m['profile'])
        self.assertIn('ohtaka-fat', seen)
        # and a line with one share and one below-baseline pin is not drawn: still one share
        below = fm.pin_point('b' * 40, '2026-11-02', counts, ['priming 100 ms < 250 ms'])
        keep = fm.pin_point('c' * 40, '2026-11-20', counts)
        text = gen_site.across_pins_html({('zen5-cpu', 'mkl'): [below, keep]}, [self.machines['zen5-cpu']])
        self.assertIn('appearing from the second pin', text)
        self.assertIn('recorded below the timing baseline', text)

    def test_win_share_across_pins_starts_at_the_second_pin(self):
        index = self.index
        pins = index.split('<h2 id="pins">', 1)[1].split('<h2', 1)[0]
        # every older zen5 pin was recorded before the fair harness: no second share yet
        self.assertIn('appearing from the second pin', pins)
        self.assertIn('vendor rows withdrawn', pins)
        # with two pins the section draws the lines and their table
        fm = gen_site.family_matrix
        m = self.machines['zen5-cpu']
        # with two pins the section draws one line per (machine, vendor) and their table (#129)
        mkl, openblas = m['vendors']['mkl']['total'], m['vendors']['openblas']['total']
        points = {('zen5-cpu', 'mkl'): [
                      {'commit': 'a' * 40, 'date': '2026-11-01', 'counts': mkl, 'why': None},
                      {'commit': m['commit'], 'date': m['date'], 'counts': mkl, 'why': None}],
                  ('zen5-cpu', 'openblas'): [
                      {'commit': 'a' * 40, 'date': '2026-11-01', 'counts': openblas, 'why': None},
                      {'commit': m['commit'], 'date': m['date'], 'counts': openblas, 'why': None}]}
        drawn = gen_site.across_pins_html(points, [m])
        self.assertEqual(drawn.count('<polyline'), 2)
        self.assertIn('zen5-cpu · vs MKL</text>', drawn)
        self.assertIn('zen5-cpu · vs OpenBLAS</text>', drawn)
        self.assertIn('table: the plotted numbers', drawn)
        self.assertEqual(drawn.count('<tr><td>zen5-cpu</td><td>MKL</td>'), 2)
        self.assertEqual(drawn.count('<tr><td>zen5-cpu</td><td>OpenBLAS</td>'), 2)
        # each point states its own denominator
        self.assertIn('<th>decided cells</th><th>suites</th>', drawn)
        self.assertEqual(drawn.count(f'<td>{348}</td>'), 4)
        self.assertIn('can be over different cell sets', drawn)
        across = fm.across_pins(self.history, [m])
        # one line per vendor arm the machine recorded at its current pin
        self.assertEqual({k for k in across}, {('zen5-cpu', v) for v in m['vendors']} | {
            ('zen5-cpu', r['vendor']) for r in self.history if r['profile'] == 'zen5-cpu'})
        for (profile, vendor), line in across.items():
            # an older pin is counted over one page per suite of that arm, like the current one
            for point in line:
                if point['commit'] == m['commit']:
                    self.assertEqual(point['suites'], sorted({a.suite for a in m['arms'] if a.vendor == vendor}))
                    continue
                rows = [r for r in self.history if r['profile'] == 'zen5-cpu' and r['vendor'] == vendor
                        and r['library_commit'] == point['commit']]
                self.assertEqual(point['suites'], sorted({r['suite'] for r in rows}))
        self.assertEqual(across[('zen5-cpu', 'mkl')][-1]['counts'], mkl)
        # and with one arm per (suite, vendor): a pin with two pages of one arm (v1 and v2 timing)
        # is counted over the newest only
        seen = []
        tally = fm.tally
        try:
            fm.tally = lambda arms: (seen.append([(x.suite, x.vendor) for x in arms]), tally(arms))[1]
            fm.across_pins(self.history, [m])
        finally:
            fm.tally = tally
        self.assertTrue(seen)
        for arms in seen:
            self.assertEqual(len(arms), len(set(arms)), arms)
            # and every older point is over one vendor's arms
            self.assertEqual(len({v for _, v in arms}), 1, arms)

    def test_a_pin_without_a_decided_cell_is_never_a_share_point(self):
        # The review's state on #125: an older pre-fair pin (every vendor row withdrawn) next to
        # the current pin. It raised TypeError in across_pins_html and failed the Pages deploy.
        fm = gen_site.family_matrix
        m = self.machines['zen5-cpu']
        withdrawn = {'win': 0, 'tie': 0, 'lose': 0, 'no_spread': 0, 'withdrawn': 348}
        why = 'vendor rows withdrawn (recorded before the fair harness)'
        # the consumer: even handed the undecided counts as a point, it never indexes a missing share
        review = {('zen5-cpu', 'mkl'): [
            {'commit': 'a' * 40, 'date': '2026-10-16', 'counts': withdrawn, 'why': 'withdrawn'},
            {'commit': m['commit'], 'date': m['date'], 'counts': m['total'], 'why': None}]}
        text = gen_site.across_pins_html(review, [m])
        self.assertIn('<code>zen5-cpu · vs MKL</code>: 1 pin with a share, 1 pin(s) without one (withdrawn)', text)
        self.assertNotIn('<polyline', text)
        # the producer: a pin with no decided cell carries no counts and says why, the current
        # pin included
        self.assertEqual(fm.pin_point('b' * 40, '2026-10-16', withdrawn),
                         {'commit': 'b' * 40, 'date': '2026-10-16', 'counts': None, 'why': why})
        only_old = {**m, 'total': withdrawn, 'vendors': {'mkl': {**m['vendors']['mkl'], 'total': withdrawn}}}
        points = fm.across_pins([], [only_old])[('zen5-cpu', 'mkl')]
        self.assertEqual([(p['counts'], p['why']) for p in points], [(None, why)])
        text = gen_site.across_pins_html({('zen5-cpu', 'mkl'): points}, [only_old])
        self.assertIn('<code>zen5-cpu · vs MKL</code>: no pin with a share, 1 pin(s) without one '
                      '(vendor rows withdrawn (recorded before the fair harness))', text)
        self.assertNotIn('None', text)
        # one older decided pin plus a current pin without a decided cell: no crash, no line
        older = fm.pin_point('c' * 40, '2026-10-01', m['total'])
        text = gen_site.across_pins_html({('zen5-cpu', 'mkl'): [older] + points}, [only_old])
        self.assertIn('1 pin with a share, 1 pin(s) without one', text)

    def test_the_page_and_the_cli_print_the_same_percentages(self):
        fm = gen_site.family_matrix
        # one rounding, exact on the counts, summing to 100; a tied remainder never goes to win
        self.assertEqual(fm.percentages(self.machines['zen5-cpu']['total']), [61, 18, 21])
        self.assertEqual(fm.percentages({'win': 1, 'tie': 1, 'lose': 1, 'no_spread': 0, 'withdrawn': 0}),
                         [33, 33, 34])
        self.assertEqual(fm.percentages({'win': 143, 'tie': 17, 'lose': 20, 'no_spread': 0, 'withdrawn': 0}),
                         [79, 10, 11])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fm.main()
        cli = out.getvalue()
        for m in self.machines.values():
            win, tie, lose = fm.percentages(m['total'])
            self.assertEqual(win + tie + lose, 100)
            self.assertIn(f'win {win}% / tie {tie}% / lose {lose}%', cli)
            self.assertIn(f'aria-label="win {win}%, tie {tie}%, lose {lose}%"', self.index)

    def test_only_the_machines_the_charts_were_drawn_from_link_to_them(self):
        # a tile is one line of the page; only a machine the charts were drawn from links them, and
        # it links its own pages (#114), not another machine's
        for profile in ('zen5-cpu', 'evo2-zen5-16c', 'keyaki-64', 'ohtaka-fat'):
            tile = self.index.split(f'<div class="tile" id="{profile}">', 1)[1].split('\n', 1)[0]
            self.assertNotIn('throughput-', tile, profile)
        published = self.index.split(f'<div class="tile" id="{PUBLISHED}">', 1)[1].split('\n', 1)[0]
        self.assertIn(gen_site.chart_page_name(PUBLISHED, ('f64', 'f')), published)

    def test_a_machine_with_several_arms_is_counted_per_vendor(self):
        # #129: zen5-cpu measured MKL, OpenBLAS and AOCL. Each vendor's counts are `tally` over that
        # vendor's arms alone, the CLI prints the same counts, and the page's tile and per-family
        # table carry them; the fastest-of-all counts stay what they were.
        fm = gen_site.family_matrix
        m = self.machines['zen5-cpu']
        self.assertEqual(list(m['vendors']), ['mkl', 'openblas', 'aocl'])
        expected = {'mkl': (268, 34, 46, 77), 'openblas': (325, 12, 11, 93), 'aocl': (254, 53, 41, 73)}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fm.main()
        cli = out.getvalue().split('zen5-cpu ', 1)[1].split('\nohtaka-cpu', 1)[0]
        for vendor, (win, tie, lose, pct) in expected.items():
            with self.subTest(vendor=vendor):
                families, _ = fm.tally([a for a in m['arms'] if a.vendor == vendor])
                self.assertEqual(m['vendors'][vendor]['families'], families)
                t = m['vendors'][vendor]['total']
                self.assertEqual((t['win'], t['tie'], t['lose']), (win, tie, lose))
                self.assertEqual(fm.percentages(t)[0], pct)
                label = fm.VENDOR_LABELS[vendor]
                split = fm.percentages(t)
                self.assertIn(f'vs {label:9} win {split[0]}% / tie {split[1]}% / lose {split[2]}% '
                              f'· {win}/{tie}/{lose} cells', cli)
                tile = self.index.split(f'<div class="tile" id="{vendor}-zen5-cpu">', 1)[1].split('<div class="tile"', 1)[0]
                self.assertIn(f'{win} / {tie} / {lose} (win / tie / lose', tile)
                self.assertIn(f'vs {label}</div>', tile)
                self.assertIn(f'<b>{pct}%</b> on Zen 5 · 12 cores', self.section(vendor))
        # the strictest view keeps today's number, beside the vendors in the per-family table
        self.assertEqual(fm.percentages(m['total'])[0], 61)
        table = self.strictest().split('id="vs-table-zen5-cpu">', 1)[1].split('</table>', 1)[0]
        self.assertIn('<th>vs MKL</th><th>vs OpenBLAS</th><th>vs AOCL</th><th>vs fastest of all</th>', table)
        self.assertIn('<b>77%</b> <span class="sm">(268/34/46)</span></td><td><b>93%</b> <span class="sm">'
                      '(325/12/11)</span></td><td><b>73%</b> <span class="sm">(254/53/41)</span></td><td><b>61%</b> '
                      '<span class="sm">(211/62/75)</span>', table)

    def test_a_vendor_tile_states_its_own_arms_recording(self):
        # Review of #132: a vendor tile copied the machine's newest date and its thread range. The
        # zen5 MKL arms were recorded on 2026-11-20 and the OpenBLAS/AOCL ones later; ohtaka-cpu's
        # MKL arm is one 128T full-node row, so it has no counted thread row at all.
        fm = gen_site.family_matrix
        for m in self.machines.values():
            for vendor, v in m['vendors'].items():
                mine = [a for a in m['arms'] if a.vendor == vendor]
                self.assertEqual(v['date'], max(a.date for a in mine))
                self.assertEqual(v['commit'], max(mine, key=lambda a: a.date).commit)
                tile = self.index.split(f'<div class="tile" id="{vendor}-{m["profile"]}">', 1)[1] \
                    .split('<div class="tile"', 1)[0]
                self.assertIn(f'&middot; {v["date"]} &middot;', tile)
        zen5 = self.machines['zen5-cpu']
        self.assertNotEqual(zen5['vendors']['mkl']['date'], zen5['date'])
        mkl = self.index.split('<div class="tile" id="mkl-zen5-cpu">', 1)[1].split('<div class="tile"', 1)[0]
        self.assertIn(f'&middot; {zen5["vendors"]["mkl"]["date"]} &middot;', mkl)
        self.assertNotIn(f'&middot; {zen5["date"]} &middot;', mkl)
        # an arm that is one 128T full-node row has no counted thread row at all
        m = self.mkl_counted_nothing()
        self.assertEqual(m['vendors']['mkl']['threads'], [])
        section = gen_site.vendor_section_html('mkl', [m], gen_site.family_matrix.universe([m]), {})
        tile = section.split('<div class="tile" id="mkl-uncounted-mkl-host">', 1)[1].split('<div class="tile"', 1)[0]
        self.assertIn('no counted thread row', tile)
        self.assertNotIn('threads &middot;', tile)
        self.assertIn('128T row measures every core', tile)
        # and the across-pins point of each line is stamped with that arm's own pin and date
        across = fm.across_pins(self.history, [zen5])
        for vendor, v in zen5['vendors'].items():
            self.assertEqual((across[('zen5-cpu', vendor)][-1]['commit'], across[('zen5-cpu', vendor)][-1]['date']),
                             (v['commit'], v['date']))

    def test_an_arm_that_counted_nothing_is_measured_not_missing(self):
        # Review of #132: "not measured" means no arm, on the tile, in the CLI and in the sections
        # alike. The machine is synthetic (see `mkl_counted_nothing`): its MKL arm has cells whose
        # only row is the 128T full-node one.
        fm = gen_site.family_matrix
        m = self.mkl_counted_nothing()
        self.assertIn('mkl', m['vendors'])
        self.assertNotIn('mkl', m['missing'])
        self.assertEqual(fm.uncounted(m), ['mkl'])
        self.assertIsNone(fm.not_measured(m, 'mkl'))
        families = fm.universe([m])
        text = 'vs OpenBLAS (AOCL not measured) (MKL measured, no cell counted)'
        tile = gen_site.tile_html(m, families, {})
        self.assertIn(text, tile)
        self.assertNotIn('MKL, AOCL not measured', tile)
        # and on the recorded machines: a vendor a machine has an arm of is never listed as "not
        # measured" on its tile (what is listed is what it lacks, which changes with publication)
        for real in self.machines.values():
            real_tile = gen_site.tile_html(real, gen_site.family_matrix.universe([real]), {})
            for vendor in real['vendors']:
                label = gen_site.family_matrix.VENDOR_LABELS[vendor]
                self.assertNotRegex(real_tile, rf'\([^)]*\b{label}\b[^)]*not measured\)',
                                    (real['profile'], vendor))
        self.assertNotIn('<p class="absent', gen_site.vendor_section_html('mkl', [m], families, {}))
        out = io.StringIO()
        with mock.patch.object(fm, 'machines', return_value=[m]), \
                mock.patch.object(fm, 'unrecorded', return_value=[]), \
                contextlib.redirect_stdout(out):
            fm.main()
        cli = out.getvalue()
        self.assertIn(text, cli)
        self.assertIn('vs MKL       measured, no cell counted', cli)

    def test_grouping_by_vendor_changes_no_verdict(self):
        # #129 item 3: only the grouping changes. Every cell of the fastest-of-all view is the same
        # cell, with the same result and medians, in the section of the vendor that was fastest there.
        for m in self.machines.values():
            for family, counts in m['families'].items():
                for cell in counts['cells']:
                    mine = m['vendors'][cell['vendor']]['families'][family]['cells']
                    self.assertIn(cell, mine, (m['profile'], cell['at']))
            # and a vendor's cells are cells some arm of that vendor compared
            for vendor, v in m['vendors'].items():
                for counts in v['families'].values():
                    self.assertTrue(all(c['vendor'] == vendor for c in counts['cells']))

    def test_a_machine_missing_an_arm_has_no_tile_and_says_not_measured(self):
        # ohtaka-fat (Intel) measured MKL only: no OpenBLAS or AOCL tile or column; each section
        # names it as not measured against that vendor, and AOCL says why (an AMD-host arm).
        fm = gen_site.family_matrix
        m = self.machines['ohtaka-fat']
        self.assertEqual(list(m['vendors']), ['mkl'])
        self.assertEqual(fm.not_measured(m, 'openblas'), 'not measured against OpenBLAS')
        self.assertIn('AMD-host arm', fm.not_measured(m, 'aocl'))
        self.assertIsNone(fm.not_measured(m, 'mkl'))
        for vendor, label in (('openblas', 'OpenBLAS'), ('aocl', 'AOCL')):
            section = self.section(vendor)
            self.assertNotIn(f'id="{vendor}-ohtaka-fat"', section)
            self.assertNotIn(f'href="#{vendor}-ohtaka-fat"', section)
            absent = section.split('<p class="absent sm">', 1)[1].split('</p>', 1)[0]
            self.assertIn(f'Not measured against {label}:', absent)
            self.assertIn('<code>ohtaka-fat</code>', absent)
        self.assertIn('id="mkl-ohtaka-fat"', self.section('mkl'))
        # the MKL section may list machines that never ran the arm, but not the one that did
        self.assertNotIn('<code>ohtaka-fat</code>', ''.join(self.section('mkl').split('<p class="absent')[1:]))
        # independent of the recorded data: drop zen5's AOCL arm and its AOCL section loses the tile
        zen5 = self.machines['zen5-cpu']
        cut = dict(zen5, vendors={v: c for v, c in zen5['vendors'].items() if v != 'aocl'})
        families = fm.universe([cut])
        section = gen_site.vendor_section_html('aocl', [cut], families, {})
        self.assertNotIn('<div class="tile"', section)
        self.assertNotIn('<table class="share">', section)
        self.assertIn('Not measured against AOCL: Zen 5 · 12 cores <code>zen5-cpu</code>', section)
        self.assertIn('No machine measured AOCL.', section)
        self.assertIn('<div class="tile" id="mkl-zen5-cpu">', gen_site.vendor_section_html('mkl', [cut], families, {}))
        # and the CLI says the same
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fm.main()
        cli = out.getvalue().split('ohtaka-fat ', 1)[1]
        self.assertIn('vs OpenBLAS  not measured against OpenBLAS', cli)

    def test_the_page_opens_with_the_faer_section(self):
        # #150: the comparison the campaign is named for is the first thing on the page, and it is
        # built the way the vendor sections are (`family_matrix.by_faer` = `tally` with the faer row
        # as the opponent), so a machine that recorded the row has a tile and a matrix column there.
        fm = gen_site.family_matrix
        section = self.section('faer')
        self.assertIn('<h2>vs upstream faer</h2>', section)
        recorded = [p for p, m in self.machines.items() if m['faer']['arms']]
        self.assertEqual(re.findall(r'<div class="tile" id="faer-([^"]+)">', section), recorded)
        head = section.split('<table class="share">', 1)[1].split('</thead>', 1)[0]
        self.assertEqual(re.findall(r'<a href="#faer-([^"]+)">', head), recorded)
        # the rule the section counts under is stated on the page
        self.assertIn('counted once per machine', section)
        self.assertIn('the arm in MKL, OpenBLAS, AOCL order stands for it', section)
        # the counts, the headline and the CLI are the section's own numbers
        for m in self.machines.values():
            faer = m['faer']
            if not faer['arms']:
                continue
            s = fm.percentages(faer['total'])
            t = faer['total']
            tile = section.split(f'<div class="tile" id="faer-{m["profile"]}">', 1)[1] \
                .split('<div class="tile"', 1)[0]
            self.assertIn(f'{s[0]}% <span class="unit">win</span>', tile)
            self.assertIn(f'{t["win"]} / {t["tie"]} / {t["lose"]} (win / tie / lose of '
                          f'{t["win"] + t["tie"] + t["lose"]} cells) &middot; vs faer', tile)
            self.assertIn(f'<b>{s[0]}%</b>', section)
        # a machine none of whose arms recorded the faer row has no tile and is named instead
        absent = [p for p, m in self.machines.items() if not m['faer']['arms']]
        self.assertTrue(absent)
        note = section.split('<p class="absent sm">', 1)[1].split('</p>', 1)[0]
        for profile in absent:
            self.assertNotIn(f'id="faer-{profile}"', section)
            self.assertIn(f'<code>{profile}</code>', note)
        self.assertIn('recorded a <code>faer</code> row beside a colmat row', note)
        # the CLI says the same, on the faer line under each machine
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fm.main()
        cli = out.getvalue()
        for m in self.machines.values():
            faer = m['faer']
            if not faer['arms']:
                self.assertIn('vs faer      no faer row recorded', cli)
                continue
            s = fm.percentages(faer['total'])
            t = faer['total']
            self.assertIn(f'vs faer      win {s[0]}% / tie {s[1]}% / lose {s[2]}% · '
                          f'{t["win"]}/{t["tie"]}/{t["lose"]} cells', cli)
        # and the per-family table gives the faer column first
        self.assertIn('family             vs faer', cli)

    def test_the_faer_section_counts_one_cell_per_machine(self):
        # #150 item 3: each vendor arm is its own process with its own faer and colmat rows, so the
        # same cell can appear in up to three arms. The faer view counts it once, under the arm in
        # vendor_rank order that recorded it. The arms below are the recorded evo2 MKL arms under
        # each vendor's name: same rows, so every arm carries every cell.
        fm = gen_site.family_matrix
        mkl = [a for a in self.machines['evo2-zen5-16c']['arms'] if a.vendor == 'mkl']
        self.assertGreater(len(mkl), 1)  # two suites, each its own process and its own cells

        class Copy:
            def __init__(self, arm, vendor):
                self.arm = arm
                self.vendor = vendor

            def __getattr__(self, name):
                return getattr(self.arm, name)

        alone, _ = fm.tally(mkl, opponent=fm.FAER)
        for order in (('mkl', 'openblas', 'aocl'), ('aocl', 'openblas', 'mkl')):
            arms = [Copy(arm, vendor) for vendor in order for arm in mkl]
            families, compared = fm.tally(arms, opponent=fm.FAER)
            self.assertEqual(families, alone, order)
            cells = [c for counts in families.values() for c in counts['cells']]
            self.assertEqual(len(cells), len({c['at'] for c in cells}))
            self.assertEqual({c['vendor'] for c in cells}, {'mkl'})
            self.assertEqual(sum(c['win'] + c['tie'] + c['lose'] for c in families.values()),
                             len(cells))
            self.assertEqual(compared, ['mkl'])
        # and the recording itself: only the MKL arm carries the faer row there, so the machine's
        # faer cells are exactly that arm's
        self.assertEqual(self.machines['evo2-zen5-16c']['faer']['arms'], ['mkl'])
        self.assertEqual(self.machines['evo2-zen5-16c']['faer']['families'], alone)

    def test_a_family_with_no_vendor_route_is_still_compared_with_faer(self):
        # #150 item 4: `full_piv_lu` and `triangular_solve` have no vendor row on the machines whose
        # arms never measured that route (the strictest matrix dashes them), but every recorded page
        # carries the faer row, so the faer section compares them there.
        fm = gen_site.family_matrix
        rows = dict(re.findall(r'<th scope="row">([^<]+)</th>(.*?)</tr>',
                               self.section('faer').split('<table class="share">', 1)[1]
                               .split('</table>', 1)[0]))
        strictest = dict(re.findall(r'<th scope="row">([^<]+)</th>(.*?)</tr>',
                                    self.strictest().split('<table class="share">', 1)[1]
                                    .split('</table>', 1)[0]))
        columns = [p for p, m in self.machines.items() if m['faer']['arms']]
        for family in ('triangular_solve', 'full_piv_lu'):
            with self.subTest(family=family):
                # zen5-cpu's column: dashed "no vendor cell" in the strictest view (its arms never
                # measured the family against a vendor), counted against faer
                strictest_cell = re.findall(r'<td class="([^"]+)"[^>]*>(?:<a [^>]*>)?([^<]*)<',
                                            strictest[family])[0]
                self.assertEqual(strictest_cell, ('na', 'no vendor cell'))
                faer_cells = re.findall(r'<td class="([^"]+)"[^>]*>(?:<a [^>]*>)?([^<]*)<',
                                        rows[family])
                self.assertEqual(len(faer_cells), len(columns))
                for (cls, text), profile in zip(faer_cells, columns):
                    counts = self.machines[profile]['faer']['families'][family]
                    self.assertIn(cls, ('w', 't', 'l'), (profile, text))
                    self.assertTrue(text.startswith(f'{fm.percentages(counts)[0]}%'), (profile, text))
        # every family is a row of the matrix, so the section covers 12 of 12
        self.assertEqual(list(rows), list(fm.FAMILY_ORDER))
        # householder_apply is recorded but has no row inside the cell rule: the cell says so with
        # the faer wording, and the family is not hidden
        self.assertIn('<td class="na" title="no faer cell (recorded; no row inside the cell rule',
                      rows['householder_apply'])
        self.assertNotIn('no vendor cell', rows['householder_apply'])
        self.assertEqual(fm.absence(self.machines['zen5-cpu'], 'householder_apply', 'faer'),
                         'no faer cell (recorded; no row inside the cell rule: F order, f64/c64, every '
                         'dimension >= 256, batch 1, kernel route)')
        # the loss list is the tally's own losing cells, not a second code path
        self.assertEqual(fm.regressions(self.machines['zen5-cpu']['arms'], opponent=fm.FAER),
                         self.machines['zen5-cpu']['regressions'])
        self.assertTrue(any(c['at'][0] == 'triangular_solve'
                            for c in self.machines['zen5-cpu']['regressions']))

    def test_the_faer_section_lists_the_regressions_against_upstream(self):
        # #150 item 5: the cells colmat loses to its own baseline are on the landing page, largest
        # ratio first, each linked to the recorded page that states it -- not only in a 5,000-line
        # per-run page.
        fm = gen_site.family_matrix
        section = self.section('faer')
        body = section.split('<table class="regressions">', 1)[1].split('</table>', 1)[0]
        rows = re.findall(r'<tr>(.*?)</tr>', body)[1:]
        expected = sorted(((m['profile'], c) for m in self.machines.values()
                           for c in m['regressions']),
                          key=lambda r: (-r[1]['ratio'], str(r[1]['at'])))
        self.assertTrue(expected)
        self.assertEqual(len(rows), len(expected))
        self.assertEqual([r[1]['ratio'] for r in expected],
                         sorted((c['ratio'] for _, c in expected), reverse=True))
        pages = {}
        for row, (profile, cell) in zip(rows, expected):
            family, shape, dtype, threads = cell['at']
            self.assertEqual(cell['result'], 'lose')
            self.assertGreater(cell['ratio'], 1)
            self.assertIn(f'<code>{profile}</code>', row)
            self.assertIn(f'<td>{family}</td>', row)
            self.assertIn(f'{threads}T', row)
            self.assertIn(str(shape[0]), row)
            self.assertIn(f'{cell["colmat_ms"]:.3g}', row)
            self.assertIn(f'{cell["opponent_ms"]:.3g}', row)
            self.assertIn(f'{cell["ratio"]:.2f}&times;', row)
            self.assertIn(gen_site._page_href(cell['page']), row)
            pages.setdefault(cell['page'], (ROOT / cell['page']).read_text())
        # the linked pages state the loss themselves, under the faer row's name
        for text in pages.values():
            self.assertRegex(text, r'slower than `faer(-upstream)?`')
        # every loss the tally counts against faer is listed, and nothing else is
        counted = sum(c['lose'] for m in self.machines.values() for c in m['faer']['families'].values())
        self.assertEqual(len(expected), counted)
        for m in self.machines.values():
            if not m['faer']['arms']:
                continue
            self.assertEqual(m['faer']['total']['lose'], len(m['regressions']))

    def test_how_the_numbers_are_made(self):
        method = self.index.split('<h2 id="method">', 1)[1].split('<h2', 1)[0]
        toolkit = re.search(r'campaign-toolkit@([0-9a-f]{40})', (ROOT / 'requirements.txt').read_text())
        pin = rev_file_value((ROOT / gen_site.PIN).read_text())
        for words in ('scripts/gen_site.py', 'scripts/family_matrix.py', 'run.yaml', toolkit.group(1),
                      pin, 'scripts/setup_extern_deps.sh', 'comparison_verdict', 'floored at 5%',
                      'Noise floor', 'os-shared'):
            self.assertIn(words, method)
        # The OS-SHARED caveat was read from the keyaki-os-shared suite declaration; that suite is
        # removed with its retired profile (docs/keyaki-retired.md), so no live suite carries it.
        self.assertNotIn('OS-SHARED, NOT COMPARABLE WITH THE 60T ROW', method)


if __name__ == '__main__':
    unittest.main()
