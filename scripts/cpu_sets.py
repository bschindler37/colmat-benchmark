#!/usr/bin/env python3
"""Derive a profile's thread-row CPU sets from the node's L3 topology, and check the declared ones.

colmat-benchmark#143: the `ohtaka-cpu` rows were listed by hand (`0-15` ...) and the 16T row spans
four L3 domains, which a reader of "16T" would not guess. This reads
`/sys/devices/system/cpu/cpu*/cache/index3/shared_cpu_list` (under `--sysfs-root`, default `/`),
fills whole L3 domains in CPU order for each requested thread count, and reports for every row the
domains it spans and whether it is L3-local (one domain). `check` compares a profile's `thread_rows` and
every suite's `cpu_sets` for that profile with the
derived sets and exits 1 on a difference, so a hand-edited list cannot drift from the node in size or in
the number of L3 domains it spans (a row shifted to another aligned block, or a stale observer list, is
not detected: each row is judged from its own first CPU).

Two kinds of profile (colmat-benchmark#170):

  * contiguous numbering (ohtaka-cpu): rows are derived from the L3 domains in sysfs, as above.
  * interleaved numbering (ohtaka-fat): a profile whose `l3:` string says
    "node k = CPUs = k mod N" has node k = the CPUs that are k mod N, so a row cannot be derived from CPU order and is judged on
    its per-node counts instead. Every row must (1) name exactly `threads` distinct CPUs, (2) differ by
    at most one CPU between any two NUMA nodes it uses, (3) leave no node between its first and last
    used node empty (so no node it uses is empty), (4) keep its observer off every
    node it measures on, and each suite's `cpu_sets` must equal the profile's row of the same thread
    count. A row of 28 CPUs on one node and 4 on another, which a contiguous check cannot see, fails (2).
    The per-node counts of every row are printed. `--sysfs-root` is optional here: when given, each L3
    domain must lie inside one declared node (it checks the declaration against the node).

    cpu_sets.py derive --threads 1,16,32,64,128 [--sysfs-root /]
    cpu_sets.py check ohtaka-cpu [--sysfs-root /]
    cpu_sets.py check ohtaka-fat [--sysfs-root SYSFS]
"""
import argparse
import json
import math
import re
from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]


def parse_cpu_list(text):
    cpus = []
    for part in text.strip().split(','):
        if part:
            lo, _, hi = part.partition('-')
            cpus += range(int(lo), int(hi or lo) + 1)
    return cpus


def fmt_cpu_list(cpus):
    cpus = sorted(cpus)
    out, i = [], 0
    while i < len(cpus):
        j = i
        while j + 1 < len(cpus) and cpus[j + 1] == cpus[j] + 1:
            j += 1
        out.append(str(cpus[i]) if i == j else f'{cpus[i]}-{cpus[j]}')
        i = j + 1
    return ','.join(out)


def l3_domains(sysfs_root=Path('/')):
    """Distinct L3 domains of the online CPUs, as sorted CPU lists, lowest first."""
    seen = {}
    for p in Path(sysfs_root).glob('sys/devices/system/cpu/cpu[0-9]*/cache/index3/shared_cpu_list'):
        cpus = tuple(sorted(parse_cpu_list(p.read_text())))
        seen[cpus] = None
    domains = sorted(seen)
    flat = [c for d in domains for c in d]
    if len(flat) != len(set(flat)):
        raise SystemExit('L3 domains overlap: ' + json.dumps(domains))
    return [list(d) for d in domains]


def derive_row(threads, domains, start=0):
    """Fill whole L3 domains in CPU order from CPU `start`; the observer is every CPU outside the
    domains touched. `start` is the first CPU of a declared row, so a profile whose rows begin
    above CPU 0 (the observing side sits on CCX 0) is judged on its own start, not on CPU 0."""
    everything = sorted(c for d in domains for c in d)
    pool = [c for c in everything if c >= start]
    if threads > len(pool):
        raise SystemExit(f'{threads}T from CPU {start} needs {threads} CPUs, only {len(pool)} remain')
    measured = pool[:threads]
    touched = [d for d in domains if set(d) & set(measured)]
    observer = sorted(set(everything) - {c for d in touched for c in d})
    return {
        'threads': threads, 'measured': fmt_cpu_list(measured), 'observer': fmt_cpu_list(observer),
        'l3_domains_spanned': len(touched),
        'domain_sizes': sorted({len(d) for d in touched}),
        'l3_local': len(touched) == 1,
        'whole_domains': all(set(d) <= set(measured) for d in touched),
        'smallest_domain_count': math.ceil(threads / max(len(d) for d in domains)),
    }


