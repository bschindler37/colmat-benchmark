"""cpu_sets against a fake sysfs shaped like an ohtaka F1cpu node (32 L3 domains of 4 CPUs)."""
import tempfile
from pathlib import Path
import unittest

import cpu_sets
import yaml
from campaign_toolkit import allocation


def fake_sysfs(root, domain_size, cpus=128):
    for c in range(cpus):
        base = (c // domain_size) * domain_size
        d = Path(root) / f'sys/devices/system/cpu/cpu{c}/cache/index3'
        d.mkdir(parents=True)
        (d / 'shared_cpu_list').write_text(f'{base}-{base + domain_size - 1}\n')


class CpuSetsTest(unittest.TestCase):
    def test_ohtaka_rows_span_the_domains_they_fill(self):
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            domains = cpu_sets.l3_domains(Path(t))
            self.assertEqual(len(domains), 32)
            rows = {r: cpu_sets.derive_row(r, domains) for r in (1, 16, 32, 64, 128)}
        self.assertEqual({r: v['l3_domains_spanned'] for r, v in rows.items()},
                         {1: 1, 16: 4, 32: 8, 64: 16, 128: 32})
        self.assertTrue(rows[1]['l3_local'])
        self.assertFalse(rows[16]['l3_local'])
        self.assertEqual(rows[16]['measured'], '0-15')
        self.assertEqual(rows[16]['observer'], '16-127')
        self.assertEqual(rows[1]['observer'], '4-127')  # the CCX's three idle peers stay unmeasured
        self.assertEqual(rows[128]['observer'], '')

    def test_a_16_cpu_l3_group_would_be_local(self):
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 16)
            self.assertTrue(cpu_sets.derive_row(16, cpu_sets.l3_domains(Path(t)))['l3_local'])

    def test_declared_ohtaka_sets_match_the_derived_ones(self):
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t]), 0)

    def test_declared_evo2_smt_off_sets_match_the_derived_ones(self):
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 8, cpus=16)
            self.assertEqual(cpu_sets.main(['check', 'evo2-zen5-16c-smt-off', '--sysfs-root', t]), 0)
        rows, suites = cpu_sets.declared('evo2-zen5-16c-smt-off')
        self.assertEqual({t: (r['measured'], r['observer']) for t, r in rows.items()},
                         {1: ('0', '8-15'), 4: ('0-3', '8-15'), 8: ('0-7', '8-15'), 16: ('0-15', '')})
        self.assertEqual(suites['colmat-kernels'], [([1, 4, 8, 16], ['0', '0-3', '0-7', '0-15'])])
        self.assertEqual(suites['colmat-kernels-large'], [([4, 8, 16], ['0-3', '0-7', '0-15'])])
        # The regime/family rows (#219) and QL/RQ/LQ/QP3/polar (#84) are suites of their own, one run spec each.
        for suite in ('colmat-kernels-regimes', 'colmat-kernels-products', 'colmat-kernels-ql-polar'):
            self.assertEqual(suites[suite], [([1, 4, 8, 16], ['0', '0-3', '0-7', '0-15'])])

    def test_a_suite_that_lost_a_row_is_a_mismatch(self):
        import yaml
        real = cpu_sets.declared
        def lost(profile):
            rows, suites = real(profile)
            return rows, {'x': [([16, 32, 64, 128], ['0-15', '0-31'])]}
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            cpu_sets.declared = lost
            try:
                self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t]), 1)
            finally:
                cpu_sets.declared = real

    def test_rows_that_start_above_cpu0_are_judged_on_their_own_start(self):
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4, cpus=64)
            domains = cpu_sets.l3_domains(Path(t))
            row = cpu_sets.derive_row(16, domains, start=4)
        self.assertEqual(row['measured'], '4-19')
        self.assertEqual(row['l3_domains_spanned'], 4)
        self.assertTrue(set(cpu_sets.parse_cpu_list('0-3')).isdisjoint(cpu_sets.parse_cpu_list(row['measured'])))

    def test_an_observer_inside_a_measured_domain_is_a_mismatch(self):
        real = cpu_sets.declared
        def clash(profile):
            rows, suites = real(profile)
            rows = {t: dict(r, observer='0-3') if t == 16 else r for t, r in rows.items()}
            return rows, suites
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            cpu_sets.declared = clash
            try:
                self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t]), 1)
            finally:
                cpu_sets.declared = real

    def test_a_row_that_starts_inside_a_domain_is_a_mismatch(self):
        real = cpu_sets.declared
        def shifted(profile):
            rows, suites = real(profile)
            return {t: dict(r, measured='2-17', observer='20-127') if t == 16 else r for t, r in rows.items()}, suites
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            cpu_sets.declared = shifted
            try:
                self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t]), 1)
            finally:
                cpu_sets.declared = real

    def test_a_suite_row_for_an_undeclared_thread_count_must_still_be_domain_aligned(self):
        real = cpu_sets.declared
        def odd(profile):
            rows, suites = real(profile)
            return rows, {'s': [([8], ['2-9'])]}
        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4)
            cpu_sets.declared = odd
            try:
                self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t]), 1)
            finally:
                cpu_sets.declared = real

    def _fat(self, rows):
        """Check ohtaka-fat with its thread_rows replaced by `rows` ({t: (measured, observer)})."""
        real = cpu_sets.declared
        def fake(profile):
            r, suites = real(profile)
            return {t: dict(r[16], threads=t, measured=m, observer=o) for t, (m, o) in rows.items()}, {}
        cpu_sets.declared = fake
        try:
            return cpu_sets.main(['check', 'ohtaka-fat'])
        finally:
            cpu_sets.declared = real

    OBS = ','.join(str(c) for c in range(3, 112, 4))

    def test_declared_fat_rows_are_symmetric_over_nodes_0_to_2(self):
        rows, _ = cpu_sets.declared('ohtaka-fat')
        counts = {t: cpu_sets.node_counts(cpu_sets.parse_cpu_list(r['measured']), 4) for t, r in rows.items()}
        self.assertEqual(counts, {16: [6, 5, 5, 0], 32: [11, 11, 10, 0], 64: [22, 21, 21, 0],
                                  112: [28, 28, 28, 28]})
        self.assertEqual(cpu_sets.main(['check', 'ohtaka-fat']), 0)

    def test_the_pre_170_fat_rows_fail(self):
        old16 = ','.join(str(c) for c in range(0, 64, 4))
        old32 = old16 + ',' + ','.join(str(c) for c in range(64, 112, 4)) + ',1,5,9,13'
        self.assertEqual(self._fat({32: (old32, self.OBS)}), 1)          # 28/4/0/0
        self.assertEqual(self._fat({16: (old16, self.OBS)}), 0)          # one node, nothing to skew

    def test_a_row_that_skips_a_node_it_sits_between_fails(self):
        # nodes 0 and 2 with 4/4 leave node 1 empty inside the span
        self.assertEqual(self._fat({8: ('0,4,8,12,2,6,10,14', self.OBS)}), 1)

    def test_an_observer_on_a_measured_node_fails(self):
        row = ','.join(str(c) for c in (0, 4, 8, 1, 5, 9, 2, 6, 10))
        self.assertEqual(self._fat({9: (row, self.OBS)}), 0)
        self.assertEqual(self._fat({9: (row, '2,6,10')}), 1)

    def test_a_row_naming_the_wrong_number_of_cpus_fails(self):
        self.assertEqual(self._fat({9: ('0,4,8,1,5,9,2,6', self.OBS)}), 1)

    def test_a_suite_cpu_set_that_differs_from_the_profile_row_fails(self):
        real = cpu_sets.declared
        def drift(profile):
            rows, suites = real(profile)
            return rows, {'s': [([16], ['0,4,8,12,16,20,1,5,9,13,17,2,6,10,14,22'])]}
        cpu_sets.declared = drift
        try:
            self.assertEqual(cpu_sets.main(['check', 'ohtaka-fat']), 1)
        finally:
            cpu_sets.declared = real

    def test_a_contiguous_profile_named_cpu_by_cpu_without_numa_is_still_refused(self):
        real = cpu_sets.numa_declaration
        cpu_sets.numa_declaration = lambda profile: None  # as if its l3 string did not name the nodes
        try:
            with tempfile.TemporaryDirectory() as t:
                fake_sysfs(t, 4, cpus=112)
                self.assertEqual(cpu_sets.main(['check', 'ohtaka-fat', '--sysfs-root', t]), 2)
        finally:
            cpu_sets.numa_declaration = real


