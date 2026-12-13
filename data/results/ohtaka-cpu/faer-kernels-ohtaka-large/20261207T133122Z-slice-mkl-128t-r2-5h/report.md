# `faer-kernels-ohtaka-large` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u04n4`
- timestamp: `2026-12-07T17:15:38.568097Z`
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
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band; below the timing baseline `·` also covers a ratio within 1.10×.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 4096, 4096x4096x4096, 4095, 4097, 8192x512, 512x8192 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 2 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 4.03%, worst 143.09% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 70 of 155 engine cells exceed 5% and carry `!`; median within-process relative SD 1.52%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/4096x4096x4096/b1` | 271.942 ± 11.121 (W 5.18974) | 202.865 ± 10.5695 (W 1.61898) | 🔴 colmat 1.34× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 2323.56 ± 285.519 (W 0.455796) | 1823.7 ± 334.069 (W 429.575) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n4096/b1` | 425.317 ± 15.2244 (W 6.79537) | 225.22 ± 10.5479 (W 10.0469) | 🔴 colmat 1.89× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 461.488 ± 12.4134 (W 5.68958) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 5651.67 ± 689.6 (W 2977.79) | 1260.47 ± 215.083 (W 271.449) | 🔴 colmat 4.48× slower than `lapack-mkl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `lu/n8192/b1 [api-inclusive]` | 6763.65 ± 9.32475 (W 46.4298) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/8192x512/b1` | 52.9708 ± 0.0399452 (W 1.17825) | 22.9478 ± 1.23075 (W 0.202968) | 🔴 colmat 2.31× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/8192x512/b1 [api-inclusive]` | 60.5366 ± 1.86363 (W 1.13679) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/512x8192/b1` | 29.4498 ± 0.332527 (W 0.28887) | 202.559 ± 204.946 (W 17.9459) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/512x8192/b1 [api-inclusive]` | 41.1755 ± 0.547367 (W 0.148312) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/n4095/b1` | 355.76 ± 5.67505 (W 8.36577) | 219.281 ± 2.91814 (W 6.88167) | 🔴 colmat 1.62× slower than `lapack-mkl` |  |
| `lu/n4095/b1 [api-inclusive]` | 446.34 ± 6.47203 (W 19.0806) | - | - | `*` one row has no measurement here |
| `lu/n4097/b1` | 357.306 ± 4.13346 (W 1.54821) | 225.936 ± 1.0296 (W 2.76935) | 🔴 colmat 1.58× slower than `lapack-mkl` |  |
| `lu/n4097/b1 [api-inclusive]` | 441.264 ± 1.27214 (W 4.05234) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n4096/b1` | 212.783 ± 0.560085 (W 1.06908) | 174.637 ± 2.72531 (W 4.73693) | 🔴 colmat 1.22× slower than `lapack-mkl` |  |
| `cholesky/n4096/b1 [api-inclusive]` | 260.856 ± 0.272318 (W 3.28419) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 1517.89 ± 23.6115 (W 3.00159) | 1088.36 ± 548.373 (W 35.8775) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 1691.96 ± 36.3269 (W 28.0916) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n4095/b1` | 216.174 ± 0.718838 (W 0.554744) | 169.887 ± 0.30497 (W 3.12748) | 🔴 colmat 1.27× slower than `lapack-mkl` |  |
| `cholesky/n4095/b1 [api-inclusive]` | 264.108 ± 1.13098 (W 0.244476) | - | - | `*` one row has no measurement here |
| `cholesky/n4097/b1` | 211.065 ± 0.914 (W 1.15254) | 170.989 ± 2.52342 (W 1.11285) | 🔴 colmat 1.23× slower than `lapack-mkl` |  |
| `cholesky/n4097/b1 [api-inclusive]` | 267.157 ± 0.358877 (W 1.65127) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n4096/b1` | 402.82 ± 15.2526 (W 4.83448) | 228.01 ± 4.75606 (W 4.40862) | 🔴 colmat 1.77× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n4096/b1 [api-inclusive]` | 437.754 ± 6.63255 (W 0.657588) | - | - | `*` one row has no measurement here |
| `solve/n8192/b1` | 7052.72 ± 337.172 (W 1270.55) | 1467.6 ± 87.4514 (W 312.615) | 🔴 colmat 4.81× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n8192/b1 [api-inclusive]` | 6787.15 ± 36.2643 (W 26.3911) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `solve/n4095/b1` | 341.781 ± 14.5068 (W 3.34352) | 218.167 ± 5.40145 (W 5.26611) | 🔴 colmat 1.57× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n4095/b1 [api-inclusive]` | 453.257 ± 2.43004 (W 7.24421) | - | - | `*` one row has no measurement here |
| `solve/n4097/b1` | 355.68 ± 23.8973 (W 4.42286) | 234.331 ± 7.11452 (W 9.06393) | 🔴 colmat 1.52× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n4097/b1 [api-inclusive]` | 438.608 ± 0.762131 (W 3.74145) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n4096/b1` | 1.82836 ± 0.0259148 (W 0.00712693) | 7.39103 ± 0.0476919 (W 0.0169957) | 🔵 colmat 4.04× faster than `lapack-mkl` |  |
| `triangular_solve/n8192/b1` | 7.12958 ± 0.558201 (W 0.0469126) | 16.9994 ± 1.1773 (W 0.0126703) | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `triangular_solve/n4095/b1` | 3.1794 ± 0.0824596 (W 0.0177919) | 6.9664 ± 0.445856 (W 0.0161524) | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n4097/b1` | 1.84637 ± 0.0248626 (W 0.0192588) | 6.95931 ± 0.465226 (W 0.00065867) | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu/n4096/b1` | 663.608 ± 137.055 (W 26.1716) | 50821.6 ± 1603.46 (W 186.821) | 🔵 colmat 76.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n4096/b1 [api-inclusive]` | 839.073 ± 20.5014 (W 7.24911) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n8192/b1` | 4435.25 ± 235.031 (W 1186.46) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n8192/b1 [api-inclusive]` | 4452.95 ± 110.342 (W 99.5867) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/8192`.

