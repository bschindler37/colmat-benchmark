# `faer-kernels-large` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-11-14T01:21:05.031820Z`
- colmat (fork, measured) commit: `325e482b6532624d06236ad6991a41c57b0c23d1`, colmat version `0.28.0`, features `std, rayon`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.74%, worst 31.67% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 64 of 1664 engine cells exceed 5% and carry `!`; median within-process relative SD 0.34%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 21.6826 ± 0.0409597 (W 0.0406991) | 21.6424 ± 0.20663 (W 0.169745) | 10.3376 ± 0.0555986 (W 0.0470489) | · | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  | 18.8003 ± 0.0506035 (W 0.0272054) | 18.3263 ± 0.608642 (W 0.145667) | 6.0448 ± 0.107417 (W 0.0387393) | · | 🔴 faer-fork 3.11× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1024/b1 [in_place]` | 13.4597 ± 0.206311 (W 0.0350693) | 57.0183 ± 0.613114 (W 2.14374) | - | 🔵 faer-fork 4.24× faster than `faer-upstream` | - | `*` one row has no measurement here | 9.63266 ± 0.0270532 (W 0.0416498) | 43.9045 ± 0.224891 (W 0.247553) | - | 🔵 faer-fork 4.56× faster than `faer-upstream` | - | `*` one row has no measurement here |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.83643 ± 0.00478221 (W 0.00363303) | 0.644989 ± 0.012419 (W 0.0121182) | 0.345523 ± 0.00397135 (W 0.00326615) | 🔴 faer-fork 1.30× slower than `faer-upstream` | 🔴 faer-fork 2.42× slower than `lapack-mkl` |  | 0.824773 ± 0.0101768 (W 0.00205491) | 0.667125 ± 0.0206756 (W 0.0226278) | 0.315481 ± 0.000540986 (W 0.00276909) | 🔴 faer-fork 1.24× slower than `faer-upstream` | 🔴 faer-fork 2.61× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [in_place]` | 0.484698 ± 0.00839683 (W 0.00352539) | 0.801673 ± 0.0230175 (W 0.014003) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.435539 ± 0.0018439 (W 0.00218777) | 0.864125 ± 0.0167855 (W 0.019427) | - | 🔵 faer-fork 1.98× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.836788 ± 0.0025301 (W 0.00328023) | 0.584875 ± 0.0037985 (W 0.0111212) | 0.358838 ± 0.00453985 (W 0.00223353) | 🔴 faer-fork 1.43× slower than `faer-upstream` | 🔴 faer-fork 2.33× slower than `lapack-mkl` |  | 0.825292 ± 0.00196353 (W 0.00362575) | 0.613238 ± 0.0256134 (W 0.0244044) | 0.322474 ± 0.00187351 (W 0.00298675) | 🔴 faer-fork 1.35× slower than `faer-upstream` | 🔴 faer-fork 2.56× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n257/b1 [in_place]` | 0.50509 ± 0.00628089 (W 0.00593763) | 0.806424 ± 0.0114268 (W 0.0171129) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.459143 ± 0.000364803 (W 0.00213637) | 0.886577 ± 0.0349478 (W 0.017064) | - | 🔵 faer-fork 1.93× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 4.42536 ± 0.0164621 (W 0.0123755) | 3.28435 ± 0.0520829 (W 0.0505979) | 1.61333 ± 0.00242659 (W 0.00821289) | 🔴 faer-fork 1.35× slower than `faer-upstream` | 🔴 faer-fork 2.74× slower than `lapack-mkl` |  | 4.15317 ± 0.0878004 (W 0.0164993) | 2.97546 ± 0.0463714 (W 0.0564309) | 1.12992 ± 0.00421127 (W 0.00798201) | 🔴 faer-fork 1.40× slower than `faer-upstream` | 🔴 faer-fork 3.68× slower than `lapack-mkl` |  |
| `lu/n511/b1 [in_place]` | 2.13632 ± 0.0089702 (W 0.00627278) | 3.33856 ± 0.0766651 (W 0.0524128) | - | 🔵 faer-fork 1.56× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.73262 ± 0.0023234 (W 0.0109098) | 3.27627 ± 0.00793618 (W 0.0639815) | - | 🔵 faer-fork 1.89× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 3.76476 ± 0.00888607 (W 0.00766292) | 2.50862 ± 0.0167701 (W 0.0449345) | 1.73153 ± 0.0029178 (W 0.00462654) | 🔴 faer-fork 1.50× slower than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  | 3.49493 ± 0.0179944 (W 0.0065065) | 2.36267 ± 0.0224774 (W 0.0709859) | 1.16976 ± 0.00815023 (W 0.0101748) | 🔴 faer-fork 1.48× slower than `faer-upstream` | 🔴 faer-fork 2.99× slower than `lapack-mkl` |  |
| `lu/n513/b1 [in_place]` | 2.25364 ± 0.0111782 (W 0.0183875) | 3.45152 ± 0.0566357 (W 0.0387331) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.83388 ± 0.00355295 (W 0.00896799) | 3.4201 ± 0.0365686 (W 0.0661197) | - | 🔵 faer-fork 1.86× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 66.8122 ± 0.257574 (W 0.136001) | 69.7695 ± 0.214387 (W 0.261646) | - | · | - | `*` one row has no measurement here | 54.3369 ± 0.162766 (W 0.410715) | 57.5504 ± 0.286044 (W 0.0820995) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [in_place]` | 58.6223 ± 0.402509 (W 0.0911531) | 76.1186 ± 0.278509 (W 0.0649998) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here | 45.3143 ± 0.14199 (W 0.0550983) | 61.3985 ± 0.172494 (W 0.105264) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 2.26782 ± 0.015306 (W 0.00808844) | 2.62764 ± 0.0134688 (W 0.0064772) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.22375 ± 0.00868447 (W 0.009156) | 2.86397 ± 0.12588 (W 0.0112721) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n255/b1 [in_place]` | 1.25411 ± 0.00339646 (W 0.00283541) | 1.9854 ± 0.0102316 (W 0.00222637) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.14783 ± 0.00572611 (W 0.00653909) | 1.97998 ± 0.00554858 (W 0.00225434) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.5981 ± 0.0952958 (W 0.00485583) | 1.90111 ± 0.00904107 (W 0.00237325) | - | 🔵 faer-fork 1.19× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.52742 ± 0.00274581 (W 0.00647895) | 1.89982 ± 0.00831488 (W 0.00247952) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [in_place]` | 1.28116 ± 0.0965452 (W 0.00895656) | 2.05068 ± 0.00280984 (W 0.00183075) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.17358 ± 0.0130908 (W 0.00514677) | 2.04684 ± 0.00370842 (W 0.0128455) | - | 🔵 faer-fork 1.74× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 13.0265 ± 0.0441602 (W 0.0198131) | 14.451 ± 0.0490557 (W 0.0273257) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 11.9002 ± 0.0589471 (W 0.059768) | 13.6017 ± 0.0755464 (W 0.0286917) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [in_place]` | 6.21799 ± 0.0158973 (W 0.0237093) | 9.25152 ± 0.065605 (W 0.0140794) | - | 🔵 faer-fork 1.49× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.76132 ± 0.000690006 (W 0.0139625) | 8.30294 ± 0.0792388 (W 0.0158385) | - | 🔵 faer-fork 1.74× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 7.40424 ± 0.0401568 (W 0.0102742) | 8.57248 ± 0.0803646 (W 0.0117971) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.18483 ± 0.0675248 (W 0.0337588) | 7.68877 ± 0.0312817 (W 0.0138921) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [in_place]` | 6.34087 ± 0.0119869 (W 0.00917272) | 9.38726 ± 0.016255 (W 0.0155033) | - | 🔵 faer-fork 1.48× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.82597 ± 0.00654688 (W 0.00851554) | 8.4587 ± 0.0516051 (W 0.0105624) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 7.70353 ± 0.0412505 (W 0.0267235) | 7.65151 ± 0.103207 (W 0.122624) | 7.38192 ± 0.0313992 (W 0.0318815) | · | · |  | 6.07092 ± 0.0920831 (W 0.015993) | 6.12762 ± 0.0512221 (W 0.0509744) | 4.36875 ± 0.00684701 (W 0.029558) | · | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  |
| `cholesky/n1024/b1 [in_place]` | 7.45906 ± 0.0343903 (W 0.0189571) | 7.29462 ± 0.0963511 (W 0.203021) | - | · | - | `*` one row has no measurement here | 5.35445 ± 0.0114997 (W 0.0116676) | 5.56209 ± 0.0473388 (W 0.0843377) | - | · | - | `*` one row has no measurement here |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.234555 ± 0.00410123 (W 0.00186419) | 0.32355 ± 0.000711352 (W 0.0158029) | 0.303075 ± 0.00388885 (W 0.00841939) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.225384 ± 0.00373428 (W 0.00213996) | 0.309679 ± 0.00268163 (W 0.0211857) | 0.259241 ± 0.00215933 (W 0.00419705) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [in_place]` | 0.546462 ± 0.00281869 (W 0.00248886) | 0.529281 ± 0.0515519 (W 0.0177563) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.53692 ± 0.00161544 (W 0.00247193) | 0.493106 ± 0.0510198 (W 0.0389829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.222785 ± 0.00212159 (W 0.00140417) | 0.293975 ± 0.008702 (W 0.0124118) | 0.299036 ± 0.00761405 (W 0.0107995) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 0.206489 ± 0.000150722 (W 0.00179527) | 0.299129 ± 0.00628773 (W 0.0288679) | 0.270749 ± 0.00179517 (W 0.00540348) | 🔵 faer-fork 1.45× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  |
| `cholesky/n257/b1 [in_place]` | 0.554698 ± 0.000664595 (W 0.00240396) | 0.540721 ± 0.00734563 (W 0.0521257) | - | · | - | `*` one row has no measurement here | 0.543191 ± 0.00341528 (W 0.00234688) | 0.508364 ± 0.0086988 (W 0.0544937) | - | `?` not evidence vs `faer-upstream`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.959649 ± 0.00236641 (W 0.00472319) | 1.14905 ± 0.0308903 (W 0.0477712) | 1.36878 ± 0.00443148 (W 0.0122361) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.818847 ± 0.00542402 (W 0.00401647) | 1.04697 ± 0.0176412 (W 0.0281547) | 0.929319 ± 0.0140269 (W 0.0223531) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |
| `cholesky/n511/b1 [in_place]` | 1.57972 ± 0.00281872 (W 0.00386832) | 1.5597 ± 0.0272933 (W 0.132538) | - | · | - | `*` one row has no measurement here | 1.40449 ± 0.00451045 (W 0.00163577) | 1.37638 ± 0.0232353 (W 0.0411924) | - | · | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.903853 ± 0.00618634 (W 0.00222711) | 1.04815 ± 0.0148704 (W 0.0276208) | 1.44066 ± 0.00576138 (W 0.00449768) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 0.766114 ± 0.0180426 (W 0.00432734) | 0.97287 ± 0.0236761 (W 0.0293295) | 0.958743 ± 0.00368061 (W 0.0107028) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [in_place]` | 1.58296 ± 0.00647335 (W 0.0040625) | 1.66636 ± 0.0223433 (W 0.0801823) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here | 1.42341 ± 0.0201917 (W 0.00426603) | 1.41493 ± 0.0126205 (W 0.0761748) | - | · | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.086593 ± 0.000564226 (W 0.000778189) | 0.090188 ± 0.00195747 (W 0.000673303) | - | · | - | `*` one row has no measurement here | 0.07528 ± 0.00113225 (W 0.000497848) | 0.077565 ± 0.00107746 (W 0.000480769) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.012904 ± 6.1101e-05 (W 5.27257e-05) | 0.012434 ± 0.000180622 (W 0.000190776) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013145 ± 0.000184906 (W 8.34865e-05) | 0.012493 ± 0.000179556 (W 0.000158661) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.013074 ± 0.000145535 (W 0.000101485) | 0.012543 ± 4.12351e-05 (W 6.41662e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013214 ± 0.00022581 (W 7.64676e-05) | 0.012704 ± 5.2915e-05 (W 0.000186449) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.031709 ± 0.000210792 (W 0.000321332) | 0.04277 ± 0.000859501 (W 0.000249372) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.030727 ± 0.000246293 (W 0.000183432) | 0.041569 ± 0.000699614 (W 0.000287307) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n513/b1` | 0.031951 ± 0.000322804 (W 0.00024696) | 0.031198 ± 0.000150467 (W 0.000246952) | - | · | - | `*` one row has no measurement here | 0.029906 ± 0.000288808 (W 0.000171873) | 0.030035 ± 3.98037e-05 (W 0.000131835) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 14.236 ± 0.125253 (W 0.0406178) | 20.55 ± 0.0818316 (W 0.114544) | 10.5278 ± 0.0850569 (W 0.0472396) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 11.8705 ± 0.403452 (W 0.260786) | 18.0163 ± 0.711828 (W 0.11862) | 6.17742 ± 0.0394732 (W 0.028831) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.92× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1024/b1 [in_place]` | 12.8437 ± 0.0574792 (W 0.104531) | 39.9711 ± 0.810662 (W 0.910141) | - | 🔵 faer-fork 3.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 9.06749 ± 0.0327671 (W 0.0501806) | 35.4798 ± 0.49814 (W 0.186754) | - | 🔵 faer-fork 3.91× faster than `faer-upstream` | - | `*` one row has no measurement here |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.56055 ± 0.00615261 (W 0.00298329) | 0.591566 ± 0.000504763 (W 0.00800573) | 0.341937 ± 0.00132209 (W 0.00247797) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` |  | 0.558822 ± 0.00378458 (W 0.00378394) | 0.603214 ± 0.00652842 (W 0.0180168) | 0.309242 ± 0.00560366 (W 0.00240387) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.81× slower than `lapack-mkl` |  |
| `solve/n255/b1 [in_place]` | 0.471879 ± 0.0035495 (W 0.00309745) | 0.78202 ± 0.022262 (W 0.0122985) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.422244 ± 0.00317601 (W 0.00326325) | 0.830563 ± 0.0071391 (W 0.0222452) | - | 🔵 faer-fork 1.97× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.83769 ± 0.00365777 (W 0.00502212) | 0.556871 ± 0.00332779 (W 0.00624895) | 0.349648 ± 0.00332349 (W 0.00279059) | 🔴 faer-fork 1.50× slower than `faer-upstream` | 🔴 faer-fork 2.40× slower than `lapack-mkl` |  | 0.827608 ± 0.00393823 (W 0.00399063) | 0.597834 ± 0.00790093 (W 0.0239881) | 0.315967 ± 0.000335871 (W 0.00326395) | 🔴 faer-fork 1.38× slower than `faer-upstream` | 🔴 faer-fork 2.62× slower than `lapack-mkl` |  |
| `solve/n257/b1 [in_place]` | 0.497102 ± 0.000665444 (W 0.00263306) | 0.785776 ± 0.00895383 (W 0.0130464) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.451039 ± 0.00323003 (W 0.00235439) | 0.843493 ± 0.0131839 (W 0.0307765) | - | 🔵 faer-fork 1.87× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 4.11588 ± 0.0261914 (W 0.00519565) | 2.94719 ± 0.0169941 (W 0.0521776) | 1.59919 ± 0.00458897 (W 0.00592579) | 🔴 faer-fork 1.40× slower than `faer-upstream` | 🔴 faer-fork 2.57× slower than `lapack-mkl` |  | 3.84096 ± 0.0322331 (W 0.0140311) | 2.7198 ± 0.0276872 (W 0.0552341) | 1.0923 ± 0.00685183 (W 0.00712264) | 🔴 faer-fork 1.41× slower than `faer-upstream` | 🔴 faer-fork 3.52× slower than `lapack-mkl` |  |
| `solve/n511/b1 [in_place]` | 2.01332 ± 0.00563422 (W 0.00467091) | 3.26836 ± 0.0417782 (W 0.0414155) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.6065 ± 0.00266829 (W 0.00373947) | 3.24964 ± 0.0177418 (W 0.040419) | - | 🔵 faer-fork 2.02× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 3.69306 ± 0.0335652 (W 0.00609382) | 2.41949 ± 0.0179754 (W 0.0234723) | 1.63081 ± 0.00650052 (W 0.00604013) | 🔴 faer-fork 1.53× slower than `faer-upstream` | 🔴 faer-fork 2.26× slower than `lapack-mkl` |  | 3.4293 ± 0.0173843 (W 0.0039158) | 2.30882 ± 0.0406425 (W 0.0572862) | 1.13365 ± 0.00239248 (W 0.00712969) | 🔴 faer-fork 1.49× slower than `faer-upstream` | 🔴 faer-fork 3.02× slower than `lapack-mkl` |  |
| `solve/n513/b1 [in_place]` | 2.12031 ± 0.0112347 (W 0.00665592) | 3.38313 ± 0.0322241 (W 0.0360728) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.71202 ± 0.0050184 (W 0.00750591) | 3.2991 ± 0.0455123 (W 0.048883) | - | 🔵 faer-fork 1.93× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 19.4563 ± 0.0667024 (W 0.0451079) | 74.0385 ± 0.346091 (W 0.309381) | 20.6081 ± 0.0855124 (W 0.0469778) | 🔵 faer-fork 3.81× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 10.3987 ± 0.162199 (W 0.0095706) | 71.1924 ± 0.676499 (W 0.279297) | 14.1459 ± 0.0690369 (W 0.0381185) | 🔵 faer-fork 6.85× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.658443 ± 0.00137406 (W 0.00289206) | 2.30938 ± 0.00658195 (W 0.0129085) | 0.670999 ± 0.00242493 (W 0.00303172) | 🔵 faer-fork 3.51× faster than `faer-upstream` | · |  | 0.612203 ± 0.00338252 (W 0.0021148) | 2.5721 ± 0.018666 (W 0.0126109) | 0.569017 ± 0.00126112 (W 0.00260043) | 🔵 faer-fork 4.20× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.701123 ± 0.00350359 (W 0.00255876) | 2.41525 ± 0.00670396 (W 0.0180225) | 0.682331 ± 0.00381869 (W 0.00355834) | 🔵 faer-fork 3.44× faster than `faer-upstream` | · |  | 0.650506 ± 0.00140836 (W 0.00242284) | 2.63594 ± 0.00308087 (W 0.0151994) | 0.585894 ± 0.00354846 (W 0.00301504) | 🔵 faer-fork 4.05× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 3.21925 ± 0.0053886 (W 0.00943651) | 9.729 ± 0.0130292 (W 0.050839) | 3.75775 ± 0.00863239 (W 0.0103437) | 🔵 faer-fork 3.02× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 1.89519 ± 0.0131477 (W 0.0145498) | 9.9063 ± 0.0292988 (W 0.0439363) | 2.27278 ± 0.0113522 (W 0.00585757) | 🔵 faer-fork 5.23× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 3.22696 ± 0.00759072 (W 0.00862458) | 9.41759 ± 0.0306698 (W 0.039213) | 3.82723 ± 0.00115815 (W 0.0104698) | 🔵 faer-fork 2.92× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 2.25683 ± 0.00760027 (W 0.011421) | 9.26687 ± 0.0348761 (W 0.0415518) | 2.31682 ± 0.00535701 (W 0.00364967) | 🔵 faer-fork 4.11× faster than `faer-upstream` | · |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 51.4099 ± 0.375854 (W 0.114251) | 58.4072 ± 2.30159 (W 0.187328) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 33.4737 ± 0.160532 (W 0.152829) | 45.6095 ± 3.39881 (W 4.20526) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`.

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.57079 ± 0.00632397 (W 0.00731565) | 2.22095 ± 0.0188506 (W 0.00761022) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.40765 ± 0.00394351 (W 0.00724388) | 2.14501 ± 0.0199727 (W 0.0164399) | - | 🔵 faer-fork 1.52× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.67514 ± 0.0074871 (W 0.0128176) | 2.32313 ± 0.00798302 (W 0.00791471) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.49263 ± 0.00769057 (W 0.00528351) | 2.20788 ± 0.0125373 (W 0.0171275) | - | 🔵 faer-fork 1.48× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 8.35353 ± 0.049146 (W 0.0177704) | 9.57369 ± 0.0233817 (W 0.0256178) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.17324 ± 0.0306807 (W 0.153683) | 8.28578 ± 0.766145 (W 0.374509) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 8.68976 ± 0.0993763 (W 0.0233364) | 9.07106 ± 0.0363794 (W 0.0286112) | - | · | - | `*` one row has no measurement here | 6.61788 ± 0.0295022 (W 0.00857416) | 7.62418 ± 0.387499 (W 0.295171) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 123.182 ± 0.326803 (W 0.196614) | 188.384 ± 1.34445 (W 0.385421) | 121.595 ± 0.410018 (W 0.443137) | 🔵 faer-fork 1.53× faster than `faer-upstream` | · |  | 96.6621 ± 0.146491 (W 0.129247) | 164.183 ± 0.310927 (W 1.02874) | 94.4156 ± 0.391531 (W 0.199942) | 🔵 faer-fork 1.70× faster than `faer-upstream` | · |  |
| `svd_values/n1024/b1 [in_place]` | 122.558 ± 0.380361 (W 0.293871) | 188.912 ± 0.761462 (W 0.349783) | - | 🔵 faer-fork 1.54× faster than `faer-upstream` | - | `*` one row has no measurement here | 96.7818 ± 0.471495 (W 0.105084) | 164.001 ± 0.540601 (W 0.538025) | - | 🔵 faer-fork 1.69× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.36141 ± 0.00538287 (W 0.00668017) | 10.7328 ± 0.0485758 (W 0.0187723) | 5.22381 ± 0.014516 (W 0.00996047) | 🔵 faer-fork 2.00× faster than `faer-upstream` | · |  | 5.30307 ± 0.0200281 (W 0.0073304) | 10.776 ± 0.0307761 (W 0.0175915) | 5.06663 ± 0.0125393 (W 0.00683732) | 🔵 faer-fork 2.03× faster than `faer-upstream` | · |  |
| `svd_values/n255/b1 [in_place]` | 5.34745 ± 0.0270275 (W 0.0123291) | 10.7067 ± 0.0452909 (W 0.020377) | - | 🔵 faer-fork 2.00× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.281 ± 0.0144531 (W 0.00970359) | 10.7884 ± 0.0813476 (W 0.0214051) | - | 🔵 faer-fork 2.04× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.149 ± 0.0172167 (W 0.0114391) | 8.1952 ± 0.0386835 (W 0.0133551) | 5.29667 ± 0.0199918 (W 0.0102324) | 🔵 faer-fork 1.59× faster than `faer-upstream` | · |  | 5.00074 ± 0.00989784 (W 0.00736511) | 8.26924 ± 0.0477475 (W 0.0168061) | 5.15342 ± 0.0267788 (W 0.0204099) | 🔵 faer-fork 1.65× faster than `faer-upstream` | · |  |
| `svd_values/n257/b1 [in_place]` | 5.12133 ± 0.011262 (W 0.0137431) | 8.07464 ± 0.03543 (W 0.0178438) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.02879 ± 0.0321447 (W 0.0158857) | 8.20159 ± 0.127142 (W 0.0141307) | - | 🔵 faer-fork 1.63× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 24.8197 ± 0.118202 (W 0.0337287) | 40.963 ± 0.096128 (W 0.0822525) | 19.3799 ± 0.0261562 (W 0.0196884) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 22.9344 ± 0.0919952 (W 0.0298213) | 39.3957 ± 0.171026 (W 0.0378857) | 16.5426 ± 0.0362183 (W 0.0275662) | 🔵 faer-fork 1.72× faster than `faer-upstream` | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [in_place]` | 24.791 ± 0.0846572 (W 0.0276972) | 40.928 ± 0.0924985 (W 0.0414935) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here | 22.9202 ± 0.0467398 (W 0.0405595) | 39.4184 ± 0.11951 (W 0.0766215) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 22.2471 ± 0.0280958 (W 0.0570898) | 29.7261 ± 0.0753153 (W 0.0469525) | 19.6332 ± 0.076942 (W 0.0250784) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 20.1343 ± 0.0444713 (W 0.0262795) | 28.3298 ± 0.0375945 (W 0.0685918) | 16.6351 ± 0.0743268 (W 0.0339842) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [in_place]` | 22.1291 ± 0.0810903 (W 0.0335455) | 29.8596 ± 0.0338384 (W 0.0560097) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here | 20.1414 ± 0.0697073 (W 0.051289) | 28.1302 ± 0.119901 (W 0.0387379) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 242.758 ± 0.604366 (W 0.587367) | 295.563 ± 0.91129 (W 2.06971) | 294.657 ± 0.780957 (W 1.88857) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 181.24 ± 0.0818886 (W 0.538731) | 246.376 ± 2.46665 (W 3.60233) | 228.212 ± 1.04845 (W 0.891901) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [in_place]` | 220.59 ± 1.04881 (W 0.310841) | 274.76 ± 1.53304 (W 0.429917) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 159.867 ± 0.270632 (W 0.444875) | 228.062 ± 0.384662 (W 0.609789) | - | 🔵 faer-fork 1.43× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 11.3246 ± 0.0512627 (W 0.031301) | 13.5145 ± 0.0279358 (W 0.0268442) | 10.7664 ± 0.113922 (W 0.0559397) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  | 10.8352 ± 0.051825 (W 0.0154281) | 13.5616 ± 0.0470708 (W 0.0370706) | 9.8983 ± 0.0254252 (W 0.0275769) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `svd_thin/n255/b1 [in_place]` | 11.2919 ± 0.0587959 (W 0.0183185) | 13.5495 ± 0.0191071 (W 0.0160657) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.8163 ± 0.0354539 (W 0.0201331) | 13.6192 ± 0.0249263 (W 0.0235281) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 9.03299 ± 0.0433764 (W 0.0131649) | 10.1571 ± 0.0184101 (W 0.0192702) | 11.0208 ± 0.0380155 (W 0.053587) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 8.41067 ± 0.0142311 (W 0.0079952) | 10.2273 ± 0.0345884 (W 0.017839) | 10.2241 ± 0.0166895 (W 0.0370726) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [in_place]` | 9.02984 ± 0.00866136 (W 0.013571) | 10.013 ± 0.0330845 (W 0.012097) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 8.39611 ± 0.0297694 (W 0.015446) | 10.1299 ± 0.0137034 (W 0.0130617) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 44.8172 ± 0.044223 (W 0.0582382) | 54.5499 ± 0.15858 (W 0.577649) | 45.2564 ± 0.0158875 (W 0.353514) | 🔵 faer-fork 1.22× faster than `faer-upstream` | · |  | 39.3127 ± 0.0284019 (W 0.0360993) | 51.317 ± 0.105745 (W 0.0754251) | 37.3263 ± 0.0804897 (W 0.183577) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  |
| `svd_thin/n511/b1 [in_place]` | 44.7162 ± 0.131693 (W 0.0513428) | 54.46 ± 0.133626 (W 0.0658448) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here | 39.2531 ± 0.100352 (W 0.065704) | 51.4614 ± 0.26412 (W 0.0491104) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 41.2897 ± 0.0758827 (W 0.0304027) | 41.7921 ± 0.011436 (W 0.375303) | 45.9079 ± 0.123737 (W 0.163585) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 35.3088 ± 0.086786 (W 0.052829) | 38.2516 ± 0.14375 (W 0.140826) | 37.8664 ± 0.143144 (W 0.167747) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [in_place]` | 41.0372 ± 0.180092 (W 0.0195734) | 41.6381 ± 0.122953 (W 0.071201) | - | · | - | `*` one row has no measurement here | 35.2627 ± 0.12288 (W 0.0365374) | 38.1427 ± 0.0489769 (W 0.0816281) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 116.202 ± 0.264421 (W 0.932201) | 116.409 ± 0.306545 (W 0.995313) | 122.289 ± 0.165379 (W 0.225023) | · | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 91.4501 ± 0.211231 (W 0.675483) | 97.8036 ± 0.26589 (W 0.342525) | 83.8924 ± 0.246542 (W 0.428222) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `eigh/n1024/b1 [in_place]` | 114.299 ± 0.309163 (W 0.347312) | 115.779 ± 0.0652857 (W 0.0658644) | - | · | - | `*` one row has no measurement here | 90.2579 ± 0.0824523 (W 0.0900113) | 97.1794 ± 0.0958897 (W 0.290367) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 6.39326 ± 0.0309511 (W 0.011433) | 6.93382 ± 0.0272611 (W 0.00895773) | 4.43139 ± 0.00746603 (W 0.00718821) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  | 6.12516 ± 0.00985797 (W 0.00861112) | 6.90084 ± 0.0228506 (W 0.021965) | 3.7923 ± 0.00676174 (W 0.00703691) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |
| `eigh/n255/b1 [in_place]` | 6.39432 ± 0.0117428 (W 0.00642554) | 6.90587 ± 0.00994012 (W 0.00916415) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.12745 ± 0.0134174 (W 0.0091971) | 6.92406 ± 0.0201303 (W 0.0286846) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 6.39027 ± 0.0249633 (W 0.0105241) | 6.99014 ± 0.0277076 (W 0.0101965) | 4.53407 ± 0.0210992 (W 0.00441358) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 6.09504 ± 0.207251 (W 0.00999473) | 6.98307 ± 0.020287 (W 0.0238136) | 3.88886 ± 0.0109207 (W 0.013664) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n257/b1 [in_place]` | 6.34503 ± 0.0381378 (W 0.00597917) | 6.92297 ± 0.0151859 (W 0.0105181) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.08228 ± 0.0139981 (W 0.0101463) | 6.94471 ± 0.041101 (W 0.0355497) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 23.7886 ± 0.0385697 (W 0.369342) | 25.1678 ± 0.0645924 (W 0.0345716) | 19.319 ± 0.0617419 (W 0.0195019) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 21.2971 ± 0.0698002 (W 0.0494354) | 23.5818 ± 0.0462817 (W 0.0501558) | 13.5024 ± 0.0709084 (W 0.0234793) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `eigh/n511/b1 [in_place]` | 23.6395 ± 0.0570108 (W 0.027051) | 25.0287 ± 0.0328293 (W 0.0299349) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 21.2067 ± 0.0228238 (W 0.0325003) | 23.554 ± 0.0625643 (W 0.0674339) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 24.1285 ± 0.0747392 (W 0.0246714) | 25.4986 ± 0.032104 (W 0.0349764) | 19.68 ± 0.0763298 (W 0.0247138) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 21.672 ± 0.0365656 (W 0.0370036) | 23.9903 ± 0.135906 (W 0.196762) | 13.7649 ± 0.0502661 (W 0.0154203) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `eigh/n513/b1 [in_place]` | 24.1765 ± 0.0966044 (W 0.0100796) | 25.4848 ± 0.0868896 (W 0.044088) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here | 21.6918 ± 0.0273553 (W 0.0536241) | 23.9838 ± 0.10676 (W 0.0430993) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 19.2605 ± 0.0596214 (W 0.0348223) | 14.2759 ± 0.115663 (W 0.225136) | 8.89462 ± 0.0234473 (W 0.0241016) | 🔴 faer-fork 1.35× slower than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  | 16.1653 ± 0.121463 (W 0.054611) | 11.3957 ± 0.00997052 (W 0.188151) | 5.28372 ± 0.0319222 (W 0.0178298) | 🔴 faer-fork 1.42× slower than `faer-upstream` | 🔴 faer-fork 3.06× slower than `lapack-mkl` |  |
| `lu/n1024/b1 [in_place]` | 11.8183 ± 0.0257099 (W 0.0127333) | 13.4048 ± 0.0722765 (W 0.119211) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 8.69303 ± 0.00900581 (W 0.016255) | 10.3403 ± 0.0615906 (W 0.128908) | - | 🔵 faer-fork 1.19× faster than `faer-upstream` | - | `*` one row has no measurement here |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.745217 ± 0.00528671 (W 0.00359996) | 0.627463 ± 0.00561589 (W 0.00791119) | 0.292812 ± 0.00137578 (W 0.00297458) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔴 faer-fork 2.55× slower than `lapack-mkl` |  | 0.742089 ± 0.0052717 (W 0.00317019) | 0.653273 ± 0.0198928 (W 0.0243879) | 0.276063 ± 0.00117048 (W 0.00246698) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔴 faer-fork 2.69× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [in_place]` | 0.399791 ± 0.00618563 (W 0.00336701) | 0.514963 ± 0.00534403 (W 0.0136573) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.382189 ± 0.00287548 (W 0.00238637) | 0.549206 ± 0.0198669 (W 0.0313676) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.722565 ± 0.00442389 (W 0.00485639) | 0.570558 ± 0.000584238 (W 0.0118834) | 0.297051 ± 0.00248493 (W 0.0036626) | 🔴 faer-fork 1.27× slower than `faer-upstream` | 🔴 faer-fork 2.43× slower than `lapack-mkl` |  | 0.717556 ± 0.00165963 (W 0.00272525) | 0.570644 ± 0.0199661 (W 0.0253739) | 0.282341 ± 0.00123395 (W 0.00233055) | 🔴 faer-fork 1.26× slower than `faer-upstream` | 🔴 faer-fork 2.54× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n257/b1 [in_place]` | 0.406066 ± 0.00571038 (W 0.0032664) | 0.525769 ± 0.0044339 (W 0.00768548) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.392508 ± 0.0016468 (W 0.00212492) | 0.53576 ± 0.0202105 (W 0.0296741) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 3.88598 ± 0.0150552 (W 0.00914352) | 3.06188 ± 0.0535233 (W 0.0722985) | 1.40843 ± 0.00777444 (W 0.00568961) | 🔴 faer-fork 1.27× slower than `faer-upstream` | 🔴 faer-fork 2.76× slower than `lapack-mkl` |  | 3.61728 ± 0.0272101 (W 0.00796851) | 2.87112 ± 0.01103 (W 0.0457363) | 1.00341 ± 0.0132494 (W 0.00780607) | 🔴 faer-fork 1.26× slower than `faer-upstream` | 🔴 faer-fork 3.60× slower than `lapack-mkl` |  |
| `lu/n511/b1 [in_place]` | 1.83784 ± 0.00122562 (W 0.00988541) | 2.17781 ± 0.0268938 (W 0.0464394) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.56422 ± 0.00504887 (W 0.0024536) | 1.99142 ± 0.0305145 (W 0.0619112) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 3.26135 ± 0.0185476 (W 0.00612309) | 2.37556 ± 0.00868943 (W 0.0229576) | 1.43654 ± 0.00822235 (W 0.00401035) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 2.27× slower than `lapack-mkl` |  | 2.97495 ± 0.00586269 (W 0.0082382) | 2.22165 ± 0.0411868 (W 0.058952) | 1.03198 ± 0.00704602 (W 0.00366608) | 🔴 faer-fork 1.34× slower than `faer-upstream` | 🔴 faer-fork 2.88× slower than `lapack-mkl` |  |
| `lu/n513/b1 [in_place]` | 1.92648 ± 0.00762072 (W 0.00652295) | 2.24206 ± 0.0120928 (W 0.0285708) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.62793 ± 0.0104637 (W 0.00479233) | 2.04441 ± 0.0618316 (W 0.0642936) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 64.221 ± 0.172383 (W 0.0632524) | 61.0293 ± 0.157638 (W 0.196163) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here | 51.8751 ± 0.0296244 (W 0.0907837) | 49.1981 ± 0.045088 (W 0.0894425) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [in_place]` | 61.7624 ± 0.311528 (W 0.0530089) | 65.4541 ± 0.271063 (W 0.127549) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 46.8641 ± 0.1728 (W 0.103474) | 50.8977 ± 0.199015 (W 0.0572699) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 2.18347 ± 0.0118426 (W 0.0119092) | 2.6191 ± 0.0196504 (W 0.0137024) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.15031 ± 0.0065911 (W 0.0086266) | 2.62555 ± 0.13744 (W 0.0172919) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n255/b1 [in_place]` | 1.1661 ± 0.00225312 (W 0.00466677) | 1.98004 ± 0.00259833 (W 0.00112269) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.10457 ± 0.00461563 (W 0.00540569) | 1.97985 ± 0.000733778 (W 0.00290927) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.47253 ± 0.000559861 (W 0.00503493) | 1.88432 ± 0.00398131 (W 0.00341551) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.42522 ± 0.0657892 (W 0.00619888) | 1.87849 ± 0.00229859 (W 0.00564027) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1 [in_place]` | 1.18606 ± 0.00438023 (W 0.00809671) | 2.0447 ± 0.00548304 (W 0.00163238) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.11799 ± 0.0621973 (W 0.0038406) | 2.04093 ± 0.00367988 (W 0.0031963) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 12.5562 ± 0.0703334 (W 0.0210995) | 14.284 ± 0.0225325 (W 0.0464041) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 11.4115 ± 0.0638836 (W 0.0364045) | 13.2994 ± 0.0927487 (W 0.0224093) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [in_place]` | 5.96662 ± 0.0244573 (W 0.0116279) | 9.20402 ± 0.0129419 (W 0.0153174) | - | 🔵 faer-fork 1.54× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.56409 ± 0.0310732 (W 0.0114769) | 8.17675 ± 0.0837213 (W 0.0210336) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.88806 ± 0.0053056 (W 0.0193729) | 8.43852 ± 0.0406225 (W 0.0184426) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.65265 ± 0.0253298 (W 0.0150926) | 7.54451 ± 0.0238925 (W 0.0254774) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [in_place]` | 6.04108 ± 0.0105441 (W 0.0129973) | 9.38571 ± 0.064713 (W 0.0228931) | - | 🔵 faer-fork 1.55× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.68679 ± 0.0315332 (W 0.0258892) | 8.34636 ± 0.0590799 (W 0.0135081) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.19355 ± 0.0218624 (W 0.00832124) | 5.64841 ± 0.0147838 (W 0.0787845) | 6.15734 ± 0.0506228 (W 0.0284211) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.78265 ± 0.0550405 (W 0.00513843) | 4.06758 ± 0.0448349 (W 0.0592013) | 3.45122 ± 0.0518705 (W 0.0469805) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `cholesky/n1024/b1 [in_place]` | 4.44468 ± 0.0220848 (W 0.00836183) | 4.51111 ± 0.0371272 (W 0.141558) | - | · | - | `*` one row has no measurement here | 2.75208 ± 0.0322725 (W 0.00606843) | 3.11337 ± 0.0127852 (W 0.0377849) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.235267 ± 0.00152486 (W 0.00215394) | 0.333579 ± 0.00213284 (W 0.0081213) | 0.240767 ± 0.00519727 (W 0.00613479) | 🔵 faer-fork 1.42× faster than `faer-upstream` | · |  | 0.230018 ± 0.00500755 (W 0.00142285) | 0.310481 ± 0.00770226 (W 0.0242556) | 0.209344 ± 0.00273376 (W 0.00318427) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `cholesky/n255/b1 [in_place]` | 0.202402 ± 0.000461732 (W 0.00213301) | 0.287563 ± 0.0100088 (W 0.0120167) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.194977 ± 0.0047765 (W 0.00193033) | 0.282939 ± 0.0198288 (W 0.0232406) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.22031 ± 0.00474442 (W 0.00279797) | 0.293557 ± 0.0096762 (W 0.0119103) | 0.240414 ± 0.00261657 (W 0.012277) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% | 0.207831 ± 0.00131498 (W 0.00157186) | 0.280338 ± 0.00241725 (W 0.0242968) | 0.221247 ± 0.00240595 (W 0.0025314) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  |
| `cholesky/n257/b1 [in_place]` | 0.189327 ± 0.00437115 (W 0.0023231) | 0.259169 ± 0.0043241 (W 0.0131732) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.167275 ± 0.00737921 (W 0.00208569) | 0.252269 ± 0.0333998 (W 0.0291304) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.957468 ± 0.00354273 (W 0.00224852) | 1.13703 ± 0.0180419 (W 0.0520826) | 1.19276 ± 0.00564353 (W 0.0179952) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.817244 ± 0.00508685 (W 0.0023704) | 1.04162 ± 0.0103346 (W 0.0324715) | 0.781132 ± 0.0034471 (W 0.00567691) | 🔵 faer-fork 1.27× faster than `faer-upstream` | · |  |
| `cholesky/n511/b1 [in_place]` | 0.769747 ± 0.00996888 (W 0.00248633) | 0.947173 ± 0.0133244 (W 0.0409767) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.624214 ± 0.0128601 (W 0.00248721) | 0.8519 ± 0.00424854 (W 0.0279807) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.890161 ± 0.00851652 (W 0.00338063) | 1.039 ± 0.0185889 (W 0.028791) | 1.236 ± 0.0062064 (W 0.00800525) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 0.74383 ± 0.0051217 (W 0.00211722) | 0.970446 ± 0.0205756 (W 0.0390333) | 0.80947 ± 0.00632734 (W 0.0176293) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [in_place]` | 0.77398 ± 0.00636602 (W 0.00297748) | 0.996185 ± 0.0260981 (W 0.0312609) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.618624 ± 0.00803058 (W 0.00331889) | 0.849475 ± 0.0423256 (W 0.0375021) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.110956 ± 0.0009306 (W 0.000635905) | 0.10748 ± 0.00201744 (W 0.00309284) | - | · | - | `*` one row has no measurement here | 0.094687 ± 0.000311106 (W 0.000628574) | 0.089717 ± 0.000922962 (W 0.0007577) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.015619 ± 1.00167e-05 (W 0.000221459) | 0.013635 ± 7.05006e-05 (W 6.46529e-05) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01568 ± 0.00023596 (W 0.000234212) | 0.013917 ± 0.000188247 (W 0.000117594) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.016161 ± 0.00035612 (W 0.000283289) | 0.014057 ± 0.000145775 (W 7.06067e-05) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01576 ± 0.00022354 (W 0.000208484) | 0.013806 ± 5.7735e-05 (W 7.6565e-05) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.040166 ± 0.000635132 (W 0.000453739) | 0.04806 ± 0.000251198 (W 0.000580183) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.038122 ± 0.00066202 (W 0.000350308) | 0.048391 ± 0.000302692 (W 0.000531898) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n513/b1` | 0.040277 ± 0.000584092 (W 0.00054962) | 0.03759 ± 0.000249574 (W 0.000232188) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.038153 ± 0.000159199 (W 0.000318711) | 0.035577 ± 0.000329379 (W 0.00163359) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 12.1904 ± 0.0501994 (W 0.022252) | 13.6561 ± 0.146741 (W 0.20402) | 8.91847 ± 0.11376 (W 0.0192574) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 9.07949 ± 0.105048 (W 0.0285503) | 10.7793 ± 0.061997 (W 0.119616) | 5.16733 ± 0.0154991 (W 0.00716849) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |
| `solve/n1024/b1 [in_place]` | 10.6826 ± 0.0621033 (W 0.0180923) | 12.3264 ± 0.185627 (W 0.203077) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.78244 ± 0.0271466 (W 0.0114819) | 9.52184 ± 0.0110313 (W 0.0552112) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.477802 ± 0.00114414 (W 0.00320198) | 0.570071 ± 0.00698912 (W 0.00844148) | 0.282463 ± 0.00220087 (W 0.00239038) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.69× slower than `lapack-mkl` |  | 0.470916 ± 0.00244096 (W 0.00204424) | 0.587592 ± 0.0194987 (W 0.020971) | 0.268711 ± 0.00247648 (W 0.00317849) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n255/b1 [in_place]` | 0.390517 ± 0.0028051 (W 0.00325286) | 0.477649 ± 0.00693414 (W 0.0102169) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.374732 ± 0.00138712 (W 0.00334408) | 0.466106 ± 0.0213311 (W 0.0209184) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.723932 ± 0.0032848 (W 0.00200286) | 0.53393 ± 0.00592464 (W 0.00942034) | 0.289637 ± 0.00224511 (W 0.00240701) | 🔴 faer-fork 1.36× slower than `faer-upstream` | 🔴 faer-fork 2.50× slower than `lapack-mkl` |  | 0.717824 ± 0.00612526 (W 0.00637643) | 0.566666 ± 0.00463895 (W 0.0266027) | 0.272737 ± 0.00232682 (W 0.00229685) | 🔴 faer-fork 1.27× slower than `faer-upstream` | 🔴 faer-fork 2.63× slower than `lapack-mkl` |  |
| `solve/n257/b1 [in_place]` | 0.399601 ± 0.00369566 (W 0.00301015) | 0.481426 ± 0.0031931 (W 0.00737741) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.379862 ± 0.00271375 (W 0.00287374) | 0.476545 ± 0.00779446 (W 0.0201474) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 3.60429 ± 0.037204 (W 0.0105224) | 2.72415 ± 0.098464 (W 0.0968422) | 1.39949 ± 0.0103465 (W 0.00338207) | 🔴 faer-fork 1.32× slower than `faer-upstream` | 🔴 faer-fork 2.58× slower than `lapack-mkl` | `!` between-start range over 5% | 3.31538 ± 0.0131078 (W 0.00872874) | 2.52656 ± 0.0706427 (W 0.051409) | 0.972789 ± 0.00322879 (W 0.00589764) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔴 faer-fork 3.41× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n511/b1 [in_place]` | 1.74032 ± 0.0129252 (W 0.00778026) | 2.02845 ± 0.00976705 (W 0.0393356) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.46583 ± 0.00557676 (W 0.00492503) | 1.90432 ± 0.0237313 (W 0.036586) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 3.21487 ± 0.0120765 (W 0.00771929) | 2.28784 ± 0.0266679 (W 0.0254179) | 1.42942 ± 0.0087345 (W 0.00569602) | 🔴 faer-fork 1.41× slower than `faer-upstream` | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 2.91873 ± 0.00957826 (W 0.00492492) | 2.13697 ± 0.0381371 (W 0.0446307) | 1.00982 ± 0.00365755 (W 0.00423169) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 2.89× slower than `lapack-mkl` |  |
| `solve/n513/b1 [in_place]` | 1.82508 ± 0.00424065 (W 0.00374644) | 2.10216 ± 0.0182201 (W 0.0307633) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.5302 ± 0.00373977 (W 0.00405628) | 1.94014 ± 0.0254992 (W 0.0662859) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 17.4162 ± 0.0866635 (W 0.0528572) | 20.8108 ± 0.0799621 (W 0.0422813) | 18.9807 ± 0.0684608 (W 0.0221499) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 9.11012 ± 0.00525193 (W 0.0107389) | 18.9351 ± 0.111457 (W 0.28033) | 13.1684 ± 0.0485515 (W 0.0099825) | 🔵 faer-fork 2.08× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.580837 ± 0.00265726 (W 0.00252206) | 1.32301 ± 0.00576347 (W 0.00552069) | 0.617355 ± 0.00093472 (W 0.00261556) | 🔵 faer-fork 2.28× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.568048 ± 0.0046772 (W 0.00248217) | 1.58393 ± 0.0033902 (W 0.0053026) | 0.535006 ± 0.00271537 (W 0.00205518) | 🔵 faer-fork 2.79× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.59888 ± 0.00164287 (W 0.00263097) | 1.36245 ± 0.0118389 (W 0.00679041) | 0.626512 ± 0.00240342 (W 0.00347376) | 🔵 faer-fork 2.28× faster than `faer-upstream` | · |  | 0.582282 ± 0.00250205 (W 0.00453765) | 1.64592 ± 0.00980859 (W 0.00517648) | 0.549111 ± 0.001168 (W 0.00356388) | 🔵 faer-fork 2.83× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 2.92347 ± 0.0021836 (W 0.00310366) | 4.45006 ± 0.0266607 (W 0.00878157) | 3.56244 ± 0.00822018 (W 0.00809105) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 1.75245 ± 0.0128585 (W 0.00578953) | 4.73862 ± 0.0257779 (W 0.0292229) | 2.14705 ± 0.00726857 (W 0.00321302) | 🔵 faer-fork 2.70× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 2.89604 ± 0.00979324 (W 0.00980339) | 4.26678 ± 0.0243719 (W 0.0116733) | 3.62001 ± 0.00545998 (W 0.00900487) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 2.04695 ± 0.00552547 (W 0.0030867) | 4.47817 ± 0.0154124 (W 0.0257328) | 2.18116 ± 0.0219436 (W 0.00723926) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 48.4456 ± 0.258984 (W 0.106177) | 49.3629 ± 0.0427026 (W 0.0559477) | - | · | - | `*` one row has no measurement here | 30.9182 ± 0.130027 (W 0.033687) | 35.6664 ± 0.176527 (W 3.16078) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`.

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.46757 ± 0.00655474 (W 0.00816395) | 2.1903 ± 0.00848513 (W 0.00555829) | - | 🔵 faer-fork 1.49× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.2941 ± 0.00397575 (W 0.00704223) | 2.1237 ± 0.00783693 (W 0.0116693) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.54555 ± 0.00452113 (W 0.0100965) | 2.28126 ± 0.00513248 (W 0.00614178) | - | 🔵 faer-fork 1.48× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.37102 ± 0.0163314 (W 0.00376043) | 2.17522 ± 0.150678 (W 0.00788815) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 7.7908 ± 0.0472815 (W 0.0143783) | 9.29706 ± 0.0318732 (W 0.0377318) | - | 🔵 faer-fork 1.19× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.54072 ± 0.014725 (W 0.0181623) | 7.39656 ± 1.0615 (W 0.738601) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` (marginal: spread 1.00 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 8.05239 ± 0.0919607 (W 0.0133583) | 8.77971 ± 0.0266999 (W 0.035875) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.05133 ± 0.178951 (W 0.0286219) | 7.26963 ± 0.0464131 (W 0.0474664) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 115.132 ± 0.264741 (W 0.556972) | 180.899 ± 0.276178 (W 0.431686) | 120.559 ± 0.0927047 (W 0.119235) | 🔵 faer-fork 1.57× faster than `faer-upstream` | · |  | 88.6857 ± 0.140277 (W 0.0662699) | 155.777 ± 0.318449 (W 0.141463) | 94.6457 ± 0.105647 (W 0.217191) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [in_place]` | 114.796 ± 0.87964 (W 0.120129) | 180.768 ± 0.346494 (W 0.408408) | - | 🔵 faer-fork 1.57× faster than `faer-upstream` | - | `*` one row has no measurement here | 88.2836 ± 0.281769 (W 0.101816) | 155.839 ± 0.452152 (W 0.441572) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.30684 ± 0.0157815 (W 0.0120038) | 10.7588 ± 0.0469233 (W 0.00894971) | 5.13484 ± 0.0258643 (W 0.00824344) | 🔵 faer-fork 2.03× faster than `faer-upstream` | · |  | 5.2611 ± 0.0351572 (W 0.00944331) | 10.7991 ± 0.0129056 (W 0.00984609) | 5.01844 ± 0.0151768 (W 0.00608552) | 🔵 faer-fork 2.05× faster than `faer-upstream` | · |  |
| `svd_values/n255/b1 [in_place]` | 5.32042 ± 0.0197915 (W 0.0203392) | 10.7457 ± 0.0140584 (W 0.0140472) | - | 🔵 faer-fork 2.02× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.27019 ± 0.0209286 (W 0.00946285) | 10.8592 ± 0.046862 (W 0.0199187) | - | 🔵 faer-fork 2.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.16214 ± 0.00416575 (W 0.00877037) | 8.12806 ± 0.0254061 (W 0.00917192) | 5.24692 ± 0.019529 (W 0.00787274) | 🔵 faer-fork 1.57× faster than `faer-upstream` | · |  | 5.03573 ± 0.0258733 (W 0.0050585) | 8.20364 ± 0.0464878 (W 0.00933948) | 5.12203 ± 0.0119894 (W 0.00481403) | 🔵 faer-fork 1.63× faster than `faer-upstream` | · |  |
| `svd_values/n257/b1 [in_place]` | 5.15957 ± 0.0108679 (W 0.0116322) | 8.10678 ± 0.0335256 (W 0.0135393) | - | 🔵 faer-fork 1.57× faster than `faer-upstream` | - | `*` one row has no measurement here | 5.04631 ± 0.0120924 (W 0.0122121) | 8.17729 ± 0.100671 (W 0.0492808) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 24.6665 ± 0.0576262 (W 0.0485984) | 40.826 ± 0.0684286 (W 0.0800282) | 19.2078 ± 0.00734254 (W 0.0323989) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 22.7912 ± 0.0285926 (W 0.0376523) | 39.3214 ± 0.147903 (W 0.394241) | 16.392 ± 0.0423493 (W 0.0197109) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [in_place]` | 24.7827 ± 0.169082 (W 0.0273806) | 40.7578 ± 0.09517 (W 0.0811874) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here | 22.8142 ± 0.112492 (W 0.0241699) | 39.2935 ± 0.0238317 (W 0.035729) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 22.0993 ± 0.0748579 (W 0.0369092) | 29.5466 ± 0.0962257 (W 0.0336482) | 19.3547 ± 0.0483827 (W 0.392744) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 19.9343 ± 0.102967 (W 0.0291941) | 27.9439 ± 0.142938 (W 0.0339054) | 16.4976 ± 0.0344845 (W 0.0412538) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [in_place]` | 22.0623 ± 0.0736485 (W 0.0232504) | 29.5829 ± 0.0636291 (W 0.0485371) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` | - | `*` one row has no measurement here | 19.9474 ± 0.0992446 (W 0.0301946) | 28.0231 ± 0.217071 (W 0.0338348) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 235.685 ± 1.13839 (W 0.494106) | 289.577 ± 1.50981 (W 2.08137) | 291.68 ± 1.09761 (W 3.79908) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 174.611 ± 0.441959 (W 0.769037) | 240.998 ± 1.90756 (W 2.10528) | 231.536 ± 4.92748 (W 4.72629) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [in_place]` | 214.055 ± 0.260591 (W 0.412466) | 267.117 ± 0.643379 (W 0.287804) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 153.553 ± 0.569277 (W 0.396552) | 221.341 ± 0.439112 (W 0.616078) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 11.3961 ± 0.049858 (W 0.0246546) | 13.6423 ± 0.0201331 (W 0.026458) | 9.75375 ± 0.0295401 (W 0.0112594) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 10.8994 ± 0.0217072 (W 0.0113117) | 13.6565 ± 0.0399823 (W 0.0228775) | 8.9793 ± 0.0149818 (W 0.0203549) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_thin/n255/b1 [in_place]` | 11.3455 ± 0.00845521 (W 0.0138503) | 13.6357 ± 0.0537504 (W 0.0145608) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.8452 ± 0.0906635 (W 0.0150938) | 13.6644 ± 0.0338379 (W 0.0203802) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 9.01523 ± 0.0120489 (W 0.0160168) | 10.1407 ± 0.0753459 (W 0.0240465) | 10.0782 ± 0.0241672 (W 0.0115369) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 8.4545 ± 0.0863201 (W 0.0301253) | 10.186 ± 0.0402753 (W 0.0285124) | 9.27874 ± 0.0152527 (W 0.0189518) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [in_place]` | 8.97759 ± 0.0223287 (W 0.0186272) | 10.0999 ± 0.0512068 (W 0.0175366) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 8.40185 ± 0.0330984 (W 0.00725904) | 10.147 ± 0.105087 (W 0.0149759) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 44.7801 ± 0.209837 (W 0.0403058) | 54.4378 ± 0.0674597 (W 0.503348) | 40.3428 ± 0.058606 (W 0.060686) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 39.126 ± 0.104007 (W 0.0291602) | 51.1258 ± 0.06901 (W 0.164046) | 32.5419 ± 0.13239 (W 0.0435174) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `svd_thin/n511/b1 [in_place]` | 44.6885 ± 0.222262 (W 0.0405148) | 54.2804 ± 0.16536 (W 0.0520292) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here | 39.2019 ± 0.0651873 (W 0.0448153) | 51.0071 ± 0.219603 (W 0.0854846) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 41.1042 ± 0.131115 (W 0.0544574) | 41.5065 ± 0.0654735 (W 0.333011) | 41.1294 ± 0.0412634 (W 0.047686) | · | · |  | 35.0798 ± 0.0389521 (W 0.0567478) | 38.1674 ± 0.0804846 (W 0.0703322) | 33.2084 ± 0.14671 (W 0.0463144) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `svd_thin/n513/b1 [in_place]` | 40.9744 ± 0.174649 (W 0.0267381) | 41.3748 ± 0.0463703 (W 0.0449661) | - | · | - | `*` one row has no measurement here | 35.0038 ± 0.0359056 (W 0.0393383) | 37.8019 ± 0.14032 (W 0.103739) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 113.751 ± 0.174976 (W 0.76086) | 114.338 ± 0.13684 (W 1.22002) | 120.584 ± 0.262872 (W 0.376518) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 89.0556 ± 0.275815 (W 0.442804) | 95.4294 ± 0.288327 (W 0.661712) | 82.387 ± 0.08508 (W 0.318624) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `eigh/n1024/b1 [in_place]` | 112.097 ± 0.262791 (W 0.113717) | 114.003 ± 0.317006 (W 0.138427) | - | · | - | `*` one row has no measurement here | 88.1571 ± 0.126204 (W 0.0341229) | 94.973 ± 0.221744 (W 0.569704) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 6.37986 ± 0.0211818 (W 0.00364327) | 6.96989 ± 0.0495063 (W 0.0154936) | 4.37813 ± 0.00419056 (W 0.00501443) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  | 6.12839 ± 0.0267176 (W 0.0108656) | 6.94824 ± 0.0640233 (W 0.0321636) | 3.74822 ± 0.00447172 (W 0.00764174) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` |  |
| `eigh/n255/b1 [in_place]` | 6.3751 ± 0.0120413 (W 0.0060438) | 6.9139 ± 0.00772116 (W 0.0186304) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.12192 ± 0.0138672 (W 0.0144885) | 6.91971 ± 0.0150938 (W 0.0239487) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 6.38183 ± 0.00635286 (W 0.00992167) | 6.98584 ± 0.00611926 (W 0.00795208) | 4.46217 ± 0.00583232 (W 0.00446326) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 6.08741 ± 0.0235521 (W 0.0053065) | 6.94805 ± 0.0455263 (W 0.0158985) | 3.83279 ± 0.0120026 (W 0.0077288) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `eigh/n257/b1 [in_place]` | 6.3625 ± 0.0296239 (W 0.0094577) | 6.89562 ± 0.00681129 (W 0.00730653) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.05709 ± 0.00757102 (W 0.00701067) | 6.92067 ± 0.00539166 (W 0.0228908) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 23.7188 ± 0.0697893 (W 0.0217638) | 25.0119 ± 0.0418851 (W 0.0459356) | 19.0497 ± 0.0399292 (W 0.0290086) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 21.3026 ± 0.0469997 (W 0.0498458) | 23.6176 ± 0.21168 (W 0.203679) | 13.2045 ± 0.0896019 (W 0.0334755) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `eigh/n511/b1 [in_place]` | 23.6288 ± 0.0160442 (W 0.0243257) | 24.993 ± 0.0262744 (W 0.0227173) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 21.1626 ± 0.03288 (W 0.0370341) | 23.5756 ± 0.0209196 (W 0.0420241) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 24.1594 ± 0.11906 (W 0.0199397) | 25.4852 ± 0.046924 (W 0.0217691) | 19.3272 ± 0.0583588 (W 0.0285249) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 21.6506 ± 0.089108 (W 0.0273157) | 23.9411 ± 0.030793 (W 0.271849) | 13.5928 ± 0.0571972 (W 0.0512797) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `eigh/n513/b1 [in_place]` | 24.1951 ± 0.13138 (W 0.0487556) | 25.5304 ± 0.166505 (W 0.0279406) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 21.644 ± 0.095296 (W 0.0289077) | 23.8615 ± 0.0397822 (W 0.0443222) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 52.78 ± 0.203906 (W 0.229004) | 45.0149 ± 0.249102 (W 0.657185) | 38.7698 ± 0.0912468 (W 0.0627391) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 41.1002 ± 0.0802842 (W 0.0745731) | 32.4647 ± 0.242383 (W 0.295069) | 21.9537 ± 0.0881577 (W 0.107096) | 🔴 faer-fork 1.27× slower than `faer-upstream` | 🔴 faer-fork 1.87× slower than `lapack-mkl` |  |
| `lu/n1024/b1 [in_place]` | 35.3059 ± 0.155852 (W 0.187758) | 82.0361 ± 1.15542 (W 1.92859) | - | 🔵 faer-fork 2.32× faster than `faer-upstream` | - | `*` one row has no measurement here | 23.4244 ± 0.0710831 (W 0.0397642) | 58.4357 ± 1.50469 (W 1.61668) | - | 🔵 faer-fork 2.49× faster than `faer-upstream` | - | `*` one row has no measurement here |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 1.94197 ± 0.00158919 (W 0.00655894) | 1.38699 ± 0.00452853 (W 0.0187786) | 0.8484 ± 0.00312755 (W 0.00471063) | 🔴 faer-fork 1.40× slower than `faer-upstream` | 🔴 faer-fork 2.29× slower than `lapack-mkl` |  | 1.84228 ± 0.0104304 (W 0.00513032) | 1.2844 ± 0.00407332 (W 0.014461) | 0.603424 ± 0.00195856 (W 0.00366979) | 🔴 faer-fork 1.43× slower than `faer-upstream` | 🔴 faer-fork 3.05× slower than `lapack-mkl` |  |
| `lu/n255/b1 [in_place]` | 1.11314 ± 0.00757567 (W 0.00354256) | 1.3335 ± 0.00315074 (W 0.0120537) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.975628 ± 0.000440508 (W 0.00323428) | 1.26864 ± 0.00388012 (W 0.0175229) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 1.84739 ± 0.00656427 (W 0.00558964) | 1.28109 ± 0.0138956 (W 0.0267991) | 0.895368 ± 0.00420871 (W 0.00266296) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  | 1.74144 ± 0.0239457 (W 0.00419069) | 1.14213 ± 0.0189046 (W 0.0217493) | 0.619794 ± 0.00228318 (W 0.00576644) | 🔴 faer-fork 1.52× slower than `faer-upstream` | 🔴 faer-fork 2.81× slower than `lapack-mkl` |  |
| `lu/n257/b1 [in_place]` | 1.14319 ± 0.00599788 (W 0.00355792) | 1.32057 ± 0.0206367 (W 0.017358) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.979902 ± 0.00262593 (W 0.00329443) | 1.23168 ± 0.0234167 (W 0.0180703) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 9.77945 ± 0.0549223 (W 0.0284313) | 6.79567 ± 0.0793344 (W 0.102949) | 5.15017 ± 0.00841138 (W 0.00801473) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔴 faer-fork 1.90× slower than `lapack-mkl` |  | 8.56403 ± 0.0763955 (W 0.0279354) | 5.35264 ± 0.0345822 (W 0.0230863) | 2.88264 ± 0.010198 (W 0.00802554) | 🔴 faer-fork 1.60× slower than `faer-upstream` | 🔴 faer-fork 2.97× slower than `lapack-mkl` |  |
| `lu/n511/b1 [in_place]` | 5.55677 ± 0.0195964 (W 0.0129702) | 6.27194 ± 0.0366205 (W 0.0981595) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.97679 ± 0.0054445 (W 0.0100932) | 4.98484 ± 0.0327644 (W 0.0381853) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 9.65383 ± 0.0773826 (W 0.0273565) | 6.58106 ± 0.0235632 (W 0.0905547) | 5.26381 ± 0.0160215 (W 0.00967271) | 🔴 faer-fork 1.47× slower than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 8.32122 ± 0.126425 (W 0.0166902) | 5.02123 ± 0.0260192 (W 0.108205) | 2.95089 ± 0.0103142 (W 0.0107472) | 🔴 faer-fork 1.66× slower than `faer-upstream` | 🔴 faer-fork 2.82× slower than `lapack-mkl` |  |
| `lu/n513/b1 [in_place]` | 5.73006 ± 0.0418254 (W 0.0163315) | 6.33749 ± 0.0563439 (W 0.101962) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.09816 ± 0.00362875 (W 0.00704542) | 5.04804 ± 0.0557353 (W 0.0473783) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 155.108 ± 0.736916 (W 0.904533) | 154.097 ± 0.908384 (W 0.431304) | - | · | - | `*` one row has no measurement here | 96.2851 ± 0.902329 (W 0.695831) | 96.8773 ± 0.960995 (W 0.410897) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [in_place]` | 137.404 ± 0.404895 (W 0.69808) | 161.086 ± 0.875419 (W 0.468414) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here | 77.1501 ± 0.195292 (W 0.988889) | 99.3288 ± 0.380684 (W 0.406776) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 4.08332 ± 0.00985027 (W 0.0103896) | 5.75162 ± 0.0220418 (W 0.00788224) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.75233 ± 0.00494636 (W 0.012746) | 5.74287 ± 0.0609054 (W 0.0145679) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [in_place]` | 1.98069 ± 0.0205396 (W 0.00930313) | 4.26415 ± 0.00716012 (W 0.0121707) | - | 🔵 faer-fork 2.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.60732 ± 0.0127554 (W 0.00424953) | 4.30637 ± 0.0246648 (W 0.0115122) | - | 🔵 faer-fork 2.68× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 2.71547 ± 0.0145452 (W 0.00558727) | 4.45236 ± 0.0707872 (W 0.0390749) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.38659 ± 0.00390801 (W 0.0104477) | 4.38995 ± 0.033394 (W 0.0107907) | - | 🔵 faer-fork 1.84× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [in_place]` | 2.02612 ± 0.00957879 (W 0.00450398) | 4.40932 ± 0.0159476 (W 0.007825) | - | 🔵 faer-fork 2.18× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.65938 ± 0.129299 (W 0.00556951) | 4.42041 ± 0.00805016 (W 0.00382737) | - | 🔵 faer-fork 2.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 20.6742 ± 0.0638051 (W 0.0269257) | 24.8059 ± 0.0620252 (W 0.0415496) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 17.1353 ± 0.0842499 (W 0.0345394) | 22.4904 ± 0.0508126 (W 0.0224384) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [in_place]` | 11.1564 ± 0.0607642 (W 0.0209057) | 19.0766 ± 0.114996 (W 0.0286631) | - | 🔵 faer-fork 1.71× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.30871 ± 0.0424847 (W 0.0149069) | 16.654 ± 0.0585426 (W 0.0268805) | - | 🔵 faer-fork 2.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 15.1888 ± 0.0892238 (W 0.0248321) | 19.0048 ± 0.115329 (W 0.049835) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 11.4515 ± 0.0367113 (W 0.0546625) | 16.664 ± 0.0270493 (W 0.0235637) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [in_place]` | 11.307 ± 0.0595612 (W 0.0270205) | 19.1896 ± 0.107642 (W 0.0197135) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.46312 ± 0.952103 (W 0.140203) | 16.7914 ± 0.0703011 (W 0.0138514) | - | 🔵 faer-fork 2.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 19.5183 ± 0.136464 (W 0.177542) | 20.2771 ± 0.0666746 (W 0.30678) | 19.957 ± 0.0765588 (W 0.0573158) | · | · |  | 13.4673 ± 0.227294 (W 0.268866) | 13.9526 ± 0.159237 (W 0.160974) | 11.3672 ± 0.0314857 (W 0.0372896) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |
| `cholesky/n1024/b1 [in_place]` | 19.992 ± 0.107279 (W 0.0153234) | 21.0694 ± 0.206017 (W 0.219636) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here | 13.7007 ± 0.0422892 (W 0.016216) | 13.0105 ± 0.210236 (W 0.255451) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.664247 ± 0.00455239 (W 0.00364786) | 0.737359 ± 0.009681 (W 0.0091134) | 0.500219 ± 0.00078123 (W 0.00897118) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.603833 ± 0.00169096 (W 0.00225895) | 0.719262 ± 0.00303916 (W 0.0189385) | 0.341112 ± 0.00118376 (W 0.00288174) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |
| `cholesky/n255/b1 [in_place]` | 1.55089 ± 0.00442435 (W 0.00476037) | 1.67362 ± 0.0060781 (W 0.00804799) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.49856 ± 0.00308191 (W 0.00366738) | 1.19423 ± 0.00240253 (W 0.125841) | - | 🔴 faer-fork 1.25× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.615541 ± 0.00247918 (W 0.00446447) | 0.704928 ± 0.00472678 (W 0.0109128) | 0.522393 ± 0.0106669 (W 0.00903267) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 0.54769 ± 0.00196373 (W 0.00206798) | 0.660228 ± 0.0117103 (W 0.018675) | 0.34985 ± 0.00500475 (W 0.00666551) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `cholesky/n257/b1 [in_place]` | 1.57141 ± 0.00416426 (W 0.00347784) | 1.69845 ± 0.010294 (W 0.114803) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here | 1.49973 ± 0.00492502 (W 0.00346902) | 1.16973 ± 0.00895114 (W 0.140488) | - | 🔴 faer-fork 1.28× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 2.88389 ± 0.0156329 (W 0.00788559) | 3.14992 ± 0.0977455 (W 0.137473) | 2.64176 ± 0.0107651 (W 0.0116084) | 🔵 faer-fork 1.09× faster than `faer-upstream` (marginal: spread 0.69 of the difference) | 🔴 faer-fork 1.09× slower than `lapack-mkl` | `!` between-start range over 5% | 2.31296 ± 0.0197635 (W 0.0133611) | 2.483 ± 0.0192102 (W 0.0476534) | 1.47353 ± 0.00347797 (W 0.0097985) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `cholesky/n511/b1 [in_place]` | 4.68741 ± 0.012674 (W 0.00596917) | 5.00913 ± 0.0845061 (W 0.0933942) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.05607 ± 0.00817378 (W 0.0131463) | 3.54041 ± 0.095595 (W 0.136427) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 2.79634 ± 0.0058453 (W 0.00953053) | 3.03535 ± 0.0760855 (W 0.0728719) | 2.74794 ± 0.00287671 (W 0.00893352) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 2.17707 ± 0.0239535 (W 0.00582585) | 2.34396 ± 0.0179035 (W 0.0207899) | 1.53495 ± 0.00395186 (W 0.00803891) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  |
| `cholesky/n513/b1 [in_place]` | 4.68658 ± 0.0206676 (W 0.00700273) | 5.06327 ± 0.180494 (W 0.114495) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.04404 ± 0.00354073 (W 0.00521648) | 3.44549 ± 0.12684 (W 0.215402) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.194753 ± 0.00220538 (W 0.00283779) | 0.205172 ± 0.00162753 (W 0.00370502) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.135112 ± 0.00159082 (W 0.000905577) | 0.15021 ± 0.00147287 (W 0.00184783) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.022051 ± 5.03322e-05 (W 0.000116838) | 0.023844 ± 6.55006e-05 (W 7.79744e-05) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.021821 ± 0.000195945 (W 0.000119299) | 0.023744 ± 0.000229776 (W 5.41969e-05) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n257/b1` | 0.022131 ± 7.02377e-05 (W 0.000138996) | 0.024285 ± 7.29178e-05 (W 9.35414e-05) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.021711 ± 3.64737e-05 (W 6.37275e-05) | 0.023975 ± 6.02522e-05 (W 0.000119793) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n511/b1` | 0.055725 ± 0.000113715 (W 0.000218136) | 0.088597 ± 0.00123914 (W 0.00178887) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.050926 ± 0.000401546 (W 0.000345583) | 0.088397 ± 0.000913609 (W 0.000540725) | - | 🔵 faer-fork 1.74× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n513/b1` | 0.055263 ± 0.000268664 (W 0.000519508) | 0.061737 ± 0.000642358 (W 0.00226001) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.051396 ± 0.00145639 (W 0.000260001) | 0.057989 ± 0.000746983 (W 0.000512138) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 39.3117 ± 0.068026 (W 0.155298) | 43.8722 ± 0.141906 (W 0.617745) | 37.0474 ± 0.273543 (W 0.106161) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 27.4646 ± 0.065856 (W 0.0672457) | 32.0687 ± 0.214909 (W 0.183019) | 21.1769 ± 0.0326176 (W 0.0882753) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  |
| `solve/n1024/b1 [in_place]` | 35.1899 ± 0.0438487 (W 0.116001) | 63.696 ± 1.03268 (W 1.45839) | - | 🔵 faer-fork 1.81× faster than `faer-upstream` | - | `*` one row has no measurement here | 22.8336 ± 0.0453942 (W 0.0289964) | 47.5755 ± 0.160072 (W 0.392759) | - | 🔵 faer-fork 2.08× faster than `faer-upstream` | - | `*` one row has no measurement here |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 1.87224 ± 0.00147439 (W 0.0072134) | 1.27515 ± 0.0090304 (W 0.0113586) | 0.810966 ± 0.00404745 (W 0.00279041) | 🔴 faer-fork 1.47× slower than `faer-upstream` | 🔴 faer-fork 2.31× slower than `lapack-mkl` |  | 1.76823 ± 0.00447654 (W 0.00618398) | 1.16375 ± 0.0127294 (W 0.0119655) | 0.603505 ± 0.00314004 (W 0.00671366) | 🔴 faer-fork 1.52× slower than `faer-upstream` | 🔴 faer-fork 2.93× slower than `lapack-mkl` |  |
| `solve/n255/b1 [in_place]` | 1.11267 ± 0.000599641 (W 0.00403504) | 1.33449 ± 0.0170735 (W 0.0136343) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.970404 ± 0.00085753 (W 0.00290932) | 1.25431 ± 0.00643156 (W 0.0103022) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 1.86399 ± 0.0131261 (W 0.00470379) | 1.26608 ± 0.0219957 (W 0.0255206) | 0.85393 ± 0.00367572 (W 0.00179583) | 🔴 faer-fork 1.47× slower than `faer-upstream` | 🔴 faer-fork 2.18× slower than `lapack-mkl` |  | 1.73781 ± 0.0161471 (W 0.00568277) | 1.14304 ± 0.0123108 (W 0.0163119) | 0.618971 ± 0.00305089 (W 0.00438849) | 🔴 faer-fork 1.52× slower than `faer-upstream` | 🔴 faer-fork 2.81× slower than `lapack-mkl` |  |
| `solve/n257/b1 [in_place]` | 1.14449 ± 0.00426855 (W 0.00502657) | 1.32275 ± 0.0111474 (W 0.0222538) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.969953 ± 0.00264766 (W 0.00287268) | 1.24306 ± 0.0140549 (W 0.0193167) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 9.74828 ± 0.058968 (W 0.0203381) | 6.70815 ± 0.0803922 (W 0.144043) | 5.08989 ± 0.00647477 (W 0.00833178) | 🔴 faer-fork 1.45× slower than `faer-upstream` | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  | 8.34572 ± 0.0662334 (W 0.0217357) | 5.26578 ± 0.0144068 (W 0.0328838) | 2.91437 ± 0.0128687 (W 0.00803394) | 🔴 faer-fork 1.58× slower than `faer-upstream` | 🔴 faer-fork 2.86× slower than `lapack-mkl` |  |
| `solve/n511/b1 [in_place]` | 5.55525 ± 0.0249018 (W 0.0159161) | 6.25874 ± 0.0212494 (W 0.126796) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.91839 ± 0.0189553 (W 0.0187973) | 5.14361 ± 0.0608485 (W 0.027363) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 9.80051 ± 0.0764631 (W 0.0206337) | 6.62349 ± 0.0336561 (W 0.0924749) | 5.17868 ± 0.0127186 (W 0.00970969) | 🔴 faer-fork 1.48× slower than `faer-upstream` | 🔴 faer-fork 1.89× slower than `lapack-mkl` |  | 8.35809 ± 0.082453 (W 0.0346865) | 5.05033 ± 0.0105012 (W 0.0565741) | 2.98033 ± 0.00615504 (W 0.00768733) | 🔴 faer-fork 1.65× slower than `faer-upstream` | 🔴 faer-fork 2.80× slower than `lapack-mkl` |  |
| `solve/n513/b1 [in_place]` | 5.72387 ± 0.0171248 (W 0.00888479) | 6.34953 ± 0.0497963 (W 0.0943317) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 4.03179 ± 0.0205802 (W 0.00542259) | 5.03941 ± 0.0127982 (W 0.0437587) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 63.9394 ± 0.0628685 (W 0.131671) | 117.584 ± 0.498218 (W 0.154119) | 73.1944 ± 0.223791 (W 0.0940797) | 🔵 faer-fork 1.84× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 35.1617 ± 0.139961 (W 0.0284339) | 100.256 ± 0.914566 (W 1.24345) | 42.0689 ± 0.268238 (W 0.216251) | 🔵 faer-fork 2.85× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 1.61997 ± 0.00190852 (W 0.0045837) | 3.47568 ± 0.0118211 (W 0.00629844) | 1.60244 ± 0.00187063 (W 0.0040259) | 🔵 faer-fork 2.15× faster than `faer-upstream` | · |  | 1.31357 ± 0.0451652 (W 0.00902274) | 3.57129 ± 0.014073 (W 0.0200908) | 1.61964 ± 0.000433696 (W 0.00293473) | 🔵 faer-fork 2.72× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n257/b1` | 1.69167 ± 0.00185568 (W 0.0043201) | 3.54499 ± 0.0113825 (W 0.00406023) | 1.65893 ± 0.0107122 (W 0.00590041) | 🔵 faer-fork 2.10× faster than `faer-upstream` | · |  | 1.35418 ± 0.00419166 (W 0.00759388) | 3.64947 ± 0.00617005 (W 0.0315888) | 1.67565 ± 0.0025456 (W 0.00346002) | 🔵 faer-fork 2.69× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 9.43771 ± 0.0029305 (W 0.0234702) | 15.6602 ± 0.0178297 (W 0.0587199) | 10.9949 ± 0.0397303 (W 0.0169512) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 5.04553 ± 0.0200953 (W 0.00884124) | 14.2251 ± 0.0493773 (W 0.0905726) | 5.58261 ± 0.00973866 (W 0.00639299) | 🔵 faer-fork 2.82× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 9.65118 ± 0.0191891 (W 0.0149736) | 16.8822 ± 0.0384022 (W 0.0554606) | 11.1934 ± 0.0108863 (W 0.020913) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 5.72815 ± 0.0137249 (W 0.0130736) | 14.3863 ± 0.165263 (W 0.142895) | 5.73805 ± 0.0171492 (W 0.00927959) | 🔵 faer-fork 2.51× faster than `faer-upstream` | · |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 167.019 ± 0.620535 (W 0.22166) | 177.12 ± 0.952982 (W 1.22619) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 102.011 ± 0.320699 (W 0.174737) | 125.359 ± 2.66563 (W 3.93536) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`.

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 4.22757 ± 0.00922179 (W 0.0214237) | 5.08598 ± 0.0103129 (W 0.0194041) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.27735 ± 0.0171679 (W 0.0106472) | 4.4934 ± 0.432186 (W 0.263174) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 4.29148 ± 0.0105835 (W 0.00943723) | 5.22168 ± 0.0240417 (W 0.0132021) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.34123 ± 0.0109615 (W 0.0113955) | 5.04228 ± 0.477924 (W 0.189341) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 25.4998 ± 0.0137662 (W 0.0517206) | 26.7921 ± 0.025785 (W 0.0277675) | - | · | - | `*` one row has no measurement here | 16.5027 ± 0.0877603 (W 0.0415799) | 18.332 ± 2.7552 (W 0.350277) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 25.9653 ± 0.141122 (W 0.0368732) | 27.504 ± 0.109822 (W 0.158498) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 17.4538 ± 0.13722 (W 0.0243634) | 21.6373 ± 2.23016 (W 1.96823) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 315.359 ± 1.03758 (W 3.09806) | 363.446 ± 0.647156 (W 3.9538) | 360.293 ± 1.63282 (W 2.06183) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 194.166 ± 0.713912 (W 0.424603) | 246.901 ± 0.839712 (W 3.38998) | 227.822 ± 0.265021 (W 1.3229) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [in_place]` | 315.507 ± 1.35775 (W 0.793701) | 367.211 ± 1.63236 (W 0.567389) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 193.336 ± 0.376763 (W 0.378831) | 246.652 ± 0.341151 (W 0.562471) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 7.86522 ± 0.985004 (W 0.0174101) | 16.3686 ± 0.058303 (W 0.0440938) | 7.61321 ± 0.0118279 (W 0.018839) | 🔵 faer-fork 2.08× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 7.36863 ± 0.00761191 (W 0.0162183) | 16.3153 ± 0.150143 (W 0.0510494) | 6.1683 ± 0.0246419 (W 0.012759) | 🔵 faer-fork 2.21× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  |
| `svd_values/n255/b1 [in_place]` | 7.81494 ± 0.00842816 (W 0.00725806) | 16.516 ± 0.0362702 (W 0.0508819) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.3656 ± 0.0266837 (W 0.00673037) | 16.6464 ± 0.147802 (W 0.0372356) | - | 🔵 faer-fork 2.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 7.59808 ± 0.0646532 (W 0.0155131) | 13.1221 ± 0.207538 (W 0.0201711) | 7.7488 ± 0.00377547 (W 0.00550193) | 🔵 faer-fork 1.73× faster than `faer-upstream` | · |  | 7.00253 ± 0.00346573 (W 0.0164988) | 12.7662 ± 0.258112 (W 0.0194026) | 6.2622 ± 0.0224827 (W 0.013559) | 🔵 faer-fork 1.82× faster than `faer-upstream` | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  |
| `svd_values/n257/b1 [in_place]` | 7.46269 ± 0.0129094 (W 0.0132925) | 12.8065 ± 0.0182264 (W 0.0248383) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here | 6.96517 ± 0.0413997 (W 0.00832904) | 12.7765 ± 0.279771 (W 0.029353) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 40.8147 ± 0.135437 (W 0.0754352) | 57.1219 ± 0.194673 (W 0.0841928) | 40.2784 ± 0.00944934 (W 0.0359248) | 🔵 faer-fork 1.40× faster than `faer-upstream` | · |  | 33.2665 ± 0.0911625 (W 0.103346) | 50.6665 ± 0.0988859 (W 0.0709155) | 27.5993 ± 0.0758516 (W 0.04343) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [in_place]` | 40.9638 ± 0.122408 (W 0.0366365) | 56.9182 ± 0.122531 (W 0.07116) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here | 33.4795 ± 0.301636 (W 0.32559) | 50.5777 ± 0.0490636 (W 0.0940839) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 39.2547 ± 0.0820225 (W 0.0377722) | 47.4136 ± 0.435935 (W 0.0730407) | 40.6017 ± 0.128851 (W 0.0293407) | 🔵 faer-fork 1.21× faster than `faer-upstream` | · |  | 31.0418 ± 0.372486 (W 0.059218) | 41.2539 ± 0.264963 (W 0.0484508) | 27.818 ± 0.0381474 (W 0.0219961) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [in_place]` | 38.8301 ± 0.0950323 (W 0.0565469) | 47.5591 ± 0.0745288 (W 0.0815812) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.8653 ± 0.109641 (W 0.0446349) | 41.063 ± 0.0833089 (W 0.0562036) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 577.282 ± 1.8067 (W 0.928032) | 618.002 ± 1.13799 (W 0.994338) | 726.365 ± 1.52756 (W 2.51149) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 364.435 ± 2.39289 (W 1.42824) | 433.656 ± 3.05917 (W 6.80724) | 476.564 ± 1.14376 (W 3.81035) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [in_place]` | 533.297 ± 0.922908 (W 0.619581) | 573.185 ± 1.10276 (W 1.51928) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here | 320.647 ± 0.358351 (W 0.855898) | 394.494 ± 2.05813 (W 8.11372) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 16.4887 ± 0.0467825 (W 0.030254) | 21.7726 ± 0.0666013 (W 0.0479282) | 17.6684 ± 0.0502545 (W 0.0773198) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 14.5016 ± 0.0183235 (W 0.0132977) | 21.2922 ± 0.077936 (W 0.102422) | 13.8617 ± 0.0201483 (W 0.0761094) | 🔵 faer-fork 1.47× faster than `faer-upstream` | · |  |
| `svd_thin/n255/b1 [in_place]` | 16.3981 ± 0.0323157 (W 0.0277141) | 21.5969 ± 0.0399556 (W 0.0201374) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here | 14.4448 ± 0.0216872 (W 0.012096) | 21.2836 ± 0.074401 (W 0.0372242) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 13.9531 ± 0.0627316 (W 0.0253819) | 17.2921 ± 0.0527855 (W 0.0264036) | 17.9985 ± 0.01161 (W 0.0953841) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 11.8698 ± 0.0307909 (W 0.0239772) | 16.7454 ± 0.0232989 (W 0.124165) | 14.128 ± 0.140985 (W 0.207567) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [in_place]` | 13.8241 ± 0.015578 (W 0.0230075) | 17.2097 ± 0.032663 (W 0.0611406) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here | 11.7616 ± 0.0228833 (W 0.0186841) | 16.6573 ± 0.027198 (W 0.0395628) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 77.2143 ± 0.149134 (W 0.104897) | 88.1624 ± 0.0503062 (W 1.09869) | 91.2478 ± 0.0892728 (W 0.15367) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 57.9967 ± 0.114287 (W 0.0765835) | 73.6086 ± 0.598905 (W 0.670345) | 63.212 ± 0.24446 (W 0.190268) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [in_place]` | 76.7936 ± 0.178478 (W 0.111951) | 86.0722 ± 0.12625 (W 0.25617) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here | 58.0991 ± 0.0494279 (W 0.361717) | 73.4804 ± 0.187826 (W 0.316376) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 74.6824 ± 0.353404 (W 0.0487873) | 77.3094 ± 0.113919 (W 1.05387) | 92.4354 ± 0.135833 (W 0.221715) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 54.8212 ± 0.182853 (W 0.0755569) | 62.1289 ± 0.233939 (W 0.321455) | 64.0973 ± 0.205444 (W 0.356018) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [in_place]` | 73.9362 ± 0.0960504 (W 0.128192) | 75.2832 ± 0.210359 (W 0.199378) | - | · | - | `*` one row has no measurement here | 54.7264 ± 0.137992 (W 0.0490897) | 61.7175 ± 0.0898978 (W 0.212215) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 244.595 ± 0.190801 (W 0.55598) | 252.279 ± 0.55318 (W 2.30619) | 357.7 ± 0.995187 (W 0.849743) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 166.218 ± 0.27391 (W 0.36127) | 190.096 ± 0.886392 (W 1.46251) | 225.748 ± 0.567431 (W 0.535253) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [in_place]` | 234.127 ± 0.303848 (W 0.257882) | 240.466 ± 0.326312 (W 0.404883) | - | · | - | `*` one row has no measurement here | 155.59 ± 0.286565 (W 0.374459) | 177.87 ± 0.586488 (W 1.79931) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 8.70841 ± 0.0163745 (W 0.0108387) | 11.3831 ± 0.0408993 (W 0.00830908) | 10.0291 ± 0.0152179 (W 0.0167155) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 7.73092 ± 0.00742051 (W 0.021873) | 11.1577 ± 0.0405819 (W 0.0389334) | 8.15996 ± 0.0310299 (W 0.0291391) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [in_place]` | 8.64489 ± 0.0164431 (W 0.00772548) | 11.2951 ± 0.0354751 (W 0.0144697) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.67267 ± 0.00146627 (W 0.00586671) | 11.1266 ± 0.0459196 (W 0.03671) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 8.69167 ± 0.0506419 (W 0.00815419) | 11.429 ± 0.0510498 (W 0.0162664) | 9.59066 ± 0.0121544 (W 0.0268493) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 7.71153 ± 0.00519006 (W 0.00787677) | 11.1517 ± 0.0498636 (W 0.0534063) | 7.68349 ± 0.0583759 (W 0.0541255) | 🔵 faer-fork 1.45× faster than `faer-upstream` | · |  |
| `eigh/n257/b1 [in_place]` | 8.63433 ± 0.0370625 (W 0.0129399) | 11.3558 ± 0.0293156 (W 0.00907576) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.69642 ± 0.0222216 (W 0.0221867) | 11.1206 ± 0.0170206 (W 0.0418899) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 39.3404 ± 0.0139501 (W 0.0363662) | 44.8072 ± 0.0416193 (W 0.0701113) | 53.1734 ± 0.136548 (W 0.12633) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 30.3842 ± 0.0493944 (W 0.0263038) | 39.1526 ± 0.180796 (W 0.323371) | 37.6844 ± 0.131801 (W 0.153071) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [in_place]` | 39.2013 ± 0.0482552 (W 0.0705539) | 44.6069 ± 0.0721696 (W 0.0379312) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.2017 ± 0.0323739 (W 0.0289772) | 38.7186 ± 0.0694298 (W 0.152552) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 39.8576 ± 0.0415886 (W 0.0227947) | 45.5132 ± 0.026657 (W 0.0563598) | 53.6741 ± 0.0620723 (W 0.0904956) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 30.7911 ± 0.0956595 (W 0.0580754) | 39.2463 ± 0.119802 (W 0.307897) | 38.1181 ± 0.108994 (W 0.19265) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [in_place]` | 39.7738 ± 0.0351537 (W 0.0384826) | 45.3682 ± 0.0296526 (W 0.054976) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.6887 ± 0.0403675 (W 0.0297111) | 39.0131 ± 0.101234 (W 0.184606) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 47.5924 ± 0.22211 (W 0.0909472) | 37.0484 ± 0.121189 (W 0.288705) | 37.7366 ± 0.123363 (W 0.0264986) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 36.0356 ± 0.12209 (W 0.0624468) | 24.9725 ± 0.0825276 (W 0.0753861) | 21.0751 ± 0.0279713 (W 0.0704487) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔴 faer-fork 1.71× slower than `lapack-mkl` |  |
| `lu/n1024/b1 [in_place]` | 32.1338 ± 0.123464 (W 0.0305641) | 34.8396 ± 0.354918 (W 0.296981) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 20.3817 ± 0.0789472 (W 0.0365686) | 22.2299 ± 0.122594 (W 0.0781541) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |

### lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 1.78305 ± 0.00535954 (W 0.00906219) | 1.35388 ± 0.012816 (W 0.0137569) | 0.794268 ± 0.00173171 (W 0.00306033) | 🔴 faer-fork 1.32× slower than `faer-upstream` | 🔴 faer-fork 2.24× slower than `lapack-mkl` |  | 1.68946 ± 0.014556 (W 0.00458681) | 1.28397 ± 0.00317571 (W 0.00692299) | 0.56402 ± 0.00386607 (W 0.00360655) | 🔴 faer-fork 1.32× slower than `faer-upstream` | 🔴 faer-fork 3.00× slower than `lapack-mkl` |  |
| `lu/n255/b1 [in_place]` | 1.00993 ± 0.00423673 (W 0.004793) | 1.16575 ± 0.00734249 (W 0.0151269) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.904744 ± 0.00483986 (W 0.00246655) | 1.06979 ± 0.00451402 (W 0.0160538) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 1.6786 ± 0.00965179 (W 0.00531847) | 1.2836 ± 0.00967789 (W 0.0200905) | 0.835075 ± 0.0035425 (W 0.00277365) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔴 faer-fork 2.01× slower than `lapack-mkl` |  | 1.5696 ± 0.00186622 (W 0.00675382) | 1.1437 ± 0.00764025 (W 0.0142596) | 0.57545 ± 0.00125913 (W 0.003773) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 2.73× slower than `lapack-mkl` |  |
| `lu/n257/b1 [in_place]` | 1.02647 ± 0.00687252 (W 0.00324726) | 1.1646 ± 0.00489692 (W 0.0310076) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.888924 ± 0.00257882 (W 0.00248413) | 1.0403 ± 0.002141 (W 0.0223907) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 8.79426 ± 0.0103243 (W 0.0117341) | 6.43161 ± 0.058347 (W 0.092787) | 4.83788 ± 0.0144054 (W 0.0126254) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 1.82× slower than `lapack-mkl` |  | 7.40673 ± 0.0470537 (W 0.035543) | 5.06485 ± 0.0107098 (W 0.0327791) | 2.71613 ± 0.00332876 (W 0.0109986) | 🔴 faer-fork 1.46× slower than `faer-upstream` | 🔴 faer-fork 2.73× slower than `lapack-mkl` |  |
| `lu/n511/b1 [in_place]` | 5.08905 ± 0.0161991 (W 0.00702496) | 5.67085 ± 0.0245141 (W 0.129806) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.71514 ± 0.00769962 (W 0.00581982) | 4.27474 ± 0.0179435 (W 0.0329779) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 8.65124 ± 0.0305309 (W 0.0320803) | 6.29342 ± 0.0493826 (W 0.126978) | 4.97296 ± 0.0112336 (W 0.00870712) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 1.74× slower than `lapack-mkl` |  | 7.32115 ± 0.0317455 (W 0.0320847) | 4.74923 ± 0.013085 (W 0.0395356) | 2.77705 ± 0.00729528 (W 0.00200463) | 🔴 faer-fork 1.54× slower than `faer-upstream` | 🔴 faer-fork 2.64× slower than `lapack-mkl` |  |
| `lu/n513/b1 [in_place]` | 5.17598 ± 0.00415358 (W 0.00709507) | 5.82341 ± 0.0601236 (W 0.0892824) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.78911 ± 0.00536465 (W 0.00348022) | 4.19394 ± 0.0516847 (W 0.0627046) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 151.087 ± 0.894801 (W 1.28536) | 145.25 ± 0.529928 (W 0.649624) | - | · | - | `*` one row has no measurement here | 91.3331 ± 0.187094 (W 0.368418) | 87.3338 ± 0.309805 (W 0.341543) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [in_place]` | 142.23 ± 0.5165 (W 0.258484) | 151.362 ± 0.0711718 (W 0.491439) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here | 77.1857 ± 0.622394 (W 0.236343) | 89.5617 ± 0.293291 (W 0.623024) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 3.88631 ± 0.0168433 (W 0.0149613) | 5.73196 ± 0.0315533 (W 0.00697836) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.58731 ± 0.0121205 (W 0.0111834) | 5.67515 ± 0.0249925 (W 0.0113363) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [in_place]` | 1.86242 ± 0.00239729 (W 0.00692319) | 4.30368 ± 0.0344573 (W 0.00939559) | - | 🔵 faer-fork 2.31× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.50888 ± 0.0158927 (W 0.00371146) | 4.26161 ± 0.0216157 (W 0.00316284) | - | 🔵 faer-fork 2.82× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 2.54827 ± 0.0106188 (W 0.0064661) | 4.34224 ± 0.0351197 (W 0.00914081) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.20896 ± 0.0078895 (W 0.00397773) | 4.36611 ± 0.0275355 (W 0.0104853) | - | 🔵 faer-fork 1.98× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [in_place]` | 1.89872 ± 0.000602 (W 0.0065656) | 4.42379 ± 0.030063 (W 0.0066607) | - | 🔵 faer-fork 2.33× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.54731 ± 0.0119956 (W 0.00454223) | 4.40977 ± 0.0463887 (W 0.00571035) | - | 🔵 faer-fork 2.85× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 19.7224 ± 0.033199 (W 0.0391819) | 24.563 ± 0.0326935 (W 0.0354541) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 16.2225 ± 0.0167146 (W 0.0274537) | 22.3187 ± 0.111508 (W 0.0290925) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [in_place]` | 10.737 ± 0.0249772 (W 0.0150673) | 18.9389 ± 0.048152 (W 0.0274899) | - | 🔵 faer-fork 1.76× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.05137 ± 0.0113006 (W 0.0195719) | 16.6131 ± 0.0773483 (W 0.0242386) | - | 🔵 faer-fork 2.36× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 14.0326 ± 0.0388201 (W 0.038758) | 18.6699 ± 0.0490065 (W 0.0242112) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.4085 ± 0.0913663 (W 0.0204638) | 16.3942 ± 0.0518266 (W 0.0237378) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [in_place]` | 10.8676 ± 0.0828121 (W 0.0225946) | 19.2979 ± 0.0485742 (W 0.0239271) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.14086 ± 0.0201447 (W 0.0108918) | 16.7072 ± 0.0752943 (W 0.0229477) | - | 🔵 faer-fork 2.34× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 16.8078 ± 0.0287578 (W 0.0228556) | 17.416 ± 0.375311 (W 0.248248) | 19.7131 ± 0.0309345 (W 0.0404737) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 10.9736 ± 0.0215542 (W 0.0144333) | 11.2784 ± 0.0123846 (W 0.133002) | 10.9273 ± 0.0483407 (W 0.0376717) | · | · |  |
| `cholesky/n1024/b1 [in_place]` | 15.0642 ± 0.00648233 (W 0.0109622) | 15.7615 ± 0.406336 (W 0.436278) | - | · | - | `*` one row has no measurement here | 9.18755 ± 0.0166638 (W 0.0213656) | 9.38199 ± 0.0792323 (W 0.121376) | - | · | - | `*` one row has no measurement here |

### cholesky, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.659422 ± 0.00256283 (W 0.00443087) | 0.736408 ± 0.0032073 (W 0.00488169) | 0.443305 ± 0.00731435 (W 0.00903109) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 0.600937 ± 0.00155092 (W 0.00284416) | 0.718911 ± 0.00533291 (W 0.0151249) | 0.300469 ± 0.00290696 (W 0.00288898) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |
| `cholesky/n255/b1 [in_place]` | 0.568499 ± 0.0005501 (W 0.0023021) | 0.65821 ± 0.000677403 (W 0.00589222) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.510159 ± 0.00179333 (W 0.00474461) | 0.637886 ± 0.00108128 (W 0.00961343) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.619808 ± 0.00652449 (W 0.00420194) | 0.705409 ± 0.00818148 (W 0.00860795) | 0.464435 ± 0.000713029 (W 0.0070617) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.543741 ± 0.000626538 (W 0.00335876) | 0.673012 ± 0.00468191 (W 0.0132628) | 0.304807 ± 0.00165317 (W 0.00939921) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  |
| `cholesky/n257/b1 [in_place]` | 0.544977 ± 0.00212326 (W 0.00284575) | 0.633875 ± 0.00727708 (W 0.0120273) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.476336 ± 0.00152399 (W 0.00402727) | 0.597702 ± 0.0106339 (W 0.0211333) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 2.82441 ± 0.00311524 (W 0.00813543) | 3.09524 ± 0.0133121 (W 0.0678097) | 2.47236 ± 0.00816157 (W 0.0109549) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 2.25495 ± 0.0326232 (W 0.00562725) | 2.43116 ± 0.038666 (W 0.00943393) | 1.35753 ± 0.00269303 (W 0.00873317) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.66× slower than `lapack-mkl` |  |
| `cholesky/n511/b1 [in_place]` | 2.43443 ± 0.00362709 (W 0.00348252) | 2.85444 ± 0.0755803 (W 0.116564) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.82105 ± 0.015744 (W 0.00352442) | 2.03852 ± 0.00485177 (W 0.0508204) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 2.75027 ± 0.0396406 (W 0.00679556) | 2.97457 ± 0.0687362 (W 0.111558) | 2.57191 ± 0.0152216 (W 0.00951302) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 2.12245 ± 0.0130366 (W 0.00642015) | 2.29606 ± 0.0152319 (W 0.05614) | 1.41307 ± 0.00553616 (W 0.0133207) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `cholesky/n513/b1 [in_place]` | 2.39537 ± 0.00473102 (W 0.00385379) | 2.6882 ± 0.143897 (W 0.138029) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.74173 ± 0.00480995 (W 0.00517702) | 1.99089 ± 0.011018 (W 0.0500377) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.212038 ± 0.0022838 (W 0.00326602) | 0.229941 ± 0.00700091 (W 0.00468909) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.154047 ± 0.000724846 (W 0.00204795) | 0.161731 ± 0.00387075 (W 0.00165589) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/1024`.

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.022061 ± 0.000166934 (W 0.000284193) | 0.023694 ± 9.59705e-05 (W 0.000136015) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.022753 ± 0.000297232 (W 0.000121907) | 0.023484 ± 0.000213854 (W 6.96419e-05) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n257/b1` | 0.022602 ± 0.000198109 (W 0.00016991) | 0.023754 ± 0.000193521 (W 8.18535e-05) | - | · | - | `*` one row has no measurement here | 0.022803 ± 0.000147852 (W 0.000121447) | 0.023955 ± 0.000188813 (W 9.03881e-05) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n511/b1` | 0.058098 ± 0.00126052 (W 0.000314288) | 0.088545 ± 0.000413946 (W 0.00215411) | - | 🔵 faer-fork 1.52× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.056576 ± 0.000392457 (W 0.00035201) | 0.088026 ± 0.000892652 (W 0.000714998) | - | 🔵 faer-fork 1.56× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n513/b1` | 0.059801 ± 0.000966413 (W 0.000465694) | 0.066624 ± 0.000911472 (W 0.000251166) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.056145 ± 0.00135144 (W 0.000511479) | 0.063569 ± 0.000300361 (W 0.000446571) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/255`, `triangular_solve/257`, `triangular_solve/511`, `triangular_solve/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 34.8783 ± 0.0697695 (W 0.0308131) | 37.2479 ± 0.318923 (W 0.442206) | 34.7137 ± 0.129366 (W 0.082749) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  | 22.8334 ± 0.0473337 (W 0.015491) | 24.8256 ± 0.117141 (W 0.104771) | 18.9639 ± 0.158548 (W 0.0794233) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `solve/n1024/b1 [in_place]` | 31.6663 ± 0.0534187 (W 0.0457817) | 34.0398 ± 0.219209 (W 0.290119) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here | 20.1336 ± 0.0142453 (W 0.0352987) | 22.2154 ± 0.0686255 (W 0.0864087) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here |

### solve, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 1.71783 ± 0.0110309 (W 0.0096373) | 1.26245 ± 0.0123602 (W 0.0189775) | 0.75204 ± 0.00514989 (W 0.00421021) | 🔴 faer-fork 1.36× slower than `faer-upstream` | 🔴 faer-fork 2.28× slower than `lapack-mkl` |  | 1.61161 ± 0.0183583 (W 0.00882798) | 1.15283 ± 0.0142151 (W 0.0169249) | 0.555393 ± 0.00490714 (W 0.00436473) | 🔴 faer-fork 1.40× slower than `faer-upstream` | 🔴 faer-fork 2.90× slower than `lapack-mkl` |  |
| `solve/n255/b1 [in_place]` | 1.01647 ± 0.00776817 (W 0.00315744) | 1.15368 ± 0.00991711 (W 0.0130024) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.89837 ± 0.000164564 (W 0.0035311) | 1.05705 ± 0.0105824 (W 0.0145156) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 1.71758 ± 0.00204798 (W 0.00639984) | 1.26442 ± 0.018019 (W 0.0178809) | 0.79177 ± 0.00414859 (W 0.00101131) | 🔴 faer-fork 1.36× slower than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  | 1.58312 ± 0.00457021 (W 0.00466698) | 1.15423 ± 0.00391962 (W 0.0135198) | 0.571092 ± 0.00277064 (W 0.00359952) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 2.77× slower than `lapack-mkl` |  |
| `solve/n257/b1 [in_place]` | 1.02107 ± 0.00237572 (W 0.00182907) | 1.18975 ± 0.0140002 (W 0.0154188) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.884564 ± 0.00146489 (W 0.00169524) | 1.04275 ± 0.0136041 (W 0.0208296) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 8.78503 ± 0.0888692 (W 0.017531) | 6.3733 ± 0.07095 (W 0.0793038) | 4.79644 ± 0.0134225 (W 0.0154582) | 🔴 faer-fork 1.38× slower than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 7.28246 ± 0.0488136 (W 0.0124379) | 4.9652 ± 0.0268788 (W 0.0409605) | 2.71874 ± 0.00290708 (W 0.00861469) | 🔴 faer-fork 1.47× slower than `faer-upstream` | 🔴 faer-fork 2.68× slower than `lapack-mkl` |  |
| `solve/n511/b1 [in_place]` | 5.07506 ± 0.0289748 (W 0.0164983) | 5.74982 ± 0.0251844 (W 0.0830691) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.67938 ± 0.0027918 (W 0.00754168) | 4.25352 ± 0.0165372 (W 0.0113852) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 8.73692 ± 0.071529 (W 0.026387) | 6.30799 ± 0.106658 (W 0.122566) | 4.85242 ± 0.0219601 (W 0.0150726) | 🔴 faer-fork 1.39× slower than `faer-upstream` | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  | 7.33942 ± 0.0456996 (W 0.0147924) | 4.77254 ± 0.0102075 (W 0.0541674) | 2.76461 ± 0.00634919 (W 0.00512706) | 🔴 faer-fork 1.54× slower than `faer-upstream` | 🔴 faer-fork 2.65× slower than `lapack-mkl` |  |
| `solve/n513/b1 [in_place]` | 5.16799 ± 0.0188132 (W 0.0114001) | 5.71524 ± 0.0568211 (W 0.12809) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.74872 ± 0.00753071 (W 0.00410925) | 4.17708 ± 0.00906394 (W 0.0372929) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 60.389 ± 0.154676 (W 0.399887) | 66.0981 ± 0.190237 (W 0.119426) | 72.8021 ± 0.109953 (W 0.115716) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 32.0915 ± 0.156173 (W 0.0968553) | 52.7961 ± 0.314206 (W 1.00411) | 40.9014 ± 0.258988 (W 0.0963326) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

### qr_factor, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 1.52518 ± 0.00440404 (W 0.00360772) | 2.59156 ± 0.0105187 (W 0.00451294) | 1.55225 ± 0.00175476 (W 0.00672405) | 🔵 faer-fork 1.70× faster than `faer-upstream` | · |  | 1.2377 ± 0.0455258 (W 0.00655499) | 2.70845 ± 0.00907524 (W 0.0197595) | 1.58164 ± 0.00299654 (W 0.00473186) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n257/b1` | 1.56954 ± 0.00363955 (W 0.00450745) | 2.62916 ± 0.00895992 (W 0.00568142) | 1.60298 ± 0.00708035 (W 0.0027173) | 🔵 faer-fork 1.68× faster than `faer-upstream` | · |  | 1.2724 ± 0.0054583 (W 0.00238728) | 2.74682 ± 0.023122 (W 0.0135552) | 1.63655 ± 0.00676616 (W 0.00463559) | 🔵 faer-fork 2.16× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 8.93722 ± 0.0303616 (W 0.00868558) | 10.9239 ± 0.0460204 (W 0.0287688) | 10.6324 ± 0.0325883 (W 0.0290102) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 4.72968 ± 0.00960647 (W 0.0109513) | 9.94261 ± 0.0804347 (W 0.0910173) | 5.42893 ± 0.00312467 (W 0.0126236) | 🔵 faer-fork 2.10× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 9.04308 ± 0.012048 (W 0.0163719) | 11.1506 ± 0.0274979 (W 0.0112852) | 10.8033 ± 0.0175029 (W 0.00775205) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 5.31488 ± 0.0199697 (W 0.0113794) | 10.0266 ± 0.0510278 (W 0.114837) | 5.55603 ± 0.00515824 (W 0.00384389) | 🔵 faer-fork 1.89× faster than `faer-upstream` | · |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 161.363 ± 0.682077 (W 0.264855) | 167.294 ± 3.13731 (W 2.71425) | - | · | - | `*` one row has no measurement here | 96.1386 ± 0.0146911 (W 0.133554) | 119.718 ± 4.31498 (W 5.16069) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`.

### qr, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 4.03952 ± 0.0106252 (W 0.00616186) | 5.05459 ± 0.0215036 (W 0.0104256) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.10582 ± 0.00893484 (W 0.0229898) | 4.19775 ± 0.477788 (W 0.0415984) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 4.15092 ± 0.0144343 (W 0.00955852) | 5.16883 ± 0.0671509 (W 0.0123416) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.20116 ± 0.0219351 (W 0.00542611) | 4.30721 ± 0.130951 (W 0.407704) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 24.4881 ± 0.0210301 (W 0.0381728) | 26.4691 ± 0.0477692 (W 0.0836724) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 15.5529 ± 0.0361599 (W 0.0599922) | 21.1889 ± 1.50317 (W 1.95761) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 25.009 ± 0.0300516 (W 0.129554) | 27.0525 ± 0.735343 (W 0.0415001) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here | 16.4658 ± 0.022345 (W 0.0145191) | 21.3314 ± 1.48815 (W 1.28258) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 309.505 ± 0.624773 (W 2.9362) | 356.053 ± 0.659671 (W 3.47022) | 437.101 ± 1.56231 (W 1.14503) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 187.364 ± 0.214808 (W 0.271425) | 238.893 ± 0.961639 (W 3.14815) | 253.948 ± 1.51229 (W 0.721817) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [in_place]` | 306.072 ± 0.489844 (W 0.697595) | 357.735 ± 1.58447 (W 0.653749) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here | 187.281 ± 1.22891 (W 0.89709) | 237.466 ± 0.396929 (W 0.250756) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_values, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 7.88146 ± 0.0638848 (W 0.0113698) | 16.4085 ± 0.206233 (W 0.0314844) | 7.49543 ± 0.0194716 (W 0.00519482) | 🔵 faer-fork 2.08× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  | 7.38885 ± 0.106983 (W 0.00862104) | 16.3705 ± 0.0406878 (W 0.0351671) | 6.11041 ± 0.00974159 (W 0.00896178) | 🔵 faer-fork 2.22× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_values/n255/b1 [in_place]` | 7.8581 ± 0.0491285 (W 0.0122856) | 16.5027 ± 0.0830529 (W 0.0239344) | - | 🔵 faer-fork 2.10× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.36177 ± 0.0190934 (W 0.0147443) | 16.4826 ± 0.0894646 (W 0.0387478) | - | 🔵 faer-fork 2.24× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 7.56339 ± 0.0207483 (W 0.0173733) | 12.8168 ± 0.177284 (W 0.029855) | 7.70574 ± 0.00920537 (W 0.0120633) | 🔵 faer-fork 1.69× faster than `faer-upstream` | · |  | 7.03589 ± 0.00773014 (W 0.0133821) | 12.8981 ± 0.196853 (W 0.0126219) | 6.21385 ± 0.0309765 (W 0.015074) | 🔵 faer-fork 1.83× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  |
| `svd_values/n257/b1 [in_place]` | 7.52015 ± 0.0407678 (W 0.00706626) | 12.8095 ± 0.192548 (W 0.0339818) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.01076 ± 0.0172212 (W 0.0129601) | 13.2024 ± 0.231118 (W 0.0408847) | - | 🔵 faer-fork 1.88× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 40.6811 ± 0.122712 (W 0.0453672) | 56.8488 ± 0.31602 (W 0.110263) | 39.8392 ± 0.0970041 (W 0.0340086) | 🔵 faer-fork 1.40× faster than `faer-upstream` | · |  | 33.1854 ± 0.183505 (W 0.0737608) | 50.4947 ± 0.0852251 (W 0.370057) | 27.3645 ± 0.0427662 (W 0.0348637) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [in_place]` | 41.0137 ± 0.206896 (W 0.0708811) | 56.6065 ± 0.16381 (W 0.133593) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here | 33.047 ± 0.569307 (W 0.0363497) | 50.4808 ± 0.100221 (W 0.21111) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 38.7482 ± 0.0843571 (W 0.406808) | 47.3336 ± 0.0463897 (W 0.0833632) | 40.3452 ± 0.123767 (W 0.0379788) | 🔵 faer-fork 1.22× faster than `faer-upstream` | · |  | 30.7392 ± 0.0687737 (W 0.0440612) | 40.9145 ± 0.0856719 (W 0.133205) | 27.7231 ± 0.0670301 (W 0.0479121) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [in_place]` | 38.6395 ± 0.0400806 (W 0.0231863) | 47.3327 ± 0.11856 (W 0.163502) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.629 ± 0.125181 (W 0.0179353) | 40.6308 ± 0.239396 (W 0.039415) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 569.416 ± 0.863725 (W 2.17832) | 609.374 ± 0.64833 (W 3.96193) | 792.102 ± 3.43265 (W 1.72175) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 358.448 ± 1.47602 (W 1.38095) | 428.847 ± 7.05931 (W 6.05452) | 496.96 ± 1.17911 (W 1.91664) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [in_place]` | 526.386 ± 1.62999 (W 0.73868) | 564.52 ± 2.07388 (W 1.08524) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here | 312.982 ± 0.62875 (W 0.6069) | 390.611 ± 1.80828 (W 2.86378) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |

### svd_thin, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 16.4379 ± 0.141773 (W 0.0347621) | 21.7033 ± 0.077474 (W 0.0884314) | 15.7084 ± 0.0173999 (W 0.0204824) | 🔵 faer-fork 1.32× faster than `faer-upstream` | · |  | 14.4695 ± 0.0318864 (W 0.0461287) | 21.4133 ± 0.0621601 (W 0.153159) | 12.0061 ± 0.0399414 (W 0.0365096) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_thin/n255/b1 [in_place]` | 16.3216 ± 0.0719092 (W 0.0194459) | 21.5965 ± 0.0286505 (W 0.0529361) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here | 14.3384 ± 0.039559 (W 0.028869) | 21.3347 ± 0.0427234 (W 0.0487931) | - | 🔵 faer-fork 1.49× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 13.8878 ± 0.0500141 (W 0.0189725) | 17.2282 ± 0.00519476 (W 0.0505432) | 15.9862 ± 0.029774 (W 0.0203027) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 11.801 ± 0.0308609 (W 0.0209457) | 16.7936 ± 0.0790944 (W 0.0613095) | 12.2151 ± 0.0439734 (W 0.0513202) | 🔵 faer-fork 1.42× faster than `faer-upstream` | · |  |
| `svd_thin/n257/b1 [in_place]` | 13.7788 ± 0.0363909 (W 0.0178039) | 17.1772 ± 0.0410916 (W 0.0124567) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here | 11.7154 ± 0.0319025 (W 0.0134291) | 16.7242 ± 0.0544403 (W 0.0499493) | - | 🔵 faer-fork 1.43× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 77.6409 ± 0.408698 (W 0.0582814) | 88.0841 ± 0.116262 (W 1.15203) | 82.5095 ± 0.33926 (W 0.0554837) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 58.1064 ± 0.314668 (W 0.0644188) | 73.3509 ± 0.0816056 (W 0.600302) | 54.6994 ± 0.0764596 (W 0.0658115) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `svd_thin/n511/b1 [in_place]` | 76.5755 ± 0.117212 (W 0.423835) | 85.8769 ± 0.103791 (W 0.145083) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here | 57.9476 ± 0.517768 (W 0.401122) | 73.0511 ± 0.101562 (W 0.363337) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 73.8089 ± 0.0653189 (W 0.0689706) | 77.123 ± 0.119708 (W 1.13335) | 83.5315 ± 0.0433847 (W 0.049087) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 54.7802 ± 0.151851 (W 0.136131) | 62.1236 ± 0.10678 (W 0.434142) | 55.2551 ± 0.215093 (W 0.0878704) | 🔵 faer-fork 1.13× faster than `faer-upstream` | · |  |
| `svd_thin/n513/b1 [in_place]` | 73.6024 ± 0.110894 (W 0.0440633) | 75.2609 ± 0.0354337 (W 0.0708223) | - | · | - | `*` one row has no measurement here | 54.4414 ± 0.110281 (W 0.0771984) | 61.5558 ± 0.0713274 (W 0.426556) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 241.817 ± 0.543288 (W 0.832851) | 248.955 ± 0.3812 (W 2.52619) | 355.257 ± 1.87657 (W 0.665299) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 163.789 ± 0.376153 (W 0.375725) | 185.788 ± 0.539458 (W 1.51926) | 223.623 ± 0.476136 (W 2.20416) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [in_place]` | 231.073 ± 0.1952 (W 0.380894) | 238.045 ± 0.244135 (W 0.254271) | - | · | - | `*` one row has no measurement here | 153.292 ± 0.552656 (W 0.341199) | 176.035 ± 1.41218 (W 2.13071) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here |

### eigh, linalg-boundary

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 8.70507 ± 0.0638871 (W 0.0130489) | 11.3443 ± 0.0211598 (W 0.0225534) | 9.94724 ± 0.0409974 (W 0.021462) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 7.72144 ± 0.0286902 (W 0.00792163) | 11.1066 ± 0.0283418 (W 0.0309817) | 8.05651 ± 0.0298304 (W 0.0186668) | 🔵 faer-fork 1.44× faster than `faer-upstream` | · |  |
| `eigh/n255/b1 [in_place]` | 8.66883 ± 0.0209514 (W 0.00674669) | 11.3139 ± 0.0265748 (W 0.0166313) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.66732 ± 0.0197187 (W 0.010429) | 11.0877 ± 0.0224492 (W 0.0298325) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 8.65853 ± 0.0332638 (W 0.00585526) | 11.3687 ± 0.0313015 (W 0.0100747) | 10.1061 ± 0.0202728 (W 0.0285149) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 7.70146 ± 0.0129407 (W 0.0083062) | 11.1261 ± 0.059653 (W 0.0224854) | 8.18974 ± 0.339647 (W 0.0341467) | 🔵 faer-fork 1.44× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `eigh/n257/b1 [in_place]` | 8.65795 ± 0.0458451 (W 0.00874145) | 11.3305 ± 0.0127692 (W 0.0123483) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here | 7.68065 ± 0.0293931 (W 0.00953788) | 11.115 ± 0.0157089 (W 0.0428502) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 39.3081 ± 0.0749017 (W 0.029999) | 44.7733 ± 0.0307629 (W 0.0290567) | 52.791 ± 0.0662815 (W 0.175906) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  | 30.3072 ± 0.0532641 (W 0.0186914) | 38.9097 ± 0.127365 (W 0.527396) | 37.4182 ± 0.0707231 (W 0.17319) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [in_place]` | 39.1083 ± 0.0486008 (W 0.0483226) | 44.5769 ± 0.0322081 (W 0.0281707) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.1604 ± 0.0330024 (W 0.0296004) | 38.6635 ± 0.105695 (W 0.209488) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 39.7039 ± 0.0704798 (W 0.0225264) | 45.4523 ± 0.0693637 (W 0.0349751) | 53.1368 ± 0.0582192 (W 0.141809) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  | 30.6895 ± 0.0517762 (W 0.0216335) | 39.4402 ± 0.0620395 (W 0.736525) | 37.6038 ± 0.106328 (W 0.131392) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [in_place]` | 39.7749 ± 0.11872 (W 0.0560338) | 45.3308 ± 0.0582864 (W 0.400097) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.6862 ± 0.435581 (W 0.412926) | 38.9511 ± 0.0831203 (W 0.137943) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.5932 ± 0.166764 (W 0.00976558) | 17.5622 ± 0.0131613 (W 0.0130532) | 20.7511 ± 0.0484366 (W 0.0449277) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 9.01113 ± 0.020852 (W 0.0103235) | 9.0086 ± 0.00769324 (W 0.0182185) | 11.5621 ± 0.0930537 (W 0.0517571) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 17.5771 ± 0.0244381 (W 0.0133738) | 17.5675 ± 0.00861818 (W 0.0154059) | 20.6677 ± 0.0368678 (W 0.0270294) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 9.0186 ± 1.63125 (W 0.00887925) | 9.00937 ± 0.0283563 (W 0.0147257) | 11.5364 ± 0.0840004 (W 0.0583983) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 69.8765 ± 0.240695 (W 0.0739385) | 69.975 ± 0.0395879 (W 0.110112) | 110.925 ± 0.139626 (W 0.14738) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 35.2812 ± 0.107139 (W 0.0220637) | 35.3068 ± 0.0948715 (W 0.0292731) | 44.822 ± 0.495823 (W 0.342621) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 69.9013 ± 0.247624 (W 0.0513624) | 69.8965 ± 0.10096 (W 0.085793) | 110.846 ± 0.167257 (W 0.183466) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 35.2806 ± 0.134748 (W 0.0247568) | 35.3219 ± 0.128461 (W 0.0177607) | 45.2551 ± 0.351659 (W 0.258761) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `5d66fe6adc69ea1ecc3ecfdc57e1658229b506ca`
- toolkit commit: `d487991f2fa2e1a151f78389c5ef449a614e750c`
- measured binary SHA-256: `27c07ca9fee3595513452bdbb1ad19e2b8ff08c27d26818fd56d6cf833189fde`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels-large --checkout extern/t4a-faer --upstream ./extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --dtypes f64,c64 --reps 5 --aa 3 --prime-ms 250 --label pub-325e482-20261113-large1024-mkl --no-publish --threads 4,8 --regimes linalg-large,gemm-large,linalg-boundary --shapes 1024,1024x1024x1024,255,257,511,513`
- raw data: `data/results/zen5-cpu/faer-kernels-large/20261113T220035Z-pub-325e482-20261113-large1024-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `faer-upstream` as built in this run: `faer-upstream` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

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
