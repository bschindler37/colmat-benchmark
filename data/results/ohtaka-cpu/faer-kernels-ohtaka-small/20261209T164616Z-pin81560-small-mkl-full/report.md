# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u01n2`
- timestamp: `2026-12-09T17:52:02.265826Z`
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

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.65%, worst 36.16% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 129 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 1.12%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 494.646 ± 3.71456 (W 0.996177) | 419.159 ± 5.0503 (W 0.170521) | 🔴 colmat 1.18× slower than `lapack-mkl` |  | 47.5657 ± 1.3194 (W 0.320189) | 82.1203 ± 1.71025 (W 2.59544) | 🔵 colmat 1.73× faster than `lapack-mkl` |  | 29.9361 ± 0.11685 (W 0.135734) | 42.1574 ± 5.61477 (W 0.631299) | 🔵 colmat 1.41× faster than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 29.0429 ± 0.449484 (W 0.100698) | 37.7629 ± 2.90608 (W 1.31568) | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 41.4605 ± 1.51119 (W 0.204373) | 53.337 ± 8.95321 (W 1.09189) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 172.993 ± 1.24838 (W 0.34197) | 196.092 ± 3.4724 (W 0.67626) | 🔵 colmat 1.13× faster than `lapack-mkl` |  | 41.8615 ± 0.770181 (W 1.86195) | 28.6357 ± 1.37408 (W 0.615613) | 🔴 colmat 1.46× slower than `lapack-mkl` | `!` between-start range over 5% | 42.8508 ± 0.134362 (W 1.53473) | 30.4189 ± 2.58947 (W 1.44209) | 🔴 colmat 1.41× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 49.9974 ± 1.25447 (W 1.85277) | 42.0392 ± 1.28335 (W 0.86928) | 🔴 colmat 1.19× slower than `lapack-mkl` |  | 74.9864 ± 0.370747 (W 0.45671) | 58.361 ± 1.26793 (W 1.75453) | 🔴 colmat 1.28× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 201.322 ± 0.0725838 (W 0.35811) | - | - | `*` one row has no measurement here | 67.4381 ± 1.15475 (W 0.913125) | - | - | `*` one row has no measurement here | 63.5643 ± 0.0760005 (W 0.363007) | - | - | `*` one row has no measurement here | 74.4989 ± 3.31205 (W 2.04137) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 96.347 ± 0.163209 (W 0.958103) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/2048x128/b1` | 1.21382 ± 0.00562928 (W 0.00721486) | 1.15925 ± 0.00586828 (W 0.00489756) | · |  | 1.08976 ± 0.0138551 (W 0.0182084) | 0.983191 ± 0.00568372 (W 0.00492014) | 🔴 colmat 1.11× slower than `lapack-mkl` |  | 1.30653 ± 0.00593192 (W 0.0039301) | 0.980636 ± 0.00671751 (W 0.00645873) | 🔴 colmat 1.33× slower than `lapack-mkl` |  | 1.60796 ± 0.00932886 (W 0.0178433) | 0.972846 ± 0.00573251 (W 0.00835878) | 🔴 colmat 1.65× slower than `lapack-mkl` |  | 2.33379 ± 0.130564 (W 0.0132462) | 0.977931 ± 0.00134704 (W 0.00739883) | 🔴 colmat 2.39× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.25099 ± 0.018925 (W 0.00953917) | - | - | `*` one row has no measurement here | 1.36741 ± 0.0250189 (W 0.0153236) | - | - | `*` one row has no measurement here | 1.63967 ± 0.00342523 (W 0.00980957) | - | - | `*` one row has no measurement here | 1.93868 ± 0.00177272 (W 0.00849444) | - | - | `*` one row has no measurement here | 2.71025 ± 0.0619291 (W 0.00695123) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/128x2048/b1` | 1.53684 ± 0.00458559 (W 0.00483166) | 6.32214 ± 0.00289843 (W 0.0432583) | 🔵 colmat 4.11× faster than `lapack-mkl` |  | 0.325213 ± 0.00253568 (W 0.0120214) | 0.446095 ± 0.00907572 (W 0.0120969) | 🔵 colmat 1.37× faster than `lapack-mkl` |  | 0.365533 ± 0.00711844 (W 0.00522926) | 0.640772 ± 0.0121926 (W 0.00680937) | 🔵 colmat 1.75× faster than `lapack-mkl` |  | 0.498098 ± 0.00717006 (W 0.00401967) | 0.928008 ± 0.0107268 (W 0.0102874) | 🔵 colmat 1.86× faster than `lapack-mkl` |  | 0.889305 ± 0.00152947 (W 0.00756737) | 1.4157 ± 0.0660911 (W 0.0187261) | 🔵 colmat 1.59× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.56333 ± 0.00489318 (W 0.00452837) | - | - | `*` one row has no measurement here | 0.542377 ± 0.00118228 (W 0.0112387) | - | - | `*` one row has no measurement here | 0.607349 ± 0.00282701 (W 0.00769224) | - | - | `*` one row has no measurement here | 0.839416 ± 4.94975e-05 (W 0.00356793) | - | - | `*` one row has no measurement here | 1.39411 ± 0.005234 (W 0.00424531) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1023/b1` | 19.8557 ± 0.0881345 (W 0.0321861) | 24.8984 ± 0.00253215 (W 0.108194) | 🔵 colmat 1.25× faster than `lapack-mkl` |  | 6.91187 ± 0.155481 (W 0.169384) | 4.63851 ± 0.131655 (W 0.0817551) | 🔴 colmat 1.49× slower than `lapack-mkl` |  | 8.85732 ± 0.177215 (W 0.304805) | 6.77366 ± 0.149772 (W 0.0975675) | 🔴 colmat 1.31× slower than `lapack-mkl` |  | 11.4324 ± 0.112858 (W 0.199515) | 11.0378 ± 0.221113 (W 0.134389) | · |  | 18.9984 ± 0.0218644 (W 0.027984) | 14.3238 ± 0.448342 (W 0.481897) | 🔴 colmat 1.33× slower than `lapack-mkl` |  |
| `lu/n1023/b1 [api-inclusive]` | 26.8568 ± 0.108815 (W 0.164914) | - | - | `*` one row has no measurement here | 15.2746 ± 0.403776 (W 0.285338) | - | - | `*` one row has no measurement here | 15.0747 ± 0.499452 (W 0.259347) | - | - | `*` one row has no measurement here | 16.4691 ± 0.090212 (W 0.0993112) | - | - | `*` one row has no measurement here | 20.8051 ± 0.128486 (W 0.088082) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.7507 ± 0.120808 (W 0.0900192) | 24.8343 ± 0.077373 (W 0.155734) | 🔵 colmat 1.20× faster than `lapack-mkl` |  | 7.34386 ± 0.0324421 (W 0.238938) | 4.67623 ± 0.0221091 (W 0.0816768) | 🔴 colmat 1.57× slower than `lapack-mkl` |  | 9.15489 ± 0.122339 (W 0.195414) | 6.89542 ± 0.126492 (W 0.067593) | 🔴 colmat 1.33× slower than `lapack-mkl` |  | 11.1241 ± 0.306563 (W 0.25835) | 11.1864 ± 0.075362 (W 0.114803) | · |  | 19.2682 ± 0.207684 (W 0.053428) | 14.6244 ± 0.578075 (W 0.256146) | 🔴 colmat 1.32× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 26.0737 ± 0.268708 (W 0.100266) | - | - | `*` one row has no measurement here | 13.9104 ± 0.327064 (W 0.519987) | - | - | `*` one row has no measurement here | 14.3383 ± 0.371942 (W 0.227185) | - | - | `*` one row has no measurement here | 14.1407 ± 0.221307 (W 0.11451) | - | - | `*` one row has no measurement here | 19.8421 ± 0.0453164 (W 0.0373913) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 156.018 ± 2.08302 (W 0.698613) | 116.583 ± 0.00517673 (W 0.342062) | 🔴 colmat 1.34× slower than `lapack-mkl` |  | 16.2368 ± 0.095412 (W 0.207794) | 14.3173 ± 0.00670054 (W 0.431337) | 🔴 colmat 1.13× slower than `lapack-mkl` |  | 15.3733 ± 3.41864 (W 0.403574) | 16.8394 ± 0.517756 (W 1.00289) | · | `!` between-start range over 5%; `p` position effect over 5% | 20.5361 ± 2.6366 (W 0.992405) | 35.3381 ± 0.522432 (W 2.52913) | 🔵 colmat 1.72× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 33.7082 ± 0.0680102 (W 0.0895256) | 40.2802 ± 1.10108 (W 5.29793) | 🔵 colmat 1.19× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) |  |
| `cholesky/n2048/b1 [api-inclusive]` | 138.333 ± 0.171246 (W 0.375685) | - | - | `*` one row has no measurement here | 28.8634 ± 0.249623 (W 1.70676) | - | - | `*` one row has no measurement here | 28.0425 ± 1.21531 (W 1.05794) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 32.9746 ± 0.603105 (W 1.25226) | - | - | `*` one row has no measurement here | 46.1629 ± 0.361629 (W 0.17749) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1023/b1` | 11.1021 ± 0.0215081 (W 0.0109586) | 14.0032 ± 0.0291491 (W 0.0817626) | 🔵 colmat 1.26× faster than `lapack-mkl` |  | 2.85715 ± 0.0616604 (W 0.128678) | 2.66241 ± 0.0973792 (W 0.0708861) | 🔴 colmat 1.07× slower than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5% | 3.79867 ± 0.0782739 (W 0.113761) | 4.42299 ± 0.0512879 (W 0.174382) | 🔵 colmat 1.16× faster than `lapack-mkl` |  | 4.7823 ± 0.00173948 (W 0.0795028) | 6.91551 ± 0.0266007 (W 0.405164) | 🔵 colmat 1.45× faster than `lapack-mkl` |  | 6.94344 ± 0.203272 (W 0.0267246) | 8.41291 ± 0.856412 (W 0.524833) | 🔵 colmat 1.21× faster than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 15.3794 ± 1.15554 (W 0.0771861) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 5.18708 ± 0.0941166 (W 0.0767056) | - | - | `*` one row has no measurement here | 6.66688 ± 0.946476 (W 0.59721) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 6.8265 ± 0.0844165 (W 0.0144855) | - | - | `*` one row has no measurement here | 8.92167 ± 0.226318 (W 0.0192832) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 11.7956 ± 0.0312718 (W 0.0908012) | 14.1207 ± 0.00290692 (W 0.0474397) | 🔵 colmat 1.20× faster than `lapack-mkl` |  | 2.90866 ± 0.0934908 (W 0.0536861) | 2.60767 ± 0.0911015 (W 0.18138) | 🔴 colmat 1.12× slower than `lapack-mkl` (marginal: spread 0.61 of the difference) |  | 3.48247 ± 0.000928431 (W 0.05235) | 4.79286 ± 0.155802 (W 0.35155) | 🔵 colmat 1.38× faster than `lapack-mkl` |  | 4.48863 ± 0.159679 (W 0.0237452) | 6.57587 ± 0.282004 (W 0.263344) | 🔵 colmat 1.47× faster than `lapack-mkl` | `!` between-start range over 5% | 6.376 ± 0.119721 (W 0.0628156) | 8.18757 ± 0.560852 (W 0.469002) | 🔵 colmat 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 10.5342 ± 0.0617488 (W 0.0459319) | - | - | `*` one row has no measurement here | 4.60735 ± 0.116067 (W 0.0899551) | - | - | `*` one row has no measurement here | 6.29399 ± 0.85825 (W 0.794391) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 6.03459 ± 0.0431696 (W 0.0333291) | - | - | `*` one row has no measurement here | 7.90455 ± 0.29379 (W 0.151649) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n2048/b1` | 162.905 ± 2.07193 (W 0.539038) | 186.582 ± 1.2649 (W 0.557153) | 🔵 colmat 1.15× faster than `lapack-mkl` |  | 40.3412 ± 0.0289539 (W 1.80898) | 32.1751 ± 2.67891 (W 1.01093) | 🔴 colmat 1.25× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 43.776 ± 2.47028 (W 1.80373) | 30.9098 ± 3.83525 (W 1.08435) | 🔴 colmat 1.42× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 48.1046 ± 3.31922 (W 1.56229) | 44.1133 ± 0.603877 (W 2.23755) | · | `!` between-start range over 5% | 70.6398 ± 0.542678 (W 0.350948) | 69.9857 ± 1.26323 (W 6.20767) | · |  |
| `solve/n2048/b1 [api-inclusive]` | 187.939 ± 0.827461 (W 0.473434) | - | - | `*` one row has no measurement here | 68.5899 ± 0.810708 (W 1.39512) | - | - | `*` one row has no measurement here | 64.845 ± 0.952193 (W 2.1474) | - | - | `*` one row has no measurement here | 74.2593 ± 2.3381 (W 3.2664) | - | - | `*` one row has no measurement here | 94.6044 ± 2.03203 (W 0.870251) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1023/b1` | 19.5199 ± 0.000650538 (W 0.0378036) | 24.6289 ± 0.157054 (W 0.094884) | 🔵 colmat 1.26× faster than `lapack-mkl` |  | 6.59882 ± 0.165783 (W 0.0976967) | 4.99921 ± 0.0175129 (W 0.0679819) | 🔴 colmat 1.32× slower than `lapack-mkl` |  | 7.9204 ± 0.116002 (W 0.218125) | 7.17842 ± 0.0922548 (W 0.174395) | 🔴 colmat 1.10× slower than `lapack-mkl` |  | 10.0505 ± 0.0010543 (W 0.100477) | 11.5867 ± 0.134741 (W 0.10055) | 🔵 colmat 1.15× faster than `lapack-mkl` |  | 17.987 ± 0.892432 (W 0.249766) | 15.5613 ± 0.0210131 (W 0.26028) | 🔴 colmat 1.16× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 26.544 ± 0.194882 (W 0.128794) | - | - | `*` one row has no measurement here | 15.3312 ± 0.275442 (W 0.228228) | - | - | `*` one row has no measurement here | 14.6618 ± 0.610295 (W 0.147685) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 16.6866 ± 0.216939 (W 0.159192) | - | - | `*` one row has no measurement here | 22.3363 ± 0.148881 (W 1.38062) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.5057 ± 0.127345 (W 0.0753397) | 24.7149 ± 0.0336102 (W 0.0675479) | 🔵 colmat 1.21× faster than `lapack-mkl` |  | 6.65561 ± 0.0948188 (W 0.113513) | 5.08731 ± 0.070384 (W 0.111641) | 🔴 colmat 1.31× slower than `lapack-mkl` |  | 8.40061 ± 0.0318007 (W 0.131237) | 7.19287 ± 0.103745 (W 0.118087) | 🔴 colmat 1.17× slower than `lapack-mkl` |  | 10.2526 ± 0.206136 (W 0.0923893) | 11.5157 ± 0.308225 (W 0.0845605) | 🔵 colmat 1.12× faster than `lapack-mkl` |  | 17.4582 ± 0.157607 (W 0.0581693) | 14.2176 ± 0.0316982 (W 0.196445) | 🔴 colmat 1.23× slower than `lapack-mkl` |  |
| `solve/n1025/b1 [api-inclusive]` | 26.4067 ± 0.0567418 (W 0.138984) | - | - | `*` one row has no measurement here | 14.3132 ± 0.428646 (W 0.279818) | - | - | `*` one row has no measurement here | 14.5137 ± 0.0948131 (W 0.193521) | - | - | `*` one row has no measurement here | 16.5123 ± 0.213382 (W 0.109872) | - | - | `*` one row has no measurement here | 21.584 ± 0.121714 (W 0.322984) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n2048/b1` | 1.92595 ± 0.0746273 (W 0.01034) | 1.71843 ± 0.0485556 (W 0.0207788) | 🔴 colmat 1.12× slower than `lapack-mkl` | `!` between-start range over 5% | 0.286519 ± 0.00714249 (W 0.0110968) | 1.71686 ± 0.04524 (W 0.00741917) | 🔵 colmat 5.99× faster than `lapack-mkl` |  | 0.372412 ± 0.0543221 (W 0.00797874) | 1.24316 ± 0.21962 (W 0.0366232) | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% | 0.444752 ± 0.000502753 (W 0.0232793) | 1.41491 ± 0.0588801 (W 0.0196116) | 🔵 colmat 3.18× faster than `lapack-mkl` | `!` between-start range over 5% | 0.683037 ± 0.0334667 (W 0.0199818) | 1.48604 ± 0.112726 (W 0.00785222) | 🔵 colmat 2.18× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1023/b1` | 0.121665 ± 0.000289914 (W 0.00119266) | 0.102303 ± 0.000339411 (W 0.00233486) | 🔴 colmat 1.19× slower than `lapack-mkl` |  | 0.0996525 ± 0.00267074 (W 0.00206486) | 0.103701 ± 0.000601748 (W 0.000605417) | · |  | 0.118944 ± 0.00453397 (W 0.00682926) | 0.103554 ± 0.000495682 (W 0.000630712) | 🔴 colmat 1.15× slower than `lapack-mkl` | `!` between-start range over 5% | 0.170532 ± 0.00450568 (W 0.0135742) | 0.104372 ± 0.000432042 (W 0.00155686) | 🔴 colmat 1.63× slower than `lapack-mkl` |  | 0.195538 ± 0.0428606 (W 0.0125983) | 0.104122 ± 0.000502753 (W 0.0016422) | 🔴 colmat 1.88× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.128803 ± 0.00469095 (W 0.00235049) | 0.107618 ± 0.000178191 (W 0.00172505) | 🔴 colmat 1.20× slower than `lapack-mkl` | `!` between-start range over 5% | 0.0973735 ± 0.000140714 (W 0.00232394) | 0.106264 ± 0.000672459 (W 0.000994474) | 🔵 colmat 1.09× faster than `lapack-mkl` |  | 0.119991 ± 0.00865074 (W 0.00413467) | 0.10618 ± 1.41421e-05 (W 0.000631268) | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.89 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.159656 ± 0.00468246 (W 0.0109636) | 0.104903 ± 0.000772161 (W 0.000259502) | 🔴 colmat 1.52× slower than `lapack-mkl` |  | 0.198138 ± 0.0134393 (W 0.0101273) | 0.105158 ± 0.00119077 (W 0.000611379) | 🔴 colmat 1.88× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n2048/b1` | 3116.72 ± 239.405 (W 12.6091) | 6745.65 ± 4.53315 (W 26.0026) | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 204.365 ± 37.0289 (W 40.2535) | 6468.13 ± 451.904 (W 58.9925) | 🔵 colmat 31.65× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 109.077 ± 3.19393 (W 5.04786) | 5230.18 ± 371.446 (W 4.58538) | 🔵 colmat 47.95× faster than `lapack-mkl` | `!` between-start range over 5% | 95.914 ± 0.72705 (W 1.82011) | 6175.56 ± 238.105 (W 8.79431) | 🔵 colmat 64.39× faster than `lapack-mkl` | `!` between-start range over 5% | 182.246 ± 7.97388 (W 1.08676) | 6737.74 ± 101.513 (W 18.7382) | 🔵 colmat 36.97× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3171.18 ± 81.5728 (W 23.8565) | - | - | `*` one row has no measurement here | 190.01 ± 20.0179 (W 22.3228) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 141.941 ± 1.86261 (W 27.899) | - | - | `*` one row has no measurement here | 118.958 ± 2.50624 (W 3.24125) | - | - | `*` one row has no measurement here | 195.646 ± 3.55582 (W 2.76027) | - | - | `*` one row has no measurement here |

### full_piv_lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1023/b1` | 106.256 ± 0.349155 (W 0.0973138) | 305.311 ± 0.841815 (W 0.17081) | 🔵 colmat 2.87× faster than `lapack-mkl` |  | 19.7718 ± 0.45007 (W 0.0743898) | 306.008 ± 0.427303 (W 0.102899) | 🔵 colmat 15.48× faster than `lapack-mkl` |  | 21.9996 ± 0.188293 (W 0.0674196) | 305.655 ± 0.431483 (W 0.193551) | 🔵 colmat 13.89× faster than `lapack-mkl` |  | 33.6102 ± 1.86538 (W 0.0801524) | 305.714 ± 0.776028 (W 0.46334) | 🔵 colmat 9.10× faster than `lapack-mkl` | `!` between-start range over 5% | 61.2541 ± 0.346108 (W 1.17883) | 305.046 ± 0.027399 (W 0.662588) | 🔵 colmat 4.98× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 103.046 ± 0.0223417 (W 0.433572) | - | - | `*` one row has no measurement here | 24.933 ± 0.0457823 (W 0.225454) | - | - | `*` one row has no measurement here | 26.885 ± 0.233629 (W 0.0821446) | - | - | `*` one row has no measurement here | 37.9443 ± 0.43566 (W 0.0891594) | - | - | `*` one row has no measurement here | 60.1762 ± 0.380449 (W 0.579504) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 108.462 ± 0.309859 (W 0.0794782) | 307.125 ± 0.218509 (W 0.14807) | 🔵 colmat 2.83× faster than `lapack-mkl` |  | 17.6479 ± 0.103677 (W 0.105947) | 307.394 ± 0.332878 (W 0.0960933) | 🔵 colmat 17.42× faster than `lapack-mkl` |  | 18.9443 ± 0.0211863 (W 0.0692064) | 308.048 ± 1.21184 (W 0.0905739) | 🔵 colmat 16.26× faster than `lapack-mkl` |  | 29.2862 ± 0.328905 (W 0.0667092) | 307.425 ± 0.060826 (W 0.40647) | 🔵 colmat 10.50× faster than `lapack-mkl` |  | 52.0926 ± 0.451774 (W 0.580335) | 306.808 ± 0.221542 (W 0.524948) | 🔵 colmat 5.89× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 105.139 ± 0.257562 (W 0.506648) | - | - | `*` one row has no measurement here | 22.58 ± 0.0110881 (W 0.228547) | - | - | `*` one row has no measurement here | 24.5922 ± 0.309173 (W 0.152832) | - | - | `*` one row has no measurement here | 33.4831 ± 1.94275 (W 0.129105) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 54.575 ± 1.48388 (W 0.820491) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n2048/b1` | 2667.18 ± 8.42176 (W 6.1195) | 3030.27 ± 30.4272 (W 10.2625) | 🔵 colmat 1.14× faster than `lapack-mkl` |  | 257.513 ± 1.60666 (W 2.69775) | 558.121 ± 0.940281 (W 7.0624) | 🔵 colmat 2.17× faster than `lapack-mkl` |  | 256.707 ± 2.28323 (W 2.51156) | 674.595 ± 3.4071 (W 30.8259) | 🔵 colmat 2.63× faster than `lapack-mkl` |  | 405.86 ± 1.352 (W 8.37107) | 933.478 ± 114.069 (W 36.8857) | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 781.493 ± 8.6504 (W 3.52455) | 1942.88 ± 165.68 (W 129.599) | 🔵 colmat 2.49× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 2695.25 ± 16.8841 (W 4.17818) | - | - | `*` one row has no measurement here | 274.904 ± 0.457154 (W 1.81536) | - | - | `*` one row has no measurement here | 269.915 ± 4.88834 (W 2.24111) | - | - | `*` one row has no measurement here | 463.224 ± 18.5221 (W 46.1296) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1603.05 ± 16.9398 (W 397.501) | - | - | `*` one row has no measurement here |

### eigh, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1023/b1` | 249.521 ± 0.549182 (W 0.347866) | 246.326 ± 0.215632 (W 0.75964) | · |  | 60.6471 ± 0.0912514 (W 0.519315) | 91.9916 ± 4.35954 (W 3.51526) | 🔵 colmat 1.52× faster than `lapack-mkl` | `!` between-start range over 5% | 64.3572 ± 0.0258476 (W 2.49233) | 101.529 ± 0.162907 (W 2.58114) | 🔵 colmat 1.58× faster than `lapack-mkl` |  | 92.7827 ± 0.569214 (W 0.764514) | 200.996 ± 9.80043 (W 11.6577) | 🔵 colmat 2.17× faster than `lapack-mkl` | `!` between-start range over 5% | 169.651 ± 2.19142 (W 0.800358) | 331.078 ± 84.6512 (W 20.7953) | 🔵 colmat 1.95× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 255.6 ± 1.25926 (W 1.33966) | - | - | `*` one row has no measurement here | 63.8432 ± 0.0629735 (W 2.15522) | - | - | `*` one row has no measurement here | 68.3911 ± 3.54943 (W 2.86395) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 105.815 ± 0.954234 (W 6.36869) | - | - | `*` one row has no measurement here | 187.565 ± 1.68155 (W 3.88788) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 249.525 ± 0.38942 (W 0.424072) | 245.501 ± 0.228225 (W 0.76258) | · |  | 59.7777 ± 0.691669 (W 0.65342) | 97.1545 ± 2.39301 (W 5.29006) | 🔵 colmat 1.63× faster than `lapack-mkl` |  | 64.6988 ± 0.0487387 (W 1.81866) | 107.406 ± 2.93899 (W 8.77777) | 🔵 colmat 1.66× faster than `lapack-mkl` |  | 95.8406 ± 0.29075 (W 1.02368) | 219.25 ± 10.2675 (W 15.7773) | 🔵 colmat 2.29× faster than `lapack-mkl` | `!` between-start range over 5% | 172.097 ± 0.298916 (W 1.29697) | 444.651 ± 50.2196 (W 27.6253) | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 256.333 ± 0.288254 (W 1.1746) | - | - | `*` one row has no measurement here | 63.0972 ± 0.935802 (W 1.76768) | - | - | `*` one row has no measurement here | 70.4064 ± 1.55688 (W 2.91584) | - | - | `*` one row has no measurement here | 103.267 ± 7.49018 (W 6.43558) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 191.34 ± 0.227453 (W 4.72899) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 389.629 ± 3.39494 (W 1.22611) | 623.348 ± 0.200606 (W 1.38106) | 🔵 colmat 1.60× faster than `lapack-mkl` |  | 36.8706 ± 0.454453 (W 0.58076) | 54.4458 ± 0.481111 (W 1.16194) | 🔵 colmat 1.48× faster than `lapack-mkl` |  | 38.9568 ± 0.456312 (W 0.661595) | 55.4577 ± 3.08193 (W 0.81874) | 🔵 colmat 1.42× faster than `lapack-mkl` | `!` between-start range over 5% | 64.0402 ± 3.03188 (W 1.90374) | 74.7256 ± 6.41564 (W 4.97808) | 🔵 colmat 1.17× faster than `lapack-mkl` (marginal: spread 0.88 of the difference) | `!` between-start range over 5% | 97.3158 ± 7.02841 (W 6.05937) | 95.2115 ± 0.419567 (W 2.17758) | · | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/2048x128/b1` | 3.06818 ± 0.00715592 (W 0.0165265) | 3.45493 ± 0.168425 (W 0.023339) | 🔵 colmat 1.13× faster than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% | 2.57219 ± 0.513051 (W 0.0586463) | 1.87846 ± 0.117044 (W 0.0487295) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.66725 ± 0.107251 (W 0.0202348) | 2.88455 ± 0.0237036 (W 0.0296031) | 🔵 colmat 1.08× faster than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5% | 3.04404 ± 0.0139802 (W 0.0154623) | 2.72731 ± 0.0146173 (W 0.0325807) | 🔴 colmat 1.12× slower than `lapack-mkl` |  | 5.23158 ± 0.430628 (W 0.0676043) | 3.10192 ± 0.0377496 (W 0.0272769) | 🔴 colmat 1.69× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/128x2048/b1` | 3.11934 ± 0.00979343 (W 0.00332902) | 7.38207 ± 0.112767 (W 0.0655646) | 🔵 colmat 2.37× faster than `lapack-mkl` |  | 0.607474 ± 0.0210272 (W 0.0133264) | 2.06088 ± 0.00122895 (W 0.0124614) | 🔵 colmat 3.39× faster than `lapack-mkl` |  | 0.60235 ± 0.0125596 (W 0.0154192) | 1.98593 ± 0.0339638 (W 0.0739771) | 🔵 colmat 3.30× faster than `lapack-mkl` |  | 0.666415 ± 0.00597929 (W 0.00439937) | 2.62411 ± 0.0297388 (W 0.0351734) | 🔵 colmat 3.94× faster than `lapack-mkl` |  | 1.01667 ± 0.0220971 (W 0.00482257) | 4.32411 ± 0.00707319 (W 1.82353) | 🔵 colmat 4.25× faster than `lapack-mkl` |  |