class ToolkitDeclaredProfileTest(unittest.TestCase):
    """colmat-benchmark#195: bare-name profiles resolve through campaign_toolkit/profiles/<name>.yaml."""

    def test_the_toolkit_declared_profiles_pass(self):
        for name in ('evo2-zen5-16c', 'minisforum-p-core', 'zen2-cpu'):
            self.assertEqual(cpu_sets.main(['check', name]), 0, name)

    def test_the_rows_come_from_the_toolkit_file(self):
        rows, suites = cpu_sets.declared('evo2-zen5-16c')
        self.assertEqual({t: r['measured'] for t, r in rows.items()}, {1: '0', 4: '0-3', 8: '0-7', 16: '0-15'})
        self.assertIn('colmat-kernels', suites)

    def test_a_suite_set_that_drifts_from_the_toolkit_row_fails(self):
        real = cpu_sets.declared
        def drift(profile):
            rows, _ = real(profile)
            return rows, {'s': [([8], ['0-3,8-11'])]}
        cpu_sets.declared = drift
        try:
            self.assertEqual(cpu_sets.main(['check', 'evo2-zen5-16c']), 1)
        finally:
            cpu_sets.declared = real

    def test_a_missing_descriptor_names_the_file(self):
        real = cpu_sets.yaml.safe_load
        cpu_sets.yaml.safe_load = lambda text: {'profiles': ['no-such-profile']}
        try:
            with self.assertRaises(SystemExit) as cm:
                cpu_sets.declared('no-such-profile')
            self.assertIn('campaign_toolkit/profiles/no-such-profile.yaml', str(cm.exception))
        finally:
            cpu_sets.yaml.safe_load = real


