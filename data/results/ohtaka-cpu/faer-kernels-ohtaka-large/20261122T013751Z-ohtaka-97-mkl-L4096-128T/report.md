# `faer-kernels-ohtaka-large` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c15u01n1`
- timestamp: `2026-11-22T01:43:13.735463Z`
- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.96%, worst 7.96% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 2 of 10 engine cells exceed 5% and carry `!`; median within-process relative SD 1.17%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `128T` (CPU 0-127)

| case | faer-fork (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/4096x4096x4096/b1` | 278.878 ± 13.6905 (W 17.6469) | 173.373 ± 3.00393 (W 1.31308) | 🔴 faer-fork 1.61× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `128T` (CPU 0-127)

| case | faer-fork (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n4096/b1` | 342.68 ± 10.415 (W 2.06609) | 216.29 ± 6.73131 (W 5.54891) | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `lu/n4096/b1 [api-inclusive]` | 436.682 ± 0.355382 (W 8.48281) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `128T` (CPU 0-127)

| case | faer-fork (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n4096/b1` | 210.676 ± 1.04706 (W 2.32093) | 164.676 ± 1.40374 (W 4.90275) | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |
| `cholesky/n4096/b1 [api-inclusive]` | 263.12 ± 1.26464 (W 2.95056) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `128T` (CPU 0-127)

| case | faer-fork (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr_factor/n4096/b1` | 434.292 ± 4.52299 (W 3.31991) | 394.773 ± 22.2128 (W 16.7534) | 🔴 faer-fork 1.10× slower than `lapack-mkl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `2f3694e6fff8705cb8bbb83891fcaf4c5c3ec878`
- toolkit commit: `34cf62b2504fa68857c5c1a33c125d22c5620452`
- measured binary SHA-256: `28f65c9377b26accb0bb2db3767a576cff7269aef894be3e4e835ae53b3af97f`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 3 reps, priming 100 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (priming 100 ms < 250 ms; 3 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-large --vendor mkl --checkout /home/k0156/k015600/cb97c/extern/t4a-faer --upstream /home/k0156/k015600/cb97c/extern/upstream-faer --label ohtaka-97-mkl-L4096-128T --reps 3 --aa 2 --prime-ms 100 --threads 128 --shapes 4096,4096x4096x4096 --families gemm,lu,cholesky,qr_factor --regimes gemm-ohtaka,linalg-ohtaka`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-large/20261122T013751Z-ohtaka-97-mkl-L4096-128T/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c15u01n1`
- CPU sets: 128T -> `0-127`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
