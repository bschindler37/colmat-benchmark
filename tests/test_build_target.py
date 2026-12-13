"""A build names its compiler target, or it is refused (#153).

One `-C target-cpu` is one kernel: the same `mul_add` becomes `zmm` code with six accumulators under
`znver5` and YMM code with 129 stack accesses at the toolchain's baseline. Nothing used to record
which one a page was built with, so two pages behind one library could be two kernels. The rule
(`scripts/build_target.py`) is: the profile's `targets:` declaration in `benchmarks/profiles.yaml`,
or the flag, and `default` is a declaration like any other -- never a silent fall-back. The build
script refuses it after the fact; the recorder refuses it before the allocation, and exports the
target for the build, which is what puts it in the run's `build.toolchain` and `build-info.json`.
"""
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_target  # noqa: E402
import gen_index  # noqa: E402
import record_run  # noqa: E402
from campaign_toolkit import descriptor, hostinfo  # noqa: E402

BUILD_SCRIPT = ROOT / 'scripts/build_for_faer_rev.sh'


def declared_profiles():
    """`{name: entry}` of the profiles `benchmarks/profiles.yaml` declares inline."""
    doc = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
    return {entry['name']: entry for entry in doc['profiles'] if not isinstance(entry, str)}


def listed_profiles():
    """Every profile a suite lists, required or optional: a build can be recorded under any."""
    names = set()
    for path in sorted((ROOT / 'benchmarks/suites').glob('*.yaml')):
        suite = yaml.safe_load(path.read_text())
        names.update(suite.get('required_profiles') or [])
        names.update(suite.get('optional_profiles') or [])
    return names


def profiles_file(tmp, targets):
    """A `profiles.yaml` that declares only `targets`."""
    path = pathlib.Path(tmp) / 'benchmarks/profiles.yaml'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({'targets': targets}))
    return path


