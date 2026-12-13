# Running `colmat-benchmark` on `evo2` under Slurm

This document defines how `colmat-benchmark` jobs are submitted to `evo2` (`AMD Ryzen AI MAX+ 395`)
once Slurm is enabled on that host.

## Partitions

| partition | script | default walltime | purpose |
| --- | --- | --- | --- |
| `bench` | [`scripts/evo2/run.sbatch`](../scripts/evo2/run.sbatch) | `12:00:00` | Periodic long measurements. Strictly **1 cell = 1 job** (`-N 1 -n 1 -c 16 --exclusive`; `-c 16` matches the SMT-off measurement profile `evo2-zen5-16c-smt-off` in `benchmarks/profiles.yaml:53-89`, while `--exclusive` reserves the whole node — pass `--cpus-per-task=32` if `slurm.conf` exposes 32 SMT-on CPUs). Never bundle multiple cells (e.g. all 6 cells) into one job. |
| `perf` | [`scripts/evo2/perf.sbatch`](../scripts/evo2/perf.sbatch) | `00:30:00` | Short performance-iteration jobs (`-N 1 -n 1 -c 16 --exclusive`). Hard ceiling **30 minutes** (any request above 30 min is refused with exit 2). Intended for higher `PriorityTier` than `bench` in site `slurm.conf` so short iterations can interleave between `bench` cells (site configuration; the script itself does not set Slurm priority). Runs the exact same host/power/idle/placement gates as `bench`. |

You may also submit `scripts/evo2/run.sbatch` with `--partition=perf --time=00:30:00`; when
`SLURM_JOB_PARTITION=perf` is seen, the same 30-minute ceiling is enforced (exit 2 above 30 min).

## One cell = one job (6 cells)

Every `(cell, vendor)` pair is submitted as its own Slurm job with its own checkout directory (because
`scripts/record_run.py` holds a non-blocking exclusive lock at `<checkout>/target/campaign.lock`):

| cell # | args (`cell vendor`) | suite | vendor arm | per-cell checkout example |
| --- | --- | --- | --- | --- |
| 1 | `small mkl` | `colmat-kernels` | MKL | `$HOME/work/colmat-evo2/small-mkl` |
| 2 | `small openblas` | `colmat-kernels` | OpenBLAS | `$HOME/work/colmat-evo2/small-openblas` |
| 3 | `small aocl` | `colmat-kernels` | AOCL | `$HOME/work/colmat-evo2/small-aocl` |
| 4 | `large mkl` | `colmat-kernels-large` | MKL | `$HOME/work/colmat-evo2/large-mkl` |
| 5 | `large openblas` | `colmat-kernels-large` | OpenBLAS | `$HOME/work/colmat-evo2/large-openblas` |
| 6 | `large aocl` | `colmat-kernels-large` | AOCL | `$HOME/work/colmat-evo2/large-aocl` |

Passing more than one cell or vendor (for example `small large mkl`, `small,large mkl`, or `all`), or
attempting to override `--vendor`, `--checkout`, `--upstream`, or the suite after `--`, is refused
immediately with exit 2. For the `aocl` cells (cells 3 and 6), `AOCL_ROOT` is resolved via
`scripts/resolve_aocl_root.sh` (supporting AOCL 5.x and 6.x layouts and explicit `AOCL_ROOT`
overrides) and exported before the in-allocation build.

## No worker or resident processes on `evo2`

Do **not** run agent workers or persistent resident daemons on `evo2`. Measurements are submitted and
monitored remotely over SSH from a worker on `evo`.

Because `sbatch` resolves the script path against the SSH shell's working directory (`$HOME`) rather
than `--chdir`, `cd` into the cell checkout first (or pass `$HOME/work/colmat-evo2/<cell>-<vendor>/scripts/evo2/run.sbatch`
explicitly) so the submitted `#SBATCH` header and the sourced `scripts/evo2/common.sh` always come
from the same checkout:

