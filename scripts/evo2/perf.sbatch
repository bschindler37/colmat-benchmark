#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# evo2 perf short job: max 30 minutes (intended for higher PriorityTier in site slurm.conf so short
# iterations can interleave between bench cells; the script itself does not set Slurm priority).
# -c 16 matches evo2's SMT-off measurement profile (evo2-zen5-16c-smt-off, benchmarks/profiles.yaml:53-89);
# --exclusive reserves the whole node (override with --cpus-per-task=32 if slurm.conf exposes SMT-on 32 CPUs).
# Same fail-closed host/power/idle/single-cell verification as scripts/evo2/run.sbatch, plus strict
# 30-minute walltime enforcement (exit 2 above 30m). Example (from an evo worker):
#   ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/perf.sbatch small mkl -- --no-publish --shapes 64,64x64x64,32,32x32x32 --threads 4,8 --label perf-exp"
set -euo pipefail

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:+$SLURM_SUBMIT_DIR/scripts/evo2}"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    echo "ERROR: cannot locate scripts/evo2/common.sh (submit with --chdir=<checkout> or set EVO2_SCRIPTS_DIR)" >&2
    exit 2
}

EVO2_COMMON_SH=$(evo2_locate_common)
# shellcheck source=scripts/evo2/common.sh
source "$EVO2_COMMON_SH"
evo2_run_job perf "$@"
