<!-- generated from data/results/zen5-cpu/faer-kernels-large/20261016T080927Z-baseline-v2-large-1024-openblas/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `faer-kernels-large` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-16T08:41:53.289089Z`
- colmat (fork, measured) commit: `bfe4041cd9918815e3b3f766ac0332b792badb7d`, colmat version `0.24.4`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=24`
- host role: `development` — **provisional**: recorded on a development host, superseded by the measurement host's dataset

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `zen5-cpu` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.73%, worst 33.65% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 9 of 68 engine cells exceed 5% and carry `!`; median within-process relative SD 0.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 24.7473 ± 3.35295 (W 0.0815234) | 33.0613 ± 0.144024 (W 0.708839) | 🔵 faer-fork 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 22.6229 ± 2.87695 (W 0.562169) | 29.2207 ± 0.160869 (W 0.36619) | 🔵 faer-fork 1.29× faster than `lapack-openblas` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 82.2486 ± 0.65778 (W 0.943794) | - | - | `*` one row has no measurement here | 73.402 ± 1.34736 (W 0.447026) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 7.91107 ± 0.00122683 (W 0.0546606) | 20.954 ± 0.0835447 (W 0.0626113) | 🔵 faer-fork 2.65× faster than `lapack-openblas` |  | 6.82608 ± 0.319527 (W 0.107089) | 19.0363 ± 0.0709794 (W 0.0307536) | 🔵 faer-fork 2.79× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 75.68 ± 0.36162 (W 0.27035) | 51.8532 ± 0.705017 (W 0.0937911) | 🔴 faer-fork 1.46× slower than `lapack-openblas` |  | 78.5392 ± 0.925161 (W 1.13837) | 46.5479 ± 1.25406 (W 0.947594) | 🔴 faer-fork 1.69× slower than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 63.2263 ± 0.476217 (W 0.306947) | 112.455 ± 0.174488 (W 0.397696) | 🔵 faer-fork 1.78× faster than `lapack-openblas` |  | 56.4808 ± 5.12738 (W 0.91347) | 94.1746 ± 4.06385 (W 0.537699) | 🔵 faer-fork 1.67× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 211.262 ± 0.267747 (W 1.0007) | 231.429 ± 4.416 (W 1.0284) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  | 198.049 ± 0.118067 (W 1.31367) | 216.895 ± 3.05126 (W 0.411427) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 307.169 ± 0.45538 (W 2.53935) | 468.604 ± 9.23103 (W 4.47171) | 🔵 faer-fork 1.53× faster than `lapack-openblas` |  | 270.944 ± 0.594843 (W 1.09629) | 420.027 ± 1.37008 (W 4.20405) | 🔵 faer-fork 1.55× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 120.692 ± 0.354673 (W 0.111962) | 142.71 ± 0.0362555 (W 0.325833) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 102.951 ± 1.30785 (W 0.527554) | 115.593 ± 0.311017 (W 0.29878) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 17.4674 ± 3.6198 (W 0.184682) | 14.0369 ± 0.334582 (W 0.0231225) | · | `!` between-start range over 5%; `p` position effect over 5% | 15.5013 ± 3.68865 (W 7.21155) | 7.75509 ± 0.0394905 (W 0.0226038) | 🔴 faer-fork 2.00× slower than `lapack-openblas` (marginal: spread 0.93 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 74.3232 ± 0.105128 (W 0.356304) | - | - | `*` one row has no measurement here | 59.9582 ± 0.313472 (W 0.138905) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.71587 ± 0.0188515 (W 0.0597576) | 7.67209 ± 0.00515552 (W 0.0286857) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  | 4.45137 ± 0.0506402 (W 0.0748533) | 5.77694 ± 0.0544543 (W 0.0272148) | 🔵 faer-fork 1.30× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 26.0475 ± 0.00439962 (W 0.0556778) | 37.8475 ± 0.123529 (W 0.0493685) | 🔵 faer-fork 1.45× faster than `lapack-openblas` |  | 27.3821 ± 0.373609 (W 0.369422) | 30.7959 ± 0.0979414 (W 0.034053) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 55.9837 ± 0.659992 (W 0.670778) | 83.9471 ± 1.52972 (W 0.0696535) | 🔵 faer-fork 1.50× faster than `lapack-openblas` |  | 49.7738 ± 4.52389 (W 1.66653) | 69.017 ± 0.915282 (W 0.107342) | 🔵 faer-fork 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 203.538 ± 0.0841104 (W 0.442618) | 207.312 ± 2.30724 (W 0.297738) | · |  | 190.028 ± 0.234659 (W 0.947545) | 204.608 ± 3.102 (W 0.770656) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 299.638 ± 1.28406 (W 1.10497) | 407.866 ± 22.1629 (W 9.75994) | 🔵 faer-fork 1.36× faster than `lapack-openblas` | `!` between-start range over 5% | 264.315 ± 0.703279 (W 0.882691) | 354.877 ± 6.09666 (W 0.710345) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 118.328 ± 0.413745 (W 0.262446) | 128.798 ± 0.500233 (W 0.42272) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 101.349 ± 0.0525557 (W 0.474623) | 101.684 ± 0.646404 (W 0.090469) | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.6032 ± 0.0190191 (W 0.0198661) | 20.5209 ± 0.0369895 (W 0.035951) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 9.05363 ± 0.00191131 (W 0.0150568) | 10.7594 ± 0.157588 (W 0.0153365) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.6104 ± 0.00211496 (W 0.0162851) | 20.5278 ± 0.051336 (W 0.205324) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 9.03653 ± 0.000717713 (W 0.0154474) | 10.5648 ± 0.106033 (W 0.0393749) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `86201665e0945d798e18a3b2a5278f67b6505e3f`
- toolkit commit: `884b638a744449a59ab1c98453fce4e242cb462d`
- measured binary SHA-256: `25322cf27657b8a0bfb24194340f08ff03d0d8651868dc74156f8d1750d81589`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels-large --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor openblas --engines faer-fork,lapack-openblas --regimes gemm-large,linalg-large --shapes 1024,1024x1024x1024 --dtypes f64 --families lu,full_piv_lu,cholesky,qr_factor,qr,svd_values,svd_thin,eigh,gemm --reps 5 --aa 2 --prime-ms 250 --label baseline-v2-large-1024-openblas`
- raw data: `data/results/zen5-cpu/faer-kernels-large/20261016T080927Z-baseline-v2-large-1024-openblas/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=24`

**Hardware**

- CPU: `AMD Ryzen AI 9 HX 470`
- logical CPUs: `24`
- L3: `24 MiB (2 instances)`
- L3 domains: `0-3: 16 MiB shared; 4-11: 8 MiB shared`
- OS / arch: `Linux 7.0.0-38-generic` / `x86_64`
- hostname: `shinaoka-EVO-X1Pro`
- CPU sets: 4T -> `4-7`, 8T -> `4-11`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