class BuildTargetRuleTest(unittest.TestCase):
    def test_a_build_that_names_no_target_is_refused_naming_the_flag(self):
        with self.assertRaises(build_target.Refusal) as caught:
            build_target.resolve(None)
        message = str(caught.exception)
        self.assertIn('does not name its compiler target', message)
        self.assertIn('--target-profile <profile>', message)
        self.assertIn('--target-cpu', message)
        self.assertIn('benchmarks/profiles.yaml', message)

    def test_the_profile_declaration_is_the_target_a_build_uses(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5',
                                                 'target_features': '+avx512f'}})
            resolved = build_target.resolve('probe', path=path)
        self.assertEqual((resolved['target_cpu'], resolved['target_features']),
                         ('znver5', '+avx512f'))
        self.assertEqual(resolved['source'], 'profile:probe')
        self.assertEqual(resolved['flags'], ['-C target-cpu=znver5', '-C target-feature=+avx512f'])

    def test_default_is_a_declaration_and_adds_no_flag(self):
        # `default` says "the toolchain's own baseline" on purpose; it is recorded, not guessed.
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default',
                                                 'target_features': 'default'}})
            resolved = build_target.resolve('probe', path=path, rustflags='-C link-arg=-Wl,-z,now')
        self.assertEqual(resolved['target_cpu'], 'default')
        self.assertEqual(resolved['flags'], [])
        self.assertEqual(resolved['rustflags'], '-C link-arg=-Wl,-z,now')

    def test_a_profile_that_declares_nothing_is_refused_naming_the_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.resolve('probe', path=path)
        self.assertIn("profile 'probe' declares no `targets.probe.target_cpu`",
                      str(caught.exception))

    def test_a_flag_overrides_the_declaration(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            resolved = build_target.resolve('probe', target_cpu='znver5', path=path)
        self.assertEqual(resolved['target_cpu'], 'znver5')
        self.assertEqual(resolved['source'], 'flag')

    def test_an_inherited_rustflags_naming_another_target_is_refused_not_appended(self):
        # Two targets in one command line is a binary nobody can state: cargo takes the last, and
        # the record would name the first.
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.resolve('probe', path=path, rustflags='-C target-cpu=znver5')
        self.assertIn('RUSTFLAGS asks for `-C target-cpu=znver5`', str(caught.exception))
        self.assertIn("profile 'probe' names `default`", str(caught.exception))

    def test_the_encoded_rustflags_are_read_the_same_way(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5'}})
            agreed = build_target.resolve(
                'probe', path=path, encoded_rustflags='-C\x1flink-arg=-Wl,-z,now\x1f-C\x1ftarget-cpu=znver5')
            self.assertEqual(agreed['encoded_rustflags'],
                             '-C\x1flink-arg=-Wl,-z,now\x1f-C\x1ftarget-cpu=znver5')
            with self.assertRaises(build_target.Refusal):
                build_target.resolve('probe', path=path,
                                     encoded_rustflags='-C\x1ftarget-cpu=default')

    def test_empty_encoded_rustflags_returns_none_so_callers_unset_it(self):
        # Cargo prefers a set-but-empty CARGO_ENCODED_RUSTFLAGS over RUSTFLAGS, so resolve()
        # returns None rather than '' and callers unset the variable instead of letting cargo drop
        # a declared non-default target.
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5'}})
            resolved = build_target.resolve('probe', path=path, encoded_rustflags='')
        self.assertIsNone(resolved['encoded_rustflags'])
        self.assertEqual(resolved['rustflags'], '-C target-cpu=znver5')

    def test_space_separated_codegen_target_flags_are_parsed_and_refused(self):
        kept, found = build_target.split_flags(
            ['-C', 'link-arg=-Wl,-z,now', '-C', 'target-cpu', 'znver2',
             '--codegen', 'target-feature', '+avx2'])
        self.assertEqual(kept, ['-C', 'link-arg=-Wl,-z,now'])
        self.assertEqual(found, {'cpu': 'znver2', 'features': '+avx2'})
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'znver5'}})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.resolve('probe', path=path, rustflags='-C target-cpu znver2')
            self.assertIn('RUSTFLAGS asks for `-C target-cpu=znver2`', str(caught.exception))
            with self.assertRaises(build_target.Refusal):
                build_target.resolve('probe', path=path,
                                     encoded_rustflags='-C\x1ftarget-cpu\x1fznver2')
            agreed = build_target.resolve('probe', path=path,
                                          rustflags='-C link-arg=-Wl,-z,now -C target-cpu znver5')
            self.assertEqual(agreed['rustflags'], '-C link-arg=-Wl,-z,now -C target-cpu=znver5')

    def test_the_declaration_names_the_two_values_the_profile_schema_does_not_carry(self):
        doc = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
        for name, entry in sorted(doc['targets'].items()):
            with self.subTest(profile=name):
                self.assertEqual(set(entry) - {'target_cpu', 'target_features', 'notes'}, set())
                self.assertIn(entry['target_cpu'], ('default', 'znver2', 'znver5', 'cascadelake'))

    def test_every_profile_a_suite_lists_declares_a_target(self):
        # Otherwise the refusal only appears at record time, after the allocation.
        targets = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())['targets']
        for name in sorted(listed_profiles()):
            with self.subTest(profile=name):
                self.assertIn(name, targets, f'{name} is listed by a suite but declares no target')
                self.assertTrue(targets[name]['target_cpu'])

    def test_a_declaration_with_an_unknown_key_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default', 'target_cp': 'x'}})
            with self.assertRaises(build_target.Refusal) as caught:
                build_target.declared('probe', path)
        self.assertIn('unknown key', str(caught.exception))

    def test_the_command_line_prints_the_assignments_the_build_record_carries(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            out = subprocess.run([sys.executable, str(ROOT / 'scripts/build_target.py'),
                                  '--target-profile', 'probe', '--target-cpu', 'znver5',
                                  '--target-features', '+avx512f', '--profiles-file', str(path)],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn('BUILD_TARGET_CPU=znver5', out)
        self.assertIn('BUILD_TARGET_FEATURES=+avx512f', out)
        self.assertIn('BUILD_TARGET_SOURCE=flag', out)
        self.assertIn('RUSTFLAGS=', out)

    def test_the_build_script_refuses_a_target_it_was_not_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_file = pathlib.Path(tmp) / 'pin.env'
            # The script calls `python3` for its rule; keep the interpreter that runs this test.
            env = {**os.environ, 'FBENCH_PROFILE': '', 'RUSTFLAGS': '',
                   'PATH': f"{pathlib.Path(sys.executable).parent}:{os.environ['PATH']}"}
            env.pop('CARGO_ENCODED_RUSTFLAGS', None)
            env.pop('FBENCH_TARGET_CPU', None)
            env.pop('FBENCH_TARGET_FEATURES', None)
            env.pop('FBENCH_PYTHON', None)
            done = subprocess.run(
                ['bash', str(BUILD_SCRIPT), '--checkout', f'{tmp}/fork',
                 '--upstream', f'{tmp}/upstream', '--vendor', 'none', '--out', str(out_file)],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('--target-profile <profile>', done.stderr)
            self.assertIn('--target-cpu', done.stderr)
            self.assertIn('colmat-benchmark#153', done.stderr)
            self.assertFalse(out_file.exists(), 'a refused build wrote a build record')

    def test_the_build_script_names_the_interpreter_when_pyyaml_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake_py = pathlib.Path(tmp) / 'no-yaml-python'
            fake_py.write_text('#!/bin/sh\nexit 1\n')
            fake_py.chmod(0o755)
            out_file = pathlib.Path(tmp) / 'pin.env'
            env = {**os.environ, 'FBENCH_PYTHON': str(fake_py)}
            done = subprocess.run(
                ['bash', str(BUILD_SCRIPT), '--checkout', f'{tmp}/fork',
                 '--upstream', f'{tmp}/upstream', '--vendor', 'none', '--out', str(out_file),
                 '--target-profile', 'ohtaka-fat'],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn(str(fake_py), done.stderr)
            self.assertIn('PyYAML', done.stderr)
            self.assertIn('FBENCH_PYTHON', done.stderr)
            self.assertNotIn('Traceback', done.stderr)
            self.assertFalse(out_file.exists())

    def test_the_build_script_names_missing_interpreter(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_file = pathlib.Path(tmp) / 'pin.env'
            env = {**os.environ, 'FBENCH_PYTHON': 'definitely-no-such-python3'}
            done = subprocess.run(
                ['bash', str(BUILD_SCRIPT), '--checkout', f'{tmp}/fork',
                 '--upstream', f'{tmp}/upstream', '--vendor', 'none', '--out', str(out_file),
                 '--target-profile', 'ohtaka-fat'],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn('definitely-no-such-python3', done.stderr)
            self.assertIn('PyYAML', done.stderr)
            self.assertFalse(out_file.exists())


class RecorderExportsTheTargetTest(unittest.TestCase):
    """The recorder's half: what the build inherits is what the run's build record carries."""

    def test_the_declared_target_reaches_the_run_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'znver5', 'target_features': '+avx512f'}})
            with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'CARGO_ENCODED_RUSTFLAGS': ''}):
                with redirect_stderr(io.StringIO()):
                    record_run.apply_target({'name': 'probe'}, tmp, environ=os.environ)
                # Empty CARGO_ENCODED_RUSTFLAGS must be unset so cargo does not ignore RUSTFLAGS.
                self.assertNotIn('CARGO_ENCODED_RUSTFLAGS', os.environ)
                # hostinfo.toolchain() is what campaign_toolkit.record_run writes as
                # `build.toolchain`, from the environment the build inherits.
                toolchain = hostinfo.toolchain()
        self.assertEqual(toolchain['target_cpu'], 'znver5')
        self.assertIn('target-feature=+avx512f', toolchain['rustflags'])

    def test_record_run_accepts_target_cpu_and_target_features_passthrough(self):
        cpu, features, rest = record_run.pop_target_flags(
            ['zen5-cpu', 'colmat-kernels', '--target-cpu', 'znver5',
             '--target-features=+avx512f', '--vendor', 'mkl'])
        self.assertEqual((cpu, features), ('znver5', '+avx512f'))
        self.assertEqual(rest, ['zen5-cpu', 'colmat-kernels', '--vendor', 'mkl'])

        seen_argv, seen_env = [], {}

        def fake_recorder(argv, root=None):
            seen_argv.extend(argv)
            seen_env.update(os.environ)
            return 0

        # `zen5-cpu` is undeclared in `targets:`, so without `--target-cpu` it is refused; passing
        # `--target-cpu default` satisfies the refusal and forwards the target to the build script.
        with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'FBENCH_TARGET_CPU': 'stale'}, clear=False), \
                mock.patch.object(record_run, 'record_run_main', fake_recorder), \
                mock.patch.object(record_run, 'require_host'), \
                mock.patch.object(record_run, 'apply_placement'), \
                redirect_stderr(io.StringIO()):
            os.environ.pop('CARGO_ENCODED_RUSTFLAGS', None)
            rc = record_run.main(['zen5-cpu', '--target-cpu', 'default', '--no-publish'], root=ROOT)
        self.assertEqual(rc, 0)
        self.assertEqual(seen_argv, ['zen5-cpu', '--no-publish'])
        self.assertEqual(seen_env['FBENCH_TARGET_CPU'], 'default')
        # Re-resolving as build_for_faer_rev.sh does agrees idempotently with source='flag'.
        re_resolved = build_target.resolve(
            seen_env['FBENCH_PROFILE'], target_cpu=seen_env.get('FBENCH_TARGET_CPU'),
            target_features=seen_env.get('FBENCH_TARGET_FEATURES'),
            rustflags=seen_env.get('RUSTFLAGS', ''), path=ROOT / 'benchmarks/profiles.yaml')
        self.assertEqual((re_resolved['target_cpu'], re_resolved['source']), ('default', 'flag'))

    def test_record_run_drops_stale_ambient_target_env_when_no_flag_is_passed(self):
        seen_env = {}

        def fake_recorder(argv, root=None):
            seen_env.update(os.environ)
            return 0

        with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'FBENCH_TARGET_CPU': 'znver5'}, clear=False), \
                mock.patch.object(record_run, 'record_run_main', fake_recorder), \
                mock.patch.object(record_run, 'require_host'), \
                mock.patch.object(record_run, 'apply_placement'), \
                redirect_stderr(io.StringIO()):
            os.environ.pop('CARGO_ENCODED_RUSTFLAGS', None)
            rc = record_run.main(['ohtaka-fat', '--no-publish'], root=ROOT)
        self.assertEqual(rc, 0)
        self.assertNotIn('FBENCH_TARGET_CPU', seen_env)
        self.assertEqual(seen_env['RUSTFLAGS'], '')

    def test_a_default_target_exports_no_flag_and_records_no_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            with mock.patch.dict(os.environ, {'RUSTFLAGS': '', 'CARGO_ENCODED_RUSTFLAGS': ''}):
                with redirect_stderr(io.StringIO()):
                    record_run.apply_target({'name': 'probe'}, tmp, environ=os.environ)
                self.assertEqual(hostinfo.toolchain()['target_cpu'], None)

    def test_the_recorder_refuses_a_profile_with_no_declared_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {})
            with self.assertRaises(SystemExit) as caught, redirect_stderr(io.StringIO()):
                record_run.apply_target({'name': 'missing'}, tmp, environ={})
        self.assertIn('--target-cpu', str(caught.exception.code))
        self.assertIn('Nothing was written', str(caught.exception.code))

    def test_the_recorder_refuses_a_contradicting_ambient_target_before_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            profiles_file(tmp, {'probe': {'target_cpu': 'default'}})
            environ = {'RUSTFLAGS': '-C target-cpu=znver5'}
            with self.assertRaises(SystemExit) as caught, redirect_stderr(io.StringIO()):
                record_run.apply_target({'name': 'probe'}, tmp, environ=environ)
            self.assertEqual(environ['RUSTFLAGS'], '-C target-cpu=znver5')
        self.assertIn('RUSTFLAGS asks for', str(caught.exception.code))

    def test_record_run_help_lists_shim_options(self):
        done = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/record_run.py'), '--help'],
            capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        for flag in ('--allow-sub-frozen', '--target-cpu', '--target-features'):
            self.assertIn(flag, done.stdout)
        # `--help` is honoured even alongside flags that would otherwise be refused.
        done_with_sub = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/record_run.py'), '--reps', '1', '-h'],
            capture_output=True, text=True)
        self.assertEqual(done_with_sub.returncode, 0, done_with_sub.stderr)
        self.assertIn('--allow-sub-frozen', done_with_sub.stdout)


