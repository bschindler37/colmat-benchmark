# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c17u17n2`
- timestamp: `2026-12-07T02:47:06.468605Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.15, linked shared, kernel `Zen`, pthread threading, config `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-cpu` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 2048, 2048x2048x2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 4.89%, worst 74.99% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 2.50%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 87.4224 ± 23.9336 (W 2.21368) | 156.432 ± 1.36678 (W 19.2735) | 🔵 colmat 1.79× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 91.4705 ± 2.06574 (W 2.01415) | 228.375 ± 82.4306 (W 24.9142) | 🔵 colmat 2.50× faster than `lapack-openblas` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 4570.92 ± 272.823 (W 164.597) | 3965.53 ± 6.81096 (W 298.445) | 🔴 colmat 1.15× slower than `lapack-openblas` (marginal: spread 0.64 of the difference) | `!` between-start range over 5% | 4384.22 ± 236.75 (W 915.361) | 5578.54 ± 2336.06 (W 324.85) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 107.37 ± 0.134613 (W 3.36828) | 388.254 ± 102.911 (W 31.5592) | 🔵 colmat 3.62× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 176.749 ± 3.58318 (W 4.79313) | 593.967 ± 1.63523 (W 98.0821) | 🔵 colmat 3.36× faster than `lapack-openblas` |  |
| `lu/n2048/b1 [api-inclusive]` | 150.82 ± 6.89811 (W 0.647532) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 207.479 ± 0.0923637 (W 0.606734) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 6299.26 ± 2098.87 (W 652.565) | 3491.81 ± 200.343 (W 638.434) | · | `!` between-start range over 5%; `p` position effect over 5% | 14033.8 ± 7441.12 (W 2258.55) | 21888.8 ± 6288.6 (W 7159.07) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n8192/b1 [api-inclusive]` | 7311.53 ± 14.676 (W 123.817) | - | - | `*` one row has no measurement here | 19114.9 ± 425.926 (W 426.466) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 41.4268 ± 3.59269 (W 1.09168) | 49.6726 ± 2.40876 (W 1.26489) | 🔵 colmat 1.20× faster than `lapack-openblas` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 71.0819 ± 0.638282 (W 0.39352) | 98.255 ± 1.60123 (W 2.68876) | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 57.3842 ± 3.02427 (W 0.802963) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 94.6305 ± 0.122315 (W 0.695445) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2314.49 ± 34.1363 (W 21.0281) | 1237.92 ± 46.1508 (W 138.356) | 🔴 colmat 1.87× slower than `lapack-openblas` | `!` between-start range over 5% | 2700.1 ± 374.887 (W 188.174) | 1301.76 ± 388.716 (W 111.419) | 🔴 colmat 2.07× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 2502.42 ± 27.7337 (W 28.6969) | - | - | `*` one row has no measurement here | 3228.11 ± 35.7073 (W 90.0328) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 111.215 ± 2.9661 (W 2.92911) | 751.205 ± 52.6598 (W 12.8688) | 🔵 colmat 6.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 170.329 ± 4.40858 (W 1.12144) | 936.343 ± 256.571 (W 13.0356) | 🔵 colmat 5.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n8192/b1` | 7541.72 ± 26.5806 (W 30.0652) | 20530.1 ± 655.607 (W 697.578) | 🔵 colmat 2.72× faster than `lapack-openblas` |  | 9991.08 ± 52.3605 (W 98.6417) | 30148.8 ± 2242.88 (W 872.768) | 🔵 colmat 3.02× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `bafac4c6c257e8f049c220f3a04be3439e6bc10c`
- toolkit commit: `33bf3a3c8677992558c1a7a99e5b98b6a8553172`
- measured binary SHA-256: `c8f2aac86e792d1e1eea40ff4d39e1bdf05fbf711144442f10307684526fd749`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor openblas --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-c64 --reps 5 --aa 2 --prime-ms 250 --threads 64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261207T010727Z-pin81560-c64/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-c64.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked shared; openblas 0.3.15; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c17u17n2`
- CPU sets: 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 6 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 6 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
