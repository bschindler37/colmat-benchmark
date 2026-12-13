#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 12:00:00
# evo2 bench job: one cell (small|large) x one vendor (mkl|openblas|aocl) per Slurm job.
# -c 16 matches evo2's SMT-off measurement profile (evo2-zen5-16c-smt-off, benchmarks/profiles.yaml:53-89);
# --exclusive reserves the whole node (override with --cpus-per-task=32 if slurm.conf exposes SMT-on 32 CPUs).
# Never submit more than one cell in a single job. Example (from an evo worker; cd into the cell
# checkout first because sbatch resolves the script path against the submit cwd, not --chdir):
#   ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/run.sbatch small mkl"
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
evo2_run_job bench "$@"
