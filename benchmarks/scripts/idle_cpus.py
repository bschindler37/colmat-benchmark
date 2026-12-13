#!/usr/bin/env python3
"""Pick idle CPUs inside one L3 domain, or check that given CPUs are idle.

This copy lives in the harness repository, not in the measured library: faer has
no `benchmarks/` directory and the fork's AGENTS.md forbids adding one. It is the
copy from `tensor4all/tlinalg-rs` `benchmarks/scripts/idle_cpus.py` at c5d1d61f
(see docs/provenance.md), itself adapted from `tensor4all/tprims-rs`
`benchmarks/scripts/idle_cpus.py` (MIT, Copyright (c) 2026 Lukas Devos and
tensor4all contributors). The one deliberate difference from that upstream is in
`check`: it expands the given CPUs with every CPU sharing their last-level cache,
because a busy peer - an SMT sibling or a core in the same L3 domain - contends for
the cache the measured cores are using, and a measured set that fills only part of
its domain would otherwise leave that contention invisible. Upstream checked only
the listed logical CPUs.

PERFORMANCE_TIPS.md (Performance-Sensitive Tests And Benchmarks) requires the
measured process to be pinned to cores of one L3 domain that are idle
immediately before and after each measurement; "idle" is a `/proc/stat` busy
fraction over a few seconds. This script implements that observation on
Linux with the standard library only.

    idle_cpus.py pick N [--seconds S] [--max-busy F]   # prints e.g. 8,9,10,11
    idle_cpus.py check CPUS [--seconds S] [--max-busy F] [--own PID ...]
    idle_cpus.py who CPUS --own PID [--own PID ...]   # running threads on CPUS: own tree vs foreign

`pick` exits 2 when no L3 domain has N idle CPUs; `check` exits 1 when a CPU
or one of its siblings is busy. Both exit 3 off Linux (CPU affinity is
Linux-only): record that pinning was unavailable instead.

`check --own` takes this run's own process tree - the pids given, and every process below them: the
recorder, the wrapper, this checker - out of the time it judges (#231). A row whose measured set is
every online CPU has no CPU left to put the observer on, so the observer's own CPU time would
otherwise reject the very cell it is observing. The own tree's CPU time over the window is
subtracted from the CPU each of its threads last ran on, never more than that CPU was busy;
whatever is still above the threshold rejects the row, so a foreign process on a measured CPU is
still busy and still rejects it.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

DEFAULT_SECONDS = 3.0
DEFAULT_MAX_BUSY = 0.05


def parse_cpu_list(text: str) -> list[int]:
    """`0-3,8,10-11` -> [0, 1, 2, 3, 8, 10, 11]."""
    cpus: list[int] = []
    for part in text.strip().split(","):
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return cpus


def read_times(root: Path) -> dict[int, tuple[int, int]]:
    """Per-CPU (busy, total) jiffies from `proc/stat`."""
    out: dict[int, tuple[int, int]] = {}
    for line in (root / "proc/stat").read_text().splitlines():
        head, *fields = line.split()
        if not head.startswith("cpu") or head == "cpu":
            continue
        v = [int(x) for x in fields]
        idle = v[3] + (v[4] if len(v) > 4 else 0)  # idle + iowait
        total = sum(v[:8])  # guest time is already inside user/nice
        out[int(head[3:])] = (total - idle, total)
    return out


def busy_fractions(root: Path, seconds: float, sleep=time.sleep) -> dict[int, float]:
    a = read_times(root)
    sleep(seconds)
    b = read_times(root)
    frac: dict[int, float] = {}
    for cpu, (busy1, tot1) in b.items():
        busy0, tot0 = a.get(cpu, (busy1, tot1))
        dt = tot1 - tot0
        frac[cpu] = (busy1 - busy0) / dt if dt > 0 else 0.0
    return frac


def l3_domains(root: Path, cpus: list[int]) -> list[list[int]]:
    """Distinct L3 domains (cache index3 shared_cpu_list), lowest CPU first."""
    seen: dict[tuple[int, ...], None] = {}
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list"
        dom = tuple(parse_cpu_list(p.read_text())) if p.exists() else (cpu,)
        seen.setdefault(dom, None)
    return sorted((list(d) for d in seen), key=lambda d: d[0])


def siblings(root: Path, cpu: int) -> list[int]:
    """The hardware threads sharing `cpu`'s physical core, `cpu` itself included."""
    p = root / f"sys/devices/system/cpu/cpu{cpu}/topology/thread_siblings_list"
    return parse_cpu_list(p.read_text()) if p.exists() else [cpu]


def with_cache_peers(root: Path, cpus: list[int]) -> list[int]:
    """`cpus` expanded with every CPU sharing their last-level cache (SMT siblings included)."""
    out: set[int] = set()
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list"
        out.update(parse_cpu_list(p.read_text()) if p.exists() else siblings(root, cpu))
    return sorted(out)


