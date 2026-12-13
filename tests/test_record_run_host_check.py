"""The write path refuses a host its profile does not describe; no build or measurement.

`zen2-cpu` declares 128 logical cores with SMT on; the measurement host as it is
measured today reports 64 logical with SMT off. The recorder used to accept that
pair and file the run under `zen2-cpu` (faer-benchmark#55), so the host check must
fail before the recorder writes anything, and pass on the machine the profile
actually describes.
"""
import contextlib
import io
import os
import pathlib
import shutil
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import record_run  # noqa: E402
from campaign_toolkit import hostinfo  # noqa: E402

CPU = 'sys/devices/system/cpu'


def sysfs(root, online, smt=None, siblings=None):
    """A sysfs tree holding `online` CPUs, an SMT switch and, optionally, a sibling map."""
    cpu = pathlib.Path(root) / CPU
    (cpu / 'smt').mkdir(parents=True, exist_ok=True)
    (cpu / 'online').write_text(online + '\n')
    if smt is not None:
        (cpu / 'smt/active').write_text(smt + '\n')
    for n, group in (siblings or {}).items():
        path = cpu / f'cpu{n}/topology'
        path.mkdir(parents=True, exist_ok=True)
        (path / 'thread_siblings_list').write_text(group + '\n')
    return str(root)


def profile(name):
    for entry in yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())['profiles']:
        if not isinstance(entry, str) and entry['name'] == name:
            return entry
    if name in ('zen2-cpu', 'evo2-zen5-16c'):
        from campaign_toolkit import descriptor
        return descriptor.shared_profile(name)
    raise AssertionError(f'no profile {name}')