INTERLEAVE = re.compile(r'node k = CPUs = k mod (\d+)')


def numa_declaration(profile_name):
    """The node count of a profile whose CPU numbering interleaves the nodes, else None.

    Declared by the profile's own `l3:` string ("... node k = CPUs = k mod 4"); profiles.yaml has no
    other field for it (`numa:` is the toolkit schema's placement record, not a layout)."""
    profiles = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
    prof = next((p for p in profiles['profiles']
                 if isinstance(p, dict) and p.get('name') == profile_name), None)
    m = INTERLEAVE.search(str((prof or {}).get('l3', '')))
    return int(m.group(1)) if m else None


def node_counts(cpus, nodes):
    """CPUs per NUMA node, node k being the CPUs that are k mod `nodes`."""
    counts = [0] * nodes
    for c in cpus:
        counts[c % nodes] += 1
    return counts


def judge_interleaved_row(label, threads, measured, observer, nodes):
    """Problems with one row of an interleaved profile, and its per-node counts."""
    bad = []
    cpus = parse_cpu_list(measured)
    if len(cpus) != threads or len(set(cpus)) != len(cpus):
        bad.append(f'{label} {threads}T: names {len(cpus)} CPUs ({len(set(cpus))} distinct), not {threads}')
    counts = node_counts(set(cpus), nodes)
    used = [k for k, n in enumerate(counts) if n]
    if used and max(counts[k] for k in used) - min(counts[k] for k in used) > 1:
        bad.append(f'{label} {threads}T: per-node counts {"/".join(map(str, counts))} differ by more than one '
                   f'(a row must be floor(t/s) / ceil(t/s) over the s nodes it uses)')
    if used and any(counts[k] == 0 for k in range(used[0], used[-1] + 1)):
        bad.append(f'{label} {threads}T: per-node counts {"/".join(map(str, counts))} leave a node inside '
                   f'the span of the row empty')
    clash = sorted({c for c in parse_cpu_list(observer or '') if counts[c % nodes]})
    if clash:
        bad.append(f'{label} {threads}T: observer CPUs {fmt_cpu_list(clash)} sit on a node the row measures on '
                   f'(one L3 domain per node)')
    return bad, counts


def cmd_check_interleaved(args, nodes):
    rows, suites = declared(args.profile)
    bad = []
    if args.sysfs_root:
        for dom in l3_domains(Path(args.sysfs_root)):
            if len({c % nodes for c in dom}) != 1:
                bad.append(f'L3 domain {fmt_cpu_list(dom)} spans more than one declared NUMA node '
                           f'(node k = CPUs that are k mod {nodes})')
    print(f'profile {args.profile}: {nodes} NUMA nodes, node k = CPUs that are k mod {nodes}')
    for t, row in rows.items():
        b, counts = judge_interleaved_row('profile row', t, row['measured'], row.get('observer'), nodes)
        bad += b
        used = [k for k, n in enumerate(counts) if n]
        print(f'{t:>4}T per-node counts {"/".join(map(str, counts))}  nodes used {used}  '
              f'observer on node(s) {sorted({c % nodes for c in parse_cpu_list(row.get("observer") or "")})}')
    for suite, runs in suites.items():
        for threads, sets in runs:
            if len(threads) != len(sets):
                bad.append(f'suite {suite}: {len(threads)} thread counts but {len(sets)} cpu_sets')
            for t, cpus in zip(threads, sets):
                if t not in rows:
                    bad.append(f'suite {suite} {t}T: no such row in the profile')
                    continue
                observer = rows[t].get('observer')
                b, _ = judge_interleaved_row(f'suite {suite}', t, cpus, observer, nodes)
                bad += b
                if sorted(parse_cpu_list(cpus)) != sorted(parse_cpu_list(rows[t]['measured'])):
                    bad.append(f'suite {suite} {t}T: cpu_sets differ from the profile row')
    for b in bad:
        print('MISMATCH', b, file=sys.stderr)
    print('cpu_sets check:', 'FAIL' if bad else 'PASS')
    return 1 if bad else 0


