# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c14u01n1`
- timestamp: `2026-12-08T20:09:33.584870Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `aocl` 5.1.0, linked shared, kernel `blis=zen2, flame=avx2`, openmp threading, config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 4.39%, worst 65.71% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 2.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 89.7445 ± 18.7844 (W 0.565019) | 66.962 ± 13.0047 (W 2.76966) | · | `!` between-start range over 5%; `p` position effect over 5% | 101.067 ± 9.77253 (W 3.32434) | 48.2327 ± 8.04612 (W 11.1772) | 🔴 colmat 2.10× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 5058.54 ± 348.65 (W 217.162) | 2810.52 ± 235.415 (W 63.2935) | 🔴 colmat 1.80× slower than `lapack-aocl` | `!` between-start range over 5% | 4535.78 ± 323.707 (W 418.124) | 2151.32 ± 234.727 (W 379.2) | 🔴 colmat 2.11× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 106.516 ± 4.0518 (W 1.31358) | 194.778 ± 0.330391 (W 5.46071) | 🔵 colmat 1.83× faster than `lapack-aocl` | `!` between-start range over 5% | 172.872 ± 1.69813 (W 1.27308) | 213.862 ± 7.91426 (W 5.63323) | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 140.677 ± 0.684078 (W 0.510629) | - | - | `*` one row has no measurement here | 209.671 ± 0.206972 (W 1.4771) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 6543.51 ± 1262.57 (W 206.169) | 10633 ± 182.148 (W 801.764) | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 9780.83 ± 279.72 (W 4478.21) | 7031.22 ± 60.0965 (W 138.737) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `lu/n8192/b1 [api-inclusive]` | 7244.4 ± 117.466 (W 47.766) | - | - | `*` one row has no measurement here | 18925.3 ± 105.738 (W 312.551) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 39.0946 ± 1.43947 (W 2.02902) | 74.4782 ± 21.2938 (W 93.7854) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 70.8386 ± 2.36803 (W 1.31695) | 4500.78 ± 1167.9 (W 810.764) | 🔵 colmat 63.54× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 56.5364 ± 1.37221 (W 0.490513) | - | - | `*` one row has no measurement here | 95.0754 ± 0.469595 (W 0.913286) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2303.35 ± 21.5186 (W 12.8341) | 3780.06 ± 475.419 (W 1017.24) | 🔵 colmat 1.64× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 2690.08 ± 24.8896 (W 17.3182) | 11549.4 ± 5366.56 (W 3563.78) | 🔵 colmat 4.29× faster than `lapack-aocl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 2516.16 ± 18.9528 (W 22.1372) | - | - | `*` one row has no measurement here | 3267.25 ± 7.89199 (W 74.5199) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 107.589 ± 1.18586 (W 0.27004) | 2002.99 ± 429.338 (W 1050.14) | 🔵 colmat 18.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 181.404 ± 9.15285 (W 2.52289) | 11842.5 ± 657.48 (W 1212.59) | 🔵 colmat 65.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n8192/b1` | 7663.75 ± 24.2356 (W 48.865) | 69310.1 ± 1799.82 (W 3541.62) | 🔵 colmat 9.04× faster than `lapack-aocl` |  | 10204.6 ± 201.279 (W 70.4728) | 118196 ± 912.296 (W 3345.58) | 🔵 colmat 11.58× faster than `lapack-aocl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `859689f8172cafae58196f3896638fcbf8d6f3d8`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `4569fbf2ee62ac33f4c65ae948bdfd60574f29e3f398a3ad460aeffdd4dd3716`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor aocl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-c64-aocl2 --reps 5 --aa 2 --prime-ms 250 --threads 64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261208T175242Z-pin81560-c64-aocl2/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-c64.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.1.0; kernel dispatched to `blis=zen2, flame=avx2`; openmp threading; config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c14u01n1`
- CPU sets: 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 6 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 6 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
