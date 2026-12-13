# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c14u01n1`
- timestamp: `2026-12-08T22:17:53.716761Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.94%, worst 89.68% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 10 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 1.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 80.1381 ± 4.71921 (W 0.468205) | 103.043 ± 4.09968 (W 2.36432) | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 91.0856 ± 0.509843 (W 4.42629) | 110.542 ± 70.0997 (W 3.48644) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 4493.78 ± 101.025 (W 167.437) | 4144.04 ± 56.2327 (W 250.532) | 🔴 colmat 1.08× slower than `lapack-mkl` (marginal: spread 0.72 of the difference) |  | 4330.47 ± 5.64709 (W 723.675) | 3907.46 ± 210.174 (W 506.801) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 107.608 ± 2.83466 (W 1.33671) | 97.3186 ± 0.917059 (W 3.10185) | 🔴 colmat 1.11× slower than `lapack-mkl` |  | 165.712 ± 7.3064 (W 1.58262) | 147.251 ± 4.90714 (W 1.26408) | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 147.18 ± 11.5443 (W 2.53503) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 208.348 ± 0.852754 (W 1.13589) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 7460.99 ± 24.2958 (W 156.273) | 5012.69 ± 0.9304 (W 51.813) | 🔴 colmat 1.49× slower than `lapack-mkl` |  | 13284.3 ± 3689.52 (W 2392.19) | 4533.99 ± 161.516 (W 51.2743) | 🔴 colmat 2.93× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n8192/b1 [api-inclusive]` | 7277.93 ± 85.9902 (W 136.16) | - | - | `*` one row has no measurement here | 19338.2 ± 598.866 (W 394.866) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 39.4668 ± 0.0115817 (W 2.12248) | 60.7826 ± 0.96386 (W 0.970557) | 🔵 colmat 1.54× faster than `lapack-mkl` |  | 72.6034 ± 0.217872 (W 0.36739) | 65.7472 ± 0.707001 (W 1.03144) | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 56.0474 ± 0.965551 (W 0.813347) | - | - | `*` one row has no measurement here | 96.3272 ± 1.33455 (W 1.50102) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2309.6 ± 19.5062 (W 18.0476) | 2708.78 ± 17.2267 (W 28.2256) | 🔵 colmat 1.17× faster than `lapack-mkl` |  | 2836.59 ± 253.793 (W 12.5953) | 1809.61 ± 50.1246 (W 221.36) | 🔴 colmat 1.57× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 2514.52 ± 2.5211 (W 12.3939) | - | - | `*` one row has no measurement here | 3268.07 ± 5.82678 (W 87.0526) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 108.234 ± 0.0226401 (W 0.399124) | 132.851 ± 1.39116 (W 2.17042) | 🔵 colmat 1.23× faster than `lapack-mkl` |  | 185.837 ± 1.76062 (W 4.95567) | 162.001 ± 0.450855 (W 4.56805) | 🔴 colmat 1.15× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 7611.18 ± 17.3363 (W 42.0396) | 4453.66 ± 69.9461 (W 72.6641) | 🔴 colmat 1.71× slower than `lapack-mkl` |  | 6356.21 ± 664.639 (W 893.566) | 4769.74 ± 116.371 (W 86.4483) | 🔴 colmat 1.33× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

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
- measured binary SHA-256: `a466f5747c379591047a84f79172e625ea6f958e9f424cc86ee462add0b8c14e`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-c64-mkl --reps 5 --aa 2 --prime-ms 250 --threads 64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261208T204257Z-pin81560-c64-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-c64.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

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
