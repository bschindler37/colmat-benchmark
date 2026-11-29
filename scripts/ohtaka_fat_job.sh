#!/usr/bin/env bash
# One campaign suite on one ISSP ohtaka FAT node, MKL arm only (colmat-benchmark#101, #156).
#
#   sbatch -p F2fat --time=24:00:00 --nodes=1 --ntasks=1 --cpus-per-task=112 \
#          -J cb101-<suite> -o "$CB_ROOT/slurm-%x-%j.out" scripts/ohtaka_fat_job.sh <small|large|c64>
#
# The queue, walltime and node shape are the `submission:` block of the `ohtaka-fat` profile in
# benchmarks/profiles.yaml, which also says why (F2fat is the charged queue; B waits; i1fat times out).
# This script only wraps the recorder command the ohtaka-cpu v2 run recorded in its run.yaml:
#   scripts/record_run.py <profile> <suite> --vendor <arm> --checkout ... --upstream ... \
#       --label ... --reps 5 --aa 2 --prime-ms 250
# Environment: CB_ROOT (required) is a checkout of this repository whose extern/colmat and
# extern/upstream-faer are real git checkouts at the pins; CB_VENV optionally names a Python venv
# with requirements.txt installed (default $CB_ROOT/.venv).
set -euo pipefail

SUITE_SHORT="${1:?usage: ohtaka_fat_job.sh <small|large|c64>}"
case "$SUITE_SHORT" in small|large|c64) ;; *) echo "ERROR: suite must be small, large or c64" >&2; exit 2;; esac
SUITE="faer-kernels-ohtaka-$SUITE_SHORT"
PROFILE=ohtaka-fat
CB_ROOT="$(cd "${CB_ROOT:?set CB_ROOT to the repository checkout}" && pwd -P)"
CB_VENV="${CB_VENV:-$CB_ROOT/.venv}"
cd "$CB_ROOT"

# MKL as the earlier ohtaka MKL runs loaded it (suite note, faer-kernels-ohtaka-large).
module load oneapi_mkl/2025.2.0 2>/dev/null || module load oneapi_mkl
export PATH="$HOME/.cargo/bin:$PATH"

# Refuse to measure anything but what was asked for, before any build or timing.
fail() { echo "ERROR: $*" >&2; exit 2; }
PIN="$(grep -v '^#' pins/colmat.rev | tr -d '[:space:]')"
[[ "$(git -C extern/colmat rev-parse HEAD)" == "$PIN" ]] || fail "extern/colmat is not at pins/colmat.rev ($PIN)"
[[ -z "$(git -C extern/colmat status --porcelain)" ]] || fail "extern/colmat is dirty"
TAG="$(grep -v '^#' pins/upstream-faer.rev | tr -d '[:space:]')"
git -C extern/upstream-faer rev-parse -q --verify "$TAG^{commit}" >/dev/null || fail "extern/upstream-faer lacks tag $TAG"
[[ "$(git -C extern/upstream-faer rev-parse HEAD)" == "$(git -C extern/upstream-faer rev-parse "$TAG^{commit}")" ]] \
  || fail "extern/upstream-faer is not at $TAG"
lscpu | grep -q 'Xeon.*8280' || fail "this is not an ohtaka fat node: $(lscpu | grep 'Model name')"
[[ "$(nproc --all)" == 112 && "$(nproc)" == 112 ]] || fail "need all 112 CPUs; the allocation has $(nproc) of $(nproc --all)"

echo "job ${SLURM_JOB_ID:-none} on $(hostname): $SUITE, colmat $PIN, upstream $TAG, MKLROOT=${MKLROOT:-unset}"
LABEL="ohtaka-101-$SUITE_SHORT-mkl-v2"
"$CB_VENV/bin/python" scripts/record_run.py "$PROFILE" "$SUITE" --vendor mkl \
  --checkout "$CB_ROOT/extern/colmat" --upstream "$CB_ROOT/extern/upstream-faer" \
  --label "$LABEL" --reps 5 --aa 2 --prime-ms 250

# The frozen-baseline check: a run below it is unusable, so say so in the job's own output.
RUN="$(ls -dt data/results/$PROFILE/$SUITE/*-"$LABEL" | head -1)"
echo "run directory: $RUN"
POLICY="$(grep -m1 'timing policy:' "$RUN/report.md" || true)"
echo "POLICY LINE: ${POLICY:-<none in report.md>}"
grep -q 'timing policy: v2, median of 5 reps, priming 250 ms' <<<"$POLICY" || { echo "BELOW BASELINE: repeat this suite" >&2; exit 3; }
