#!/usr/bin/env bash
# Run one measurement pinned to CPUS, valid only if CPUS were idle right
# before and right after it. The command's stdout is printed only for a valid
# run; a run spoiled by other load is retried up to PINNED_RETRIES times
# (default 3; the large grid uses PINNED_RETRIES=40 PINNED_WAIT=60, see docs/protocol-v2-baseline.md
# "Large-grid retry policy", #183), waiting PINNED_WAIT seconds (default 30) for the cores to become
# idle. Rejected executions are archived, never silently overwritten. A caller
# writing a CSV must declare its effective output path with PINNED_CSV; this
# generic wrapper does not guess a program's argument grammar.
#
#   pinned.sh CPUS -- COMMAND [ARGS...]
#
# Exits 75 when no valid run was obtained, and 76 when the command itself failed (#163).
#
# A failed command (#163) is a *failed cell*, not a reason to lose the run: its stdout, its stderr
# (kept apart, and still echoed on this script's stderr), its exit status, a signal reading of that
# status and the idle-guard snapshot taken before it ran are archived in one directory,
# `<PINNED_CSV or evidence/pinned>.failed.XXXXXX/`, the path is printed on a `pinned.sh: cell failed:`
# line (with `exit-path.txt`, #187: cgroup memory.events delta and kernel-log delta, or why they are
# unavailable), and the script exits 76 so a caller can record the cell as failed and go on to the next one.
# There is no post-check and no retry: one failure, one archive. A status above 128 is, by the shell's
# convention, death by signal (status-128); 137 (SIGKILL) is what the kernel's OOM killer sends.
#
# Evidence location (#143): the command's stdout and the guard log are created *in* an evidence
# directory on the shared filesystem, not in node-local /tmp, because on a Slurm compute node /tmp
# dies with the job and a four-hour failure would leave only a log line naming files that no
# longer exist. The directory is $PINNED_EVIDENCE_DIR if set, else
# $SLURM_SUBMIT_DIR/failed-evidence/$SLURM_JOB_ID inside a Slurm job, else $TMPDIR (or /tmp).
# Writing there directly (not copying from an EXIT trap) means a SIGKILL, a wall-time kill or a
# node failure still leaves the files; EXIT, TERM and INT traps also run cleanup so SIGTERM/SIGINT
# keep the evidence in place and log its shared-filesystem path on stderr. A valid run deletes them;
# a failed or signalled one keeps them. A
# rejected attempt (busy after the run) is archived beside $PINNED_CSV when that is declared, else
# in the evidence directory, so the "no valid run" outcome is on the shared filesystem too.
#
# Container mode (#99): with BENCH_CONTAINER=<name> the measured command runs *inside* that
# running container as `docker exec <name> taskset -c CPUS COMMAND...` instead of under a
# host `taskset`. The recorder, this script and the idle guard stay on the observing side
# (outside the container's cpuset); only the measured process is confined to the container's
# cpuset and then to CPUS inside it. The repository is mounted at the same path on both
# sides, so COMMAND's paths mean the same thing. The container's image and cpuset are
# echoed to stderr, hence into the guard log of every run. CPU affinity is Linux-only: on
# other hosts the command runs unpinned and a note goes to stderr.
#
# Placement (#172): who named the CPUs the command runs on. PINNED_PLACEMENT=declared (the default)
# pins it to CPUS with `taskset`, so CPUS is a declaration this script enforces.
# PINNED_PLACEMENT=allocated does not pin: this script launches the measured command itself as
# `srun --ntasks=1 --cpus-per-task=<number of CPUs in CPUS> --exact` (the site's own placement, with
# Slurm's default --cpu-bind, which is what a user of the host gets; #176) and refuses to run, with
# status 2, outside a Slurm job or without srun. CPUS is only the set the idle guard watches and the set the recorder compares the recorded
# allocation with. Either way the value is exported as FBENCH_PLACEMENT, the harness writes it into
# its `<csv>.affinity` sidecar beside the `Cpus_allowed_list` it read from /proc/self/status, and the
# recorder judges that list against CPUS. The idle window and the retry budget are the same in both.
#
# This copy lives in the harness repository, not in the measured library: faer
# has no `benchmarks/` directory and the fork's AGENTS.md forbids adding one, so
# the harness owns the timing protocol as well as the binary. It is the copy from
# `tensor4all/tlinalg-rs` `benchmarks/scripts/pinned.sh` at c5d1d61f (see
# docs/provenance.md), itself adapted from `tensor4all/tprims-rs`
# (MIT, Copyright (c) 2026 Lukas Devos and tensor4all contributors). The
# effective idle window, busy threshold and retry budget are echoed to stderr,
# so the guard log of a run records the policy that was actually in force
# rather than the one the manifest assumes.
set -euo pipefail
cpus=$1; shift
[[ ${1:-} == -- ]] && shift
here=$(cd "$(dirname "$0")" && pwd)
seconds=${PINNED_IDLE_SECONDS:-3}
max_busy=${PINNED_MAX_BUSY:-0.05}
retries=${PINNED_RETRIES:-3}
wait=${PINNED_WAIT:-30}
# The verdict excludes this run's own process tree (#231): on a row whose measured set is every
# online CPU there is no CPU left for the recorder or for this checker, so their own CPU time would
# otherwise reject the cell they are there to observe. `$$` is this script, `$PPID` the launcher
# that started it (the recorder); a thread of either, or below either, is ours. A foreign process on
# a measured CPU is still busy - its time is not ours to subtract - and still rejects the run.
check() { python3 "$here/idle_cpus.py" check "$cpus" --seconds "$seconds" --max-busy "$max_busy" \
    --own "$$" --own "$PPID" 2> "$guard"; }
