#!/usr/bin/env bash
# driver-bench: build both candidates from their committed Cargo.lock, then time LLT and LU on one
# thread, the two candidates interleaved (next, rs, rs, next for each rep pair). See README.md.
#
#   driver-bench/run.sh [OUT_DIR]       default: driver-bench/target/runs/<UTC timestamp>
#
# Environment: BENCH_SIZES, BENCH_MS, BENCH_PRIME_MS, BENCH_MIN_SAMPLES, BENCH_MAX_SAMPLES
# (common.rs), BENCH_PRIMITIVES (default "llt lu"), BENCH_DTYPES (default "f64 c64"),
# BENCH_REPS (default 2: one ABBA pair), BENCH_CPU (Linux: a CPU list for `taskset -c`).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out=${1:-$here/target/runs/$(date -u +%Y%m%dT%H%M%SZ)}
mkdir -p "$out"

for c in colmat-next colmat-rs; do
  (cd "$here/$c" && cargo build --release --locked --quiet)
done
next=$here/colmat-next/target/release/driver-bench-colmat-next
rs=$here/colmat-rs/target/release/driver-bench-colmat-rs

# the manifest: what the records do not repeat
host_model() {
  case "$(uname -s)" in
    Darwin) sysctl -n machdep.cpu.brand_string ;;
    *) lscpu | sed -n 's/^Model name: *//p' | head -1 ;;
  esac
}
export DB_HARNESS=$(git -C "$here" rev-parse HEAD)
# published runs under results/ do not make the harness dirty
changes=$(git -C "$here" status --porcelain -- . ":(exclude)results")
export DB_DIRTY=$([ -z "$changes" ] && echo 0 || echo 1)
# the binaries relative to the repository, and no hostname: a run directory can be published as
# written
root=$(cd "$here/.." && pwd)
export DB_MODEL=$(host_model) DB_NEXT=${next#"$root"/} DB_RS=${rs#"$root"/}
python3 - "$out/manifest.json" <<'PY'
import json, os, platform, sys
e = os.environ
json.dump({
    "schema": "driver-bench/1",
    "harness": {"commit": e["DB_HARNESS"], "dirty": e["DB_DIRTY"] == "1", "path": "driver-bench"},
    "host": {"model": e["DB_MODEL"].strip(), "os": platform.platform(),
             "machine": platform.machine(), "cpus": os.cpu_count()},
    "binaries": {"colmat-next": e["DB_NEXT"], "colmat-rs": e["DB_RS"]},
    "environment": {k: v for k, v in e.items() if k.startswith("BENCH_")},
    "placement": e.get("BENCH_CPU", "unpinned"),
}, open(sys.argv[1], "w"), indent=2)
PY

# the measured process gets no ambient thread budget
launch() {
  local rep=$1; shift
  if [ -n "${BENCH_CPU:-}" ]; then set -- taskset -c "$BENCH_CPU" "$@"; fi
  env -u RAYON_NUM_THREADS -u OMP_NUM_THREADS -u OPENBLAS_NUM_THREADS -u MKL_NUM_THREADS \
    BENCH_REP="$rep" "$@" >> "$out/samples.jsonl"
}

reps=${BENCH_REPS:-2}
for p in ${BENCH_PRIMITIVES:-llt lu}; do
  for t in ${BENCH_DTYPES:-f64 c64}; do
    for ((r = 0; r < reps; r++)); do
      if ((r % 2 == 0)); then order=("$next" "$rs"); else order=("$rs" "$next"); fi
      for bin in "${order[@]}"; do
        echo "rep $r: $(basename "$bin") $p $t" >&2
        launch "$r" "$bin" "$p" "$t"
      done
    done
  done
done
python3 "$here/summarize.py" "$out" | tee "$out/summary.md"