### full_piv_lu, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `full_piv_lu/n4095/b1` | 637.233 ± 208.368 (W 31.641) | 53803.5 ± 483.552 (W 175.902) | 🔵 colmat 84.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n4095/b1 [api-inclusive]` | 837.166 ± 17.3408 (W 7.80883) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n4097/b1` | 763.692 ± 4.7775 (W 1.89393) | 55026.1 ± 21.4164 (W 305.827) | 🔵 colmat 72.05× faster than `lapack-mkl` |  |
| `full_piv_lu/n4097/b1 [api-inclusive]` | 874.733 ± 65.7548 (W 14.8562) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n4096/b1` | 3478.58 ± 303.117 (W 94.4279) | 5425.11 ± 781.638 (W 221.839) | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n4096/b1 [api-inclusive]` | 4400.83 ± 93.7516 (W 988.632) | - | - | `*` one row has no measurement here |
| `eigh/n8192/b1` | 24751.6 ± 2049.95 (W 1352) | 100110 ± 2852.3 (W 9102.71) | 🔵 colmat 4.04× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n8192/b1 [api-inclusive]` | 27957.3 ± 7321.14 (W 2729.1) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### eigh, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `eigh/n4095/b1` | 4065.73 ± 567.274 (W 326.382) | 7964.14 ± 843.201 (W 610.555) | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n4095/b1 [api-inclusive]` | 4375.59 ± 30.3158 (W 619.124) | - | - | `*` one row has no measurement here |
| `eigh/n4097/b1` | 4282.72 ± 324.99 (W 285.776) | 7750.93 ± 1764.24 (W 617.085) | 🔵 colmat 1.81× faster than `lapack-mkl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n4097/b1 [api-inclusive]` | 5475.06 ± 766.664 (W 478.343) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr_factor/n4096/b1` | 447.303 ± 2.98064 (W 2.30974) | 382.652 ± 10.5378 (W 9.72081) | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 4092 ± 75.0653 (W 14.2205) | 2503.9 ± 49.8194 (W 379.035) | 🔴 colmat 1.63× slower than `lapack-mkl` |  |

### qr_factor, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr_factor/8192x512/b1` | 135.488 ± 4.31961 (W 1.81885) | 74.1503 ± 0.0317311 (W 3.28842) | 🔴 colmat 1.83× slower than `lapack-mkl` |  |