class RecordedAllocationAgreesWithTheCheckerTest(unittest.TestCase):
    """The toolkit judges the *recorded* CPU set (#172) with the rule `cpu_sets.py check` applies to the
    *declared* one (#171). They live in two repositories, so this is where they are held together."""

    NODES = 4

    def numa(self):
        # ohtaka-fat: node k = the CPUs that are k mod 4, CPUs 0-111
        return {str(k): ','.join(str(c) for c in range(k, 112, self.NODES)) for k in range(self.NODES)}

    def both(self, cpus):
        row = cpu_sets.fmt_cpu_list(cpus)
        threads = len(cpus)
        checker, _ = cpu_sets.judge_interleaved_row('row', threads, row, '', self.NODES)
        cells = [{'observed_cpus': row, 'placement': 'declared'}] * 2
        toolkit = allocation.judge({str(threads): row}, {threads: cells}, self.numa(), 'declared')['rows'][str(threads)]['problems']
        return bool(checker), bool(toolkit)

    def test_the_published_ohtaka_fat_rows_of_170_fail_in_both(self):
        node0 = [4 * i for i in range(28)]
        rows = {32: node0 + [1, 5, 9, 13],
                64: node0 + [1 + 4 * i for i in range(28)] + [2 + 4 * i for i in range(8)]}
        for threads, cpus in rows.items():
            with self.subTest(threads=threads):
                self.assertEqual(self.both(cpus), (True, True))

    def test_every_row_the_profile_declares_passes_in_both(self):
        profiles = yaml.safe_load((cpu_sets.ROOT / 'benchmarks/profiles.yaml').read_text())['profiles']
        fat = next(p for p in profiles if isinstance(p, dict) and p.get('name') == 'ohtaka-fat')
        for row in fat['thread_rows']:
            with self.subTest(threads=row['threads']):
                self.assertEqual(self.both(cpu_sets.parse_cpu_list(row['measured'])), (False, False))


