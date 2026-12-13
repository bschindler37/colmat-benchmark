#!/bin/bash
#SBATCH -p F2fat
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -t 24:00:00
#SBATCH -o /home/k0156/k015600/work/cb101-logs/%x.%j.log
# colmat-benchmark#101: one campaign suite on one whole ohtaka-fat node, MKL arm only, frozen v2 timing
# (reps 5, --aa 2, prime 250 ms). Submit one suite per job:
#   sbatch -J cb101-small ~/work/cb101-ops/run.sbatch small
# The recorder (and the tunnel) run on the observer CPUs (node 3); the 112T row has none and the recorder
# records "observer unavailable" for the run, as for the 128T row of #143.
# The job BUILDS ITS OWN fbench (record_run builds before it times; the build is outside every timing).
set -u
SHORT=${1:?small|large|c64}; SUITE=faer-kernels-ohtaka-$SHORT; LABEL=ohtaka-101-$SHORT-mkl-v2
# One checkout per suite: record_run holds a non-blocking exclusive lock at <checkout>/target/campaign.lock,
# so three jobs in one checkout would refuse each other. Three jobs run at the same time on three nodes.
export CB101=$HOME/work/cb101-$SHORT
source $HOME/work/cb101-ops/env-mkl.sh
source $HOME/work/cb101-ops/tunnel.sh
cd "$CB101" || exit 1
echo "job=$SLURM_JOB_ID host=$(hostname) start=$(date -Is) suite=$SUITE head=$(git rev-parse HEAD) dirty=$(git status --porcelain | wc -l) colmat=$(git -C extern/colmat rev-parse HEAD)"
echo "timing-policy: reps=5 aa=2 prime-ms=250 (frozen v2)"
lscpu | grep -q 'Xeon.*8280' || { echo "ERROR: not a fat node" >&2; exit 2; }
# Boost: the fat node exposes intel_pstate/no_turbo (=0, turbo on) but an unprivileged job cannot switch it
# off (sudo needs a password), so the recorder would refuse to start. FBENCH_ALLOW_BOOST=1 records the
# deviation instead (raw switch kept in host.power) -- the precedent the 2026-11-22 fat pages were produced
# under, which keeps the new pages comparable with them. Such a run is NOT comparable with a boost-off run;
# the suites say so in their known_blind_spots.
export FBENCH_ALLOW_BOOST=1
echo "power: no_turbo=$(cat /sys/devices/system/cpu/intel_pstate/no_turbo 2>/dev/null || echo n/a) FBENCH_ALLOW_BOOST=$FBENCH_ALLOW_BOOST"
export PINNED_EVIDENCE_DIR=$HOME/work/cb101-evidence/$SLURM_JOB_ID; mkdir -p "$PINNED_EVIDENCE_DIR"
# The build, inside this job and on every core of the allocation. Stated, not assumed: cargo's own default
# would also be the CPUs it sees, but a silent fall-back to one core is indistinguishable from a serial
# build in the timing, so the job sets it and the log names what the build used. A hung build is capped
# (timeout) instead of burning the 24 h allocation. record_run's own build afterwards is then a no-op.
export CARGO_BUILD_JOBS=112
echo "build: CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS nproc=$(nproc) host=$(hostname) start=$(date -Is)"
tb=$(date +%s)
# `--target-profile ohtaka-fat` names the compiler target this build is for, from `targets:` in
# benchmarks/profiles.yaml (colmat-benchmark#153); the recorder then exports the same one for its own
# build, so this warm-up and the recorded build are one kernel. `build_for_faer_rev.sh` invokes
# `scripts/build_target.py` which needs Python 3 + PyYAML from the campaign venv; name it explicitly
# instead of relying on PATH order from env-mkl.sh.
export FBENCH_PYTHON="${FBENCH_PYTHON:-$HOME/venv-cb101/bin/python3}"
BENCH_VENDOR=mkl BENCH_FEATURES=fbench/link-mkl timeout 10800 scripts/build_for_faer_rev.sh --checkout "$CB101/extern/colmat" \
    --upstream "$CB101/extern/upstream-faer" --vendor mkl --out "$CB101/target/pin-mkl.env" --bin fbench \
    --target-profile ohtaka-fat \
    > "$HOME/work/cb101-logs/build-$SHORT.$SLURM_JOB_ID.full.log" 2>&1
brc=$?
echo "build: rc=$brc wall=$(( $(date +%s)-tb ))s jobs_used=$(grep -c '^ *Compiling' "$HOME/work/cb101-logs/build-$SHORT.$SLURM_JOB_ID.full.log") crates compiled; log=build-$SHORT.$SLURM_JOB_ID.full.log"
[ $brc = 0 ] || { echo "ERROR: in-job build failed or timed out (rc=$brc)" >&2; exit $brc; }
t0=$(date +%s)
PINNED_RETRIES=8 PINNED_WAIT=30 taskset -c "$CB101_OBS" python scripts/record_run.py ohtaka-fat "$SUITE" --vendor mkl \
    --checkout "$CB101/extern/colmat" --upstream "$CB101/extern/upstream-faer" --label "$LABEL" \
    --reps 5 --aa 2 --prime-ms 250
rc=$?
RUN=$(ls -dt data/results/ohtaka-fat/$SUITE/*-$LABEL 2>/dev/null | head -1)
echo "rc=$rc wall=$(( $(date +%s)-t0 ))s run=$RUN"
[ -n "$RUN" ] && echo "POLICY LINE: $(grep -m1 'timing policy:' "$RUN/report.md")"
exit $rc
