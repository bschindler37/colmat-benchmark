#!/usr/bin/env bash
# Run one measurement pinned to CPUS, valid only if CPUS were idle right
# before and right after it. The command's stdout is printed only for a valid
# run; a run spoiled by other load is retried up to PINNED_RETRIES times
# (default 3), waiting PINNED_WAIT seconds (default 30) for the cores to become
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
# line, and the script exits 76 so a caller can record the cell as failed and go on to the next one.
# There is no post-check and no retry: one failure, one archive. A status above 128 is, by the shell's
# convention, death by signal (status-128); 137 (SIGKILL) is what the kernel's OOM killer sends.
#
# Evidence location (#143): the command's stdout and the guard log are created *in* an evidence
# directory on the shared filesystem, not in node-local /tmp, because on a Slurm compute node /tmp
# dies with the job and a four-hour failure would leave only a log line naming files that no
# longer exist. The directory is $PINNED_EVIDENCE_DIR if set, else
# $SLURM_SUBMIT_DIR/failed-evidence/$SLURM_JOB_ID inside a Slurm job, else $TMPDIR (or /tmp).
# Writing there directly (not copying from an EXIT trap) means a SIGKILL, a wall-time kill or a
# node failure still leaves the files. A valid run deletes them; a failed one keeps them. A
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
# PINNED_PLACEMENT=allocated does not pin: the caller launches the measured command through the
# site's own placement (`srun -c <threads> ...`, whose binding is what a user of the host gets) and
# CPUS is only the set the idle guard watches and the set the recorder compares the recorded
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
check() { python3 "$here/idle_cpus.py" check "$cpus" --seconds "$seconds" --max-busy "$max_busy" 2> "$guard"; }
placement=${PINNED_PLACEMENT:-declared}
case $placement in
    declared) pin=(taskset -c "$cpus") ;;
    allocated) pin=() ;;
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
[[ $placement == declared ]] || echo "pinned.sh: placement=allocated: not pinning; the scheduler's binding is measured and the recorder compares it with cpus=$cpus" >&2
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
keep=0
cleanup() {
    if [[ $keep == 1 ]]; then
        echo "pinned.sh: evidence retained at $tmp, $errf and $guard" >&2
    else
        rm -f "$tmp" "$guard" "$errf"
        for d in ${made_dirs[@]+"${made_dirs[@]}"}; do rmdir -- "$d" 2>/dev/null || true; done
    fi
}
trap cleanup EXIT
for attempt in $(seq 1 "$retries"); do
    if ! check; then
        echo "pinned.sh: cpus $cpus busy before run (attempt $attempt); waiting" >&2
        cat "$guard" >&2
        sleep "$wait"; continue
    fi
    keep=1  # Retain through command execution, post-check and fallible archival.
    if ${runner[@]+"${runner[@]}"} "$@" > "$tmp" 2> "$errf"; then
        cat "$errf" >&2
    else
        status=$?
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
echo "pinned.sh: no valid run on cpus $cpus" >&2
exit 75