class IndexShowsATargetChangeTest(unittest.TestCase):
    """A cell whose pages disagree about the target says so, row by row (#153)."""

    def page(self, tmp, name, cpu=None, features=None):
        run_dir = pathlib.Path(tmp) / name
        run_dir.mkdir()
        if cpu is not None:
            (run_dir / 'build-info.json').write_text(json.dumps(
                {'pin': {'BUILD_TARGET_CPU': cpu, 'BUILD_TARGET_FEATURES': features}}))
        return {'suite': 's', 'profile': 'p', 'vendor': 'mkl', 'run_dir': run_dir,
                'status': 'current', 'commit': '81560db94498', 'upstream': '0539947ffb75',
                'version': '0.34.0', 'date': '2026-12-07', 'coverage': 'full', 'page': f'r/{name}.md'}

    def test_a_cell_with_one_target_carries_no_mark(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'default')]
            gen_index.annotate(pages)
        self.assertEqual([p['target_note'] for p in pages], ['', ''])

    def test_a_cell_with_two_targets_marks_every_row_with_its_own(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'znver5')]
            gen_index.annotate(pages)
            rows = [gen_index._row(p, True) for p in pages]
        self.assertIn('**target: `default`**', rows[0])
        self.assertIn('**target: `znver5`**', rows[1])
        self.assertIn('current; **target: `default`**', rows[0])

    def test_a_page_recorded_before_the_target_record_says_unrecorded(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'znver5'), self.page(tmp, 'b')]
            gen_index.annotate(pages)
        self.assertIn('**target: unrecorded**', pages[1]['target_note'])

    def test_the_cells_are_separate_so_two_profiles_are_not_a_target_change(self):
        with tempfile.TemporaryDirectory() as tmp:
            pages = [self.page(tmp, 'a', 'default'), self.page(tmp, 'b', 'znver5')]
            pages[1]['profile'] = 'other'
            gen_index.annotate(pages)
        self.assertEqual([p['target_note'] for p in pages], ['', ''])

    def test_later_pages_with_same_target_drop_the_mark_and_index_omits_history_only_legend(self):
        descriptor.set_root(ROOT)
        pin_lib, pin_up = 'a' * 40, 'b' * 40
        with tempfile.TemporaryDirectory() as tmp:
            old = self.page(tmp, 'a', 'default')
            mid = self.page(tmp, 'b', 'znver5')
            cur = self.page(tmp, 'c', 'znver5')
            for page, commit, ts in ((old, '1' * 40, '2026-12-01T00:00:00Z'),
                                     (mid, '2' * 40, '2026-12-05T00:00:00Z'),
                                     (cur, pin_lib, '2026-12-10T00:00:00Z')):
                page.update(
                    suite='colmat-kernels', profile='ohtaka-cpu', vendor='mkl', required=True,
                    commit=commit[:12], library_commit=commit, upstream=pin_up[:12],
                    upstream_commit=pin_up, upstream_ref='faer-v0.24.4', upstream_version='0.24.4',
                    date=ts[:10], timestamp=ts, below_baseline=[], boost_on=False,
                    behind=0, stale_after=10, unattributed=False,
                    sort_key=(ts, commit[:12], pin_up[:12]),
                )
            pages = [old, mid, cur]
            gen_index.annotate(pages)
            # Only the transition (old -> mid) is marked; `cur` agrees with its predecessor `mid`.
            self.assertIn('**target: `default`**', old['target_note'])
            self.assertIn('**target: `znver5`**', mid['target_note'])
            self.assertEqual(cur['target_note'], '')
            declared = [{'suite': 'colmat-kernels', 'profile': 'ohtaka-cpu', 'vendor': 'mkl', 'required': True}]
            refs = {'library': pin_lib, 'upstream': pin_up}
            index_text = gen_index.render(pages, declared, refs, '2026-12-10T00:00:00Z', refs)
            history_text = gen_index.render_history(pages, declared, refs, '2026-12-10T00:00:00Z', refs)
        self.assertNotIn('**target:', index_text)
        self.assertNotIn(gen_index.TARGET_NOTE[0], index_text)
        self.assertIn(gen_index.TARGET_NOTE[0], history_text)

    def test_the_run_record_is_where_the_target_is_read_from(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / 'build-info.json').write_text(json.dumps(
                {'pin': {'BUILD_TARGET_CPU': 'default', 'BUILD_TARGET_FEATURES': 'default'}}))
            self.assertEqual(gen_index.read_target(run_dir), ('default', 'default'))
            (run_dir / 'build-info.json').unlink()
        self.assertEqual(gen_index.read_target(run_dir), (None, None))


if __name__ == '__main__':
    unittest.main()