def primary_threads(root: Path, cpus: list[int]) -> list[int]:
    """One hardware thread per physical core (the lowest sibling)."""
    keep = []
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/topology/thread_siblings_list"
        sib = parse_cpu_list(p.read_text()) if p.exists() else [cpu]
        if cpu == min(sib):
            keep.append(cpu)
    return keep


def pick(root: Path, n: int, frac: dict[int, float], max_busy: float) -> list[int] | None:
    """The first n idle primary CPUs of the L3 domain with the most idle ones."""
    best: list[int] | None = None
    for dom in l3_domains(root, sorted(frac)):
        idle = [c for c in primary_threads(root, dom) if frac.get(c, 1.0) <= max_busy]
        if len(idle) >= n and (best is None or len(idle) > len(best)):
            best = idle
    return None if best is None else best[:n]


def parse_stat(text: str) -> tuple[str, str, int, int, int]:
    """`/proc/.../stat` -> (comm, state, ppid, last cpu, utime+stime).

    comm may contain spaces and parentheses; the ticks are the thread's own CPU time in USER_HZ
    jiffies, the unit `proc/stat` reports in too, so the two can be subtracted.
    """
    head, _, tail = text.rpartition(")")
    f = tail.split()  # f[0] state (3), f[1] ppid (4), f[11] utime (14), f[12] stime (15), f[36] processor (39)
    return head.partition("(")[2], f[0], int(f[1]), int(f[36]), int(f[11]) + int(f[12])


def is_own(pid: int, own: list[int] | tuple[int, ...], ppids: dict[int, int]) -> bool:
    """Is `pid` one of `own`, or a process below one of them (its subtree)?"""
    seen = 0
    while pid > 1 and seen < 64:
        if pid in own:
            return True
        pid, seen = ppids.get(pid, 0), seen + 1
    return False


def threads(root: Path) -> list[tuple[int, int, str, str, int, int, int]]:
    """(pid, tid, comm, state, ppid, last cpu, utime+stime) of every thread readable under `proc`.

    Reads `proc/<pid>/stat` (for the process's parent), `proc/<pid>/task/<tid>/stat` (for the
    thread); a thread or process that exits mid-scan is skipped. The parent is read in the *same*
    pass as the thread list, so the own-tree walk below cannot use a parent map from a different
    instant and misattribute a recycled pid (#185).
    """
    out = []
    for pdir in (root / "proc").iterdir():
        if not pdir.name.isdigit():
            continue
        pid = int(pdir.name)
        try:
            ppid = parse_stat((pdir / "stat").read_text())[2]
        except (OSError, IndexError, ValueError):
            ppid = None
        try:
            tasks = list((pdir / "task").iterdir())
        except OSError:
            continue
        for t in tasks:
            try:
                comm, state, parent, cpu, ticks = parse_stat((t / "stat").read_text())
            except (OSError, IndexError, ValueError):
                continue
            out.append((pid, int(t.name), comm, state, ppid if ppid is not None else parent,
                        cpu, ticks))
    return out


def parent_map(rows) -> dict[int, int]:
    """pid -> parent pid from one `threads()` scan (the map and the thread list share an instant)."""
    return {pid: ppid for pid, _, _, _, ppid, _, _ in rows if ppid is not None}


def own_threads(root: Path, own: list[int]) -> dict[int, tuple[int, int]]:
    """tid -> (last cpu, utime+stime) for every thread of this run's own process tree."""
    rows = threads(root)
    ppids = parent_map(rows)
    return {tid: (cpu, ticks) for pid, tid, _, _, _, cpu, ticks in rows
            if is_own(pid, own, ppids)}


def own_cpu_ticks(before: dict[int, tuple[int, int]], after: dict[int, tuple[int, int]]) -> dict[int, int]:
    """The own tree's CPU time (jiffies) per CPU: the CPU each thread last ran on when the window closed.

    A thread that did not exist when the window opened contributes nothing; one that migrated within
    the window is charged to where it ended, which `check_cpus` clamps to what that CPU was busy.
    """
    out: dict[int, int] = {}
    for tid, (cpu, ticks) in after.items():
        used = ticks - before.get(tid, (cpu, ticks))[1]
        if used > 0:
            out[cpu] = out.get(cpu, 0) + used
    return out