def declared(profile_name):
    profiles = yaml.safe_load((ROOT / 'benchmarks/profiles.yaml').read_text())
    prof = next((p for p in profiles['profiles']
                 if isinstance(p, dict) and p.get('name') == profile_name), None)
    if prof is None or 'thread_rows' not in prof:
        raise SystemExit(f'profile {profile_name!r} is not declared with thread_rows in profiles.yaml')
    rows = {r['threads']: r for r in prof['thread_rows']}
    suites = {}
    for path in sorted((ROOT / 'benchmarks/suites').glob('*.yaml')):
        for run in yaml.safe_load(path.read_text()).get('runs') or []:
            sets = run.get('cpu_sets') or {}
            sets = sets.get(profile_name) if isinstance(sets, dict) else None
            if sets:
                suites[path.stem] = suites.get(path.stem, []) + [(run['threads'], sets)]
    return rows, suites


def cmd_check(args):
    nodes = numa_declaration(args.profile)
    if nodes:
        return cmd_check_interleaved(args, nodes)
    domains = l3_domains(Path(args.sysfs_root or '/'))
    rows, suites = declared(args.profile)
    for t, row in rows.items():
        if len(parse_cpu_list(row['measured'])) != 1 and ',' in row['measured']:
            print(f'cpu_sets check: profile {args.profile!r} row {t}T names its CPUs one by one '
                  f'({row["measured"][:40]}...) but its `l3:` string does not say "node k = CPUs = k mod N"; '
                  'a contiguous profile is derived from L3 domains, an interleaved one must declare its nodes',
                  file=sys.stderr)
            return 2
    bad = []
    derived = {}
    for t, row in rows.items():
        start = parse_cpu_list(row['measured'])[0]
        if start not in {dom[0] for dom in domains}:
            bad.append(f'profile row {t}T: starts at CPU {start}, which is not the first CPU of an L3 domain')
        d = derived[t] = derive_row(t, domains, start)
        if row['measured'] != d['measured']:
            bad.append(f'profile row {t}T: declared {row["measured"]!r}, derived {d["measured"]!r} from CPU {start}')
        touched = {c for dom in domains if set(dom) & set(parse_cpu_list(d['measured'])) for c in dom}
        clash = touched & set(parse_cpu_list(row.get('observer') or ''))
        if clash:
            bad.append(f'profile row {t}T: observer {row.get("observer")!r} is inside the measured L3 domains ({fmt_cpu_list(clash)})')
    for suite, runs in suites.items():
        for threads, sets in runs:
            if len(threads) != len(sets):
                bad.append(f'suite {suite}: {len(threads)} thread counts but {len(sets)} cpu_sets')
            for t, cpus in zip(threads, sets):
                start = parse_cpu_list(cpus)[0]
                if start not in {dom[0] for dom in domains}:
                    bad.append(f'suite {suite} {t}T: cpu_sets {cpus!r} starts at CPU {start}, '
                               'which is not the first CPU of an L3 domain')
                d = derived.get(t) or derive_row(t, domains, start)
                if cpus != d['measured']:
                    bad.append(f'suite {suite} {t}T: cpu_sets {cpus!r}, derived {d["measured"]!r}')
    print(f'L3 domains: {len(domains)} of sizes {sorted({len(d) for d in domains})}')
    for t, d in derived.items():
        kind = 'L3-LOCAL' if d['l3_local'] else f'NOT L3-local, {d["l3_domains_spanned"]} domains'
        print(f'{t:>4}T measured={d["measured"]:<8} observer={d["observer"] or "(none)":<10} {kind}'
              f' (whole domains: {d["whole_domains"]}, minimum possible: {d["smallest_domain_count"]})')
    for b in bad:
        print('MISMATCH', b, file=sys.stderr)
    return 1 if bad else 0


def cmd_derive(args):
    domains = l3_domains(Path(args.sysfs_root))
    print(json.dumps([derive_row(int(t), domains) for t in args.threads.split(',')], indent=1))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('derive')
    d.add_argument('--threads', required=True)
    c = sub.add_parser('check')
    c.add_argument('profile')
    d.add_argument('--sysfs-root', default='/')
    c.add_argument('--sysfs-root', default=None, help='default /; for an interleaved profile optional')
    args = ap.parse_args(argv)
    return {'derive': cmd_derive, 'check': cmd_check}[args.cmd](args)


if __name__ == '__main__':
    sys.exit(main())