### qr_factor, linalg-ohtaka-wide

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr_factor/512x8192/b1` | 15.1524 ± 0.362493 (W 0.165488) | 27.4155 ± 1.42506 (W 0.0887143) | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr_factor/n4095/b1` | 472.746 ± 0.348319 (W 5.63528) | 398.736 ± 31.3546 (W 11.2573) | 🔴 colmat 1.19× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n4097/b1` | 474.451 ± 5.26512 (W 1.29872) | 403.437 ± 3.15424 (W 11.5845) | 🔴 colmat 1.18× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n4096/b1` | 673.109 ± 18.4796 (W 8.80814) | 707.68 ± 89.7786 (W 41.8415) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n4096/b1 [api-inclusive]` | 711.257 ± 23.1556 (W 15.6831) | - | - | `*` one row has no measurement here |
| `qr/n8192/b1` | 5837.09 ± 729.316 (W 973.222) | 3960.7 ± 270.391 (W 164.054) | 🔴 colmat 1.47× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n8192/b1 [api-inclusive]` | 7200.4 ± 124.146 (W 129.703) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/8192x512/b1` | 202.845 ± 3.45276 (W 1.34117) | 154.865 ± 38.6421 (W 2.49802) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/8192x512/b1 [api-inclusive]` | 206.175 ± 0.727585 (W 3.60777) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-wide

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/512x8192/b1` | 15.5218 ± 1.29775 (W 0.105299) | 28.4618 ± 2.45153 (W 0.0788) | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/512x8192/b1 [api-inclusive]` | 28.9795 ± 0.698976 (W 0.310754) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `qr/n4095/b1` | 736.253 ± 34.1159 (W 14.3668) | 700.756 ± 57.418 (W 87.3122) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n4095/b1 [api-inclusive]` | 801.179 ± 5.30912 (W 15.1183) | - | - | `*` one row has no measurement here |
| `qr/n4097/b1` | 711.994 ± 3.71158 (W 12.9411) | 571.095 ± 27.7209 (W 5.38331) | 🔴 colmat 1.25× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n4097/b1 [api-inclusive]` | 824.755 ± 2.39269 (W 10.2584) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n4096/b1` | 13169 ± 963.293 (W 441.943) | 7905.8 ± 467.638 (W 1157.3) | 🔴 colmat 1.67× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n4096/b1 [api-inclusive]` | 11123.1 ± 601.744 (W 143.701) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n8192/b1` | 56731.6 ± 681.933 (W 55.8914) | 64257.9 ± 12315.5 (W 5233.24) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n8192/b1 [api-inclusive]` | 55990.4 ± 1184.15 (W 1381.64) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/8192x512/b1` | 202.132 ± 15.1525 (W 2.26447) | 233.226 ± 0.876554 (W 3.93036) | 🔵 colmat 1.15× faster than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/8192x512/b1 [api-inclusive]` | 202.901 ± 13.1836 (W 13.5872) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-wide

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/512x8192/b1` | 240.012 ± 9.82607 (W 10.6279) | 928.801 ± 3.27027 (W 0.578023) | 🔵 colmat 3.87× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/512x8192/b1 [api-inclusive]` | 240.356 ± 2.27309 (W 8.75111) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_values/n4095/b1` | 12711.1 ± 75.9253 (W 108.4) | 7548.01 ± 2425.91 (W 1947.37) | 🔴 colmat 1.68× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n4095/b1 [api-inclusive]` | 11604.7 ± 306.919 (W 234.856) | - | - | `*` one row has no measurement here |
| `svd_values/n4097/b1` | 14338.8 ± 1285.01 (W 811.31) | 5101.46 ± 43.0343 (W 936.504) | 🔴 colmat 2.81× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n4097/b1 [api-inclusive]` | 12100 ± 67.4564 (W 490.775) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n4096/b1` | 11723.1 ± 2770.36 (W 866.569) | 20580.2 ± 365.462 (W 1824.19) | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4096/b1 [api-inclusive]` | 13895.7 ± 83.7982 (W 118.672) | - | - | `*` one row has no measurement here |
| `svd_thin/n8192/b1` | 63102.6 ± 4841.1 (W 698.289) | 148618 ± 13809.8 (W 25993.7) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n8192/b1 [api-inclusive]` | 66829.8 ± 879.291 (W 221.086) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/8192x512/b1` | 260.875 ± 4.06115 (W 2.18665) | 499.834 ± 33.8808 (W 7.17191) | 🔵 colmat 1.92× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/8192x512/b1 [api-inclusive]` | 281.326 ± 0.5334 (W 10.2646) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/512x8192/b1` | 291.958 ± 1.67738 (W 2.50219) | 3657.16 ± 510.488 (W 44.4496) | 🔵 colmat 12.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/512x8192/b1 [api-inclusive]` | 332.627 ± 4.18319 (W 9.82791) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-boundary

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `svd_thin/n4095/b1` | 9267.05 ± 1354.08 (W 2108.75) | 11023.9 ± 3393.57 (W 1474.88) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4095/b1 [api-inclusive]` | 13626.4 ± 463.499 (W 86.9729) | - | - | `*` one row has no measurement here |
| `svd_thin/n4097/b1` | 11133.9 ± 4066.04 (W 2221.75) | 13714.2 ± 2094.85 (W 2555.01) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4097/b1 [api-inclusive]` | 13712.3 ± 91.913 (W 182.394) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/n4096/b1 [block(basis=4096,target=4096)]` | 551.975 ± 93.7991 (W 20.6972) | 6877.77 ± 566.811 (W 457.155) | 🔵 colmat 12.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n4096/b1 [sequence(basis=4096,target=4096)]` | 721.662 ± 199.356 (W 109.171) | 149.86 ± 35.6256 (W 1.21552) | 🔴 colmat 4.82× slower than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n8192/b1 [block(basis=8192,target=8192)]` | 6275.18 ± 177.545 (W 73.0853) | 44965.5 ± 1368.22 (W 509.884) | 🔵 colmat 7.17× faster than `lapack-mkl` |  |
| `householder_apply/n8192/b1 [sequence(basis=8192,target=8192)]` | 7550.74 ± 201.294 (W 285.7) | 2540.76 ± 171.673 (W 16.7971) | 🔴 colmat 2.97× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/8192x512/b1 [block(basis=512,target=512)]` | 171.854 ± 8.5342 (W 8.14179) | 201.083 ± 36.3739 (W 5.35437) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/8192x512/b1 [sequence(basis=512,target=512)]` | 179.678 ± 4.43009 (W 3.07441) | 56.0577 ± 4.73323 (W 0.835269) | 🔴 colmat 3.21× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `bafac4c6c257e8f049c220f3a04be3439e6bc10c`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `a466f5747c379591047a84f79172e625ea6f958e9f424cc86ee462add0b8c14e`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 2 reps, priming 250 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (2 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-large --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label slice-mkl-128t-r2-5h --reps 5 --aa 2 --prime-ms 250 --threads 128 --reps 2 --aa 2`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS=*|*|*=1500`, `FBENCH_CELL_OMIT=full_piv_lu|8192|*|lapack-*=vendor full_piv_lu (?getc2, unblocked) at 8192 is not run: extrapolated, not measured, from a 2048 cell on 16T that exceeded 3600 s (#189) with cost scaling as n^3, so it would not fit a 30-minute allocation, see #190`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-large/20261207T133122Z-slice-mkl-128t-r2-5h/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u04n4`
- CPU sets: 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
