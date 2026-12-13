<!-- generated from data/results/zen5-cpu/faer-kernels-large/20261016T070748Z-baseline-v2-large-1024-mkl/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `faer-kernels-large` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-16T08:08:36.592598Z`
- colmat (fork, measured) commit: `bfe4041cd9918815e3b3f766ac0332b792badb7d`, colmat version `0.24.4`, features `std, rayon`
- vendor arm: `mkl` 2026.1, linked shared, kernel not reported by the vendor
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
Each process retains 5 chronological calls; 3 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 41.70% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 104 engine cells exceed 5% and carry `!`; median within-process relative SD 0.40%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 27.1006 ± 2.83094 (W 0.087912) | 26.9865 ± 3.09508 (W 0.4363) | 11.4791 ± 1.79878 (W 0.087147) | · | 🔴 faer-fork 2.36× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 24.8652 ± 1.98478 (W 0.19583) | 25.2727 ± 0.43066 (W 0.204782) | 6.94945 ± 1.6705 (W 0.0347608) | · | 🔴 faer-fork 3.58× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 78.7025 ± 2.69718 (W 0.846929) | 78.846 ± 2.15547 (W 0.310062) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 67.9095 ± 0.28573 (W 1.16299) | 68.1518 ± 2.64226 (W 0.728946) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 7.87059 ± 0.0968967 (W 0.044553) | 7.82949 ± 0.181829 (W 0.0922589) | 8.50985 ± 0.0924928 (W 0.038586) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 6.55403 ± 0.0642547 (W 0.101343) | 6.50258 ± 0.0802526 (W 0.0756148) | 5.21569 ± 0.0665611 (W 0.0296463) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 75.8893 ± 0.35145 (W 0.143275) | 83.8032 ± 0.208634 (W 0.135684) | 20.8986 ± 0.185523 (W 0.0353598) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 3.63× slower than `lapack-mkl` |  | 78.9863 ± 0.264411 (W 0.452262) | 87.3654 ± 0.188129 (W 0.463385) | 14.5847 ± 0.09124 (W 0.0252669) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 5.42× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 63.4498 ± 3.3768 (W 0.333344) | 63.846 ± 3.5458 (W 0.530294) | 60.657 ± 0.446098 (W 0.135887) | · | · | `!` between-start range over 5% | 60.4335 ± 0.182797 (W 1.41195) | 60.8943 ± 0.630715 (W 0.913603) | 44.7056 ± 0.11345 (W 0.132593) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 210.486 ± 1.04511 (W 1.16675) | 210.824 ± 1.49859 (W 0.833745) | 124.48 ± 1.74075 (W 0.395084) | · | 🔴 faer-fork 1.69× slower than `lapack-mkl` |  | 197.016 ± 0.775948 (W 0.729115) | 197.44 ± 0.446048 (W 1.1869) | 93.6738 ± 0.439247 (W 0.0723077) | · | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 308.047 ± 0.707396 (W 0.650106) | 307.372 ± 0.442589 (W 1.0255) | 297.833 ± 1.49025 (W 4.0525) | · | · |  | 271.588 ± 0.640489 (W 1.28119) | 271.708 ± 0.360519 (W 0.917211) | 232.066 ± 0.660302 (W 0.775683) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 120.157 ± 0.206312 (W 0.272653) | 120.219 ± 0.433268 (W 0.317261) | 123.751 ± 0.343908 (W 0.346311) | · | · |  | 103.387 ± 1.304 (W 0.202489) | 103.278 ± 1.40395 (W 0.855854) | 85.3295 ± 0.0287664 (W 0.305626) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 14.9468 ± 3.0607 (W 0.0405911) | 14.8904 ± 3.03977 (W 0.052615) | 9.54245 ± 0.00934275 (W 0.0223258) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` (marginal: spread 0.99 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 12.7894 ± 2.944 (W 0.147553) | 12.8913 ± 2.92259 (W 0.148614) | 5.97116 ± 0.00697773 (W 0.013283) | · | 🔴 faer-fork 2.14× slower than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 69.5484 ± 2.839 (W 0.201665) | 69.681 ± 0.454741 (W 0.4917) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 64.6739 ± 2.85359 (W 0.154682) | 64.4843 ± 2.62264 (W 0.283175) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.77881 ± 0.0385445 (W 0.113842) | 5.77491 ± 0.0327911 (W 0.14021) | 6.826 ± 0.0720979 (W 0.0257277) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 4.3778 ± 0.00990261 (W 0.0693143) | 4.52801 ± 0.0663511 (W 0.0851089) | 4.01142 ± 0.195332 (W 0.0260098) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 26.1628 ± 0.123592 (W 0.0916088) | 26.3752 ± 0.116043 (W 0.100619) | 19.2802 ± 0.0404521 (W 0.0152723) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 27.4413 ± 0.0866959 (W 0.743561) | 28.142 ± 0.536711 (W 0.422349) | 13.349 ± 0.0844788 (W 0.0147651) | · | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 55.9268 ± 4.2173 (W 0.141656) | 56.4358 ± 4.32411 (W 0.296642) | 63.0839 ± 0.129517 (W 0.383754) | · | · | `!` between-start range over 5% | 53.0775 ± 0.528872 (W 0.708569) | 53.3991 ± 0.440188 (W 1.04288) | 48.5302 ± 0.219992 (W 0.0337383) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 203.574 ± 0.35668 (W 1.00542) | 203.661 ± 0.552836 (W 0.738528) | 122.799 ± 1.11181 (W 0.614022) | · | 🔴 faer-fork 1.66× slower than `lapack-mkl` |  | 190.06 ± 0.68192 (W 0.442582) | 189.466 ± 0.153921 (W 0.659972) | 92.5976 ± 0.569476 (W 0.397897) | · | 🔴 faer-fork 2.05× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 300.964 ± 0.537782 (W 1.07319) | 300.519 ± 0.630299 (W 1.49846) | 278.492 ± 7.84613 (W 1.20089) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5% | 264.329 ± 0.176176 (W 1.11299) | 263.802 ± 1.03202 (W 1.27489) | 214.524 ± 1.75132 (W 0.753852) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 118.015 ± 0.215064 (W 0.15223) | 118.178 ± 0.397767 (W 0.159264) | 122.35 ± 0.175199 (W 0.148641) | · | · |  | 101.13 ± 0.584854 (W 0.532204) | 101.103 ± 0.45171 (W 0.57935) | 83.6522 ± 0.0919705 (W 0.0675303) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.5673 ± 0.0415376 (W 0.0173901) | 17.6069 ± 0.0306329 (W 0.0230502) | 20.7981 ± 0.06691 (W 0.0488446) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 9.08576 ± 0.0256097 (W 0.00858562) | 9.0775 ± 0.0175452 (W 0.00985484) | 11.5945 ± 0.049691 (W 0.0398996) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.6374 ± 0.0433081 (W 0.0198054) | 17.6104 ± 0.0414932 (W 0.0303141) | 20.8986 ± 0.249234 (W 0.0415877) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 9.06527 ± 0.0461141 (W 0.0218566) | 9.06949 ± 0.00291418 (W 0.00496767) | 11.502 ± 0.0879917 (W 0.0245833) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `487e16df0d0d4b648e84f6a40fba13249418bf54`
- toolkit commit: `884b638a744449a59ab1c98453fce4e242cb462d`
- measured binary SHA-256: `7a0c2d6474f16fd0ff736e4d8b04932fbdfbf0ca57f21ea8391cc4d4e1707bfe`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels-large --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --regimes gemm-large,linalg-large --shapes 1024,1024x1024x1024 --dtypes f64 --families lu,full_piv_lu,cholesky,qr_factor,qr,svd_values,svd_thin,eigh,gemm --reps 5 --aa 3 --prime-ms 250 --label baseline-v2-large-1024-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels-large/20261016T070748Z-baseline-v2-large-1024-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `faer-upstream` as built in this run: `faer-upstream` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.1; kernel not reported by the vendor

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
