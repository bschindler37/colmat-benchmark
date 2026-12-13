<!-- generated from data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261120T074420Z-ohtaka-97/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u01n3`
- timestamp: `2026-11-20T08:03:43.096166Z`
- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Zen`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128`
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-cpu` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band; below the timing baseline `·` also covers a ratio within 1.10×.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 3 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.65%, worst 36.09% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 15 of 50 engine cells exceed 5% and carry `!`; median within-process relative SD 1.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `1T` (CPU 0), `16T` (CPU 0-15), `32T` (CPU 0-31), `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | faer-fork 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 503.437 ± 1.0473 (W 1.34971) | 408.061 ± 2.33416 (W 0.187948) | 🔴 faer-fork 1.23× slower than `lapack-openblas` |  | 45.677 ± 0.472733 (W 0.731703) | 47.111 ± 2.26824 (W 0.207457) | · | `!` between-start range over 5% | 36.7546 ± 0.451258 (W 0.233059) | 35.3397 ± 4.23796 (W 0.604077) | · | `!` between-start range over 5%; `p` position effect over 5% | 29.6241 ± 0.309093 (W 0.105518) | 36.5851 ± 2.74465 (W 0.620517) | 🔵 faer-fork 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 41.8219 ± 10.674 (W 0.095643) | 85.1513 ± 6.50018 (W 3.3554) | 🔵 faer-fork 2.04× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `1T` (CPU 0), `16T` (CPU 0-15), `32T` (CPU 0-31), `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | faer-fork 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 175.844 ± 0.242629 (W 0.51372) | 182.93 ± 0.351858 (W 0.757192) | · |  | 43.7359 ± 0.470201 (W 0.83735) | 57.4188 ± 2.17571 (W 0.818424) | 🔵 faer-fork 1.31× faster than `lapack-openblas` | `!` between-start range over 5% | 42.185 ± 0.491436 (W 1.14266) | 94.4364 ± 1.09712 (W 0.931988) | 🔵 faer-fork 2.24× faster than `lapack-openblas` |  | 48.2655 ± 1.73433 (W 2.53504) | 174.309 ± 18.0309 (W 33.1322) | 🔵 faer-fork 3.61× faster than `lapack-openblas` | `!` between-start range over 5% | 62.8526 ± 0.505171 (W 0.905395) | 783.744 ± 72.4423 (W 1071.67) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 197.015 ± 1.32959 (W 1.00246) | - | - | `*` one row has no measurement here | 69.4497 ± 0.826862 (W 1.98783) | - | - | `*` one row has no measurement here | 66.0346 ± 0.336229 (W 1.4134) | - | - | `*` one row has no measurement here | 74.1596 ± 0.207856 (W 1.90402) | - | - | `*` one row has no measurement here | 84.8587 ± 2.3666 (W 0.589644) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `1T` (CPU 0), `16T` (CPU 0-15), `32T` (CPU 0-31), `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | faer-fork 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 169.249 ± 0.397429 (W 0.619643) | 78.4094 ± 0.545102 (W 0.539179) | 🔴 faer-fork 2.16× slower than `lapack-openblas` |  | 16.3191 ± 0.117474 (W 1.23384) | 20.2765 ± 0.15621 (W 2.00713) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 19.0237 ± 0.0854086 (W 1.43338) | 20.8068 ± 0.0951808 (W 0.283342) | · |  | 21.1907 ± 2.5658 (W 0.688128) | 24.2012 ± 0.450257 (W 0.845828) | · | `!` between-start range over 5%; `p` position effect over 5% | 32.875 ± 0.0171756 (W 0.102312) | 24.8253 ± 0.815842 (W 1.13776) | 🔴 faer-fork 1.32× slower than `lapack-openblas` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 138.857 ± 0.581513 (W 0.393902) | - | - | `*` one row has no measurement here | 27.95 ± 0.495139 (W 0.350275) | - | - | `*` one row has no measurement here | 28.648 ± 2.925 (W 0.659271) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 33.7714 ± 0.487423 (W 0.771328) | - | - | `*` one row has no measurement here | 46.4998 ± 0.458547 (W 0.261296) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `1T` (CPU 0), `16T` (CPU 0-15), `32T` (CPU 0-31), `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | faer-fork 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 398.429 ± 3.96259 (W 1.59341) | 807.542 ± 23.879 (W 1.88396) | 🔵 faer-fork 2.03× faster than `lapack-openblas` |  | 39.0216 ± 0.461818 (W 1.04074) | 442.917 ± 4.1759 (W 2.90573) | 🔵 faer-fork 11.35× faster than `lapack-openblas` |  | 42.3064 ± 0.324541 (W 0.579899) | 452.979 ± 4.65823 (W 4.05121) | 🔵 faer-fork 10.71× faster than `lapack-openblas` |  | 67.668 ± 6.02228 (W 2.88154) | 441.018 ± 60.2303 (W 25.6255) | 🔵 faer-fork 6.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 92.166 ± 3.63525 (W 2.95233) | 547.389 ± 134.977 (W 728.471) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `92977df64b206b0f3a7120db69247ddd76bf80e3`
- toolkit commit: `34cf62b2504fa68857c5c1a33c125d22c5620452`
- measured binary SHA-256: `4561380d851943a642ed7b26c4b48c54303e6199c6de32f2dc9da5f4f9c8348d`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 3 reps, priming 100 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (priming 100 ms < 250 ms; 3 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas --checkout extern/t4a-faer --upstream extern/upstream-faer --label ohtaka-97 --reps 3 --aa 2 --prime-ms 100`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261120T074420Z-ohtaka-97/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-small.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u01n3`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
