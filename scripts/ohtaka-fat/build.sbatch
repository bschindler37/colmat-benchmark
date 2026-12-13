#!/bin/bash
#SBATCH -p i1fat
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -t 00:30:00
#SBATCH -J cb101-build
#SBATCH -o /home/k0156/k015600/work/cb101-logs/build.%j.log
# colmat-benchmark#101: build the MKL arm of fbench once, to prove the build works on a fat node.
# NOT part of the campaign: each measuring job builds its own binary inside the job (run.sbatch), as the
# ohtaka-cpu jobs do. This is a build, not a measurement, so the 30-minute debug queue is fine for it.
# `--target-profile ohtaka-fat` names the compiler target from `targets:` in benchmarks/profiles.yaml
# (colmat-benchmark#153): the build script refuses a target nobody named, in a job or on a host.
set -u
source $HOME/work/cb101-ops/env-mkl.sh
cd "$CB101" || exit 1
echo "job=$SLURM_JOB_ID host=$(hostname) head=$(git rev-parse HEAD) colmat=$(git -C extern/colmat rev-parse HEAD) MKLROOT=$MKLROOT"
BENCH_VENDOR=mkl BENCH_FEATURES=fbench/link-mkl scripts/build_for_faer_rev.sh --checkout "$CB101/extern/colmat" \
    --upstream "$CB101/extern/upstream-faer" --vendor mkl --out "$CB101/target/pin-mkl.env" --bin fbench \
    --target-profile ohtaka-fat \
    > "$HOME/work/cb101-logs/build-mkl.$SLURM_JOB_ID.full.log" 2>&1
rc=$?
tail -5 "$HOME/work/cb101-logs/build-mkl.$SLURM_JOB_ID.full.log"
echo "SUMMARY job=$SLURM_JOB_ID build_rc=$rc"; exit $rc