FIXTURES = Path(__file__).resolve().parents[1] / 'tests/fixtures'


class CheckedInFixtureTest(unittest.TestCase):
    """#143: CI runs `check` on a checked-in sysfs, and a hand-written row must not pass."""

    def test_the_checked_in_sysfs_passes(self):
        self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root',
                                        str(FIXTURES / 'sysfs-ohtaka-cpu')]), 0)

    def test_a_hand_written_row_replacing_the_derived_one_is_rejected(self):
        # fixture profile: 16T hand-written as "0-16" (and in the suite too)
        real = cpu_sets.ROOT
        cpu_sets.ROOT = FIXTURES / 'handwritten-ohtaka-cpu'
        try:
            self.assertEqual(cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root',
                                            str(FIXTURES / 'sysfs-ohtaka-cpu')]), 1)
        finally:
            cpu_sets.ROOT = real

    def test_the_page_caveat_is_the_profile_and_agrees_with_the_derived_domains(self):
        l3 = cpu_sets.local_profile('ohtaka-cpu')['l3']
        domains = cpu_sets.l3_domains(FIXTURES / 'sysfs-ohtaka-cpu')
        self.assertIn('NOT L3-local above 1T', l3)
        for t in (16, 32, 64, 128):
            self.assertIn(f'{t}T: {cpu_sets.derive_row(t, domains)["l3_domains_spanned"]}', l3)


class MissingSysfsTest(unittest.TestCase):
    """#143/#170: an empty or missing L3 sysfs fails explicitly rather than silently proceeding."""

    def test_empty_sysfs_fails_for_derive_and_contiguous_check(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(SystemExit) as cm_l3:
                cpu_sets.l3_domains(Path(t))
            self.assertIn('no L3 cache topology found', str(cm_l3.exception))
            self.assertIn('shared_cpu_list', str(cm_l3.exception))

            with self.assertRaises(SystemExit) as cm_derive:
                cpu_sets.main(['derive', '--threads', '1,16', '--sysfs-root', t])
            self.assertIn('no L3 cache topology found', str(cm_derive.exception))

            with self.assertRaises(SystemExit) as cm_check:
                cpu_sets.main(['check', 'ohtaka-cpu', '--sysfs-root', t])
            self.assertIn('no L3 cache topology found', str(cm_check.exception))

    def test_empty_sysfs_fails_for_interleaved_check_instead_of_silently_skipping(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(SystemExit) as cm:
                cpu_sets.main(['check', 'ohtaka-fat', '--sysfs-root', t])
            self.assertIn('no L3 cache topology found', str(cm.exception))

    def test_interleaved_check_validates_l3_domains_when_sysfs_is_provided(self):
        with tempfile.TemporaryDirectory() as t:
            for node in range(4):
                members = list(range(node, 112, 4))
                text = ','.join(str(c) for c in members) + '\n'
                for c in members:
                    d = Path(t) / f'sys/devices/system/cpu/cpu{c}/cache/index3'
                    d.mkdir(parents=True)
                    (d / 'shared_cpu_list').write_text(text)
            self.assertEqual(cpu_sets.main(['check', 'ohtaka-fat', '--sysfs-root', t]), 0)

        with tempfile.TemporaryDirectory() as t:
            fake_sysfs(t, 4, cpus=112)  # contiguous 0-3 spans all 4 mod-4 nodes
            self.assertEqual(cpu_sets.main(['check', 'ohtaka-fat', '--sysfs-root', t]), 1)


if __name__ == '__main__':
    unittest.main()