class RecordRunHostCheckTest(unittest.TestCase):
    def test_the_host_the_profile_describes_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = sysfs(tmp, '0-63', '0', {0: '0', 63: '63'})
            record_run.require_host(profile('zen2-64-smt-off'), host)  # no SystemExit

    def test_evo2_smt_off_profile_accepts_16_logical_smt_off_and_refuses_smt_on(self):
        with tempfile.TemporaryDirectory() as tmp:
            smt_off = sysfs(pathlib.Path(tmp) / 'off', '0-15', '0', {n: str(n) for n in range(16)})
            smt_on = sysfs(pathlib.Path(tmp) / 'on', '0-31', '1', {n: f'{n % 16},{n % 16 + 16}' for n in range(32)})
            record_run.require_host(profile('evo2-zen5-16c-smt-off'), smt_off)
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('evo2-zen5-16c'), smt_off)
            self.assertIn('declared 32 logical / smt on, measured 16 logical / smt off', str(raised.exception))
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('evo2-zen5-16c-smt-off'), smt_on)
            self.assertIn('declared 16 logical / smt off, measured 32 logical / smt on', str(raised.exception))

    def test_the_development_host_is_still_accepted(self):
        """`zen5-cpu` declares SMT on with a sibling offset of 12: its own host must pass."""
        with tempfile.TemporaryDirectory() as tmp:
            host = sysfs(tmp, '0-23', '1', {0: '0,12', 4: '4,16', 23: '11,23'})
            record_run.require_host(profile('zen5-cpu'), host)

    def test_a_host_with_another_logical_count_and_smt_state_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = sysfs(tmp, '0-63', '0')
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('zen2-cpu'), host)
            self.assertIn('declared 128 logical / smt on, measured 64 logical / smt off',
                          str(raised.exception))
            self.assertIn('Nothing was written', str(raised.exception))

    def test_the_other_direction_is_refused_too(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = sysfs(tmp, '0-127', '1')
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('zen2-64-smt-off'), host)
            self.assertIn('declared 64 logical / smt off, measured 128 logical / smt on',
                          str(raised.exception))

    def test_a_host_whose_sibling_map_differs_is_refused(self):
        """The same rule `idle_cpus.py check --profile` enforces with its exit 4."""
        with tempfile.TemporaryDirectory() as tmp:
            host = sysfs(tmp, '0-127', '1', {0: '0,1', 64: '64,65'})
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('zen2-cpu'), host)
            self.assertIn('cpu0 has siblings 0-1 here, the profile 0,64',
                          str(raised.exception))

    def test_a_profile_without_an_smt_block_only_checks_the_count(self):
        bare = dict(profile('zen2-64-smt-off'))
        del bare['smt']
        with tempfile.TemporaryDirectory() as tmp:
            record_run.require_host(bare, sysfs(tmp, '0-63', '0'))
        with tempfile.TemporaryDirectory() as tmp:
            record_run.require_host(bare, sysfs(tmp, '0-63', '1'))
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(bare, sysfs(tmp, '0-31', '0'))
            self.assertIn('smt undeclared', str(raised.exception))

    def test_smt_is_read_from_the_sibling_map_where_the_kernel_exposes_no_switch(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(record_run.measured(sysfs(tmp, '0-127', None, {0: '0,64', 64: '0,64'})),
                             (128, 'on', {0: [0, 64], 64: [0, 64]}))
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(record_run.measured(sysfs(tmp, '0-63', 'notsupported', {0: '0'})),
                             (64, 'off', {0: [0]}))

    def test_a_host_with_no_topology_is_refused_rather_than_assumed(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit) as raised:
                record_run.require_host(profile('zen2-64-smt-off'), tmp)
            self.assertIn('cannot check this host', str(raised.exception))

    def test_two_profile_names_in_the_arguments_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            campaign = campaign_root(tmp)
            host = sysfs(pathlib.Path(tmp) / 'host', '0-63', '0')
            with self.assertRaises(SystemExit) as raised:
                record_run.main(['zen2-64-smt-off', 'faer-kernels', '--label', 'zen2-cpu'],
                                root=campaign, host_root=host)
            self.assertIn('name more than one hardware profile', str(raised.exception))

    def test_a_mismatch_writes_nothing_and_a_match_reaches_the_recorder(self):
        """The refusal comes before the recorder, so a mismatch leaves no run directory behind."""
        with tempfile.TemporaryDirectory() as tmp:
            campaign = campaign_root(tmp)
            mismatch = sysfs(pathlib.Path(tmp) / 'mismatch', '0-63', '0')
            match = sysfs(pathlib.Path(tmp) / 'match', '0-63', '0')

            with self.assertRaises(SystemExit) as raised:
                record_run.main(['zen2-cpu', 'faer-kernels'], root=campaign, host_root=mismatch)
            self.assertIn('measured 64 logical / smt off', str(raised.exception))
            self.assertFalse((campaign / 'data').exists())
            self.assertFalse((campaign / 'target').exists())

            os.environ.pop('FBENCH_PROFILE', None)
            with mock.patch.object(record_run, 'record_run_main', return_value=0) as recorder:
                code = record_run.main(['zen2-64-smt-off', 'faer-kernels'], root=campaign,
                                       host_root=match)
            self.assertEqual(code, 0)
            recorder.assert_called_once()
            self.assertEqual(recorder.call_args.args[0], ['zen2-64-smt-off', 'faer-kernels'])
            self.assertEqual(os.environ['FBENCH_PROFILE'], 'zen2-64-smt-off')



def ohtaka_fat_host(root):
    """The fat node as the profile declares it: 112 CPUs, SMT off, each CPU its own sibling."""
    return sysfs(root, '0-111', '0', {n: str(n) for n in range(112)})


def ohtaka_fat_cpu_sets():
    return {str(row['threads']): row['measured'] for row in profile('ohtaka-fat')['thread_rows']}


class OhtakaFatObserverTest(unittest.TestCase):
    """#109: the profile carries no `os_shared`, and the 112T row still gets its caveat."""

    def test_the_profile_declares_no_whole_profile_override(self):
        self.assertNotIn('os_shared', profile('ohtaka-fat'))
        self.assertEqual(profile('ohtaka-fat')['thread_rows'][-1]['observer'], '')

    def test_recording_it_leaves_the_observer_refusals_in_place(self):
        from campaign_toolkit import record_run as toolkit
        before = (toolkit.require_observer_off_measured_cpus, toolkit.require_quiet_observing_side)
        with tempfile.TemporaryDirectory() as tmp:
            campaign = campaign_root(tmp, suites=True)
            host = ohtaka_fat_host(pathlib.Path(tmp) / 'host')
            with mock.patch.object(record_run, 'record_run_main', return_value=0):
                record_run.main(['ohtaka-fat', 'faer-kernels-ohtaka-fat-gemm'], root=campaign,
                                host_root=host)
        self.assertEqual((toolkit.require_observer_off_measured_cpus,
                          toolkit.require_quiet_observing_side), before)

    def test_the_declared_112t_row_is_admitted_with_its_caveat(self):
        """The toolkit's own path for `observer: ""`: a warning and a recorded caveat, no refusal."""
        import contextlib
        import io
        from campaign_toolkit import record_run as toolkit
        node = set(range(112))
        cpu_sets = ohtaka_fat_cpu_sets()
        # Four L3 domains of 28 CPUs, node k = CPUs that are k mod 4; the recorder sits on node 3.
        with mock.patch.object(toolkit, 'online_cpus', return_value=node), \
                mock.patch.object(toolkit, 'l3_domain', side_effect=lambda c: {x for x in node if x % 4 == c % 4}), \
                mock.patch.object(toolkit.os, 'sched_getaffinity', return_value={3, 7, 11}):
            unobserved = toolkit.unobserved_rows(profile('ohtaka-fat'), cpu_sets)
            self.assertEqual(unobserved, ['112'])
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                toolkit.require_observer_off_measured_cpus(cpu_sets, unobserved)  # no SystemExit
            self.assertIn('observer unavailable for the 112T row(s)', err.getvalue())
            self.assertEqual(toolkit.observer_affinity(cpu_sets)['caveat'],
                             'observer unavailable: no CPU lies outside the measured L3 domains')
            # Without the 112T row, nothing is unobserved and the observer rule applies again.
            clean = {t: c for t, c in cpu_sets.items() if t != '112'}
            self.assertEqual(toolkit.unobserved_rows(profile('ohtaka-fat'), clean), [])
            self.assertNotIn('caveat', toolkit.observer_affinity(clean))


class HarnessOrderTest(unittest.TestCase):
    """#109: `FBENCH_ORDER` comes from the suite's declared order, not from the operator's shell."""

    def run_main(self, suite, ambient=None):
        with tempfile.TemporaryDirectory() as tmp:
            campaign = campaign_root(tmp, suites=True)
            host = ohtaka_fat_host(pathlib.Path(tmp) / 'host')
            name = 'ohtaka-fat' if 'ohtaka' in suite else 'zen2-64-smt-off'
            if name != 'ohtaka-fat':
                host = sysfs(pathlib.Path(tmp) / 'zen2', '0-63', '0')
            env = {} if ambient is None else {'FBENCH_ORDER': ambient}
            with mock.patch.dict(os.environ, env, clear=False), \
                    mock.patch.object(record_run, 'record_run_main', return_value=0):
                if ambient is None:
                    os.environ.pop('FBENCH_ORDER', None)
                record_run.main([name, suite], root=campaign, host_root=host)
                return os.environ.get('FBENCH_ORDER')

    def test_a_single_declared_order_is_exported(self):
        self.assertEqual(self.run_main('faer-kernels-ohtaka-fat-gemm'), 'f')
        self.assertEqual(self.run_main('faer-kernels-ohtaka-fat-gemm', ambient='f'), 'f')

    def test_both_orders_leave_the_harness_default(self):
        self.assertIsNone(self.run_main('colmat-kernels'))
        self.assertIsNone(self.run_main('colmat-kernels', ambient='both'))

    def test_an_ambient_value_the_suite_does_not_declare_is_refused(self):
        with self.assertRaises(SystemExit) as raised:
            self.run_main('colmat-kernels', ambient='f')
        self.assertIn('FBENCH_ORDER=f is set in this shell', str(raised.exception))
        with self.assertRaises(SystemExit):
            self.run_main('faer-kernels-ohtaka-fat-gemm', ambient='c')

    def test_the_manifest_records_it(self):
        campaign = yaml.safe_load((ROOT / 'benchmarks/campaign.yaml').read_text())
        self.assertIn('FBENCH_ORDER', campaign['measured']['recorded_env'])


def campaign_root(tmp, suites=False):
    """A campaign root with only what the host check reads, and no run directory to write."""
    campaign = pathlib.Path(tmp) / 'campaign'
    (campaign / 'benchmarks').mkdir(parents=True)
    for name in ('campaign.yaml', 'profiles.yaml'):
        shutil.copy(ROOT / 'benchmarks' / name, campaign / 'benchmarks' / name)
    if suites:
        shutil.copytree(ROOT / 'benchmarks/suites', campaign / 'benchmarks/suites')
    return campaign


def boost_host(root, global_boost='1', policy=None, feedback=None, online='0-15', cppc=None):
    """A sysfs tree with the global boost switch, per-policy switches and CPPC feedback counters.

    `policy` maps cpu -> per-policy boost (absent CPUs expose none); `feedback` maps
    cpu -> (delivered, reference) counters, or the raw `feedback_ctrs` text, with
    reference_perf = nominal_perf = 96. `cppc` maps cpu -> {file under acpi_cppc: text, or None
    to remove it} and is applied last.
    """
    cpu = pathlib.Path(root) / CPU
    (cpu / 'cpufreq').mkdir(parents=True, exist_ok=True)
    (cpu / 'online').write_text(online + '\n')
    if global_boost is not None:
        (cpu / 'cpufreq/boost').write_text(global_boost + '\n')
    for n, value in (policy or {}).items():
        (cpu / f'cpu{n}/cpufreq').mkdir(parents=True, exist_ok=True)
        (cpu / f'cpu{n}/cpufreq/boost').write_text(value + '\n')
    for n, counters in (feedback or {}).items():
        ctrs = counters if isinstance(counters, str) else f'ref:{counters[1]} del:{counters[0]}'
        path = cpu / f'cpu{n}/acpi_cppc'
        path.mkdir(parents=True, exist_ok=True)
        (path / 'feedback_ctrs').write_text(ctrs + '\n')
        (path / 'reference_perf').write_text('96\n')
        (path / 'nominal_perf').write_text('96\n')
    for n, files in (cppc or {}).items():
        path = cpu / f'cpu{n}/acpi_cppc'
        path.mkdir(parents=True, exist_ok=True)
        for name, text in files.items():
            if text is None:
                (path / name).unlink(missing_ok=True)
            else:
                (path / name).write_text(text + '\n')
    return str(root)


# The evo2 host on 2026-12-09 (BIOS CPB disabled, SMT off): global switch 1, every per-policy
# switch 0, and cpu0's feedback counters at 0.796 of nominal since boot.
EVO2_CPB_OFF = dict(policy={n: '0' for n in range(16)},
                    feedback={n: (7452063103800, 9356091601230) for n in range(16)})


class BoostJudgementTest(unittest.TestCase):
    """The boost gate judges the per-CPU evidence, not only the global `cpufreq/boost` switch."""

    def setUp(self):
        self.toolkit = mock.patch.object(record_run, '_TOOLKIT_REQUIRE_BOOST_DISABLED')
        self.judged = self.toolkit.start()
        self.addCleanup(self.toolkit.stop)

    def judge(self, host):
        with mock.patch('sys.stderr'):
            record_run.require_boost_disabled(host)
        self.judged.assert_called_once()
        return self.judged.call_args.args[0]

    def judge_saying(self, host):
        """(the state handed to the toolkit gate, what the gate printed)."""
        printed = io.StringIO()
        with contextlib.redirect_stderr(printed):
            record_run.require_boost_disabled(host)
        self.judged.assert_called_once()
        return self.judged.call_args.args[0], printed.getvalue()

    def test_a_global_switch_no_cpu_applies_is_set_aside(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.judge(boost_host(tmp, **EVO2_CPB_OFF)), {})

    def test_the_evo2_counters_read_as_below_nominal(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = boost_host(tmp, **EVO2_CPB_OFF)
            ratio, reason = record_run.cppc_ratio(host, 0)
            self.assertIsNone(reason)
            self.assertAlmostEqual(ratio, 0.7965, places=3)

    def test_without_counters_the_per_policy_switches_alone_are_refused(self):
        # Per-policy switches are software state; with no counters nothing corroborates them.
        with tempfile.TemporaryDirectory() as tmp:
            state, said = self.judge_saying(boost_host(tmp, policy=EVO2_CPB_OFF['policy']))
            self.assertEqual(state, {'cpufreq_boost': '1'})
            self.assertIn('CPU(s) 0-15 expose no CPPC feedback counters', said)
            self.assertNotIn('judged off', said)

    def test_counters_present_but_unparseable_are_refused(self):
        unparseable = {
            'changed feedback_ctrs format': {'feedback_ctrs': 'ref=9356091601230 del=7452063103800'},
            'non-integer counter': {'feedback_ctrs': 'ref:9356091601230 del:n/a'},
            'empty feedback_ctrs': {'feedback_ctrs': ''},
            'zero reference count': {'feedback_ctrs': 'ref:0 del:0'},
            'missing reference_perf': {'reference_perf': None},
            'zero reference_perf': {'reference_perf': '0'},
            'missing nominal_perf': {'nominal_perf': None},
            'zero nominal_perf': {'nominal_perf': '0'},
            'non-integer nominal_perf': {'nominal_perf': 'unknown'},
        }
        for case, files in unparseable.items():
            with self.subTest(case), tempfile.TemporaryDirectory() as tmp:
                self.judged.reset_mock()
                host = boost_host(tmp, **EVO2_CPB_OFF, cppc={n: files for n in range(16)})
                self.assertEqual(record_run.cppc_ratio(host, 0), (None, 'unreadable'))
                state, said = self.judge_saying(host)
                self.assertEqual(state, {'cpufreq_boost': '1'})
                self.assertIn('the CPPC feedback counters of CPU(s) 0-15 exist but yield no', said)
                self.assertNotIn('expose no CPPC', said)
                self.assertNotIn('judged off', said)

    def test_one_unparseable_cpu_among_readable_ones_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = boost_host(tmp, **EVO2_CPB_OFF, cppc={9: {'feedback_ctrs': 'garbled'}})
            state, said = self.judge_saying(host)
            self.assertEqual(state, {'cpufreq_boost': '1'})
            self.assertIn('the CPPC feedback counters of CPU(s) 9 exist but yield no', said)

    def test_partial_counter_coverage_is_refused(self):
        coverage = {'1 readable of 16': [0], '15 readable of 16': list(range(15))}
        for case, readable in coverage.items():
            with self.subTest(case), tempfile.TemporaryDirectory() as tmp:
                self.judged.reset_mock()
                feedback = {n: EVO2_CPB_OFF['feedback'][n] for n in readable}
                host = boost_host(tmp, policy=EVO2_CPB_OFF['policy'], feedback=feedback)
                state, said = self.judge_saying(host)
                self.assertEqual(state, {'cpufreq_boost': '1'})
                missing = hostinfo.format_cpu_list(sorted(set(range(16)) - set(readable)))
                self.assertIn(f'CPU(s) {missing} expose no CPPC feedback counters', said)
                self.assertNotIn('judged off', said)

    def test_the_admission_names_the_counters_of_every_cpu(self):
        with tempfile.TemporaryDirectory() as tmp:
            state, said = self.judge_saying(boost_host(tmp, **EVO2_CPB_OFF))
            self.assertEqual(state, {})
            self.assertIn('on every online CPU (0-15) the per-policy boost reads 0 and the CPPC', said)
            self.assertIn('at most 0.796x nominal', said)

    def test_one_cpu_with_boost_on_leaves_the_toolkit_judgement(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = boost_host(tmp, policy={**EVO2_CPB_OFF['policy'], 7: '1'},
                              feedback=EVO2_CPB_OFF['feedback'])
            self.assertEqual(self.judge(host), {'cpufreq_boost': '1'})

    def test_a_cpu_without_a_per_policy_switch_leaves_the_toolkit_judgement(self):
        with tempfile.TemporaryDirectory() as tmp:
            policy = {n: '0' for n in range(15)}  # cpu15 exposes none
            self.assertEqual(self.judge(boost_host(tmp, policy=policy)), {'cpufreq_boost': '1'})

    def test_a_cpu_that_ran_above_nominal_leaves_the_toolkit_judgement(self):
        with tempfile.TemporaryDirectory() as tmp:
            feedback = {**EVO2_CPB_OFF['feedback'], 3: (12000, 10000)}  # 1.2x nominal
            host = boost_host(tmp, policy=EVO2_CPB_OFF['policy'], feedback=feedback)
            self.assertEqual(self.judge(host), {'cpufreq_boost': '1'})

    def test_a_global_switch_at_0_is_the_toolkits_as_before(self):
        with tempfile.TemporaryDirectory() as tmp:
            host = boost_host(tmp, global_boost='0', policy={n: '1' for n in range(16)})
            self.assertEqual(self.judge(host), {'cpufreq_boost': '0'})

    def test_a_host_without_per_policy_switches_is_judged_as_before(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.judge(boost_host(tmp)), {'cpufreq_boost': '1'})


class BoostGateEndToEndTest(unittest.TestCase):
    """With the real toolkit gate: refused on the switch alone before, admitted on the evidence now."""

    def setUp(self):
        self.ambient = os.environ.pop('FBENCH_ALLOW_BOOST', None)
        self.addCleanup(lambda: self.ambient is None or os.environ.__setitem__('FBENCH_ALLOW_BOOST', self.ambient))

    def test_the_evo2_host_passes_and_a_boosting_host_is_still_refused(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch('sys.stderr'):
            evo2 = boost_host(pathlib.Path(tmp) / 'evo2', **EVO2_CPB_OFF)
            with self.assertRaises(SystemExit):
                record_run._TOOLKIT_REQUIRE_BOOST_DISABLED({'cpufreq_boost': '1'})
            record_run.require_boost_disabled(evo2)  # no SystemExit
            boosting = boost_host(pathlib.Path(tmp) / 'on', policy={n: '1' for n in range(16)})
            with self.assertRaises(SystemExit) as raised:
                record_run.require_boost_disabled(boosting)
            self.assertIn('cpufreq_boost=1', str(raised.exception))

    def test_main_installs_the_judgement_for_the_recorder(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch('sys.stderr'):
            campaign = campaign_root(tmp)
            host = sysfs(pathlib.Path(tmp) / 'host', '0-63', '0')
            boost_host(host, online='0-63', policy={n: '0' for n in range(64)},
                       feedback={n: EVO2_CPB_OFF['feedback'][0] for n in range(64)})
            seen = {}

            def recorder(argv, root):
                from campaign_toolkit import record_run as toolkit
                toolkit.require_boost_disabled()  # what the recorder calls, with no argument
                seen['called'] = True
                return 0

            with mock.patch.object(record_run, 'record_run_main', side_effect=recorder):
                self.assertEqual(record_run.main(['zen2-64-smt-off', 'faer-kernels'], root=campaign,
                                                 host_root=host), 0)
            self.assertTrue(seen['called'])


if __name__ == '__main__':
    unittest.main()
