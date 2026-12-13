# `faer-kernels-large` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-26T22:44:02.336497Z`
- colmat (fork, measured) commit: `0e15729ad011e3813a41c168167ec61ed11a9dbb`, colmat version `0.25.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.68%, worst 71.98% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 104 of 1144 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 15.2889 ± 0.123653 (W 0.017145) | 21.4244 ± 0.202892 (W 0.231248) | 11.4177 ± 1.89564 (W 0.0277894) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 12.3582 ± 0.0311367 (W 0.050135) | 18.4633 ± 0.319329 (W 0.13216) | 6.94336 ± 1.68496 (W 0.0527673) | 🔵 faer-fork 1.49× faster than `faer-upstream` | 🔴 faer-fork 1.78× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.610839 ± 0.000987715 (W 0.00424848) | 0.64483 ± 0.0141649 (W 0.014374) | 0.384109 ± 0.00134197 (W 0.00313082) | 🔵 faer-fork 1.06× faster than `faer-upstream` (marginal: spread 0.75 of the difference) | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.595845 ± 0.00135523 (W 0.00308018) | 0.667678 ± 0.0169385 (W 0.0227831) | 0.349715 ± 0.00121712 (W 0.00224346) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.70× slower than `lapack-mkl` |  |
| `lu/n257/b1` | 0.560713 ± 0.00737309 (W 0.00272774) | 0.579058 ± 0.00442518 (W 0.00810716) | 0.561528 ± 0.00499064 (W 0.00589602) | · | · |  | 0.536729 ± 0.00194536 (W 0.00322463) | 0.596877 ± 0.0278384 (W 0.0326063) | 0.526356 ± 0.0097946 (W 0.00546542) | 🔵 faer-fork 1.11× faster than `faer-upstream` (marginal: spread 0.89 of the difference) | · | `!` between-start range over 5% |
| `lu/n511/b1` | 3.17806 ± 0.0136325 (W 0.00738789) | 3.24214 ± 0.0239061 (W 0.064997) | 2.40341 ± 0.374247 (W 0.0129722) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 2.94511 ± 0.0149993 (W 0.00945112) | 3.01697 ± 0.0214419 (W 0.0659736) | 1.85004 ± 0.350637 (W 0.00894151) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1` | 2.50491 ± 0.00747272 (W 0.0101423) | 2.51733 ± 0.0126609 (W 0.0275081) | 2.45376 ± 0.388837 (W 0.0150112) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 2.23165 ± 0.0343749 (W 0.0062602) | 2.38287 ± 0.0446029 (W 0.0512204) | 1.94267 ± 0.359167 (W 0.0105304) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 60.5783 ± 0.127839 (W 0.142613) | 68.7753 ± 1.09561 (W 0.137231) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 48.306 ± 0.209353 (W 0.0903693) | 56.484 ± 3.12476 (W 0.0789161) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 2.13915 ± 0.00907621 (W 0.00620416) | 2.62987 ± 0.0179619 (W 0.0098305) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.06217 ± 0.00759762 (W 0.00775938) | 2.65415 ± 0.0218474 (W 0.00687599) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.3889 ± 0.00746503 (W 0.0044477) | 1.91444 ± 0.0065183 (W 0.00350637) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.34045 ± 0.00533122 (W 0.00584478) | 1.9084 ± 0.00623421 (W 0.00376114) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 12.0194 ± 0.0232332 (W 0.0147796) | 14.501 ± 0.0480142 (W 0.0199941) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.7831 ± 0.00522834 (W 0.0192862) | 13.6374 ± 0.0776274 (W 0.0572607) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.17823 ± 0.0169129 (W 0.0104993) | 8.62908 ± 0.0208983 (W 0.00807289) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.95575 ± 0.0211113 (W 0.00799334) | 7.8216 ± 0.0229382 (W 0.00616231) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 7.20769 ± 0.0414504 (W 0.0069206) | 7.63869 ± 0.103407 (W 0.0574467) | 8.51624 ± 0.0205329 (W 0.039569) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 5.74091 ± 0.0346092 (W 0.0160397) | 6.24645 ± 0.0220964 (W 0.0411096) | 5.23885 ± 0.0452011 (W 0.0189536) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.252907 ± 0.00215481 (W 0.00244582) | 0.330986 ± 0.00182419 (W 0.012199) | 0.311426 ± 0.0104768 (W 0.00972924) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` | `!` between-start range over 5% | 0.252783 ± 0.00151248 (W 0.00205386) | 0.312735 ± 0.0215412 (W 0.0238528) | 0.290551 ± 0.00551075 (W 0.00282279) | 🔵 faer-fork 1.24× faster than `faer-upstream` (marginal: spread 0.66 of the difference) | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.241376 ± 0.00784962 (W 0.00178078) | 0.295286 ± 0.00757299 (W 0.00728391) | 0.324659 ± 0.00723612 (W 0.00844347) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` | `!` between-start range over 5% | 0.238474 ± 0.00119789 (W 0.00260984) | 0.287508 ± 0.0249871 (W 0.00956266) | 0.297792 ± 0.0015011 (W 0.00339033) | 🔵 faer-fork 1.21× faster than `faer-upstream` (marginal: spread 0.91 of the difference) | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.971232 ± 0.00183694 (W 0.0033249) | 1.14731 ± 0.0292773 (W 0.0441838) | 1.50635 ± 0.00466921 (W 0.0152047) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.853763 ± 0.00696728 (W 0.00391236) | 1.06226 ± 0.00890045 (W 0.0205511) | 1.06037 ± 0.0154113 (W 0.0132245) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `cholesky/n513/b1` | 0.935651 ± 0.0150567 (W 0.00228803) | 1.07518 ± 0.0270057 (W 0.0223479) | 1.55828 ± 0.014373 (W 0.0096924) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 0.800589 ± 0.0193036 (W 0.00314739) | 0.949811 ± 0.0287935 (W 0.0411713) | 1.11781 ± 0.00522438 (W 0.020388) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.080099 ± 0.00096777 (W 0.000263645) | 0.076822 ± 0.00257058 (W 0.000466257) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.077053 ± 0.00299963 (W 0.000370195) | 0.074479 ± 0.0028317 (W 0.000427208) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.011882 ± 7.76745e-05 (W 0.000102758) | 0.011391 ± 7.84241e-05 (W 4.96508e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012734 ± 3.05505e-05 (W 8.99739e-05) | 0.012223 ± 0.000564802 (W 7.79744e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.013025 ± 0.000590814 (W 0.000123375) | 0.012353 ± 0.000581671 (W 0.000151988) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012864 ± 0.000599357 (W 6.78233e-05) | 0.011631 ± 0.000572574 (W 4.06608e-05) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.038581 ± 0.000181406 (W 0.000218257) | 0.038772 ± 0.000749613 (W 0.000300875) | - | · | - | `*` one row has no measurement here | 0.030617 ± 0.000576993 (W 0.00039494) | 0.041858 ± 0.00279439 (W 0.000377042) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.029264 ± 0.000345332 (W 0.000261639) | 0.028393 ± 6.65833e-05 (W 0.000149597) | - | · | - | `*` one row has no measurement here | 0.031058 ± 9.55353e-05 (W 0.000294203) | 0.029736 ± 0.00157569 (W 0.000158262) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 14.6031 ± 0.172531 (W 0.0739914) | 20.9201 ± 0.205157 (W 0.134918) | 11.3385 ± 0.0521473 (W 0.0338558) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 11.8517 ± 0.306803 (W 0.0881208) | 18.0272 ± 0.137794 (W 0.118067) | 6.90692 ± 0.0626445 (W 0.0370786) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.584476 ± 0.00510393 (W 0.00427208) | 0.586109 ± 0.00504987 (W 0.012962) | 0.377849 ± 0.00259147 (W 0.00259478) | · | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 0.565042 ± 0.00211908 (W 0.00235387) | 0.570959 ± 0.0241826 (W 0.022559) | 0.342647 ± 0.0011726 (W 0.00466002) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n257/b1` | 0.548552 ± 0.00172418 (W 0.00256254) | 0.547928 ± 0.00758042 (W 0.0081065) | 0.384712 ± 0.0017761 (W 0.00283652) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.535753 ± 0.00485465 (W 0.00308132) | 0.537596 ± 0.0294404 (W 0.0237886) | 0.353545 ± 0.00349006 (W 0.00412668) | · | 🔴 faer-fork 1.52× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n511/b1` | 2.88433 ± 0.018455 (W 0.00619349) | 2.87096 ± 0.0357093 (W 0.0960642) | 1.75187 ± 0.00486224 (W 0.00457313) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` |  | 2.59904 ± 0.0413695 (W 0.00474563) | 2.71434 ± 0.0356605 (W 0.0550916) | 1.24015 ± 0.0135176 (W 0.00606047) | · | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  |
| `solve/n513/b1` | 2.42356 ± 0.0138765 (W 0.00646448) | 2.40377 ± 0.0216229 (W 0.0250867) | 1.79422 ± 0.010058 (W 0.00665087) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 2.14079 ± 0.784282 (W 0.0077396) | 2.22404 ± 0.0465545 (W 0.066323) | 1.29466 ± 0.0130489 (W 0.00928968) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 25.1275 ± 0.138111 (W 0.0974591) | 74.1278 ± 0.328934 (W 0.156966) | 20.9194 ± 0.0363616 (W 0.0308583) | 🔵 faer-fork 2.95× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 19.3277 ± 0.0569854 (W 0.13869) | 71.2971 ± 0.414596 (W 0.235669) | 14.4052 ± 0.0289915 (W 0.024118) | 🔵 faer-fork 3.69× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 1.10085 ± 0.00245646 (W 0.00122238) | 2.30902 ± 0.0138437 (W 0.0151077) | 0.689064 ± 0.000802843 (W 0.00239805) | 🔵 faer-fork 2.10× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  | 1.01368 ± 0.00493035 (W 0.00123874) | 2.53871 ± 0.015362 (W 0.0135857) | 0.590449 ± 0.00145056 (W 0.00269705) | 🔵 faer-fork 2.50× faster than `faer-upstream` | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 1.11976 ± 0.00399101 (W 0.00184416) | 2.39785 ± 0.00843472 (W 0.00979979) | 0.705024 ± 0.00219825 (W 0.00366311) | 🔵 faer-fork 2.14× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 1.0378 ± 0.00101873 (W 0.00184508) | 2.63021 ± 0.0344407 (W 0.0143587) | 0.60398 ± 0.00194926 (W 0.0025186) | 🔵 faer-fork 2.53× faster than `faer-upstream` | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 4.40183 ± 0.00645077 (W 0.00672731) | 9.65643 ± 0.0467208 (W 0.0455435) | 3.86821 ± 0.00611726 (W 0.00637195) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 3.68712 ± 0.0243733 (W 0.00689251) | 9.75027 ± 0.0521571 (W 0.0541781) | 2.35544 ± 0.00702558 (W 0.00490682) | 🔵 faer-fork 2.64× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 4.64483 ± 0.00270643 (W 0.00839695) | 9.32219 ± 0.0175917 (W 0.0253965) | 3.947 ± 0.0259461 (W 0.0107103) | 🔵 faer-fork 2.01× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 3.89792 ± 0.00380479 (W 0.00887751) | 9.20336 ± 0.0427488 (W 0.037692) | 2.41119 ± 0.00908382 (W 0.00435265) | 🔵 faer-fork 2.36× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 51.1515 ± 0.231634 (W 0.0336296) | 57.5396 ± 4.29682 (W 0.0402109) | 60.2472 ± 0.0858774 (W 0.0846903) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% | 29.0227 ± 4.1553 (W 0.118721) | 46.0847 ± 1.62112 (W 1.51939) | 44.544 ± 0.103337 (W 0.0634795) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.45692 ± 0.00333861 (W 0.00422076) | 1.83603 ± 0.00850622 (W 0.00591301) | 1.6202 ± 0.0082744 (W 0.00406674) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 1.21367 ± 0.000867136 (W 0.00330504) | 2.10869 ± 0.00658524 (W 0.00890205) | 1.46685 ± 0.00435327 (W 0.00546426) | 🔵 faer-fork 1.74× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |
| `qr/n257/b1` | 1.4813 ± 0.00537054 (W 0.00157312) | 1.87742 ± 0.00277336 (W 0.00477945) | 1.65073 ± 0.00414372 (W 0.0060396) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 1.22966 ± 0.0010444 (W 0.00215251) | 2.19456 ± 0.0260742 (W 0.0121666) | 1.52606 ± 0.00558184 (W 0.00649404) | 🔵 faer-fork 1.78× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `qr/n511/b1` | 8.5718 ± 0.97527 (W 0.0114124) | 9.23726 ± 0.0226536 (W 0.0273845) | 8.48653 ± 0.0191469 (W 0.0247186) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 6.71974 ± 0.318812 (W 0.00886358) | 7.64723 ± 0.427534 (W 0.293237) | 5.57179 ± 0.0372678 (W 0.0231863) | 🔵 faer-fork 1.14× faster than `faer-upstream` (marginal: spread 0.83 of the difference) | 🔴 faer-fork 1.21× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n513/b1` | 9.0041 ± 0.0228036 (W 0.0088828) | 8.7277 ± 0.889148 (W 0.0213136) | 9.4908 ± 0.534256 (W 0.0410459) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 7.00167 ± 1.01602 (W 0.00784806) | 7.50143 ± 0.0485678 (W 0.0629982) | 5.68671 ± 0.486737 (W 0.0301589) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 189.915 ± 1.95598 (W 0.79206) | 189.863 ± 0.295916 (W 1.05002) | 121.591 ± 2.50193 (W 0.152789) | · | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 163.077 ± 1.28532 (W 0.824449) | 162.516 ± 1.13216 (W 0.411721) | 93.2461 ± 0.213275 (W 0.0807721) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 10.8362 ± 0.00252167 (W 0.0195821) | 10.7191 ± 0.0075475 (W 0.0117507) | 5.38561 ± 0.00342596 (W 0.00563928) | · | 🔴 faer-fork 2.01× slower than `lapack-mkl` |  | 11.04 ± 0.0275529 (W 0.0142351) | 10.8121 ± 0.011302 (W 0.0110952) | 5.21116 ± 0.0127692 (W 0.00460451) | · | 🔴 faer-fork 2.12× slower than `lapack-mkl` |  |
| `svd_values/n257/b1` | 8.77885 ± 0.252115 (W 0.231462) | 8.24097 ± 0.0111172 (W 0.0142933) | 5.44319 ± 0.00729331 (W 0.00638607) | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.83 of the difference) | 🔴 faer-fork 1.61× slower than `lapack-mkl` | `!` between-start range over 5% | 8.49937 ± 0.10272 (W 0.0353677) | 8.35377 ± 0.0793504 (W 0.00835707) | 5.26737 ± 0.000992803 (W 0.00466328) | · | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `svd_values/n511/b1` | 41.108 ± 0.0937801 (W 0.0621559) | 40.9345 ± 0.0354652 (W 0.0457572) | 19.9674 ± 0.0578814 (W 0.0189741) | · | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  | 39.5979 ± 0.0476586 (W 0.0469395) | 39.3167 ± 0.0707645 (W 0.0275153) | 17.1602 ± 0.0359095 (W 0.0172474) | · | 🔴 faer-fork 2.31× slower than `lapack-mkl` |  |
| `svd_values/n513/b1` | 31.2348 ± 0.426378 (W 0.716674) | 29.8069 ± 0.0221166 (W 0.0449584) | 20.2139 ± 0.0153978 (W 0.0307352) | · | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 28.3737 ± 0.0612782 (W 0.038753) | 28.0342 ± 0.0872849 (W 0.0397643) | 17.2149 ± 0.027961 (W 0.0155165) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 290.641 ± 0.563345 (W 0.428699) | 290.223 ± 0.16305 (W 0.496699) | 293.803 ± 0.590372 (W 2.81371) | · | · |  | 234.88 ± 0.374954 (W 0.56068) | 241.559 ± 0.739246 (W 0.54908) | 228.825 ± 0.576396 (W 0.816317) | · | · |  |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 13.7359 ± 0.0389719 (W 0.0182751) | 13.5773 ± 0.0489639 (W 0.0207469) | 10.4049 ± 0.0175432 (W 0.0205904) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 13.5226 ± 0.0300816 (W 0.0302647) | 13.619 ± 0.0175937 (W 0.0211323) | 9.54824 ± 0.0215287 (W 0.0127394) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  |
| `svd_thin/n257/b1` | 10.388 ± 0.35454 (W 0.413347) | 10.2378 ± 0.0198883 (W 0.0182767) | 10.648 ± 0.00301726 (W 0.0161587) | · | · | `!` between-start range over 5% | 10.0196 ± 0.123829 (W 0.00849305) | 10.2725 ± 0.0150236 (W 0.0130131) | 9.86032 ± 0.050077 (W 0.0184247) | · | · |  |
| `svd_thin/n511/b1` | 54.5125 ± 0.592108 (W 0.0855432) | 54.4178 ± 0.205478 (W 0.0467012) | 43.1727 ± 2.21122 (W 0.0515058) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` | `!` between-start range over 5% | 49.9194 ± 0.104378 (W 0.392762) | 51.1429 ± 0.0557083 (W 0.0472577) | 35.0166 ± 0.113462 (W 0.0525508) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  |
| `svd_thin/n513/b1` | 43.5729 ± 0.740248 (W 0.783056) | 41.5361 ± 0.0208929 (W 0.0304697) | 43.5136 ± 0.268204 (W 0.0505724) | · | · |  | 36.5567 ± 0.0192948 (W 0.0381604) | 37.9929 ± 0.0363975 (W 0.0550978) | 35.352 ± 0.0583328 (W 0.0484179) | · | · |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 125.137 ± 3.89388 (W 0.450332) | 122.246 ± 3.55389 (W 0.238461) | 123.194 ± 0.350027 (W 0.18407) | · | · | `!` between-start range over 5% | 95.6377 ± 0.320853 (W 0.073192) | 97.5885 ± 0.274404 (W 0.391876) | 84.9277 ± 0.117028 (W 0.231987) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 6.61178 ± 0.015267 (W 0.0129169) | 6.97414 ± 0.0310231 (W 0.00734206) | 4.47091 ± 0.0213972 (W 0.00606862) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 6.3771 ± 0.00692539 (W 0.016569) | 6.9813 ± 0.0444085 (W 0.0257963) | 3.83173 ± 0.00622384 (W 0.0104927) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.66× slower than `lapack-mkl` |  |
| `eigh/n257/b1` | 6.66159 ± 0.0308905 (W 0.0067085) | 7.01461 ± 0.0283522 (W 0.00284364) | 4.54405 ± 0.00715545 (W 0.0132418) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.47× slower than `lapack-mkl` |  | 6.43147 ± 0.0154549 (W 0.00776637) | 6.99143 ± 0.010112 (W 0.00688634) | 3.90917 ± 0.0107801 (W 0.00980892) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.65× slower than `lapack-mkl` |  |
| `eigh/n511/b1` | 26.0517 ± 0.0809137 (W 0.774576) | 25.1087 ± 0.000541666 (W 0.0348679) | 19.3954 ± 0.107937 (W 0.0173405) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 22.3497 ± 0.0796574 (W 0.0401478) | 23.5913 ± 0.0359197 (W 0.0366322) | 13.8329 ± 0.0391081 (W 0.0223572) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |
| `eigh/n513/b1` | 26.6296 ± 0.74657 (W 0.0758963) | 25.6357 ± 0.0150782 (W 0.0334591) | 19.8184 ± 0.0237098 (W 0.0311984) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 22.5755 ± 0.00388892 (W 0.0282296) | 23.9675 ± 0.0277219 (W 0.0627847) | 14.0126 ± 0.0155343 (W 0.0206474) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.1227 ± 0.0218464 (W 0.0259841) | 14.1954 ± 0.205428 (W 0.159545) | 9.63611 ± 0.0812544 (W 0.0103724) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 10.2284 ± 0.0281746 (W 0.0186313) | 11.458 ± 0.055866 (W 0.0652293) | 5.99903 ± 0.0857448 (W 0.0213978) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.71× slower than `lapack-mkl` |  |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.525135 ± 0.00344998 (W 0.00404594) | 0.62877 ± 0.00467977 (W 0.00788999) | 0.330646 ± 0.00202307 (W 0.00368713) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.510841 ± 0.00154714 (W 0.00330651) | 0.660214 ± 0.0231447 (W 0.0189982) | 0.315521 ± 0.00419572 (W 0.00213802) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n257/b1` | 0.470216 ± 0.00158346 (W 0.00303354) | 0.567465 ± 0.0051202 (W 0.00649271) | 0.332544 ± 0.000498602 (W 0.00222) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 0.455237 ± 0.00305619 (W 0.00282386) | 0.56077 ± 0.0298241 (W 0.0295188) | 0.31829 ± 0.000409715 (W 0.0022159) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n511/b1` | 2.77814 ± 0.00422471 (W 0.00672233) | 3.04841 ± 0.0179146 (W 0.0802915) | 1.57858 ± 0.00599383 (W 0.00779624) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  | 2.52198 ± 0.00181393 (W 0.00738973) | 2.91122 ± 0.033267 (W 0.055902) | 1.16184 ± 0.00780634 (W 0.00382235) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  |
| `lu/n513/b1` | 2.10135 ± 0.00559339 (W 0.00667621) | 2.35736 ± 0.0223772 (W 0.0423466) | 1.60509 ± 0.00362099 (W 0.00555369) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 1.83792 ± 0.0050343 (W 0.00744456) | 2.23798 ± 0.0300917 (W 0.0634949) | 1.20284 ± 0.003042 (W 0.00453199) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 58.4282 ± 0.215923 (W 0.117619) | 60.948 ± 0.174204 (W 0.0747748) | - | · | - | `*` one row has no measurement here | 46.1518 ± 0.154734 (W 0.042401) | 48.997 ± 0.127597 (W 0.347965) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 2.04471 ± 0.0096241 (W 0.00610345) | 2.61422 ± 0.00394878 (W 0.00582571) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.97093 ± 0.00708149 (W 0.00851849) | 2.6214 ± 0.0125367 (W 0.0112139) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.2975 ± 0.00297195 (W 0.00360722) | 1.89368 ± 0.00578821 (W 0.00307843) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.24021 ± 0.0120551 (W 0.00339421) | 1.88676 ± 0.00691745 (W 0.0037113) | - | 🔵 faer-fork 1.52× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 11.5576 ± 0.0281792 (W 0.0177266) | 14.3836 ± 0.0819124 (W 0.0168251) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.3619 ± 0.0306992 (W 0.0292078) | 13.3803 ± 0.048186 (W 0.0148899) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.77315 ± 0.0242232 (W 0.00906001) | 8.51124 ± 0.597591 (W 0.0292649) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.55256 ± 0.0116334 (W 0.00965669) | 7.63472 ± 0.0339266 (W 0.00937057) | - | 🔵 faer-fork 1.68× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.14682 ± 0.0208434 (W 0.0083501) | 5.62186 ± 0.032283 (W 0.0393238) | 6.85974 ± 0.117825 (W 0.0219564) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 3.66517 ± 0.00294773 (W 0.0118847) | 4.08936 ± 0.0153284 (W 0.0519689) | 4.31952 ± 0.0601022 (W 0.0372688) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.255189 ± 0.0030105 (W 0.0030532) | 0.325946 ± 0.00809569 (W 0.0105656) | 0.265701 ± 0.00530689 (W 0.00623419) | 🔵 faer-fork 1.28× faster than `faer-upstream` | · |  | 0.254423 ± 0.000617991 (W 0.00173065) | 0.35029 ± 0.0237003 (W 0.0232733) | 0.241921 ± 0.00537378 (W 0.00314768) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1` | 0.255035 ± 0.00766872 (W 0.00203413) | 0.290377 ± 0.00827581 (W 0.00928558) | 0.278766 ± 0.00692426 (W 0.0133049) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% | 0.238105 ± 0.00069604 (W 0.00131155) | 0.293319 ± 0.0123227 (W 0.0228647) | 0.252352 ± 0.00319233 (W 0.00371332) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.965528 ± 0.00635196 (W 0.00480498) | 1.14775 ± 0.0216349 (W 0.0339332) | 1.3323 ± 0.00330548 (W 0.00984263) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.841455 ± 0.005051 (W 0.00322417) | 1.04116 ± 0.0265059 (W 0.0439113) | 0.928859 ± 0.00347723 (W 0.0083487) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |
| `cholesky/n513/b1` | 0.920236 ± 0.00352422 (W 0.00204099) | 1.06777 ± 0.00435809 (W 0.0237292) | 1.38778 ± 0.00205025 (W 0.0177413) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.784795 ± 0.021408 (W 0.00353151) | 0.940801 ± 0.015007 (W 0.0350722) | 0.955048 ± 0.00400733 (W 0.00965303) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.10206 ± 0.00329799 (W 0.00190883) | 0.098603 ± 0.00417978 (W 0.00169382) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.09076 ± 0.00242116 (W 0.000652095) | 0.087393 ± 0.00366531 (W 0.000846885) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.012664 ± 0.000956564 (W 0.000103789) | 0.012203 ± 0.000813893 (W 6.05805e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.014006 ± 0.000771934 (W 5.01817e-05) | 0.013706 ± 0.000344684 (W 4.17049e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.012935 ± 0.000562451 (W 6.99871e-05) | 0.012403 ± 0.000830606 (W 6.41872e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.014667 ± 0.00109638 (W 9.34307e-05) | 0.014116 ± 0.000225581 (W 6.04152e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.043371 ± 0.00299389 (W 0.000265339) | 0.043251 ± 0.00244788 (W 0.000297699) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.036107 ± 0.00183146 (W 0.00117851) | 0.046928 ± 0.00504509 (W 0.00204227) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.035156 ± 0.000722767 (W 0.000559246) | 0.033843 ± 0.000881587 (W 0.000508883) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.037019 ± 0.00211431 (W 0.000189426) | 0.03203 ± 0.00247037 (W 0.000205911) | - | 🔴 faer-fork 1.16× slower than `faer-upstream` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 12.4158 ± 0.0215579 (W 0.0125496) | 13.5397 ± 0.093112 (W 0.145096) | 9.51003 ± 0.0183393 (W 0.0123242) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 9.49349 ± 0.0095941 (W 0.0210669) | 10.7547 ± 0.0818199 (W 0.108359) | 6.01822 ± 0.0615941 (W 0.00783626) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.495269 ± 0.00334904 (W 0.00411342) | 0.571973 ± 0.00511507 (W 0.0099895) | 0.317867 ± 0.00317929 (W 0.00310211) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 0.480902 ± 0.00156447 (W 0.00295327) | 0.595895 ± 0.00110808 (W 0.0203419) | 0.302496 ± 0.00173641 (W 0.0032336) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `solve/n257/b1` | 0.461714 ± 0.00228961 (W 0.00261647) | 0.539624 ± 0.00622205 (W 0.00964422) | 0.324244 ± 0.000439384 (W 0.00183324) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 0.446531 ± 0.00110024 (W 0.00337089) | 0.565583 ± 0.0201904 (W 0.0281574) | 0.309244 ± 0.00200413 (W 0.00402563) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n511/b1` | 2.45216 ± 0.00964509 (W 0.00973007) | 2.73516 ± 0.0381379 (W 0.0531666) | 1.55909 ± 0.00286939 (W 0.00679283) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  | 2.19082 ± 0.00857086 (W 0.00745272) | 2.50527 ± 0.0261064 (W 0.0595892) | 1.12798 ± 0.0128748 (W 0.00472852) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.94× slower than `lapack-mkl` |  |
| `solve/n513/b1` | 2.02177 ± 0.0306112 (W 0.00369808) | 2.26985 ± 0.00732387 (W 0.0228498) | 1.59604 ± 0.00166629 (W 0.00455636) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 1.74822 ± 0.724146 (W 0.0081761) | 2.13399 ± 0.0239772 (W 0.0627675) | 1.18933 ± 0.00965214 (W 0.00445006) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 19.289 ± 0.0186603 (W 0.0179722) | 20.674 ± 0.0125038 (W 0.401344) | 19.2574 ± 0.0152877 (W 0.0174768) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  | 13.4539 ± 0.0464937 (W 0.0142495) | 18.6632 ± 0.25019 (W 0.360254) | 13.4715 ± 0.107911 (W 0.0107087) | 🔵 faer-fork 1.39× faster than `faer-upstream` | · |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.863367 ± 0.0046838 (W 0.00162403) | 1.31091 ± 0.00733595 (W 0.0048263) | 0.635225 ± 0.00214588 (W 0.0018299) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 0.77485 ± 0.0025751 (W 0.00162503) | 1.54156 ± 0.0251318 (W 0.0095413) | 0.554227 ± 0.00270318 (W 0.00249778) | 🔵 faer-fork 1.99× faster than `faer-upstream` | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.879658 ± 0.0026673 (W 0.00157302) | 1.34706 ± 0.0113508 (W 0.0053876) | 0.647224 ± 0.00122803 (W 0.00257054) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 0.792603 ± 0.00134798 (W 0.00291733) | 1.58669 ± 0.0368117 (W 0.00950346) | 0.564236 ± 0.00375071 (W 0.00218009) | 🔵 faer-fork 2.00× faster than `faer-upstream` | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 3.45295 ± 0.00357686 (W 0.00673829) | 4.40247 ± 0.00718552 (W 0.00697238) | 3.65349 ± 0.00341091 (W 0.00535654) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 2.72935 ± 0.00608073 (W 0.00286969) | 4.65861 ± 0.012359 (W 0.0224024) | 2.23347 ± 0.0013106 (W 0.00422881) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 3.68951 ± 0.00832476 (W 0.00767475) | 4.24273 ± 0.00172054 (W 0.00519627) | 3.72291 ± 0.00359684 (W 0.00523311) | 🔵 faer-fork 1.15× faster than `faer-upstream` | · |  | 2.95041 ± 0.00791275 (W 0.00712899) | 4.42099 ± 0.00750121 (W 0.0328489) | 2.27675 ± 0.00329558 (W 0.00441058) | 🔵 faer-fork 1.50× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 48.5992 ± 0.22615 (W 0.0845532) | 49.99 ± 4.23812 (W 3.20708) | 63.4868 ± 0.320383 (W 0.058208) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 25.8923 ± 3.06948 (W 0.0280376) | 35.8446 ± 3.04444 (W 2.12269) | 48.9122 ± 0.293601 (W 0.0273928) | 🔵 faer-fork 1.38× faster than `faer-upstream` (marginal: spread 0.61 of the difference) | 🔵 faer-fork 1.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.34728 ± 0.0068909 (W 0.00135621) | 1.79713 ± 0.0145736 (W 0.00405062) | 1.51532 ± 0.00211193 (W 0.00444694) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 1.10601 ± 0.00185606 (W 0.00180203) | 2.07798 ± 0.0204975 (W 0.00753983) | 1.41014 ± 0.0089013 (W 0.00395577) | 🔵 faer-fork 1.88× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |
| `qr/n257/b1` | 1.38268 ± 0.00615655 (W 0.00229933) | 1.84783 ± 0.00302314 (W 0.00326551) | 1.54517 ± 0.00320739 (W 0.0026941) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 1.12888 ± 0.00125355 (W 0.0026502) | 2.12826 ± 0.00882086 (W 0.0143903) | 1.45842 ± 0.00522526 (W 0.00728761) | 🔵 faer-fork 1.89× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |
| `qr/n511/b1` | 7.96759 ± 0.927705 (W 0.0117244) | 8.93863 ± 0.919796 (W 0.00655901) | 7.93677 ± 0.033535 (W 0.00652636) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 6.11478 ± 0.0426466 (W 0.0091057) | 7.33069 ± 0.01176 (W 0.486274) | 5.34479 ± 0.017146 (W 0.00518337) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  |
| `qr/n513/b1` | 8.38937 ± 0.0178344 (W 0.0162796) | 8.42532 ± 0.845975 (W 0.0115289) | 8.05091 ± 0.0147872 (W 0.0105771) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 5.88062 ± 0.850757 (W 0.0114172) | 7.28789 ± 0.348462 (W 0.549569) | 5.42948 ± 0.00332904 (W 0.00566809) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 182.014 ± 1.02732 (W 0.122147) | 180.612 ± 1.15032 (W 0.438749) | 120.867 ± 3.14237 (W 0.199491) | · | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  | 155.569 ± 0.300758 (W 0.4079) | 155.052 ± 3.23545 (W 0.109796) | 93.1271 ± 0.831027 (W 0.0403785) | · | 🔴 faer-fork 1.67× slower than `lapack-mkl` |  |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 10.8761 ± 0.020833 (W 0.0129861) | 10.7497 ± 0.0386433 (W 0.0123662) | 5.33246 ± 0.0019187 (W 0.00545965) | · | 🔴 faer-fork 2.04× slower than `lapack-mkl` |  | 11.054 ± 0.0388622 (W 0.0105118) | 10.8418 ± 0.0297559 (W 0.380107) | 5.16503 ± 0.00395718 (W 0.00299231) | · | 🔴 faer-fork 2.14× slower than `lapack-mkl` |  |
| `svd_values/n257/b1` | 8.75808 ± 0.0225736 (W 0.261285) | 8.20126 ± 0.0169961 (W 0.00931977) | 5.41795 ± 0.0204972 (W 0.00421182) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  | 8.4913 ± 0.00717921 (W 0.00416615) | 8.33252 ± 0.00647005 (W 0.00968447) | 5.26897 ± 0.00967566 (W 0.00728797) | · | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `svd_values/n511/b1` | 40.9458 ± 0.026698 (W 0.029943) | 40.8927 ± 0.0905096 (W 0.0291916) | 19.8199 ± 0.0504036 (W 0.0167789) | · | 🔴 faer-fork 2.07× slower than `lapack-mkl` |  | 39.315 ± 0.0780936 (W 0.0573813) | 39.1578 ± 0.108127 (W 0.0202497) | 17.054 ± 0.0198579 (W 0.0168176) | · | 🔴 faer-fork 2.31× slower than `lapack-mkl` |  |
| `svd_values/n513/b1` | 30.9776 ± 0.0241597 (W 0.348083) | 29.529 ± 0.0198116 (W 0.430422) | 19.9018 ± 0.0188624 (W 0.0242229) | · | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 28.2886 ± 0.0506369 (W 0.0141789) | 27.8408 ± 0.0204279 (W 0.0276397) | 17.0934 ± 0.0401259 (W 0.0111529) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 283.4 ± 1.19418 (W 0.63168) | 281.302 ± 1.05502 (W 0.435794) | 289.332 ± 3.3941 (W 0.465639) | · | · |  | 226.953 ± 0.427421 (W 0.243655) | 234.792 ± 0.784863 (W 0.680643) | 224.629 ± 0.109791 (W 0.489986) | · | · |  |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 13.7308 ± 0.00941651 (W 0.00939192) | 13.6419 ± 0.0419625 (W 0.021732) | 10.2504 ± 0.0174412 (W 0.0056912) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 13.5734 ± 0.016177 (W 0.0151322) | 13.6814 ± 0.0177712 (W 0.0158426) | 9.40992 ± 0.0145922 (W 0.0304719) | · | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |
| `svd_thin/n257/b1` | 10.9952 ± 0.367255 (W 0.324865) | 10.2612 ± 0.0311105 (W 0.0242333) | 10.4964 ± 0.0232147 (W 0.0117007) | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.87 of the difference) | · | `!` between-start range over 5% | 10.0662 ± 0.0755061 (W 0.0105233) | 10.2608 ± 0.005249 (W 0.0152028) | 9.70743 ± 0.0244334 (W 0.018582) | · | · |  |
| `svd_thin/n511/b1` | 54.4846 ± 0.0310074 (W 0.0600532) | 54.1957 ± 0.220561 (W 0.0353515) | 42.0982 ± 0.0677735 (W 0.0572933) | · | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 49.444 ± 0.0969601 (W 0.142139) | 50.9899 ± 0.0530928 (W 0.0690023) | 34.5364 ± 0.107276 (W 0.0367096) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  |
| `svd_thin/n513/b1` | 44.8566 ± 0.860975 (W 1.09213) | 41.3496 ± 0.0439672 (W 0.0336877) | 42.453 ± 0.133272 (W 0.0348805) | 🔴 faer-fork 1.08× slower than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) |  | 36.345 ± 0.0606219 (W 0.141537) | 37.7983 ± 0.0244827 (W 0.0434505) | 34.9137 ± 0.0816252 (W 0.040756) | · | · |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 122.531 ± 3.60414 (W 0.208148) | 114.879 ± 3.32717 (W 0.0858596) | 121.01 ± 0.575902 (W 0.417446) | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.91 of the difference) | · | `!` between-start range over 5% | 93.3394 ± 0.260403 (W 0.0649402) | 95.4342 ± 0.209441 (W 0.319422) | 83.3961 ± 0.163258 (W 0.0959462) | · | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 6.61511 ± 0.0222442 (W 0.0112775) | 6.99932 ± 0.0107783 (W 0.0086265) | 4.4169 ± 0.00799979 (W 0.00875846) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  | 6.39282 ± 0.0160973 (W 0.0056862) | 6.97127 ± 0.0500272 (W 0.0203356) | 3.79783 ± 0.00195949 (W 0.0127203) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.68× slower than `lapack-mkl` |  |
| `eigh/n257/b1` | 6.63502 ± 0.0194394 (W 0.0118285) | 6.97917 ± 0.00998241 (W 0.00860298) | 4.49318 ± 0.00706003 (W 0.00757875) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 6.41018 ± 0.0293548 (W 0.00312063) | 6.97284 ± 0.0350425 (W 0.025239) | 3.86183 ± 0.00958753 (W 0.00786134) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.66× slower than `lapack-mkl` |  |
| `eigh/n511/b1` | 26.0011 ± 0.011404 (W 0.639132) | 25.0191 ± 0.0778955 (W 0.0127703) | 19.1637 ± 0.0470863 (W 0.0224094) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 22.2454 ± 0.0494911 (W 0.0251916) | 23.5655 ± 0.0264469 (W 0.0311437) | 13.5878 ± 0.0125693 (W 0.0239689) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` |  |
| `eigh/n513/b1` | 26.5159 ± 0.75586 (W 0.618845) | 25.449 ± 0.0866339 (W 0.0260704) | 19.4341 ± 0.0144741 (W 0.0416962) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` | `!` between-start range over 5% | 22.475 ± 0.0397059 (W 0.0231769) | 23.9435 ± 0.0838365 (W 0.0488381) | 13.749 ± 0.0259618 (W 0.0185116) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.63× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 39.7059 ± 0.111423 (W 0.0777929) | 45.1866 ± 0.314953 (W 0.478054) | 40.6659 ± 0.053498 (W 0.158787) | 🔵 faer-fork 1.14× faster than `faer-upstream` | · |  | 27.8141 ± 0.292457 (W 0.0660383) | 32.658 ± 0.1592 (W 0.216435) | 23.7049 ± 0.0579646 (W 0.091025) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 1.38872 ± 0.00837836 (W 0.0142471) | 1.36096 ± 0.00743614 (W 0.0176256) | 0.937284 ± 0.00420926 (W 0.00251961) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 1.27573 ± 0.00700237 (W 0.00840261) | 1.2472 ± 0.0024317 (W 0.0106506) | 0.685341 ± 0.00178416 (W 0.00359746) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  |
| `lu/n257/b1` | 1.24796 ± 0.0033535 (W 0.00528852) | 1.24271 ± 0.00938043 (W 0.0195643) | 0.983454 ± 0.00183548 (W 0.00189811) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 1.14368 ± 0.00229551 (W 0.00504588) | 1.10191 ± 0.00573591 (W 0.01656) | 0.71169 ± 0.000792872 (W 0.00332787) | · | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `lu/n511/b1` | 6.80547 ± 0.0248752 (W 0.0188621) | 6.57377 ± 0.0311152 (W 0.132872) | 5.54116 ± 0.0338103 (W 0.0119731) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 5.47521 ± 0.0254507 (W 0.00759924) | 5.21638 ± 0.0564597 (W 0.0130268) | 3.25551 ± 0.00288171 (W 0.00817365) | · | 🔴 faer-fork 1.68× slower than `lapack-mkl` |  |
| `lu/n513/b1` | 6.63087 ± 0.0934523 (W 0.0191895) | 6.43877 ± 0.0267166 (W 0.119236) | 5.63326 ± 0.0094018 (W 0.0113693) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 5.21796 ± 0.0510076 (W 0.0108208) | 4.93295 ± 0.00838276 (W 0.0459442) | 3.32907 ± 0.0120984 (W 0.0116184) | 🔴 faer-fork 1.06× slower than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 141.614 ± 1.67767 (W 0.433762) | 153.364 ± 1.19044 (W 0.770859) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 82.9795 ± 0.341012 (W 0.445798) | 97.9086 ± 2.52788 (W 0.290769) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 3.58366 ± 0.0158802 (W 0.00806242) | 5.71347 ± 0.029184 (W 0.00926842) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.26835 ± 0.0129259 (W 0.00830654) | 5.77109 ± 0.0491542 (W 0.00869937) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 2.20646 ± 0.00538413 (W 0.00340813) | 4.41056 ± 0.00737405 (W 0.00409098) | - | 🔵 faer-fork 2.00× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.88674 ± 0.00705116 (W 0.00476537) | 4.40861 ± 0.0185987 (W 0.00538644) | - | 🔵 faer-fork 2.34× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 17.7639 ± 0.0701216 (W 0.0470432) | 24.8905 ± 0.0498136 (W 0.0249433) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here | 14.2738 ± 0.0431064 (W 0.0248943) | 22.5565 ± 0.0895494 (W 0.0393061) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 11.9937 ± 0.056213 (W 0.020334) | 19.0712 ± 0.0951722 (W 0.0332558) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here | 8.47051 ± 0.0575388 (W 0.0136234) | 16.6304 ± 0.102391 (W 0.0178265) | - | 🔵 faer-fork 1.96× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 19.3672 ± 0.0417443 (W 0.148252) | 20.576 ± 0.137307 (W 0.368724) | 21.5409 ± 0.0249502 (W 0.0336629) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 13.1182 ± 0.278379 (W 0.177781) | 13.9731 ± 0.102428 (W 0.195395) | 12.9408 ± 0.0306604 (W 0.0430966) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.688895 ± 0.00829508 (W 0.011364) | 0.740799 ± 0.00558458 (W 0.0058275) | 0.561931 ± 0.00511796 (W 0.00566056) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 0.63606 ± 0.00683346 (W 0.00340799) | 0.72202 ± 0.00232634 (W 0.0178801) | 0.408244 ± 0.00196969 (W 0.00339123) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `cholesky/n257/b1` | 0.633457 ± 0.00494325 (W 0.00248144) | 0.708359 ± 0.00618815 (W 0.0105876) | 0.581303 ± 0.0031363 (W 0.00699435) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 0.583306 ± 0.01739 (W 0.00361314) | 0.66076 ± 0.0123476 (W 0.0174259) | 0.419174 ± 0.000798615 (W 0.00663626) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.39× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1` | 2.89133 ± 0.0123348 (W 0.00756663) | 3.15723 ± 0.0746719 (W 0.114196) | 2.93287 ± 0.00454154 (W 0.0170472) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 2.26983 ± 0.013703 (W 0.00954626) | 2.48524 ± 0.018959 (W 0.0242025) | 1.77144 ± 0.00768401 (W 0.00369772) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |
| `cholesky/n513/b1` | 2.7952 ± 0.0152727 (W 0.00529862) | 3.14692 ± 0.0592375 (W 0.0859697) | 3.02909 ± 0.0134886 (W 0.00980094) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 2.1177 ± 0.0107303 (W 0.0067383) | 2.39746 ± 0.0331859 (W 0.0468091) | 1.82463 ± 0.00718534 (W 0.0112255) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.228836 ± 0.0127257 (W 0.00488301) | 0.226151 ± 0.0163946 (W 0.00306362) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.150761 ± 0.00397678 (W 0.00117685) | 0.143437 ± 0.00517653 (W 0.00176144) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.025677 ± 0.000531753 (W 7.3954e-05) | 0.023924 ± 0.000407836 (W 0.00134111) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here | 0.024786 ± 0.000392097 (W 9.02774e-05) | 0.023845 ± 0.000391932 (W 0.000126792) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n257/b1` | 0.025748 ± 0.00040079 (W 7.96637e-05) | 0.024245 ± 0.000327034 (W 9.98499e-05) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.025527 ± 0.000298664 (W 7.52808e-05) | 0.024265 ± 0.000236897 (W 8.11172e-05) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n511/b1` | 0.065582 ± 0.00114233 (W 0.000994681) | 0.085569 ± 0.00216192 (W 0.000665319) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.061104 ± 0.00117943 (W 0.000283201) | 0.087593 ± 0.00138584 (W 0.000258635) | - | 🔵 faer-fork 1.43× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n513/b1` | 0.066655 ± 0.000637867 (W 0.000521561) | 0.062486 ± 0.000695934 (W 0.000176786) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.060943 ± 0.000832468 (W 0.000364593) | 0.058158 ± 0.000458324 (W 0.00154446) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 39.9154 ± 0.374802 (W 0.0693314) | 45.0515 ± 0.637741 (W 0.67657) | 38.5661 ± 0.415515 (W 0.170545) | 🔵 faer-fork 1.13× faster than `faer-upstream` | · |  | 27.7697 ± 0.110601 (W 0.0565637) | 32.1149 ± 0.0985916 (W 0.180276) | 23.0294 ± 0.0548272 (W 0.0990599) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 1.30257 ± 0.00284971 (W 0.0126965) | 1.24584 ± 0.00742864 (W 0.0145427) | 0.900297 ± 0.00206331 (W 0.00288096) | · | 🔴 faer-fork 1.45× slower than `lapack-mkl` |  | 1.17419 ± 0.00324078 (W 0.0111336) | 1.13068 ± 0.00570983 (W 0.00754937) | 0.680824 ± 0.00253097 (W 0.00421844) | · | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |
| `solve/n257/b1` | 1.25572 ± 0.00177886 (W 0.00761545) | 1.23381 ± 0.00582785 (W 0.0171921) | 0.944029 ± 0.000808456 (W 0.00184362) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 1.12957 ± 0.00225428 (W 0.00599055) | 1.10329 ± 0.0034745 (W 0.0219347) | 0.706996 ± 0.001636 (W 0.00306178) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |
| `solve/n511/b1` | 6.61611 ± 0.00751963 (W 0.0226899) | 6.63242 ± 0.105623 (W 0.115208) | 5.50418 ± 0.0173066 (W 0.0116642) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 5.24222 ± 0.0235604 (W 0.0219729) | 5.13202 ± 0.0251148 (W 0.0272931) | 3.31065 ± 0.00908829 (W 0.0057295) | · | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `solve/n513/b1` | 6.6244 ± 0.03219 (W 0.0291389) | 6.50892 ± 0.0251434 (W 0.0691159) | 5.60226 ± 0.00436319 (W 0.00822068) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 5.21 ± 0.04111 (W 0.0121826) | 4.98189 ± 0.0096448 (W 0.0276086) | 3.3791 ± 0.00611851 (W 0.0136031) | · | 🔴 faer-fork 1.54× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 76.6298 ± 0.177886 (W 0.262987) | 117.101 ± 0.753394 (W 0.210427) | 74.0915 ± 0.018045 (W 0.138504) | 🔵 faer-fork 1.53× faster than `faer-upstream` | · |  | 53.0085 ± 0.295462 (W 0.114193) | 98.9894 ± 1.50477 (W 1.40551) | 42.7749 ± 0.0460763 (W 0.10346) | 🔵 faer-fork 1.87× faster than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 2.48263 ± 0.00649918 (W 0.0106398) | 3.42895 ± 0.0112695 (W 0.00899187) | 1.64646 ± 0.00202086 (W 0.00355019) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  | 2.12999 ± 0.00259603 (W 0.00752909) | 3.54588 ± 0.0120291 (W 0.016442) | 1.62177 ± 0.00125121 (W 0.00391485) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 2.54797 ± 0.00379426 (W 0.00666205) | 3.5347 ± 0.00438372 (W 0.00676024) | 1.70504 ± 0.00144588 (W 0.00340867) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 2.19605 ± 0.00195258 (W 0.00383037) | 3.61079 ± 0.0130065 (W 0.0152985) | 1.68073 ± 0.00190113 (W 0.00397156) | 🔵 faer-fork 1.64× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 12.1736 ± 0.158052 (W 0.0269394) | 15.6041 ± 0.0540734 (W 0.0449826) | 11.3455 ± 0.00604447 (W 0.0101329) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 9.27648 ± 0.00856132 (W 0.0747843) | 13.9309 ± 0.133138 (W 0.156098) | 5.78194 ± 0.00559285 (W 0.00880897) | 🔵 faer-fork 1.50× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 13.0992 ± 0.0310277 (W 0.0220016) | 16.7337 ± 0.0839515 (W 0.041465) | 11.5134 ± 0.00968016 (W 0.00720896) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 10.2471 ± 0.00985185 (W 0.0482245) | 14.4124 ± 0.0626668 (W 0.139357) | 5.94293 ± 0.0068108 (W 0.0122586) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 153.217 ± 0.584166 (W 0.368152) | 156.076 ± 0.190275 (W 0.259244) | 182.707 ± 0.0238564 (W 0.275977) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 97.5332 ± 5.0304 (W 0.208801) | 120.777 ± 4.82724 (W 2.27666) | 103.591 ± 0.35928 (W 0.116526) | 🔵 faer-fork 1.24× faster than `faer-upstream` | · | `!` between-start range over 5% |

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 3.88369 ± 0.00960146 (W 0.00639972) | 4.18893 ± 0.00817392 (W 0.00562822) | 3.85744 ± 0.0060083 (W 0.00380238) | 🔵 faer-fork 1.08× faster than `faer-upstream` | · |  | 2.88117 ± 0.00644315 (W 0.00432046) | 4.1682 ± 0.0254 (W 0.032313) | 2.98068 ± 0.0163006 (W 0.00705283) | 🔵 faer-fork 1.45× faster than `faer-upstream` | · |  |
| `qr/n257/b1` | 3.96548 ± 0.0109629 (W 0.0108112) | 4.25299 ± 0.0186576 (W 0.00543795) | 3.94385 ± 0.0120253 (W 0.00824775) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  | 2.94323 ± 0.0045814 (W 0.00634032) | 4.20508 ± 0.0330163 (W 0.0414679) | 3.04621 ± 0.00227462 (W 0.00438451) | 🔵 faer-fork 1.43× faster than `faer-upstream` | · |  |
| `qr/n511/b1` | 22.0968 ± 0.069447 (W 0.0185342) | 21.9746 ± 0.0298224 (W 0.0158111) | 24.7727 ± 0.0172744 (W 0.0256168) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 14.3027 ± 0.0112874 (W 0.0182419) | 18.4338 ± 0.155614 (W 0.278503) | 12.8604 ± 0.0126194 (W 0.0201581) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `qr/n513/b1` | 23.3694 ± 0.0410919 (W 0.0171024) | 22.5575 ± 0.0200774 (W 0.0124557) | 24.9705 ± 0.00635009 (W 0.0234026) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 15.4883 ± 0.0297834 (W 0.0232423) | 18.4314 ± 0.100056 (W 0.25276) | 12.9153 ± 0.004212 (W 0.0189876) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 359.046 ± 0.34697 (W 0.518037) | 364.922 ± 0.755519 (W 0.468746) | 364.706 ± 2.90894 (W 0.829622) | · | · |  | 242.119 ± 0.287629 (W 0.728774) | 246.36 ± 3.56372 (W 0.974546) | 228.065 ± 1.21865 (W 0.179522) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 13.4188 ± 0.0292498 (W 0.0172801) | 16.3923 ± 0.111163 (W 0.0268101) | 7.98748 ± 0.0504275 (W 0.228472) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.68× slower than `lapack-mkl` |  | 13.0966 ± 0.0181545 (W 0.0161033) | 16.3243 ± 0.0487834 (W 0.0159605) | 6.49308 ± 0.0228359 (W 0.00640595) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  |
| `svd_values/n257/b1` | 10.3134 ± 0.0126133 (W 0.228948) | 12.8598 ± 0.119858 (W 0.0110102) | 8.05709 ± 0.009068 (W 0.00463208) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 9.47634 ± 0.0342982 (W 0.0136421) | 13.1004 ± 0.193729 (W 0.0238556) | 6.59946 ± 0.0170054 (W 0.00706212) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |
| `svd_values/n511/b1` | 53.7606 ± 0.205719 (W 0.0717301) | 57.161 ± 0.426674 (W 0.128155) | 41.613 ± 0.0556161 (W 0.0312103) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 46.7588 ± 0.0360803 (W 0.0463245) | 50.6852 ± 0.0904416 (W 0.0537729) | 29.0289 ± 0.108251 (W 0.0165119) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `svd_values/n513/b1` | 44.1218 ± 0.0433866 (W 0.0514161) | 47.2814 ± 0.177145 (W 0.0718133) | 41.9885 ± 0.0907664 (W 0.0285026) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  | 37.1716 ± 0.0622117 (W 0.0660284) | 41.0739 ± 0.290451 (W 0.0564479) | 29.3303 ± 0.0715395 (W 0.0207416) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 597.534 ± 1.8505 (W 1.45956) | 599.484 ± 2.43223 (W 1.59357) | 743.136 ± 1.78923 (W 1.67035) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 391.515 ± 1.20232 (W 0.579019) | 425.381 ± 5.97558 (W 3.47677) | 484.476 ± 2.68344 (W 1.07715) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 18.7028 ± 0.0226042 (W 0.0381738) | 21.8344 ± 0.0820513 (W 0.0172436) | 16.5841 ± 0.0267132 (W 0.0200421) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 17.0107 ± 0.0118922 (W 0.0230661) | 21.2959 ± 0.164134 (W 0.0771616) | 12.7821 ± 0.0401252 (W 0.0139479) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  |
| `svd_thin/n257/b1` | 15.0502 ± 0.10995 (W 0.320523) | 17.4874 ± 0.185431 (W 0.0242304) | 16.8946 ± 0.0343984 (W 0.0135508) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 12.4029 ± 0.0304307 (W 0.0190023) | 17.0377 ± 0.0368387 (W 0.0389718) | 13.1224 ± 0.0228303 (W 0.011021) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1` | 82.6058 ± 0.242183 (W 0.0637878) | 85.9074 ± 0.497745 (W 0.0752515) | 86.4898 ± 4.74483 (W 0.149829) | · | · | `!` between-start range over 5% | 65.511 ± 0.0746507 (W 0.0991498) | 73.67 ± 0.198096 (W 0.276231) | 58.8024 ± 5.35986 (W 0.0739684) | 🔵 faer-fork 1.12× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n513/b1` | 71.9537 ± 0.115488 (W 0.114346) | 75.2744 ± 0.141562 (W 0.144859) | 86.9659 ± 0.030641 (W 0.0474205) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 54.1765 ± 0.13106 (W 0.0357547) | 61.8424 ± 4.5458 (W 0.356009) | 59.2312 ± 0.0346362 (W 0.0571949) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 247.522 ± 0.207948 (W 0.453777) | 250.029 ± 0.1568 (W 0.378597) | 360.808 ± 0.603727 (W 0.48) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 170.276 ± 0.346275 (W 1.1914) | 189.738 ± 0.48187 (W 1.28411) | 216.668 ± 0.242314 (W 0.586144) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 8.86518 ± 0.0214422 (W 0.00824536) | 11.3432 ± 0.0208103 (W 0.007275) | 9.67368 ± 0.0198288 (W 0.0147976) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 7.88058 ± 0.00411501 (W 0.00651451) | 11.1388 ± 0.0612588 (W 0.0330786) | 7.76304 ± 0.00892479 (W 0.00965954) | 🔵 faer-fork 1.41× faster than `faer-upstream` | · |  |
| `eigh/n257/b1` | 8.86941 ± 0.01355 (W 0.00563872) | 11.3907 ± 0.0423018 (W 0.0142729) | 9.80873 ± 0.00759512 (W 0.0107563) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 7.84612 ± 0.0087655 (W 0.00747012) | 11.1419 ± 0.0252321 (W 0.0299587) | 7.86042 ± 0.00827069 (W 0.0174984) | 🔵 faer-fork 1.42× faster than `faer-upstream` | · |  |
| `eigh/n511/b1` | 41.2633 ± 0.0114558 (W 0.580163) | 44.7583 ± 0.090506 (W 0.0427837) | 50.887 ± 0.0264357 (W 0.0290232) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 30.9081 ± 0.0408674 (W 0.0363235) | 39.2114 ± 0.190277 (W 0.401403) | 35.7262 ± 0.0580989 (W 0.0191264) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |
| `eigh/n513/b1` | 41.7937 ± 0.136334 (W 0.758278) | 45.3785 ± 0.035165 (W 0.0232981) | 51.1988 ± 0.0461654 (W 0.048982) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 31.6785 ± 0.0313543 (W 0.0155408) | 39.2138 ± 0.189181 (W 0.281024) | 35.8863 ± 0.00997647 (W 0.0300647) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 35.072 ± 0.00892312 (W 0.0252577) | 36.784 ± 0.0924306 (W 0.293464) | 37.5075 ± 0.0807879 (W 0.0758551) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 23.4217 ± 3.07873 (W 0.0375108) | 24.5505 ± 0.0425566 (W 0.146558) | 21.4351 ± 0.198915 (W 0.0915405) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 1.26585 ± 0.0147114 (W 0.0129908) | 1.35017 ± 0.0037905 (W 0.0120358) | 0.891181 ± 0.00474906 (W 0.00203078) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 1.15418 ± 0.00135967 (W 0.00811472) | 1.24264 ± 0.0108321 (W 0.0064317) | 0.659203 ± 0.00423404 (W 0.00273778) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |
| `lu/n257/b1` | 1.12828 ± 0.00345534 (W 0.00497685) | 1.2339 ± 0.0115899 (W 0.0231359) | 0.933447 ± 0.00695464 (W 0.00305096) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 1.01994 ± 0.00606028 (W 0.00466909) | 1.10586 ± 0.00307726 (W 0.0225826) | 0.680814 ± 0.00575876 (W 0.00353442) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `lu/n511/b1` | 5.96545 ± 0.0209747 (W 0.0173977) | 6.39589 ± 0.0326546 (W 0.126003) | 5.22292 ± 0.0208479 (W 0.0141014) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 4.659 ± 0.0113027 (W 0.0258893) | 4.91975 ± 0.0109035 (W 0.015829) | 3.10787 ± 0.00684454 (W 0.00657739) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `lu/n513/b1` | 5.7791 ± 0.0489326 (W 0.011886) | 6.2038 ± 0.0652932 (W 0.125764) | 5.328 ± 0.00566268 (W 0.0083) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 4.41504 ± 0.00789535 (W 0.0136093) | 4.64152 ± 0.00551321 (W 0.051424) | 3.17519 ± 0.0185102 (W 0.00639399) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 137.769 ± 0.777478 (W 0.792792) | 145.367 ± 1.2214 (W 1.18202) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 78.5633 ± 0.114552 (W 0.294384) | 87.4205 ± 0.605743 (W 0.383381) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 3.4439 ± 0.00681272 (W 0.00835975) | 5.71435 ± 0.0679436 (W 0.00979458) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.12528 ± 0.00697663 (W 0.0112755) | 5.73057 ± 0.0410212 (W 0.0046531) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 2.07933 ± 0.00208071 (W 0.00411355) | 4.38102 ± 0.0239028 (W 0.00356768) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.76169 ± 0.00448281 (W 0.00440077) | 4.41386 ± 0.0278625 (W 0.00376839) | - | 🔵 faer-fork 2.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 17.0451 ± 0.0933321 (W 0.0236847) | 24.6155 ± 0.0541777 (W 0.0262522) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here | 13.5682 ± 0.0356211 (W 0.02139) | 22.203 ± 0.103508 (W 0.0279868) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 11.1983 ± 0.0216001 (W 0.0161378) | 18.77 ± 0.224059 (W 0.0157949) | - | 🔵 faer-fork 1.68× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.64847 ± 0.0229308 (W 0.0089049) | 16.3614 ± 0.0620526 (W 0.0309463) | - | 🔵 faer-fork 2.14× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 16.6492 ± 0.0128367 (W 0.0154053) | 17.5234 ± 0.0448432 (W 0.302792) | 19.4163 ± 0.0421484 (W 0.036964) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 10.4422 ± 0.140644 (W 0.0184444) | 11.2647 ± 0.113227 (W 0.139905) | 11.1829 ± 0.0219426 (W 0.035868) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.701949 ± 0.00088312 (W 0.013791) | 0.735669 ± 0.00213972 (W 0.00745287) | 0.540106 ± 0.00940393 (W 0.00881384) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.636224 ± 0.00249367 (W 0.00284319) | 0.716224 ± 0.00109738 (W 0.0101411) | 0.381991 ± 0.00228984 (W 0.00408636) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.67× slower than `lapack-mkl` |  |
| `cholesky/n257/b1` | 0.631665 ± 0.00549234 (W 0.00145992) | 0.707576 ± 0.00995898 (W 0.0101231) | 0.534119 ± 0.012904 (W 0.0125534) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 0.572743 ± 0.0158844 (W 0.00226429) | 0.660075 ± 0.00589581 (W 0.00909069) | 0.388584 ± 0.00247202 (W 0.00526716) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.47× slower than `lapack-mkl` |  |
| `cholesky/n511/b1` | 2.83172 ± 0.00657916 (W 0.00775599) | 3.08659 ± 0.0116823 (W 0.129676) | 2.81768 ± 0.0039634 (W 0.0115102) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 2.22946 ± 0.0112047 (W 0.0130415) | 2.42557 ± 0.00584521 (W 0.0468862) | 1.7019 ± 0.00514283 (W 0.00844117) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `cholesky/n513/b1` | 2.73228 ± 0.022291 (W 0.00402835) | 3.00442 ± 0.0873119 (W 0.0775409) | 2.91288 ± 0.00836505 (W 0.00610531) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` | `!` between-start range over 5% | 2.06137 ± 0.00593036 (W 0.00358131) | 2.29722 ± 0.0246076 (W 0.0521548) | 1.75159 ± 0.00471811 (W 0.0111867) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.241469 ± 0.00258366 (W 0.00361743) | 0.24238 ± 0.00347387 (W 0.00436478) | - | · | - | `*` one row has no measurement here | 0.163294 ± 0.00601049 (W 0.00264174) | 0.160078 ± 0.00364766 (W 0.00246102) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.022391 ± 0.0013233 (W 9.5484e-05) | 0.02187 ± 0.00151692 (W 5.5857e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.022081 ± 0.00124604 (W 0.000122488) | 0.02186 ± 0.00157084 (W 9.29634e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n257/b1` | 0.024646 ± 0.00159224 (W 9.65919e-05) | 0.024475 ± 0.00155189 (W 0.00136297) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.023774 ± 0.00107493 (W 0.000224779) | 0.024205 ± 0.00148481 (W 7.99581e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n511/b1` | 0.067095 ± 0.00117342 (W 0.00135855) | 0.088255 ± 0.00203517 (W 0.00240083) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.06449 ± 0.00197704 (W 0.00181344) | 0.088183 ± 0.00214954 (W 0.00190954) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.066894 ± 0.000532709 (W 0.000291059) | 0.064991 ± 0.000546491 (W 0.000307538) | - | · | - | `*` one row has no measurement here | 0.063489 ± 0.00201369 (W 0.000309159) | 0.062647 ± 0.0012465 (W 0.000340264) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 34.913 ± 0.0203607 (W 0.0638908) | 36.7455 ± 0.0418574 (W 0.332174) | 36.5762 ± 1.26339 (W 0.0302515) | 🔵 faer-fork 1.05× faster than `faer-upstream` | · | `!` between-start range over 5% | 22.8446 ± 0.02809 (W 0.0275011) | 24.4709 ± 0.0259352 (W 0.127583) | 21.59 ± 0.115975 (W 0.0557075) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 1.17786 ± 0.00861996 (W 0.00973667) | 1.23994 ± 0.0127671 (W 0.0116898) | 0.86509 ± 0.00320943 (W 0.00234125) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 1.0544 ± 0.00447866 (W 0.00368869) | 1.12558 ± 0.0132867 (W 0.00902624) | 0.667609 ± 0.00239074 (W 0.00268791) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `solve/n257/b1` | 1.1344 ± 0.0025695 (W 0.0054521) | 1.25178 ± 0.0086094 (W 0.0112333) | 0.901268 ± 0.00137826 (W 0.00293322) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 1.0111 ± 0.0046381 (W 0.00327481) | 1.08618 ± 0.00908435 (W 0.0213513) | 0.68433 ± 0.00153685 (W 0.00341834) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  |
| `solve/n511/b1` | 5.74071 ± 0.0354567 (W 0.0125107) | 6.30722 ± 0.0498983 (W 0.110039) | 5.19526 ± 0.00781236 (W 0.0115892) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 4.42786 ± 0.00992519 (W 0.00689912) | 4.84318 ± 0.00309814 (W 0.0278717) | 3.15248 ± 0.0093035 (W 0.00647907) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  |
| `solve/n513/b1` | 5.78152 ± 0.0137835 (W 0.016264) | 6.19195 ± 0.0540154 (W 0.108265) | 5.30037 ± 0.00567602 (W 0.00783974) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 4.35956 ± 0.012209 (W 0.0117106) | 4.65993 ± 0.0507873 (W 0.0554962) | 3.21763 ± 0.00043429 (W 0.0114685) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 65.7165 ± 0.0639384 (W 0.0510325) | 65.314 ± 0.209143 (W 0.0407054) | 70.9939 ± 0.0130963 (W 0.0585293) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 42.9565 ± 0.293796 (W 0.408228) | 52.9116 ± 1.01641 (W 0.649702) | 41.1687 ± 0.382245 (W 0.0851849) | 🔵 faer-fork 1.23× faster than `faer-upstream` | · |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 2.15608 ± 0.000521348 (W 0.0021964) | 2.55916 ± 0.0114246 (W 0.00375274) | 1.58923 ± 0.00597399 (W 0.00390839) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 1.7985 ± 0.00247285 (W 0.0037803) | 2.68474 ± 0.0150479 (W 0.0134861) | 1.58454 ± 0.000329175 (W 0.00259612) | 🔵 faer-fork 1.49× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 2.22207 ± 0.00570832 (W 0.00341257) | 2.59817 ± 0.00540312 (W 0.00559458) | 1.64555 ± 0.000614065 (W 0.00245285) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 1.85809 ± 0.00570001 (W 0.00227911) | 2.72675 ± 0.0249559 (W 0.0119075) | 1.63639 ± 0.00695138 (W 0.0042039) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 10.3147 ± 0.0171998 (W 0.0110582) | 10.78 ± 0.0311029 (W 0.0096574) | 10.9441 ± 0.00990532 (W 0.0108877) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 7.32864 ± 0.0172837 (W 0.0095219) | 9.77316 ± 0.0696471 (W 0.124761) | 5.59304 ± 0.00634441 (W 0.00437328) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 11.1689 ± 0.0120586 (W 0.00990553) | 11.0055 ± 0.00746991 (W 0.0118528) | 11.1157 ± 0.0068576 (W 0.0134711) | · | · |  | 8.26737 ± 0.00754154 (W 0.00594099) | 9.92379 ± 0.0436615 (W 0.165668) | 5.73317 ± 0.00024796 (W 0.00685173) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 148.185 ± 0.144259 (W 0.387118) | 147.371 ± 0.141415 (W 0.11873) | 184.398 ± 0.208186 (W 0.131645) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 92.7224 ± 5.04944 (W 0.171393) | 112.47 ± 1.27361 (W 2.25958) | 105.714 ± 0.142643 (W 0.104887) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` (marginal: spread 0.78 of the difference) | `!` between-start range over 5% |

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 3.76851 ± 0.010137 (W 0.00430548) | 4.16488 ± 0.00634031 (W 0.00513126) | 3.73034 ± 0.00855829 (W 0.00887189) | 🔵 faer-fork 1.11× faster than `faer-upstream` | · |  | 2.76411 ± 0.0115064 (W 0.00928672) | 4.10821 ± 0.0172349 (W 0.0306085) | 2.89876 ± 0.00546647 (W 0.00890466) | 🔵 faer-fork 1.49× faster than `faer-upstream` | · |  |
| `qr/n257/b1` | 3.84518 ± 0.0100971 (W 0.00370072) | 4.23644 ± 0.00831248 (W 0.00443792) | 3.84489 ± 0.00786396 (W 0.00523287) | 🔵 faer-fork 1.10× faster than `faer-upstream` | · |  | 2.82691 ± 0.000703223 (W 0.00469327) | 4.19531 ± 0.0798837 (W 0.0379024) | 2.95942 ± 0.00807869 (W 0.00326237) | 🔵 faer-fork 1.48× faster than `faer-upstream` | · |  |
| `qr/n511/b1` | 21.1821 ± 0.0295792 (W 0.0200629) | 21.6834 ± 0.0381875 (W 0.0237842) | 23.9308 ± 0.0242643 (W 0.0297841) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 13.4559 ± 0.020918 (W 0.0105437) | 17.9366 ± 0.144714 (W 0.281434) | 12.2757 ± 0.0463857 (W 0.0326716) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `qr/n513/b1` | 22.4075 ± 0.0312179 (W 0.0142325) | 22.2201 ± 0.0114385 (W 0.0195758) | 24.0757 ± 0.0270533 (W 0.019458) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 14.5803 ± 0.0084088 (W 0.0405035) | 18.1637 ± 0.273508 (W 0.21292) | 12.3828 ± 0.0882269 (W 0.0142632) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 351.321 ± 0.641112 (W 0.957419) | 354.299 ± 2.34742 (W 0.704504) | 363.747 ± 1.93111 (W 1.47103) | · | · |  | 233.724 ± 0.678497 (W 0.481092) | 236.941 ± 0.504831 (W 0.569394) | 258.771 ± 0.318563 (W 0.552018) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 13.3843 ± 0.00856899 (W 0.0226662) | 16.3651 ± 0.0912079 (W 0.0175197) | 7.87353 ± 0.0146455 (W 0.00881417) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.70× slower than `lapack-mkl` |  | 13.1113 ± 0.00800137 (W 0.0155544) | 16.3891 ± 0.204012 (W 0.012714) | 6.47592 ± 0.0220475 (W 0.00989063) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  |
| `svd_values/n257/b1` | 10.2743 ± 0.221163 (W 0.298294) | 12.8393 ± 0.150685 (W 0.00503574) | 8.03759 ± 0.0147896 (W 0.00609572) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 9.47545 ± 0.0199488 (W 0.0105853) | 13.1736 ± 0.0576265 (W 0.0144414) | 6.58366 ± 0.00351624 (W 0.00801096) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |
| `svd_values/n511/b1` | 53.4204 ± 0.136344 (W 0.384904) | 56.8002 ± 0.303967 (W 0.0767787) | 41.1999 ± 0.138186 (W 0.0192754) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 46.3878 ± 0.100961 (W 0.0415149) | 50.2675 ± 0.177569 (W 0.0503038) | 28.7557 ± 0.130077 (W 0.0144303) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `svd_values/n513/b1` | 43.7699 ± 0.175711 (W 0.0584174) | 47.0808 ± 0.11145 (W 0.0639222) | 41.7401 ± 0.0657813 (W 0.0204141) | 🔵 faer-fork 1.08× faster than `faer-upstream` | · |  | 36.8902 ± 0.0158026 (W 0.050055) | 40.4833 ± 0.133426 (W 0.0357014) | 29.127 ± 0.0827476 (W 0.0233455) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 589.339 ± 1.08789 (W 1.13453) | 592.81 ± 3.53648 (W 1.52159) | 713.489 ± 4.09864 (W 3.53675) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 382.72 ± 3.97687 (W 0.843314) | 420.263 ± 2.53695 (W 3.64094) | 495.551 ± 2.25125 (W 0.915976) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 18.6728 ± 0.0178516 (W 0.0385926) | 21.8464 ± 0.119346 (W 0.0397561) | 16.3841 ± 0.0411357 (W 0.0329235) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 16.967 ± 0.0159506 (W 0.0206941) | 21.3301 ± 0.0445 (W 0.0517214) | 12.6482 ± 0.012647 (W 0.0244456) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  |
| `svd_thin/n257/b1` | 15.0066 ± 0.11205 (W 0.131753) | 17.1968 ± 0.134583 (W 0.0115736) | 16.6858 ± 0.0173231 (W 0.0106698) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 12.3447 ± 0.0137554 (W 0.00677539) | 17.0165 ± 0.0464053 (W 0.0663078) | 12.9462 ± 0.0168928 (W 0.0188307) | 🔵 faer-fork 1.38× faster than `faer-upstream` | · |  |
| `svd_thin/n511/b1` | 82.7872 ± 0.419649 (W 0.125977) | 85.7304 ± 0.133993 (W 0.0739075) | 85.2162 ± 0.15734 (W 0.352479) | · | · |  | 65.2374 ± 0.107253 (W 0.0740564) | 73.5402 ± 0.281473 (W 0.279713) | 57.7902 ± 0.037795 (W 0.0411367) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  |
| `svd_thin/n513/b1` | 71.7201 ± 0.143145 (W 0.0796853) | 74.8865 ± 0.0423695 (W 0.0857832) | 85.9344 ± 0.310449 (W 0.315573) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 53.8702 ± 0.0766646 (W 0.410411) | 61.5224 ± 0.396103 (W 0.235699) | 58.2583 ± 0.0528656 (W 0.0315798) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 244.465 ± 0.464229 (W 0.386157) | 247.176 ± 0.401809 (W 0.35473) | 344.377 ± 0.141906 (W 0.431048) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 168.228 ± 0.33317 (W 0.316257) | 185.994 ± 1.55312 (W 1.94008) | 215.359 ± 0.213158 (W 0.364687) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 8.87073 ± 0.0181962 (W 0.00704106) | 11.3254 ± 0.0277288 (W 0.00754283) | 9.59083 ± 0.00214443 (W 0.012569) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 7.88007 ± 0.00838306 (W 0.00855539) | 11.1399 ± 0.0359832 (W 0.0347147) | 7.70152 ± 0.0087129 (W 0.0091232) | 🔵 faer-fork 1.41× faster than `faer-upstream` | · |  |
| `eigh/n257/b1` | 8.85697 ± 0.0105398 (W 0.00803) | 11.3706 ± 0.0520336 (W 0.00729243) | 9.72117 ± 0.00958306 (W 0.00886679) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 7.84268 ± 0.0157125 (W 0.00985469) | 11.1395 ± 0.0200613 (W 0.0179405) | 7.80936 ± 0.0113866 (W 0.00769521) | 🔵 faer-fork 1.42× faster than `faer-upstream` | · |  |
| `eigh/n511/b1` | 41.2237 ± 0.0326207 (W 0.0495224) | 44.7087 ± 0.0570994 (W 0.0251391) | 50.465 ± 0.0563278 (W 0.074962) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 30.8376 ± 0.0391924 (W 0.0218269) | 38.9081 ± 0.147633 (W 0.220192) | 35.4231 ± 0.0468753 (W 0.0339524) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  |
| `eigh/n513/b1` | 41.9463 ± 0.177532 (W 0.615429) | 45.3532 ± 0.0375775 (W 0.0372642) | 50.8676 ± 0.0909592 (W 0.386206) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 31.6586 ± 0.0390348 (W 0.0362764) | 39.1482 ± 0.203296 (W 0.156682) | 35.5373 ± 0.0274062 (W 0.0303977) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.5318 ± 0.0206528 (W 0.0168497) | 17.5284 ± 0.0208024 (W 0.0105179) | 20.571 ± 0.259541 (W 0.0583996) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 8.98426 ± 0.0117082 (W 0.00478049) | 8.9862 ± 0.0129587 (W 0.00990699) | 11.4924 ± 0.0803273 (W 0.0327637) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.5436 ± 0.00856189 (W 0.0195366) | 17.5372 ± 0.0243754 (W 0.00742263) | 20.4821 ± 0.0664904 (W 0.0315495) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 8.99179 ± 0.00563696 (W 0.00964566) | 8.98835 ± 0.00164854 (W 0.0153721) | 11.4258 ± 0.174354 (W 0.0395965) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 69.7187 ± 0.0407494 (W 0.0562633) | 69.6722 ± 0.0400725 (W 0.042492) | 110.386 ± 0.666783 (W 0.107048) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 35.2042 ± 0.0148005 (W 0.0226064) | 35.1691 ± 0.0356641 (W 0.0173929) | 44.7902 ± 1.07975 (W 0.285295) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 69.7041 ± 0.0837429 (W 0.0427583) | 69.6586 ± 0.0624215 (W 0.0496877) | 110.593 ± 0.549206 (W 0.109331) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 35.2018 ± 0.0298793 (W 0.0168815) | 35.1544 ± 0.0262146 (W 0.0154923) | 43.6562 ± 0.801717 (W 0.394791) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `75b8a1f8c979039cd0fa017767ec327a89eed211`
- toolkit commit: `a4f24a7db0785a38612d767384ee8adfad31c343`
- measured binary SHA-256: `2337d291cd37227a0b9c58e6f479bb1048e57f256106df60c73395dbcec3fe37`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels-large --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --regimes linalg-large,gemm-large,linalg-boundary --shapes 1024,1024x1024x1024,255,257,511,513 --threads 4,8 --dtypes f64,c64 --reps 5 --aa 3 --prime-ms 250 --label pub-0e15729-20261027-large1024-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels-large/20261026T203117Z-pub-0e15729-20261027-large1024-mkl/`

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