```sh
jid=$(ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/run.sbatch small mkl")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

Short performance iteration on `perf` (max 30 min):

```sh
jid=$(ssh evo2 "cd \$HOME/work/colmat-evo2/small-mkl && sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/perf.sbatch small mkl -- --no-publish --shapes 64,64x64x64,32,32x32x32 --threads 4,8 --label perf-exp")
ssh evo2 "sacct -j $jid --format=JobID,Partition,State,Elapsed,ExitCode -P"
```

## Fail-closed in-job gates

Both `scripts/evo2/run.sbatch` and `scripts/evo2/perf.sbatch` share
[`scripts/evo2/common.sh`](../scripts/evo2/common.sh), print the sourced `common.sh` path and all
effective override/test-hook variables on the first log line, and exit `2` (fail closed) on any
configuration, host, profile, power, or single-cell violation — while a busy host exits `75` from
the idle gate, and non-zero build or `record_run.py` exit codes are propagated (unless
post-measurement power drift occurs, which exits `2`):

- **Slurm required**: `SLURM_JOB_ID` must be set (runs outside Slurm exit `2`).
- **Host identity and profile**: `/proc/cpuinfo` must identify `Ryzen AI MAX+ 395`; the hardware
  profile is inferred from online CPU count and SMT state (`evo2-zen5-16c-smt-off` or
  `evo2-zen5-16c`), and any explicit `EVO2_PROFILE` must match both the declared evo2 allowlist and
  the inferred host topology.
- **Boost off (`boost=0`)**: judged with the same rule as pinned `campaign_toolkit` (`@0a2ff1b`)
  `hostinfo.boost_decision` — if every online CPU exposes `cpuN/cpufreq/boost`, all per-CPU switches
  must be `0` (covering `evo2`'s `amd-pstate-epp`, where whole-host `cpufreq/boost` reads `1` while
  per-CPU reads `0`); otherwise whole-host `cpufreq/boost` must be `0`. `FBENCH_ALLOW_BOOST=1` is
  refused. Note that under global `cpufreq/boost=1`, `scripts/record_run.py`'s own boost gate
  additionally requires every online CPU's ACPI CPPC feedback counters (`acpi_cppc/feedback_ctrs`)
  to show `<= 1.0x` nominal delivered performance, so the wrapper's boost gate is a strict subset of
  `record_run.py`'s full gate (it never bypasses `record_run.py`).
- **Frequency and governor (`pre`, `pre-record`, and `post`)**: `scaling_max_freq=3000000` (from the
  `evo2-zen5-16c-smt-off` 3.0 GHz cap recorded in `benchmarks/profiles.yaml:64-78`) and
  `scaling_governor=performance` on every online CPU are verified at job start (`pre`), again
  immediately before `record_run.py` (`pre-record`, catching drift during the build before anything
  is written), and again after `record_run.py` finishes (`post`). **Manual discard on post-run
  drift**: because `post` runs after `record_run.py` has already written CSVs and `run.yaml` under
  `data/results/`, a `post` failure exits `2` and prints a warning; any run directory written by
  that job is tainted and **must be discarded manually** (never committed or published).
- **Placement (`PINNED_PLACEMENT=allocated`)**: exported unconditionally, with no outer `taskset`;
  placement is delegated to Slurm cgroups (`srun --ntasks=1 --cpus-per-task=<N> --exact` via
  `benchmarks/scripts/pinned.sh`, recorded in `<csv>.affinity` as `placement: allocated`).
- **Idle gate on allocated CPUs**: `benchmarks/scripts/idle_cpus.py check` runs against
  `Cpus_allowed_list` from `/proc/self/status`; a busy host exits `75`, unexpected `idle_cpus.py`
  errors (exit status other than `0`/`1`) fail closed with exit `2`, and
  `BENCHMARK_ALLOW_BUSY_HOST=1` is refused (exit `2`).
- **In-allocation build and evidence**: ambient build-affecting variables (`BENCH_BUILD_PROFILE`,
  `FBENCH_FORK_EXTRA_FEATURES`, `FBENCH_OPENBLAS_SYSTEM`, `FBENCH_TARGET_CPU`,
  `FBENCH_TARGET_FEATURES`, `RUSTFLAGS`, `CARGO_ENCODED_RUSTFLAGS`) are cleared and logged so the
  in-allocation build and `record_run.py` resolve identical target/profile/feature settings; `fbench`
  is built with `CARGO_BUILD_JOBS=$(nproc)`, and `PINNED_EVIDENCE_DIR` is created per `SLURM_JOB_ID`
  (retaining failure/rejection evidence on disk, #192).

## Profile placement status and unverified items

- **`PINNED_PLACEMENT=allocated` vs current profile declarations**: `benchmarks/scripts/pinned.sh`,
  `fbench` (`FBENCH_PLACEMENT=allocated` -> `<csv>.affinity` `placement: allocated`), and
  `campaign_toolkit.allocation` already support `allocated` placement. However, both existing evo2
  profiles (`evo2-zen5-16c` in pinned `campaign-toolkit` and `evo2-zen5-16c-smt-off` in
  `benchmarks/profiles.yaml`) currently declare `placement: declared`, so `scripts/record_run.py`
  will fail closed (`PINNED_PLACEMENT=allocated in the environment contradicts profile ...`) until an
  `allocated` evo2 profile declaration is enabled once Slurm is live on `evo2`. Nothing silently
  records `declared` / `pinned`.
- **Not yet verified on live `evo2`**:
  - actual `slurm.conf` (`MaxTime`, `PriorityTier` for `perf` vs `bench`, `--cpus-per-task=16` vs
    SMT-on 32 CPUs if `slurm.conf` exposes 32 logical CPUs, `--exclusive`),
  - live sysfs paths under Slurm cgroups and whether `scaling_max_freq=3000000` (from
    `benchmarks/profiles.yaml:64-78`) still holds under the Slurm-managed `evo2` configuration,
  - host-side paths for MKL, AOCL, and the Python venv.