placement=${PINNED_PLACEMENT:-declared}
count_cpus() {  # "0-3,8" -> 5
    local n=0 part
    for part in ${1//,/ }; do
        if [[ $part == *-* ]]; then n=$((n + ${part#*-} - ${part%-*} + 1)); else n=$((n + 1)); fi
    done
    echo "$n"
}
case $placement in
    declared) pin=(taskset -c "$cpus") ;;
    # allocated (#176): the site places the process. The command is launched as a Slurm step that asks
    # for the thread count and nothing else; the binding is Slurm's default (no --cpu-bind), which is
    # what a user of the host gets. A launcher that is not there is an error, never a silent fall back
    # to an unpinned or taskset run labelled allocated.
    allocated)
        [[ -n ${SLURM_JOB_ID:-} ]] || { echo "pinned.sh: PINNED_PLACEMENT=allocated needs a Slurm job (SLURM_JOB_ID unset); nothing ran" >&2; exit 2; }
        command -v srun >/dev/null || { echo "pinned.sh: PINNED_PLACEMENT=allocated needs srun on PATH; nothing ran" >&2; exit 2; }
        [[ -z ${BENCH_CONTAINER:-} ]] || { echo "pinned.sh: PINNED_PLACEMENT=allocated cannot be combined with BENCH_CONTAINER; nothing ran" >&2; exit 2; }
        pin=(srun --ntasks=1 --cpus-per-task="$(count_cpus "$cpus")" --exact) ;;
    *) echo "pinned.sh: PINNED_PLACEMENT=$placement is neither 'declared' nor 'allocated'" >&2; exit 2 ;;
esac
runner=(${pin[@]+"${pin[@]}"})
if [[ -n ${BENCH_CONTAINER:-} ]]; then
    runner=(docker exec "$BENCH_CONTAINER" ${pin[@]+"${pin[@]}"})
    echo "pinned.sh: measured in container $BENCH_CONTAINER: $(docker inspect -f 'image={{.Config.Image}} image_id={{.Image}} cpuset={{.HostConfig.CpusetCpus}}' "$BENCH_CONTAINER")" >&2
fi
if [[ $(uname -s) != Linux ]] || [[ ! -r /proc/stat ]] || ! command -v taskset >/dev/null; then
    echo "pinned.sh: CPU pinning unavailable on this host (Linux only); running unpinned" >&2
    exec "$@"
fi
echo "pinned.sh: cpus=$cpus placement=$placement idle_window=${seconds}s max_busy=$max_busy retries=$retries" >&2
[[ $placement == declared ]] || echo "pinned.sh: placement=allocated: not pinning; launched as ${pin[*]} (Slurm's default binding); the scheduler's set is measured and the recorder compares it with cpus=$cpus" >&2
export FBENCH_PLACEMENT=$placement
evidence=${PINNED_EVIDENCE_DIR:-}
if [[ -z $evidence && -n ${SLURM_JOB_ID:-} ]]; then
    evidence=${SLURM_SUBMIT_DIR:-$PWD}/failed-evidence/$SLURM_JOB_ID
fi
tmp=
made_dirs=()
if [[ -n $evidence ]]; then
    # Remember which directories this run creates, so a valid run leaves none of them behind.
    d=$evidence
    while [[ -n $d && $d != / && $d != . && ! -d $d ]]; do made_dirs+=("$d"); d=$(dirname -- "$d"); done
fi
if [[ -n $evidence ]] && mkdir -p -- "$evidence" 2>/dev/null \
        && tmp=$(mktemp "$evidence/pinned-stdout.XXXXXX" 2>/dev/null) \
        && guard=$(mktemp "$evidence/pinned-guard.XXXXXX" 2>/dev/null) \
        && errf=$(mktemp "$evidence/pinned-stderr.XXXXXX" 2>/dev/null); then
    :
else
    [[ -z $tmp ]] || rm -f -- "$tmp"

    [[ -z $evidence ]] || echo "pinned.sh: cannot create evidence dir $evidence; using ${TMPDIR:-/tmp}" >&2
    evidence=
    tmp=$(mktemp)
    guard=$(mktemp)
    errf=$(mktemp)
fi

# Exit path (#187): when a cell fails, say who ended it. Before the command runs we snapshot the
# cgroup `memory.events` of this process's cgroup and of its parent (inside a Slurm job the srun step
# is a sibling of this script's step, so the parent is the job cgroup, which covers it); after a
# failure the delta of every counter (oom, oom_kill, ...) and the kernel log since the start go to
# `exit-path.txt` in the archive. A source that cannot be read is written as "unavailable: <why>",
# never left out. Test hooks: PINNED_CGROUP_DIR (a directory standing in for the cgroup),
# PINNED_KERNEL_LOG_FILE (a file standing in for the kernel log).
cg_dirs() {
    local rel
    if [[ -n ${PINNED_CGROUP_DIR:-} ]]; then echo "$PINNED_CGROUP_DIR"; return; fi
    rel=$(sed -n 's/^0:://p' /proc/self/cgroup 2>/dev/null) || rel=
    [[ -n $rel ]] || return 0
    echo "/sys/fs/cgroup$rel"
    [[ $rel == / ]] || echo "/sys/fs/cgroup$(dirname -- "$rel")"
}
events_snapshot() {  # "<cgroup dir><TAB><counter><TAB><value>" per line
    local d
    while IFS= read -r d; do
        [[ -r $d/memory.events ]] && awk -v d="$d" -v OFS='\t' '{print d, $1, $2}' "$d/memory.events"
    done < <(cg_dirs)
    return 0
}
exit_path_report() {  # $1 = events snapshot before, $2 = start epoch, $3 = archive dir
    local before=$1 start=$2 out=$3/exit-path.txt after d key v b any=0 log
    {
        echo "# exit path of the failed cell (#187): evidence for 'the kernel killed it' vs 'it chose to exit'"
        echo "# note: the parent cgroup's counters also include sibling steps of the same job; a delta there is not necessarily this cell's"
        after=$(events_snapshot)
        if [[ -z $after ]]; then
            echo "cgroup memory.events: unavailable: no readable memory.events for this process's cgroup or its parent (cgroup v1, no /proc/self/cgroup, or not permitted)"
        else
            while IFS=$'\t' read -r d key v; do
                b=$(awk -F'\t' -v d="$d" -v k="$key" '$1==d && $2==k {print $3}' <<< "$before")
                echo "cgroup memory.events delta: $d $key ${b:-0} -> $v (+$((v - ${b:-0})))"
                any=1
            done <<< "$after"
            [[ $any == 1 ]] || echo "cgroup memory.events: unavailable: empty"
        fi
        if [[ -n ${PINNED_KERNEL_LOG_FILE:-} ]]; then
            if [[ -r $PINNED_KERNEL_LOG_FILE ]]; then echo "kernel log since start (from $PINNED_KERNEL_LOG_FILE):"; tail -n 200 -- "$PINNED_KERNEL_LOG_FILE"
            else echo "kernel log: unavailable: cannot read $PINNED_KERNEL_LOG_FILE"; fi
        elif command -v journalctl >/dev/null && log=$(journalctl -k --since "@$start" --no-pager 2>&1) \
                && [[ -n $log ]] && ! grep -qiE 'no entries|no journal files|insufficient permissions|not seeing messages' <<< "$log"; then
            # An unprivileged journalctl can exit 0 having seen nothing ("-- No entries --"): that is
            # "unavailable", not "the kernel logged nothing", so it falls through to dmesg.
            echo "kernel log since start (journalctl -k --since @$start, last 200 lines):"; tail -n 200 <<< "$log"
        elif command -v dmesg >/dev/null && log=$(dmesg 2>&1); then
            echo "kernel log: journalctl unavailable; dmesg tail (NOT a delta; the last 200 lines, compare timestamps with start epoch $start):"; tail -n 200 <<< "$log"
        else
            echo "kernel log: unavailable: journalctl and dmesg both failed or are missing (a non-root user on a compute node usually may not read the kernel log); ask the site for 'journalctl -k' / 'dmesg' of the node around epoch $start"
        fi
    } > "$out" 2>&1 || true
}
keep=0
cleaned=0
child_pid=
cleanup() {
    [[ $cleaned == 0 ]] || return 0
    cleaned=1
    if [[ $keep == 1 ]]; then
        echo "pinned.sh: evidence retained at $tmp, $errf and $guard" >&2
    else
        rm -f "$tmp" "$guard" "$errf"
        for d in ${made_dirs[@]+"${made_dirs[@]}"}; do rmdir -- "$d" 2>/dev/null || true; done
    fi
}
on_signal() {
    local code=$1
    keep=1
    if [[ -n $child_pid ]]; then
        # A non-interactive background child inherits SIG_IGN for SIGINT, so stop it with TERM.
        kill -s TERM "$child_pid" 2>/dev/null || true
        wait "$child_pid" 2>/dev/null || true
        child_pid=
    fi
    cleanup
    trap - EXIT
    exit "$code"
}
trap cleanup EXIT
trap 'on_signal 143' TERM
trap 'on_signal 130' INT
for attempt in $(seq 1 "$retries"); do
    if ! check; then
        echo "pinned.sh: cpus $cpus busy before run (attempt $attempt); waiting" >&2
        cat "$guard" >&2
        sleep "$wait" &
        child_pid=$!
        wait "$child_pid" || true
        child_pid=
        continue
    fi
    events_before=$(events_snapshot); started=$(date +%s)
    keep=1  # Retain through command execution, post-check and fallible archival.
    ${runner[@]+"${runner[@]}"} "$@" > "$tmp" 2> "$errf" &
    child_pid=$!
    if wait "$child_pid"; then
        child_pid=
        cat "$errf" >&2
    else
        status=$?
        child_pid=
        cat "$errf" >&2
        # Failed cell (#163): archive both streams, the status and the pre-run guard snapshot, then
        # report it with a distinct status. No post-check (the load is not ours to judge after a
        # crash) and no retry.
        if (( status > 128 )); then
            signal=$((status - 128)); kind=signal
            signame=$(kill -l "$signal" 2>/dev/null || echo "$signal")
        else
            signal=; signame=; kind=exit
        fi
        archive_base=${PINNED_CSV:-}
        if [[ -z $archive_base ]]; then archive_base=${evidence:+$evidence/pinned}; fi
        if archive=$(mktemp -d "${archive_base:-${TMPDIR:-/tmp}/pinned}.failed.XXXXXX") \
                && cp -- "$tmp" "$archive/command.stdout" && cp -- "$errf" "$archive/command.stderr" \
                && cp -- "$guard" "$archive/guard.log" \
                && { [[ -z ${PINNED_CSV:-} || ! -e ${PINNED_CSV:-} ]] || cp -- "$PINNED_CSV" "$archive/partial.csv"; } \
                && printf '{"status": %s, "kind": "%s", "signal": %s, "signal_name": "%s", "cpus": "%s", "command": "%s"}\n' \
                    "$status" "$kind" "${signal:-null}" "${signame:-}" "$cpus" "$1" > "$archive/failure.json"; then
            exit_path_report "$events_before" "$started" "$archive"
            keep=0
            echo "pinned.sh: cell failed: status=$status kind=$kind${signame:+ signal=$signame}${signame:+ (status-128; 137/SIGKILL is the signal the OOM killer sends)} archive=$archive" >&2
            exit 76
        fi
        echo "pinned.sh: command failed ($status) and its archive could not be written; evidence stays in place" >&2
        exit "$status"
    fi
    if check; then
        cat "$tmp"
        keep=0
        echo "pinned.sh: cpus $cpus idle before and after (attempt $attempt)" >&2
        exit 0
    fi
    echo "pinned.sh: cpus $cpus busy after run (attempt $attempt); rejecting it" >&2
    archive_base=${PINNED_CSV:-}
    if [[ -z $archive_base ]]; then archive_base=${evidence:+$evidence/pinned}; fi
    archive=$(mktemp -d "${archive_base:-${TMPDIR:-/tmp}/pinned}.rejected.XXXXXX")
    echo "pinned.sh: rejected attempt $attempt archived at $archive" >&2
    cp -- "$tmp" "$archive/command.stdout"
    if [[ -n ${PINNED_CSV:-} ]]; then
        cp -- "$PINNED_CSV" "$archive/result.csv"
    fi
    cp -- "$guard" "$archive/guard.log"
    keep=0
done
# #183: name who was running on the measured CPUs at this instant (one /proc/<pid>/task scan of the
# threads in state R), own tree (this script and its parent launcher, with all their descendants - the
# same two pids `check` excludes from the verdict, #231) vs foreign. It is the line a reader of the
# exit-75 verdict gets, so it comes last.
who=$(python3 "$here/idle_cpus.py" who "$cpus" --own "$$" --own "$PPID" 2>&1) || who="idle_cpus: who unavailable"
echo "pinned.sh: no valid run on cpus $cpus after $retries attempts of ${seconds}s (exit 75 is the guard's verdict, not a failed cell); $who" >&2
exit 75