### qr_factor, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1023/b1` | 37.8239 ± 0.216001 (W 0.0555394) | 47.6304 ± 0.0845565 (W 0.062589) | 🔵 colmat 1.26× faster than `lapack-mkl` |  | 9.51395 ± 0.0469392 (W 0.463119) | 12.8493 ± 0.171733 (W 0.2351) | 🔵 colmat 1.35× faster than `lapack-mkl` |  | 11.8025 ± 0.310802 (W 0.626801) | 14.6353 ± 0.492902 (W 0.413413) | 🔵 colmat 1.24× faster than `lapack-mkl` |  | 17.3281 ± 0.0578823 (W 0.910822) | 21.3386 ± 3.48023 (W 0.932495) | · | `!` between-start range over 5%; `p` position effect over 5% | 23.5325 ± 0.334546 (W 0.194576) | 27.654 ± 3.62324 (W 1.87452) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 40.3141 ± 0.153823 (W 0.0967562) | 46.7121 ± 0.125107 (W 0.0498664) | 🔵 colmat 1.16× faster than `lapack-mkl` |  | 10.3285 ± 0.139354 (W 0.439803) | 12.7729 ± 0.0878198 (W 0.244709) | 🔵 colmat 1.24× faster than `lapack-mkl` |  | 12.0786 ± 0.969865 (W 0.597814) | 15.0337 ± 0.222651 (W 0.516487) | 🔵 colmat 1.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 17.0475 ± 0.0355484 (W 1.02203) | 19.0138 ± 0.697131 (W 0.774311) | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5% | 25.9012 ± 0.541717 (W 2.44238) | 32.8339 ± 1.42645 (W 2.59493) | 🔵 colmat 1.27× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n2048/b1` | 998.277 ± 18.4643 (W 2.87883) | 1556.72 ± 4.13726 (W 3.05172) | 🔵 colmat 1.56× faster than `lapack-mkl` |  | 76.6405 ± 0.103051 (W 1.55364) | 130.075 ± 1.75669 (W 1.52399) | 🔵 colmat 1.70× faster than `lapack-mkl` |  | 72.6401 ± 5.44803 (W 1.37906) | 94.3367 ± 0.103259 (W 2.14078) | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 90.4309 ± 7.21049 (W 2.38526) | 106.613 ± 4.36924 (W 1.30685) | 🔵 colmat 1.18× faster than `lapack-mkl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 109.157 ± 0.606077 (W 1.7429) | 128.864 ± 4.55706 (W 2.25398) | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 1002.53 ± 14.5484 (W 9.79721) | - | - | `*` one row has no measurement here | 107.598 ± 1.15558 (W 1.30486) | - | - | `*` one row has no measurement here | 99.2979 ± 5.41268 (W 4.50895) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 124.969 ± 1.61951 (W 5.01372) | - | - | `*` one row has no measurement here | 139.885 ± 1.59575 (W 3.94259) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/2048x128/b1` | 6.29066 ± 0.00781565 (W 0.0228485) | 8.74327 ± 0.0108201 (W 0.0689503) | 🔵 colmat 1.39× faster than `lapack-mkl` |  | 2.82145 ± 0.0789428 (W 0.0903189) | 2.97197 ± 0.0077704 (W 0.0635352) | 🔵 colmat 1.05× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) |  | 3.18051 ± 0.00687873 (W 0.0192622) | 3.88842 ± 0.0442048 (W 0.0598331) | 🔵 colmat 1.22× faster than `lapack-mkl` |  | 3.94893 ± 0.164978 (W 0.0395729) | 4.23223 ± 0.0634862 (W 0.110999) | 🔵 colmat 1.07× faster than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5% | 7.64256 ± 0.0622155 (W 0.136423) | 7.62307 ± 0.00142341 (W 0.115358) | · |  |
| `qr/2048x128/b1 [api-inclusive]` | 8.31661 ± 0.037891 (W 0.187803) | - | - | `*` one row has no measurement here | 4.71067 ± 0.102083 (W 0.0452995) | - | - | `*` one row has no measurement here | 4.77776 ± 0.13968 (W 0.0305733) | - | - | `*` one row has no measurement here | 5.50024 ± 0.132962 (W 0.028031) | - | - | `*` one row has no measurement here | 9.31528 ± 0.0965696 (W 0.0249584) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/128x2048/b1` | 3.3081 ± 0.00333472 (W 0.00477828) | 7.7223 ± 0.0637428 (W 0.0356924) | 🔵 colmat 2.33× faster than `lapack-mkl` |  | 0.642946 ± 0.00996738 (W 0.0137601) | 2.24905 ± 0.00383605 (W 0.00980328) | 🔵 colmat 3.50× faster than `lapack-mkl` |  | 0.662463 ± 0.0021595 (W 0.0154703) | 2.22245 ± 0.00461741 (W 0.0260088) | 🔵 colmat 3.35× faster than `lapack-mkl` |  | 0.733402 ± 0.00957776 (W 0.0049923) | 2.6059 ± 0.0065372 (W 0.0265617) | 🔵 colmat 3.55× faster than `lapack-mkl` |  | 1.12202 ± 0.00997586 (W 0.00607869) | 4.45621 ± 0.0493532 (W 0.0846478) | 🔵 colmat 3.97× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 3.33694 ± 0.00779515 (W 0.00521368) | - | - | `*` one row has no measurement here | 1.00162 ± 0.0692229 (W 0.0214053) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.06197 ± 0.0182921 (W 0.0112782) | - | - | `*` one row has no measurement here | 1.30941 ± 0.00110521 (W 0.00670967) | - | - | `*` one row has no measurement here | 1.93047 ± 0.0971925 (W 0.0080994) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### qr, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1023/b1` | 92.9827 ± 0.570332 (W 0.098655) | 126.676 ± 0.401347 (W 0.26288) | 🔵 colmat 1.36× faster than `lapack-mkl` |  | 16.7329 ± 0.513418 (W 0.972395) | 21.8384 ± 0.409358 (W 0.230495) | 🔵 colmat 1.31× faster than `lapack-mkl` |  | 17.9011 ± 1.74651 (W 1.22308) | 20.8966 ± 0.0230651 (W 0.563861) | 🔵 colmat 1.17× faster than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 23.0563 ± 1.53586 (W 1.19734) | 25.8188 ± 0.837881 (W 0.640886) | 🔵 colmat 1.12× faster than `lapack-mkl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5% | 26.1807 ± 0.202912 (W 0.657447) | 30.3823 ± 0.503172 (W 3.17254) | 🔵 colmat 1.16× faster than `lapack-mkl` (marginal: spread 0.76 of the difference) |  |
| `qr/n1023/b1 [api-inclusive]` | 98.6621 ± 1.24555 (W 0.497377) | - | - | `*` one row has no measurement here | 25.1715 ± 0.145509 (W 0.205168) | - | - | `*` one row has no measurement here | 23.8089 ± 0.125244 (W 0.244762) | - | - | `*` one row has no measurement here | 27.3992 ± 0.0637181 (W 0.254124) | - | - | `*` one row has no measurement here | 35.1217 ± 0.0102707 (W 0.539575) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 99.0129 ± 0.308077 (W 0.11501) | 126.936 ± 1.32851 (W 0.166317) | 🔵 colmat 1.28× faster than `lapack-mkl` |  | 17.8118 ± 0.236227 (W 1.6281) | 22.5855 ± 0.429381 (W 0.284891) | 🔵 colmat 1.27× faster than `lapack-mkl` |  | 17.348 ± 0.123568 (W 0.826527) | 22.4078 ± 0.607153 (W 0.343365) | 🔵 colmat 1.29× faster than `lapack-mkl` |  | 22.0997 ± 3.70315 (W 0.982936) | 26.4846 ± 0.878314 (W 0.575685) | · | `!` between-start range over 5%; `p` position effect over 5% | 23.0788 ± 0.562545 (W 0.525141) | 30.0755 ± 0.441583 (W 5.42394) | 🔵 colmat 1.30× faster than `lapack-mkl` (marginal: spread 0.78 of the difference) |  |
| `qr/n1025/b1 [api-inclusive]` | 104.374 ± 0.789841 (W 0.51496) | - | - | `*` one row has no measurement here | 25.6654 ± 0.179247 (W 0.254668) | - | - | `*` one row has no measurement here | 23.1057 ± 0.0105606 (W 0.348801) | - | - | `*` one row has no measurement here | 27.3266 ± 0.249752 (W 0.227709) | - | - | `*` one row has no measurement here | 29.7728 ± 0.164007 (W 0.496663) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n2048/b1` | 4973.58 ± 96.6667 (W 12.0946) | 5998.76 ± 354.106 (W 24.0272) | 🔵 colmat 1.21× faster than `lapack-mkl` | `!` between-start range over 5% | 368.759 ± 0.639074 (W 12.0914) | 1007.65 ± 29.0056 (W 4.02476) | 🔵 colmat 2.73× faster than `lapack-mkl` |  | 583.213 ± 26.1179 (W 115.51) | 837.478 ± 36.3369 (W 21.9277) | 🔵 colmat 1.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 791.535 ± 64.1381 (W 107.302) | 847.428 ± 1.54338 (W 84.9386) | · | `!` between-start range over 5%; `p` position effect over 5% | 1284.03 ± 141.384 (W 114.799) | 1261.66 ± 34.4364 (W 19.392) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 5047.63 ± 48.13 (W 10.976) | - | - | `*` one row has no measurement here | 423.515 ± 1.48247 (W 35.099) | - | - | `*` one row has no measurement here | 615.083 ± 29.9934 (W 106.195) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1034.77 ± 130.123 (W 146.107) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1922.46 ± 149.474 (W 461.814) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/2048x128/b1` | 4.04006 ± 0.0108194 (W 0.0135092) | 5.83186 ± 0.0533052 (W 0.0921337) | 🔵 colmat 1.44× faster than `lapack-mkl` |  | 4.50199 ± 0.205471 (W 0.0713977) | 4.30315 ± 0.0567517 (W 0.0482702) | · | `!` between-start range over 5% | 4.4072 ± 0.0615041 (W 0.0422476) | 5.311 ± 0.0619362 (W 0.0477393) | 🔵 colmat 1.21× faster than `lapack-mkl` |  | 4.93503 ± 0.0287792 (W 0.0353421) | 5.51042 ± 0.0312725 (W 0.0473426) | 🔵 colmat 1.12× faster than `lapack-mkl` |  | 6.98829 ± 0.0540873 (W 0.110978) | 6.40316 ± 0.437745 (W 0.0440995) | · | `!` between-start range over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.00592 ± 0.00614759 (W 0.0259668) | - | - | `*` one row has no measurement here | 4.5464 ± 0.242791 (W 0.097783) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.43336 ± 0.0298364 (W 0.0513468) | - | - | `*` one row has no measurement here | 4.98933 ± 0.00914784 (W 0.0139444) | - | - | `*` one row has no measurement here | 7.12155 ± 0.0745213 (W 0.132458) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/128x2048/b1` | 4.41844 ± 0.00179888 (W 0.0576893) | 18.8755 ± 0.0323735 (W 0.0932782) | 🔵 colmat 4.27× faster than `lapack-mkl` |  | 4.1548 ± 0.215297 (W 0.0466716) | 12.926 ± 0.049559 (W 0.0223326) | 🔵 colmat 3.11× faster than `lapack-mkl` | `!` between-start range over 5% | 4.75872 ± 0.112668 (W 0.0268788) | 13.8011 ± 0.00353341 (W 0.0457745) | 🔵 colmat 2.90× faster than `lapack-mkl` |  | 4.93249 ± 0.0204425 (W 0.0240349) | 15.2653 ± 0.0267555 (W 0.0404109) | 🔵 colmat 3.09× faster than `lapack-mkl` |  | 7.08763 ± 0.170396 (W 0.230092) | 21.3691 ± 2.07494 (W 0.275455) | 🔵 colmat 3.01× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.43387 ± 0.0451976 (W 0.0273458) | - | - | `*` one row has no measurement here | 4.33126 ± 0.0761589 (W 0.0648836) | - | - | `*` one row has no measurement here | 4.93072 ± 0.121834 (W 0.0431978) | - | - | `*` one row has no measurement here | 5.00361 ± 0.00530259 (W 0.00805763) | - | - | `*` one row has no measurement here | 7.1851 ± 0.266518 (W 0.230943) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1023/b1` | 189.669 ± 0.273573 (W 0.439059) | 203.663 ± 0.901254 (W 0.283637) | 🔵 colmat 1.07× faster than `lapack-mkl` |  | 76.7565 ± 0.0297204 (W 0.20205) | 95.244 ± 0.755585 (W 0.622) | 🔵 colmat 1.24× faster than `lapack-mkl` |  | 95.555 ± 1.98287 (W 0.454979) | 103.818 ± 3.00426 (W 1.99463) | 🔵 colmat 1.09× faster than `lapack-mkl` (marginal: spread 0.60 of the difference) |  | 157.369 ± 0.0920434 (W 5.59908) | 136.267 ± 1.63301 (W 0.908486) | 🔴 colmat 1.15× slower than `lapack-mkl` |  | 216.906 ± 5.81352 (W 3.93778) | 194.422 ± 2.49067 (W 15.4538) | 🔴 colmat 1.12× slower than `lapack-mkl` (marginal: spread 0.69 of the difference) |  |
| `svd_values/n1023/b1 [api-inclusive]` | 191.51 ± 2.90306 (W 0.239422) | - | - | `*` one row has no measurement here | 80.9718 ± 1.23563 (W 2.9658) | - | - | `*` one row has no measurement here | 98.767 ± 1.16031 (W 3.67504) | - | - | `*` one row has no measurement here | 149.197 ± 11.5221 (W 18.8523) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 202.936 ± 3.93378 (W 23.3781) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 180.98 ± 0.134381 (W 0.290019) | 206.315 ± 0.898142 (W 0.19705) | 🔵 colmat 1.14× faster than `lapack-mkl` |  | 75.4779 ± 0.441073 (W 0.388288) | 98.6841 ± 0.301153 (W 0.556208) | 🔵 colmat 1.31× faster than `lapack-mkl` |  | 96.9063 ± 1.22811 (W 2.11134) | 108.652 ± 5.04689 (W 0.703658) | 🔵 colmat 1.12× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% | 158.989 ± 9.93337 (W 13.507) | 146.245 ± 3.59269 (W 2.64969) | · | `!` between-start range over 5% | 226.564 ± 7.82993 (W 15.9464) | 201.261 ± 0.66344 (W 16.7234) | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) |  |
| `svd_values/n1025/b1 [api-inclusive]` | 181.062 ± 0.436027 (W 0.238963) | - | - | `*` one row has no measurement here | 79.2902 ± 1.62556 (W 3.10274) | - | - | `*` one row has no measurement here | 97.3439 ± 0.655426 (W 4.13052) | - | - | `*` one row has no measurement here | 146.351 ± 9.01866 (W 7.66158) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 212.46 ± 6.2792 (W 9.04382) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n2048/b1` | 7098.19 ± 146.586 (W 6.40829) | 9316.52 ± 19.5839 (W 21.7975) | 🔵 colmat 1.31× faster than `lapack-mkl` |  | 702.897 ± 0.105449 (W 17.9167) | 1997.03 ± 111.807 (W 2.43747) | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5% | 1025.4 ± 41.1141 (W 126.241) | 1737.81 ± 19.1354 (W 19.4283) | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5% | 1173.6 ± 33.589 (W 103.115) | 1973.9 ± 73.5816 (W 66.9666) | 🔵 colmat 1.68× faster than `lapack-mkl` | `!` between-start range over 5% | 1518.69 ± 98.2795 (W 183.117) | 2386.12 ± 76.3075 (W 90.0478) | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 6592.78 ± 387.456 (W 379.2) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 752.609 ± 29.7192 (W 40.3025) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 885.094 ± 144.599 (W 53.2722) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1265.54 ± 77.9598 (W 149.276) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2351.87 ± 80.8807 (W 307.114) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/2048x128/b1` | 9.44028 ± 0.0169324 (W 0.186645) | 14.792 ± 0.878101 (W 0.141464) | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5% | 6.18552 ± 0.0573131 (W 0.0367244) | 9.89395 ± 0.0533455 (W 0.0917898) | 🔵 colmat 1.60× faster than `lapack-mkl` |  | 6.56779 ± 0.136368 (W 0.0231306) | 11.0806 ± 0.00170978 (W 0.166) | 🔵 colmat 1.69× faster than `lapack-mkl` |  | 7.46701 ± 0.0537564 (W 0.0267115) | 12.5127 ± 0.00521703 (W 0.135681) | 🔵 colmat 1.68× faster than `lapack-mkl` |  | 11.4285 ± 0.018843 (W 0.0141619) | 16.5393 ± 0.241217 (W 0.153251) | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 9.16787 ± 0.097469 (W 0.182655) | - | - | `*` one row has no measurement here | 6.37926 ± 0.0932448 (W 0.102209) | - | - | `*` one row has no measurement here | 6.91329 ± 0.149544 (W 0.0364481) | - | - | `*` one row has no measurement here | 7.8095 ± 0.00363382 (W 0.0481895) | - | - | `*` one row has no measurement here | 11.945 ± 0.0032435 (W 0.198827) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/128x2048/b1` | 9.29825 ± 0.101441 (W 0.0697842) | 25.9158 ± 0.00158604 (W 0.108753) | 🔵 colmat 2.79× faster than `lapack-mkl` |  | 6.09973 ± 0.0722805 (W 0.0650195) | 18.6032 ± 0.0930708 (W 0.0416142) | 🔵 colmat 3.05× faster than `lapack-mkl` |  | 6.50059 ± 0.0380388 (W 0.0203695) | 21.5023 ± 0.0240013 (W 0.074402) | 🔵 colmat 3.31× faster than `lapack-mkl` |  | 7.44888 ± 0.0732485 (W 0.0206418) | 25.664 ± 0.0901017 (W 0.178209) | 🔵 colmat 3.45× faster than `lapack-mkl` |  | 12.0276 ± 0.803125 (W 0.0212207) | 42.3567 ± 4.39084 (W 1.35773) | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.33966 ± 0.058885 (W 0.0429923) | - | - | `*` one row has no measurement here | 6.46814 ± 0.196697 (W 0.0857541) | - | - | `*` one row has no measurement here | 6.75127 ± 0.00595313 (W 0.0379507) | - | - | `*` one row has no measurement here | 7.82979 ± 0.0832731 (W 0.0159798) | - | - | `*` one row has no measurement here | 12.6205 ± 0.941781 (W 0.123883) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_thin, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1023/b1` | 442.11 ± 1.0432 (W 0.762904) | 480.55 ± 0.798032 (W 1.36421) | 🔵 colmat 1.09× faster than `lapack-mkl` |  | 145.961 ± 1.06955 (W 0.812222) | 204.234 ± 0.961583 (W 1.98306) | 🔵 colmat 1.40× faster than `lapack-mkl` |  | 167.885 ± 1.26475 (W 2.2785) | 204.695 ± 6.12265 (W 3.77241) | 🔵 colmat 1.22× faster than `lapack-mkl` |  | 222.528 ± 0.892786 (W 2.43149) | 256.274 ± 6.9074 (W 7.91106) | 🔵 colmat 1.15× faster than `lapack-mkl` |  | 307.466 ± 0.196536 (W 3.59022) | 354.359 ± 25.5885 (W 10.0392) | 🔵 colmat 1.15× faster than `lapack-mkl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 456.442 ± 0.0629318 (W 1.31608) | - | - | `*` one row has no measurement here | 157.511 ± 0.288738 (W 1.49096) | - | - | `*` one row has no measurement here | 169.184 ± 1.83307 (W 1.65857) | - | - | `*` one row has no measurement here | 215.411 ± 2.42483 (W 2.81477) | - | - | `*` one row has no measurement here | 316.513 ± 3.24453 (W 7.81946) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 438.609 ± 0.972775 (W 0.551826) | 481.154 ± 1.12516 (W 1.23729) | 🔵 colmat 1.10× faster than `lapack-mkl` |  | 147.43 ± 0.306379 (W 0.884389) | 207.83 ± 1.13327 (W 1.68693) | 🔵 colmat 1.41× faster than `lapack-mkl` |  | 171.952 ± 2.54655 (W 1.93449) | 205.82 ± 0.371046 (W 4.50004) | 🔵 colmat 1.20× faster than `lapack-mkl` |  | 224.132 ± 4.89973 (W 3.88812) | 266.358 ± 3.57127 (W 11.8352) | 🔵 colmat 1.19× faster than `lapack-mkl` |  | 316.519 ± 0.133467 (W 4.48917) | 349.326 ± 1.92972 (W 7.56182) | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 452.402 ± 0.397769 (W 1.06844) | - | - | `*` one row has no measurement here | 161.169 ± 0.62625 (W 1.09598) | - | - | `*` one row has no measurement here | 173.533 ± 1.21729 (W 1.50309) | - | - | `*` one row has no measurement here | 221.046 ± 1.41786 (W 5.51133) | - | - | `*` one row has no measurement here | 327.124 ± 5.23447 (W 12.9277) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 963.264 ± 4.05466 (W 2.79329) | 1439.56 ± 1.8318 (W 2.56274) | 🔵 colmat 1.49× faster than `lapack-mkl` |  | 113.76 ± 5.9979 (W 1.22953) | 669.016 ± 4.32648 (W 2.44641) | 🔵 colmat 5.88× faster than `lapack-mkl` | `!` between-start range over 5% | 71.2738 ± 0.525824 (W 1.60846) | 623.013 ± 21.7936 (W 1.91499) | 🔵 colmat 8.74× faster than `lapack-mkl` |  | 65.5247 ± 3.82143 (W 0.486099) | 672.761 ± 14.2315 (W 7.52739) | 🔵 colmat 10.27× faster than `lapack-mkl` | `!` between-start range over 5% | 102.159 ± 8.28767 (W 4.33706) | 746.177 ± 65.5514 (W 10.8846) | 🔵 colmat 7.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 957.61 ± 2.6835 (W 2.05929) | 933.207 ± 2.88278 (W 3.11789) | · |  | 104.427 ± 3.85687 (W 1.73338) | 69.082 ± 0.519342 (W 0.718177) | 🔴 colmat 1.51× slower than `lapack-mkl` | `!` between-start range over 5% | 65.8566 ± 3.74475 (W 1.67067) | 37.8537 ± 0.885473 (W 0.562065) | 🔴 colmat 1.74× slower than `lapack-mkl` | `!` between-start range over 5% | 64.7753 ± 4.20599 (W 0.944639) | 27.6205 ± 0.706985 (W 0.556156) | 🔴 colmat 2.35× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 145.505 ± 11.954 (W 9.04662) | 27.2399 ± 1.57938 (W 1.30635) | 🔴 colmat 5.34× slower than `lapack-mkl` | `!` between-start range over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-mkl 1T | vs `lapack-mkl` 1T | notes 1T | colmat 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | colmat 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | colmat 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | colmat 128T | lapack-mkl 128T | vs `lapack-mkl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.22626 ± 0.00646791 (W 0.0130642) | 4.41791 ± 0.0839117 (W 0.123674) | 🔵 colmat 1.37× faster than `lapack-mkl` |  | 1.09531 ± 0.0298647 (W 0.0536966) | 1.72603 ± 0.0631333 (W 0.0410418) | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5% | 1.00358 ± 0.00323289 (W 0.0169908) | 1.84703 ± 0.0395563 (W 0.0119808) | 🔵 colmat 1.84× faster than `lapack-mkl` |  | 1.54876 ± 0.0155698 (W 0.00741751) | 2.90045 ± 0.0853492 (W 0.0198505) | 🔵 colmat 1.87× faster than `lapack-mkl` |  | 4.21653 ± 0.0127173 (W 0.0282084) | 6.35486 ± 0.0974216 (W 0.0810689) | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.1999 ± 0.0205945 (W 0.00526058) | 5.36849 ± 0.0914077 (W 0.0782619) | 🔵 colmat 1.68× faster than `lapack-mkl` |  | 1.10677 ± 0.0721574 (W 0.0637288) | 0.906286 ± 0.00820597 (W 0.0215121) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% | 0.955309 ± 0.0391928 (W 0.0127067) | 0.654031 ± 0.0061787 (W 0.0103982) | 🔴 colmat 1.46× slower than `lapack-mkl` | `!` between-start range over 5% | 1.62438 ± 0.0664291 (W 0.00984479) | 0.566878 ± 0.0383683 (W 0.0116942) | 🔴 colmat 2.87× slower than `lapack-mkl` | `!` between-start range over 5% | 4.08141 ± 0.0122839 (W 0.0342178) | 0.46971 ± 0.0316451 (W 0.054743) | 🔴 colmat 8.69× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `419e1227b442cc97502061308508ad6b0f779a94`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `a466f5747c379591047a84f79172e625ea6f958e9f424cc86ee462add0b8c14e`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-small-mkl-full --reps 5 --aa 2 --prime-ms 250 --threads 1,16,32,64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261209T164616Z-pin81560-small-mkl-full/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-small.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u01n2`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 32T: **allocated**, process allowed `0-31` (32 CPUs, per NUMA node 16/16/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