def busy_threads_line(root: Path, cpu_list: str, own: list[int], exclude=()) -> str:
    """One line naming who ran on the measured CPUs: `pid/tid: comm`, own tree first, then foreign.

    `exclude` names pids that are the observer itself (the `who` process lists /proc; naming its
    own thread under "own tree" is noise, not evidence, #185). One `threads()` scan supplies both
    the running threads and the parent map, so they describe the same instant.
    """
    cpus = set(with_cache_peers(root, parse_cpu_list(cpu_list)))
    rows = threads(root)
    ppids = parent_map(rows)
    skip = set(exclude)
    running = [(pid, tid, comm) for pid, tid, comm, state, _, cpu, _ in rows
               if state == "R" and cpu in cpus and pid not in skip]
    mine = sorted(f"{p}/{t}: {c}" for p, t, c in running if is_own(p, own, ppids))
    foreign = sorted(f"{p}/{t}: {c}" for p, t, c in running if not is_own(p, own, ppids))
    return (f"idle_cpus: running on cpus {cpu_list}: own tree ({len(mine)}) [{'; '.join(mine)}]; "
            f"foreign ({len(foreign)}) [{'; '.join(foreign)}]")


def check_cpus(root: Path, cpu_list: str, seconds: float, max_busy: float,
               own: list[int] | tuple[int, ...] = (), sleep=time.sleep, out=None) -> int:
    """The idle verdict for `cpu_list`: 0 when quiet, 1 when a measured CPU or a cache peer is busy.

    This run's own process tree (`own`) is not foreign load (#231): its CPU time over the window is
    taken out of what the CPU it last ran on was busy, and never more than that CPU was busy.
    Everything else stays: a foreign process's time is not ours to subtract, so a CPU still above
    the threshold after the exclusion rejects the row.
    """
    out = sys.stderr if out is None else out
    requested = parse_cpu_list(cpu_list)
    cpus = with_cache_peers(root, requested)
    before = own_threads(root, list(own))
    t0 = read_times(root)
    sleep(seconds)
    t1 = read_times(root)
    mine = own_cpu_ticks(before, own_threads(root, list(own)))
    frac: dict[int, float] = {}
    excused: dict[int, float] = {}
    for c in cpus:
        mark = "" if c in requested else " (cache peer)"
        if c not in t1:
            frac[c] = 1.0  # a CPU whose time cannot be read is not evidence that it was idle
            print(f"cpu{c} busy=1.000 unreadable{mark}", file=out)
            continue
        busy1, tot1 = t1[c]
        busy0, tot0 = t0.get(c, (busy1, tot1))
        dt = tot1 - tot0
        raw = (busy1 - busy0) / dt if dt > 0 else 0.0
        own_frac = min(mine.get(c, 0), busy1 - busy0) / dt if dt > 0 else 0.0
        frac[c] = raw - own_frac
        if own_frac > 0:
            excused[c] = own_frac
        own_note = f" own={own_frac:.3f}" if own_frac > 0 else ""
        print(f"cpu{c} busy={raw:.3f}{own_note}{mark}", file=out)
    if excused:
        print(f"idle_cpus: excluded this run's own tree from the verdict (#231): "
              f"{sum(excused.values()):.3f} of a core on cpus {sorted(excused)}", file=out)
    busy = sorted(c for c in cpus if frac.get(c, 1.0) > max_busy)
    if busy:
        print(f"idle_cpus: busy CPUs {busy}", file=out)
        return 1
    return 0


def main(argv: list[str] | None = None, root: Path = Path("/"), sleep=time.sleep) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("who", help="name the running threads on CPUS, split into own tree and foreign (#183)")
    w.add_argument("arg", help="a CPU list")
    w.add_argument("--own", type=int, action="append", default=[], help="a pid whose subtree is this run's own")
    for name in ("pick", "check"):
        p = sub.add_parser(name)
        p.add_argument("arg", help="number of CPUs (pick) or a CPU list (check)")
        p.add_argument("--seconds", type=float, default=DEFAULT_SECONDS)
        p.add_argument("--max-busy", type=float, default=DEFAULT_MAX_BUSY)
        if name == "check":
            p.add_argument("--own", type=int, action="append", default=[],
                           help="a pid whose subtree is this run's own, not foreign load (#231)")
    a = ap.parse_args(argv)
    if not (root / "proc/stat").exists() or (root == Path("/") and not sys.platform.startswith("linux")):
        print("idle_cpus: not Linux; CPU pinning is unavailable on this host", file=sys.stderr)
        return 3
    if a.cmd == "who":
        print(busy_threads_line(root, a.arg, a.own, exclude=(os.getpid(),)), file=sys.stderr)
        return 0
    if a.cmd == "check":
        return check_cpus(root, a.arg, a.seconds, a.max_busy, a.own, sleep)
    frac = busy_fractions(root, a.seconds, sleep)
    got = pick(root, int(a.arg), frac, a.max_busy)
    if got is None:
        print(f"idle_cpus: no L3 domain has {a.arg} idle CPUs (max busy {a.max_busy})", file=sys.stderr)
        return 2
    print(",".join(map(str, got)))
    return 0

if __name__ == "__main__":
    sys.exit(main())
