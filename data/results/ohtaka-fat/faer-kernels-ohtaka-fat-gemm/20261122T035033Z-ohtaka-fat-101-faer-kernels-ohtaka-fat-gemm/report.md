# `faer-kernels-ohtaka-fat-gemm` on `ohtaka-fat`

## Summary

- hardware: `Intel Xeon Platinum 8280`, `112` logical CPUs, L3 `39424K`, profile `ohtaka-fat`, host `c18fat5`
- timestamp: `2026-11-22T03:59:19.829116Z`
- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-fat` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band; below the timing baseline `·` also covers a ratio within 1.10×.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 3 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 3.26%, worst 110.63% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 6 of 16 engine cells exceed 5% and carry `!`; median within-process relative SD 0.72%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka-fat

Threads: `16T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,85,89,93,97,101,105,109,2,6,10,14,18,22,26,30), `112T` (CPU 0-111)

| case | faer-fork 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | faer-fork 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | faer-fork 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | faer-fork 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 19.2519 ± 0.0764227 (W 0.0623407) | 15.5104 ± 0.0695079 (W 0.11335) | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 14.1765 ± 0.0822492 (W 0.0923958) | 11.5202 ± 0.212166 (W 0.177456) | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 10.8219 ± 0.0445513 (W 0.0590501) | 11.5082 ± 0.646019 (W 2.28353) | · | `!` between-start range over 5% | 8.62718 ± 1.24411 (W 0.161126) | 14.7207 ± 1.75833 (W 0.279301) | 🔵 faer-fork 1.71× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x4096x4096/b1` | 154.566 ± 0.254367 (W 0.213807) | 118.69 ± 0.312205 (W 0.32212) | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 104.283 ± 0.0620076 (W 0.192456) | 168.056 ± 14.0214 (W 14.4264) | 🔵 faer-fork 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 68.7415 ± 1.92995 (W 0.226943) | 306.381 ± 239.682 (W 120.609) | · | `!` between-start range over 5%; `p` position effect over 5% | 57.4978 ± 1.59127 (W 0.346656) | 68.4509 ± 31.9107 (W 4.72246) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `4c1237ceb2c0717c537f89c3d7ef59bb3e866e85`
- toolkit commit: `34cf62b2504fa68857c5c1a33c125d22c5620452`
- measured binary SHA-256: `98d8630aedfa98879e82eb12d7141ac57ada4716a9c0b420232a780a710c069e`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 3 reps, priming 100 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (priming 100 ms < 250 ms; 3 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-fat faer-kernels-ohtaka-fat-gemm --vendor mkl --checkout /home/k0156/k015600/cb101/extern/t4a-faer --upstream /home/k0156/k015600/cb101/extern/upstream-faer --label ohtaka-fat-101-faer-kernels-ohtaka-fat-gemm --reps 3 --aa 2 --prime-ms 100`
- raw data: `data/results/ohtaka-fat/faer-kernels-ohtaka-fat-gemm/20261122T035033Z-ohtaka-fat-101-faer-kernels-ohtaka-fat-gemm/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-fat-gemm.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `Intel Xeon Platinum 8280`
- logical CPUs: `112`
- L3: `39424K`
- L3 domains: `39424 KiB per socket: 4 domains of 28 CPUs, one per NUMA node, node k = CPUs = k mod 4`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18fat5`
- CPU sets: 16T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60`, 32T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13`, 64T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,85,89,93,97,101,105,109,2,6,10,14,18,22,26,30`, 112T -> `0-111`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
