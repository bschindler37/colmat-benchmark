<!-- generated from data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261120T080438Z-ohtaka-97/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u01n3`
- timestamp: `2026-11-20T19:02:13.034517Z`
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

Verification was narrowed (`verification.grid`): only the shapes n = 2048, 2048x2048x2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 3 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 8.69%, worst 111.28% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 26 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 2.10%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-ohtaka

Threads: `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 95.6812 ± 28.7104 (W 1.05613) | 71.541 ± 4.18888 (W 0.987909) | · | `!` between-start range over 5%; `p` position effect over 5% | 93.8904 ± 3.14048 (W 0.407758) | 165.21 ± 7.06617 (W 2.21407) | 🔵 faer-fork 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/8192x8192x8192/b1` | 4812.56 ± 815.7 (W 258.118) | 3423.77 ± 196.143 (W 196.608) | 🔴 faer-fork 1.41× slower than `lapack-openblas` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 5171.03 ± 394.173 (W 983.243) | 3915.59 ± 254.542 (W 191.589) | 🔴 faer-fork 1.32× slower than `lapack-openblas` (marginal: spread 0.78 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-ohtaka

Threads: `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 104.699 ± 11.5029 (W 1.94454) | 312.218 ± 70.079 (W 34.847) | 🔵 faer-fork 2.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 154.974 ± 0.562034 (W 0.382624) | 1302.28 ± 510.218 (W 4275.44) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 143.553 ± 11.0392 (W 1.71738) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 190.114 ± 2.12544 (W 1.09783) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 6023.49 ± 2243.38 (W 892.07) | 9906.48 ± 7795.2 (W 4756.2) | · | `!` between-start range over 5%; `p` position effect over 5% | 12382.8 ± 896.598 (W 698.291) | 30819.3 ± 12159.9 (W 7445.42) | 🔵 faer-fork 2.49× faster than `lapack-openblas` (marginal: spread 0.93 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n8192/b1 [api-inclusive]` | 6482.51 ± 41.7922 (W 108.724) | - | - | `*` one row has no measurement here | 17713 ± 28.5476 (W 348.83) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 38.4877 ± 0.20689 (W 1.9894) | 64.2069 ± 7.64403 (W 3.72403) | 🔵 faer-fork 1.67× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 71.1856 ± 0.081441 (W 0.316939) | 144.852 ± 8.09134 (W 1.40817) | 🔵 faer-fork 2.03× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 58.5656 ± 3.38664 (W 0.944355) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 94.8766 ± 0.693991 (W 1.31609) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2334.55 ± 11.009 (W 4.79634) | 1374.87 ± 92.3381 (W 30.1694) | 🔴 faer-fork 1.70× slower than `lapack-openblas` | `!` between-start range over 5% | 3024.82 ± 33.1569 (W 3.62618) | 2034.89 ± 131.04 (W 259.114) | 🔴 faer-fork 1.49× slower than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 2562.99 ± 4.79015 (W 12.0122) | - | - | `*` one row has no measurement here | 3112.87 ± 33.6346 (W 85.3289) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `64T` (CPU 0-63), `128T` (CPU 0-127)

| case | faer-fork 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | faer-fork 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 127.53 ± 1.68336 (W 5.58116) | 555.199 ± 71.8102 (W 19.9205) | 🔵 faer-fork 4.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 182.033 ± 7.79277 (W 4.64595) | 726.076 ± 119.051 (W 5.35254) | 🔵 faer-fork 3.99× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n8192/b1` | 7766.64 ± 108.117 (W 42.0831) | 31607.6 ± 3814.79 (W 12332.6) | 🔵 faer-fork 4.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 8749.64 ± 1811.2 (W 158.348) | 89301.3 ± 32685.7 (W 15274.4) | 🔵 faer-fork 10.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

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
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor openblas --checkout extern/t4a-faer --upstream extern/upstream-faer --label ohtaka-97 --reps 3 --aa 2 --prime-ms 100`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261120T080438Z-ohtaka-97/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-c64.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u01n3`
- CPU sets: 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
