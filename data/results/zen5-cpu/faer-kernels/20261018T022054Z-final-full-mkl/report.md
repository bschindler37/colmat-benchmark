# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-18T04:42:34.572396Z`
- colmat (fork, measured) commit: `2240b076a03011b2f128988fecf2967c4b1dda1c`, colmat version `0.24.4`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.92%, worst 292.18% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 403 of 3684 engine cells exceed 5% and carry `!`; median within-process relative SD 0.51%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002354 ± 2.3094e-05 (W 1.95269e-05) | 0.002324 ± 5.7735e-06 (W 9.28978e-06) | 0.004478 ± 6.35085e-06 (W 4.53674e-05) | · | 🔵 faer-fork 1.90× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002344 ± 1.52753e-05 (W 1.67988e-05) | 0.010289 ± 0.000217332 (W 0.000830094) | 0.00524 ± 0.000180103 (W 6.68581e-05) | 🔵 faer-fork 4.39× faster than `faer-upstream` | 🔵 faer-fork 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002325 ± 1.70392e-05 (W 1.18025e-05) | 0.013405 ± 0.000806196 (W 0.00124278) | 0.004869 ± 0.000235318 (W 0.000144296) | 🔵 faer-fork 5.77× faster than `faer-upstream` | 🔵 faer-fork 2.09× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017142 ± 5.2915e-05 (W 2.34521e-05) | 0.017112 ± 0.000121244 (W 1.78885e-05) | 0.024245 ± 0.000160053 (W 2.09356e-05) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017182 ± 4.16333e-05 (W 3.20936e-05) | 0.024225 ± 0.00238595 (W 0.00355242) | 0.014066 ± 0.000144777 (W 0.000182594) | 🔵 faer-fork 1.41× faster than `faer-upstream` (marginal: spread 0.64 of the difference) | 🔴 faer-fork 1.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.017172 ± 6.86319e-05 (W 2.63496e-05) | 0.018926 ± 0.000472144 (W 0.00172525) | 0.009739 ± 0.000314681 (W 0.000156143) | 🔵 faer-fork 1.10× faster than `faer-upstream` (marginal: spread 0.98 of the difference) | 🔴 faer-fork 1.76× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056686 ± 5.7735e-05 (W 4.96991e-05) | 0.056725 ± 4.51774e-05 (W 3.42053e-05) | 0.062697 ± 0.000261382 (W 0.000101751) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.051426 ± 0.00918659 (W 0.0113834) | 0.047368 ± 0.00511635 (W 0.0150239) | 0.022312 ± 0.000435613 (W 0.000174572) | · | 🔴 faer-fork 2.30× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.032791 ± 0.00291379 (W 0.00227463) | 0.035757 ± 0.00408293 (W 0.00133635) | 0.014798 ± 6.0803e-05 (W 0.000251098) | · | 🔴 faer-fork 2.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.13368 ± 0.000114159 (W 0.00125606) | 0.133759 ± 6.48254e-05 (W 0.00128933) | 0.166851 ± 0.00123155 (W 0.00105513) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.056787 ± 0.00759715 (W 0.016292) | 0.078798 ± 0.012225 (W 0.0218155) | 0.056895 ± 0.00033759 (W 0.00020429) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.083303 ± 0.0208271 (W 0.0282503) | 0.07587 ± 0.015554 (W 0.0246899) | 0.032831 ± 0.000539861 (W 0.000295667) | · | 🔴 faer-fork 2.54× slower than `lapack-mkl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.451558 ± 0.00143395 (W 0.00201468) | 0.452042 ± 0.00136074 (W 0.0023503) | 0.480235 ± 0.000828138 (W 0.0016094) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.153117 ± 0.0118323 (W 0.0169741) | 0.156121 ± 0.00801408 (W 0.0157229) | 0.135884 ± 0.00038526 (W 0.00163234) | · | · | `!` between-start range over 5% | 0.184459 ± 0.0258109 (W 0.0368955) | 0.184514 ± 0.0169322 (W 0.0281928) | 0.073768 ± 0.000527216 (W 0.000201083) | · | 🔴 faer-fork 2.50× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07627 ± 0.00262911 (W 0.00263169) | 1.07143 ± 0.00358999 (W 0.00179945) | 1.20867 ± 0.00909261 (W 0.00304305) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.308688 ± 0.00133367 (W 0.00460214) | 0.308248 ± 0.00382912 (W 0.00833497) | 0.343141 ± 0.000860162 (W 0.00225025) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.208338 ± 0.00993801 (W 0.0302008) | 0.236504 ± 0.0198754 (W 0.0333907) | 0.178946 ± 0.000466904 (W 0.00186024) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 3.616 ± 0.00260218 (W 0.0101519) | 3.61782 ± 0.00447755 (W 0.0033853) | 3.72241 ± 0.0111295 (W 0.00498178) | · | · |  | 0.930657 ± 0.00247418 (W 0.00442809) | 0.931963 ± 0.00464061 (W 0.0024646) | 1.00351 ± 0.00268381 (W 0.00191054) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.556768 ± 0.00728196 (W 0.0138288) | 0.563467 ± 0.00409095 (W 0.0139243) | 0.513413 ± 0.00207903 (W 0.00172098) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.60265 ± 0.00906581 (W 0.0100345) | 8.59844 ± 0.0270494 (W 0.00862401) | 9.94986 ± 0.0538057 (W 0.00744593) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 2.24459 ± 0.00230954 (W 0.00420232) | 2.24138 ± 0.00517418 (W 0.00803604) | 2.91311 ± 0.0766178 (W 0.0118902) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 1.19604 ± 0.0029912 (W 0.0133652) | 1.19598 ± 0.00677352 (W 0.0129342) | 1.51654 ± 0.013669 (W 0.00424002) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.4059 ± 0.0268068 (W 0.051362) | 29.409 ± 0.0197269 (W 0.0259634) | 30.4943 ± 0.0577834 (W 0.0346377) | · | · |  | 7.52557 ± 0.0101639 (W 0.0209221) | 7.521 ± 0.0130766 (W 0.0401754) | 8.49528 ± 0.00883395 (W 0.0148481) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.93312 ± 0.00744473 (W 0.0135567) | 3.92262 ± 0.0491948 (W 0.0052977) | 4.67932 ± 0.0293079 (W 0.0116377) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.27139 ± 0.0172576 (W 0.00953524) | 1.26132 ± 0.00924519 (W 0.00376172) | 1.67012 ± 0.0902396 (W 0.00598352) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5% | 0.436628 ± 0.0038306 (W 0.00377433) | 0.43374 ± 0.00350339 (W 0.00396185) | 0.420484 ± 0.0101341 (W 0.00430218) | · | · |  | 0.438187 ± 0.00297194 (W 0.00425754) | 0.43758 ± 0.00147313 (W 0.00438184) | 0.256573 ± 0.00955723 (W 0.00322455) | · | 🔴 faer-fork 1.71× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 1.07928 ± 0.00339396 (W 0.00683004) | 1.07494 ± 0.00612087 (W 0.00911776) | 1.51267 ± 0.0137499 (W 0.0137906) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.334393 ± 0.0022791 (W 0.00374061) | 0.336507 ± 0.00251934 (W 0.00555434) | 0.429431 ± 0.0409166 (W 0.00342486) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.21329 ± 0.00156605 (W 0.00379753) | 0.212809 ± 0.00117429 (W 0.00573861) | 0.288712 ± 0.000595509 (W 0.0019189) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.08382 ± 0.00216757 (W 0.00211719) | 1.08153 ± 0.00268991 (W 0.00184321) | 1.54754 ± 0.00377699 (W 0.00293541) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.309991 ± 0.00325272 (W 0.0099928) | 0.316643 ± 0.00808331 (W 0.00576895) | 0.392965 ± 0.00270678 (W 0.0029132) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 0.166828 ± 0.0192241 (W 0.02231) | 0.194529 ± 0.00410344 (W 0.0138914) | 0.198211 ± 0.000515559 (W 0.00296502) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.12697 ± 0.00593026 (W 0.00216863) | 1.12995 ± 0.00736598 (W 0.00322821) | 1.2322 ± 0.00656717 (W 0.00327457) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.310241 ± 0.00263247 (W 0.00418844) | 0.309902 ± 0.00203293 (W 0.00349869) | 0.334136 ± 0.00558498 (W 0.00259062) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.180216 ± 0.00226396 (W 0.00263421) | 0.180378 ± 0.00211561 (W 0.00430419) | 0.174245 ± 0.00244216 (W 0.00193438) | · | · |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002344 ± 0 (W 1.6559e-05) | 0.002354 ± 2.0664e-05 (W 1.6772e-05) | 0.004488 ± 6.35085e-06 (W 1.93468e-05) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002324 ± 1.95021e-05 (W 1.76153e-05) | 0.010009 ± 0.000161967 (W 0.00100098) | 0.005269 ± 0.000198908 (W 6.76846e-05) | 🔵 faer-fork 4.31× faster than `faer-upstream` | 🔵 faer-fork 2.27× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002344 ± 5.85947e-05 (W 1.63493e-05) | 0.013495 ± 7.80833e-05 (W 0.000914138) | 0.004839 ± 9.07377e-05 (W 0.000167366) | 🔵 faer-fork 5.76× faster than `faer-upstream` | 🔵 faer-fork 2.06× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017092 ± 5.18684e-05 (W 1.64317e-05) | 0.017102 ± 4.78226e-05 (W 2.38747e-05) | 0.024425 ± 2.94449e-05 (W 9.08807e-05) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017142 ± 9.45163e-05 (W 2.30217e-05) | 0.024416 ± 0.00054341 (W 0.00176389) | 0.014237 ± 5.2915e-05 (W 0.000111706) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017212 ± 0.000116895 (W 3.05827e-05) | 0.019356 ± 0.000201636 (W 0.00165294) | 0.009828 ± 0.000151327 (W 0.000178079) | 🔵 faer-fork 1.12× faster than `faer-upstream` (marginal: spread 0.77 of the difference) | 🔴 faer-fork 1.75× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056826 ± 1.73205e-05 (W 0.00114442) | 0.056796 ± 6.4291e-05 (W 0.00103168) | 0.062726 ± 7.15844e-05 (W 5.36656e-05) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.051867 ± 0.0104794 (W 0.0176151) | 0.047669 ± 0.00622603 (W 0.0136486) | 0.022341 ± 0.000320188 (W 0.000181417) | · | 🔴 faer-fork 2.32× slower than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.030848 ± 0.000189033 (W 0.00188871) | 0.030517 ± 0.00105095 (W 0.000983653) | 0.014838 ± 3.10966e-05 (W 0.000187479) | · | 🔴 faer-fork 2.08× slower than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133712 ± 7.95131e-05 (W 0.00117679) | 0.133809 ± 0.000293655 (W 0.0011374) | 0.167872 ± 0.000310421 (W 0.00143023) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.07645 ± 0.0170934 (W 0.0221512) | 0.082302 ± 0.0106446 (W 0.0203098) | 0.055422 ± 0.000496504 (W 0.000239742) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 0.080841 ± 0.0196624 (W 0.0228542) | 0.082925 ± 0.00304264 (W 0.0211401) | 0.031939 ± 0.000161125 (W 0.000179625) | · | 🔴 faer-fork 2.53× slower than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.450922 ± 0.000485507 (W 0.00183707) | 0.453522 ± 0.00118223 (W 0.00165198) | 0.483388 ± 0.00157801 (W 0.00186449) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.14909 ± 0.00735808 (W 0.0101401) | 0.143724 ± 0.0184948 (W 0.0140895) | 0.135148 ± 0.000239646 (W 0.00152123) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` (marginal: spread 0.99 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.153582 ± 0.0265241 (W 0.0257454) | 0.15774 ± 0.0117793 (W 0.0249646) | 0.074157 ± 0.000298431 (W 0.000381728) | · | 🔴 faer-fork 2.07× slower than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07343 ± 0.00319581 (W 0.00133705) | 1.07304 ± 0.000857927 (W 0.000510324) | 1.2058 ± 0.00983765 (W 0.00241322) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.302215 ± 0.00503719 (W 0.00623216) | 0.309501 ± 0.00467797 (W 0.00728244) | 0.342379 ± 0.00162621 (W 0.00181689) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 0.202701 ± 0.0210894 (W 0.0303896) | 0.231054 ± 0.0137069 (W 0.041112) | 0.179043 ± 0.000516746 (W 0.00187128) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 3.6149 ± 0.00311635 (W 0.00348074) | 3.61479 ± 0.00443401 (W 0.00335174) | 3.72729 ± 0.0111322 (W 0.00779704) | · | · |  | 0.927734 ± 0.0036114 (W 0.00448044) | 0.929855 ± 0.00425865 (W 0.00351488) | 1.00138 ± 0.000829957 (W 0.00277407) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.561874 ± 0.00362554 (W 0.0119303) | 0.566272 ± 0.00709583 (W 0.0118306) | 0.515759 ± 0.00128477 (W 0.00236111) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.6114 ± 0.0122617 (W 0.0140446) | 8.62249 ± 0.0163252 (W 0.00911727) | 9.82366 ± 0.0232834 (W 0.0231078) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 2.24611 ± 0.00414752 (W 0.00789371) | 2.23033 ± 0.00398735 (W 0.00605293) | 2.83437 ± 0.129937 (W 0.0113419) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5% | 1.19614 ± 0.00501744 (W 0.011881) | 1.20002 ± 0.00539751 (W 0.0165021) | 1.5238 ± 0.0107506 (W 0.00464843) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.4749 ± 0.0277957 (W 0.0589897) | 29.4438 ± 0.0254565 (W 0.0227297) | 30.5476 ± 0.0985044 (W 0.0351709) | · | · |  | 7.52097 ± 0.0121995 (W 0.0161638) | 7.52521 ± 0.0175154 (W 0.01498) | 8.46445 ± 0.0335384 (W 0.0318088) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.93726 ± 0.0104696 (W 0.0244513) | 3.92757 ± 0.00799661 (W 0.0223265) | 4.67702 ± 0.0178547 (W 0.0235985) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.03275 ± 0.0153065 (W 0.00133665) | 1.04038 ± 0.0169822 (W 0.00311273) | 2.64279 ± 0.00960507 (W 0.00816618) | · | 🔵 faer-fork 2.56× faster than `lapack-mkl` |  | 0.702297 ± 0.0129717 (W 0.0215853) | 0.695826 ± 0.0125635 (W 0.0224574) | 0.646081 ± 0.00295996 (W 0.00278084) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 1.1456 ± 0.0071783 (W 0.0226135) | 1.12749 ± 0.0416725 (W 0.0340772) | 0.348209 ± 0.00337602 (W 0.00418066) | · | 🔴 faer-fork 3.29× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 1.09093 ± 0.00536652 (W 0.00644672) | 1.09349 ± 0.0107605 (W 0.00410395) | 1.42352 ± 0.00642015 (W 0.0086721) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 0.321413 ± 0.00391532 (W 0.00296849) | 0.322882 ± 0.000978716 (W 0.00328554) | 0.433482 ± 0.00260624 (W 0.00202661) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.202914 ± 0.00237677 (W 0.00227311) | 0.202116 ± 0.000621425 (W 0.00287245) | 0.296272 ± 0.00207843 (W 0.0199085) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.13003 ± 0.00594033 (W 0.00185831) | 1.13103 ± 0.00587265 (W 0.00322324) | 1.23481 ± 0.01751 (W 0.00246248) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.312964 ± 0.00138283 (W 0.00354369) | 0.314556 ± 0.000237159 (W 0.00423244) | 0.333004 ± 0.00401576 (W 0.00216912) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.182701 ± 0.00588386 (W 0.00378709) | 0.181425 ± 0.00320301 (W 0.00524406) | 0.177852 ± 0.000728755 (W 0.0013022) | · | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.0886 ± 0.00251561 (W 0.000812481) | 1.08856 ± 0.00394394 (W 0.00233794) | 1.53748 ± 0.0166894 (W 0.00154392) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 0.302837 ± 0.0095656 (W 0.00730413) | 0.308776 ± 0.00288038 (W 0.00853824) | 0.392806 ± 0.00248889 (W 0.00176567) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 0.199541 ± 0.00893089 (W 0.0235024) | 0.187977 ± 0.0115557 (W 0.0185011) | 0.198746 ± 0.000763559 (W 0.00133715) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008866 ± 2.94449e-05 (W 1.67332e-05) | 0.008867 ± 1.70392e-05 (W 1.51063e-05) | 0.011101 ± 0.000115326 (W 0.000121492) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008796 ± 3.80832e-05 (W 2.11021e-05) | 0.008806 ± 1.73205e-05 (W 3.37535e-05) | 0.013936 ± 0.000175214 (W 9.58087e-05) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008847 ± 4.3589e-05 (W 1.92354e-05) | 0.008937 ± 4.16333e-05 (W 3.72867e-05) | 0.024647 ± 0.00505004 (W 0.000176204) | · | 🔵 faer-fork 2.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067866 ± 7.99646e-05 (W 5.89347e-05) | 0.067837 ± 2.08167e-05 (W 6.10098e-05) | 0.081794 ± 0.00160359 (W 0.00156029) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.036138 ± 0.00433159 (W 0.004805) | 0.04283 ± 0.00367137 (W 0.00470811) | 0.035857 ± 0.000350487 (W 0.000205409) | · | · | `!` between-start range over 5% | 0.037831 ± 0.00112343 (W 0.00175237) | 0.036558 ± 0.00130128 (W 0.00127352) | 0.015869 ± 0.000107643 (W 0.000196473) | · | 🔴 faer-fork 2.38× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/96x96x96/b1` | 0.227214 ± 0.000767817 (W 0.00153331) | 0.226776 ± 1.55671e-05 (W 0.00233133) | 0.277187 ± 0.00238902 (W 0.00390404) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.08525 ± 0.00121977 (W 0.00462181) | 0.088695 ± 0.00533642 (W 0.00754902) | 0.097993 ± 0.000495359 (W 0.00112175) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 0.050425 ± 0.000934469 (W 0.00104674) | 0.051306 ± 0.000348469 (W 0.00108605) | 0.04265 ± 8.14269e-05 (W 0.000458951) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.540187 ± 0.00162622 (W 0.00182412) | 0.540587 ± 0.00228525 (W 0.00207875) | 0.646936 ± 0.00141109 (W 0.00635951) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.160982 ± 0.00905213 (W 0.00346057) | 0.160224 ± 0.00114314 (W 0.00293813) | 0.234289 ± 0.00105044 (W 0.00233332) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5% | 0.11775 ± 0.00721401 (W 0.00647184) | 0.115126 ± 0.0150629 (W 0.00909074) | 0.094918 ± 0.000578737 (W 0.00130326) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 1.81117 ± 0.00170635 (W 0.00233621) | 1.81331 ± 0.00249968 (W 0.00207702) | 2.15295 ± 0.00671301 (W 0.0101644) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.475957 ± 9.8e-05 (W 0.00208344) | 0.476124 ± 0.00132561 (W 0.00398664) | 0.743617 ± 0.000892294 (W 0.00385173) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 0.280416 ± 0.0067698 (W 0.0050739) | 0.273994 ± 0.0102617 (W 0.012878) | 0.297708 ± 0.00176299 (W 0.00254617) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 4.28753 ± 0.00391939 (W 0.00362949) | 4.28572 ± 0.00238684 (W 0.00279406) | 5.0818 ± 0.015889 (W 0.0203449) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.12781 ± 0.00133788 (W 0.00431301) | 1.12599 ± 0.00337588 (W 0.00321248) | 1.81713 ± 0.00909435 (W 0.00629152) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.607162 ± 0.0012545 (W 0.0065771) | 0.608474 ± 0.00588081 (W 0.00649194) | 0.711259 ± 0.00249562 (W 0.00430031) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.4476 ± 0.0290427 (W 0.0185333) | 14.4453 ± 0.0320343 (W 0.0115585) | 17.1966 ± 0.040153 (W 0.0255187) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.66249 ± 0.00641576 (W 0.0104537) | 3.66167 ± 0.0147361 (W 0.00844009) | 5.79379 ± 0.00801772 (W 0.0102556) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 1.87388 ± 0.00471129 (W 0.00576858) | 1.86811 ± 0.00384058 (W 0.00803966) | 2.27213 ± 0.0218298 (W 0.00511422) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.36 ± 0.037901 (W 0.0346381) | 34.3355 ± 0.0420466 (W 0.0318785) | 40.8642 ± 0.13164 (W 0.117722) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.69425 ± 0.0186847 (W 0.0102495) | 8.71436 ± 0.0161553 (W 0.00978826) | 13.783 ± 0.0703761 (W 0.0173192) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 4.51961 ± 0.00752762 (W 0.0114865) | 4.52053 ± 0.00565585 (W 0.0107559) | 5.53616 ± 0.0255856 (W 0.0276838) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.662 ± 0.141018 (W 0.0523214) | 116.699 ± 0.174916 (W 0.0507992) | 137.065 ± 0.737453 (W 0.132374) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 29.4668 ± 0.0406856 (W 0.0166764) | 29.469 ± 0.0338782 (W 0.0286275) | 46.5634 ± 0.0802807 (W 0.0658474) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 14.9806 ± 0.00677764 (W 0.0384208) | 14.9762 ± 0.0142936 (W 0.0110445) | 18.5758 ± 0.244946 (W 0.0765071) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.14551 ± 0.00922124 (W 0.00898976) | 4.15311 ± 0.00544944 (W 0.00710163) | 5.67617 ± 0.0413727 (W 0.01315) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 1.67307 ± 0.00759251 (W 0.00640492) | 1.67197 ± 0.00912606 (W 0.00672145) | 1.93081 ± 0.0312944 (W 0.00505597) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 0.921109 ± 0.00971119 (W 0.0051579) | 0.924515 ± 0.00298422 (W 0.0108249) | 0.950082 ± 0.006227 (W 0.00329179) | · | · |  |
| `gemm/4096x16x240/b1` | 4.32572 ± 0.00342172 (W 0.00480718) | 4.32858 ± 0.00295191 (W 0.0027738) | 5.65042 ± 0.0402382 (W 0.0282167) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 1.2036 ± 0.00199013 (W 0.0109735) | 1.19956 ± 0.00164559 (W 0.00359995) | 2.1624 ± 0.065802 (W 0.0288728) | · | 🔵 faer-fork 1.80× faster than `lapack-mkl` | `!` between-start range over 5% | 0.641372 ± 0.00386338 (W 0.00277333) | 0.646211 ± 0.00303128 (W 0.00331133) | 0.998712 ± 0.156033 (W 0.00866876) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 4.40146 ± 0.0149893 (W 0.00519573) | 4.39541 ± 0.0138529 (W 0.00665671) | 5.27574 ± 0.0172707 (W 0.0172412) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 1.15165 ± 0.00149296 (W 0.00299098) | 1.15255 ± 0.000516 (W 0.00336997) | 2.04916 ± 0.00816598 (W 0.00258927) | · | 🔵 faer-fork 1.78× faster than `lapack-mkl` |  | 0.605519 ± 0.00209748 (W 0.00388274) | 0.60237 ± 0.00210318 (W 0.00336269) | 0.758103 ± 0.00540212 (W 0.00190168) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.45152 ± 0.0114862 (W 0.00748046) | 4.44508 ± 0.0126466 (W 0.00244844) | 5.79599 ± 0.0662063 (W 0.024688) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 1.22586 ± 0.00312963 (W 0.0118829) | 1.21771 ± 0.00867745 (W 0.0107496) | 2.05307 ± 0.0151009 (W 0.0139409) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 0.624503 ± 0.004192 (W 0.00438115) | 0.622629 ± 0.00150968 (W 0.00389627) | 1.21459 ± 0.0833562 (W 0.0340574) | · | 🔵 faer-fork 1.94× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008856 ± 2.5697e-05 (W 2.28035e-05) | 0.008886 ± 1.1547e-05 (W 2.32422e-05) | 0.011061 ± 3.21455e-05 (W 8.76356e-05) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008786 ± 5.50757e-06 (W 1.91128e-05) | 0.008786 ± 6.10765e-05 (W 1.9321e-05) | 0.013906 ± 0.000175291 (W 0.000130691) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008856 ± 4.50925e-05 (W 1.6288e-05) | 0.008856 ± 8.0829e-05 (W 2.44949e-05) | 0.024676 ± 0.000145041 (W 0.000124572) | · | 🔵 faer-fork 2.79× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067697 ± 6.6335e-05 (W 0.00137391) | 0.067787 ± 2.97377e-05 (W 7.47951e-05) | 0.081923 ± 9.92321e-05 (W 0.00124487) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.03674 ± 0.00120176 (W 0.00585505) | 0.036428 ± 0.00428245 (W 0.00429702) | 0.035506 ± 0.000408769 (W 0.000541298) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.036438 ± 0.00140805 (W 0.00163023) | 0.036438 ± 0.00117114 (W 0.00207809) | 0.01586 ± 7.64875e-05 (W 0.000114439) | · | 🔴 faer-fork 2.30× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/96x96x96/b1` | 0.226526 ± 0.000403443 (W 0.00196661) | 0.227307 ± 0.000125926 (W 0.00131462) | 0.273274 ± 0.00773128 (W 0.00463458) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` | `!` between-start range over 5% | 0.086722 ± 0.00707901 (W 0.0043302) | 0.091461 ± 0.00455589 (W 0.00745252) | 0.098665 ± 0.000371 (W 0.00173644) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.051586 ± 0.000431232 (W 0.00132614) | 0.051145 ± 5.11892e-05 (W 0.00180804) | 0.04278 ± 0.000193676 (W 0.00158866) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.541088 ± 0.000795747 (W 0.00219958) | 0.540535 ± 0.000957781 (W 0.00205588) | 0.648669 ± 0.00226189 (W 0.00545438) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.161116 ± 0.00220281 (W 0.00198278) | 0.160621 ± 0.000961214 (W 0.00127977) | 0.232734 ± 0.00226082 (W 0.00330524) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.113201 ± 0.00363862 (W 0.0153539) | 0.114811 ± 0.0167881 (W 0.0141103) | 0.094414 ± 0.000440518 (W 0.00155921) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 1.81546 ± 0.0027314 (W 0.0048359) | 1.81288 ± 0.00230802 (W 0.00221119) | 2.15623 ± 0.00604523 (W 0.01613) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.475231 ± 0.00109289 (W 0.00260068) | 0.473933 ± 0.00177476 (W 0.00235857) | 0.745129 ± 0.00232654 (W 0.00442165) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.274702 ± 0.00889213 (W 0.0120259) | 0.279695 ± 0.00131691 (W 0.0134383) | 0.296767 ± 0.00454456 (W 0.00285772) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 4.29142 ± 0.00388703 (W 0.00412945) | 4.28938 ± 0.00443933 (W 0.0065418) | 5.1252 ± 0.0231808 (W 0.0169582) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.1287 ± 0.00140874 (W 0.00286024) | 1.12799 ± 0.0013483 (W 0.00502595) | 1.79177 ± 0.00914387 (W 0.00632623) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 0.606741 ± 0.00675238 (W 0.0104497) | 0.608421 ± 0.00246114 (W 0.0155349) | 0.708885 ± 0.0123621 (W 0.00521934) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.4401 ± 0.00210847 (W 0.0144839) | 14.4405 ± 0.0187551 (W 0.0159395) | 17.1941 ± 0.0355475 (W 0.0397876) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.66457 ± 0.00101601 (W 0.0144141) | 3.65956 ± 0.00385635 (W 0.0112891) | 5.78918 ± 0.00328491 (W 0.00711435) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 1.87122 ± 0.0024955 (W 0.00787315) | 1.87659 ± 0.00755285 (W 0.00571765) | 2.28469 ± 0.00735629 (W 0.00707321) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.3677 ± 0.0248701 (W 0.0321853) | 34.3951 ± 0.0322887 (W 0.02259) | 40.9777 ± 0.144357 (W 0.0559149) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.6871 ± 0.0113746 (W 0.0238234) | 8.68084 ± 0.0149254 (W 0.00578644) | 13.7926 ± 0.0113138 (W 0.024708) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 4.51692 ± 0.0150375 (W 0.0137397) | 4.52013 ± 0.00655679 (W 0.0108335) | 5.53418 ± 0.0189547 (W 0.0202897) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.555 ± 0.227775 (W 0.0659476) | 116.583 ± 0.230728 (W 0.051015) | 137.29 ± 0.120788 (W 0.119573) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 29.4412 ± 0.0744645 (W 0.055066) | 29.4269 ± 0.069514 (W 0.033835) | 46.6286 ± 0.0537276 (W 0.0836177) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 14.9877 ± 0.0125451 (W 0.0152475) | 14.9717 ± 0.0109492 (W 0.0116078) | 18.814 ± 0.0945632 (W 0.172714) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.06952 ± 0.00535294 (W 0.00875229) | 4.06401 ± 0.0162937 (W 0.0095678) | 5.75794 ± 0.0367041 (W 0.0105611) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 1.93881 ± 0.0360524 (W 0.0354938) | 1.943 ± 0.0225042 (W 0.0237524) | 10.7274 ± 5.71818 (W 0.010817) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 2.53512 ± 0.0302307 (W 0.0604282) | 2.56179 ± 0.0162209 (W 0.0411651) | 10.9553 ± 2.8322 (W 0.028922) | · | 🔵 faer-fork 4.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 4.35275 ± 0.0108986 (W 0.0073466) | 4.36615 ± 0.00498718 (W 0.0111681) | 5.40234 ± 0.0191754 (W 0.0324377) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 1.20359 ± 0.00375458 (W 0.00758401) | 1.2069 ± 0.00294774 (W 0.00419565) | 2.33017 ± 0.0959523 (W 0.0293613) | · | 🔵 faer-fork 1.94× faster than `lapack-mkl` | `!` between-start range over 5% | 0.646585 ± 0.00262139 (W 0.00428315) | 0.641443 ± 0.0035976 (W 0.00372469) | 1.51241 ± 0.166638 (W 0.0570995) | · | 🔵 faer-fork 2.34× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 4.45023 ± 0.00850906 (W 0.0039297) | 4.45262 ± 0.0108411 (W 0.00633943) | 5.74946 ± 0.0753443 (W 0.0147895) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 1.22861 ± 0.0194504 (W 0.00788873) | 1.21347 ± 0.0149861 (W 0.0105781) | 2.04965 ± 0.01301 (W 0.0137536) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 0.620995 ± 0.00253787 (W 0.00422748) | 0.617792 ± 0.0051189 (W 0.00542166) | 1.24108 ± 0.017678 (W 0.0547372) | · | 🔵 faer-fork 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.40318 ± 0.00729405 (W 0.00551394) | 4.39251 ± 0.00793512 (W 0.00924198) | 5.24162 ± 0.0023032 (W 0.00823043) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.14827 ± 0.00070091 (W 0.00308969) | 1.14908 ± 0.00195634 (W 0.00568401) | 2.07473 ± 0.00780322 (W 0.00314641) | · | 🔵 faer-fork 1.81× faster than `lapack-mkl` |  | 0.6008 ± 0.0028476 (W 0.00277518) | 0.601972 ± 0.00288141 (W 0.00391911) | 0.760144 ± 0.00213218 (W 0.00320344) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008616 ± 8.92767e-05 (W 4.82701e-05) | 0.007413 ± 0.000190316 (W 6.08046e-05) | 0.012232 ± 8.72372e-05 (W 5.54995e-05) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.008475 ± 8.09135e-05 (W 3.37224e-05) | 0.007464 ± 0.000124231 (W 0.000138094) | 0.012293 ± 9.70069e-05 (W 0.000100216) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008516 ± 0.000105532 (W 4.37401e-05) | 0.007374 ± 8.07279e-05 (W 0.000107686) | 0.012163 ± 0.000122639 (W 6.37966e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030747 ± 0.000160416 (W 0.000211032) | 0.026389 ± 0.000110726 (W 8.25663e-05) | 0.04317 ± 3.10966e-05 (W 0.00149158) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.030898 ± 0.000276298 (W 0.000133492) | 0.044101 ± 0.00146783 (W 0.00314284) | 0.0428 ± 0.000117758 (W 0.000175529) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` | `!` between-start range over 5% | 0.031338 ± 0.000703685 (W 0.000199662) | 0.049131 ± 0.000212039 (W 0.00308229) | 0.042729 ± 0.000234578 (W 0.000120724) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.079578 ± 0.00204213 (W 0.00258309) | 0.069178 ± 0.00200173 (W 0.00155777) | 0.11248 ± 0.000555044 (W 0.00173706) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` | `!` between-start range over 5% | 0.075741 ± 0.000155307 (W 0.00250715) | 0.104125 ± 0.00209594 (W 0.00292274) | 0.093585 ± 0.00111656 (W 0.00259026) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.076402 ± 0.000655221 (W 0.00277155) | 0.119352 ± 0.00573023 (W 0.00443461) | 0.08576 ± 0.00310481 (W 0.000263594) | 🔵 faer-fork 1.56× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133829 ± 0.00028232 (W 0.00144699) | 0.136283 ± 0.0191023 (W 0.00246883) | 0.170579 ± 0.0180743 (W 0.0015878) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.134811 ± 0.01691 (W 0.00198069) | 0.208918 ± 0.0181285 (W 0.00503039) | 0.151683 ± 0.0137695 (W 0.00113535) | 🔵 faer-fork 1.55× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.133909 ± 0.0174418 (W 0.000248574) | 0.215482 ± 0.0215168 (W 0.00598219) | 0.149008 ± 0.0240796 (W 0.00168015) | 🔵 faer-fork 1.61× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1` | 0.978133 ± 0.113787 (W 0.00262997) | 1.0354 ± 0.0033718 (W 0.00278384) | 0.969257 ± 0.138566 (W 0.00308172) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.984812 ± 0.11847 (W 0.00428287) | 1.19304 ± 0.0107922 (W 0.0229439) | 0.378836 ± 0.118967 (W 0.0031752) | · | 🔴 faer-fork 2.60× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.993016 ± 0.118606 (W 0.00303944) | 1.26487 ± 0.0159839 (W 0.0247415) | 0.348348 ± 0.160828 (W 0.00358196) | 🔵 faer-fork 1.27× faster than `faer-upstream` (marginal: spread 0.76 of the difference) | 🔴 faer-fork 2.85× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 6.61874 ± 0.00769851 (W 0.0260746) | 7.23469 ± 0.0416093 (W 0.0202127) | 6.95554 ± 0.0463936 (W 0.00879937) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 4.79117 ± 0.0497945 (W 0.0626725) | 5.54832 ± 0.091966 (W 0.0452072) | 2.62024 ± 0.0267705 (W 0.0106286) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 4.61288 ± 0.0626201 (W 0.0463689) | 5.83823 ± 0.137319 (W 0.0309373) | 2.23114 ± 0.137061 (W 0.0130218) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 2.07× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.472851 ± 0.00888951 (W 0.00234567) | 0.469253 ± 0.00129081 (W 0.00567441) | 0.658085 ± 0.131895 (W 0.00401574) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.494905 ± 0.00365238 (W 0.00955494) | 0.505314 ± 0.00798809 (W 0.0162394) | 0.528143 ± 0.115416 (W 0.00253592) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.474648 ± 0.00379076 (W 0.00390324) | 0.521723 ± 0.00508256 (W 0.0104885) | 0.596431 ± 0.16584 (W 0.00414013) | 🔵 faer-fork 1.10× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1` | 15.5271 ± 0.151852 (W 0.104221) | 19.0107 ± 0.0572532 (W 0.0459348) | 18.4564 ± 2.22171 (W 0.10964) | 🔵 faer-fork 1.22× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 9.44436 ± 0.242802 (W 0.0790707) | 13.0586 ± 0.0215643 (W 0.0311717) | 13.3381 ± 1.95067 (W 0.0241313) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.91525 ± 0.155704 (W 0.0623181) | 12.2089 ± 1.30911 (W 0.0389335) | 4.11046 ± 1.88566 (W 0.0633409) | 🔵 faer-fork 1.37× faster than `faer-upstream` (marginal: spread 0.69 of the difference) | 🔴 faer-fork 2.17× slower than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 15.9505 ± 0.0792559 (W 0.0569628) | 18.1045 ± 0.4605 (W 0.0296078) | 76.2242 ± 1.49084 (W 1.48923) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 4.78× faster than `lapack-mkl` |  | 7.16624 ± 0.0720459 (W 0.0540109) | 9.39501 ± 0.131754 (W 0.0344547) | 10.086 ± 0.164072 (W 0.0400572) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 5.90529 ± 0.155054 (W 0.158631) | 7.98146 ± 0.158757 (W 0.0824309) | 6.90186 ± 0.0674991 (W 0.0281824) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.394014 ± 0.000668637 (W 0.00256832) | 0.509149 ± 0.00235567 (W 0.00295957) | 0.929932 ± 0.136908 (W 0.00282794) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.230485 ± 0.0028292 (W 0.00335072) | 0.380617 ± 0.00768683 (W 0.00909974) | 0.295771 ± 0.00682027 (W 0.00287557) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.2145 ± 0.00589133 (W 0.0042352) | 0.367551 ± 0.0101086 (W 0.0250594) | 0.173212 ± 0.00199792 (W 0.00268336) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.011732 ± 0.000136504 (W 3.76191e-05) | 0.01069 ± 0.000123977 (W 5.68331e-05) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011922 ± 0.000204287 (W 0.000118652) | 0.01083 ± 0.000309823 (W 9.44473e-05) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011852 ± 0.000500707 (W 0.00023954) | 0.01054 ± 0.000150688 (W 4.30023e-05) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.050955 ± 0.000293995 (W 0.000114491) | 0.047328 ± 0.000105832 (W 0.0001556) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051045 ± 0.000113271 (W 0.00022001) | 0.047179 ± 0.000344574 (W 0.000391002) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051495 ± 0.000133043 (W 0.000667418) | 0.047107 ± 0.000397107 (W 0.00160601) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.147034 ± 0.00240801 (W 0.00243852) | 0.138416 ± 0.0019799 (W 0.00249395) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.144056 ± 0.000404122 (W 0.00306806) | 0.133901 ± 9.8e-05 (W 0.00252053) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.144017 ± 0.00237568 (W 0.00213897) | 0.129221 ± 0.00262848 (W 0.00167679) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.311628 ± 0.00166414 (W 0.00186122) | 0.314018 ± 0.00185163 (W 0.00240524) | - | · | - | `*` one row has no measurement here | 0.309379 ± 0.00111227 (W 0.00339864) | 0.312913 ± 0.000296635 (W 0.00330057) | - | · | - | `*` one row has no measurement here | 0.309446 ± 0.00476729 (W 0.0023641) | 0.31124 ± 0.000146523 (W 0.00152803) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.71393 ± 0.00506735 (W 0.00749537) | 2.75356 ± 0.0121079 (W 0.00718541) | - | · | - | `*` one row has no measurement here | 2.70845 ± 0.0160673 (W 0.00469348) | 2.76267 ± 0.00914209 (W 0.00631548) | - | · | - | `*` one row has no measurement here | 2.68494 ± 0.00570133 (W 0.0114871) | 2.75612 ± 0.0115351 (W 0.00493987) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 22.0294 ± 0.125311 (W 0.0428615) | 22.6009 ± 0.0800522 (W 0.0504289) | - | · | - | `*` one row has no measurement here | 17.5331 ± 0.133319 (W 0.125142) | 17.9376 ± 0.245358 (W 0.282998) | - | · | - | `*` one row has no measurement here | 17.3728 ± 0.120087 (W 0.0740669) | 17.8783 ± 0.0440912 (W 0.0584642) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.816833 ± 0.00393724 (W 0.00192804) | 0.819597 ± 0.00894258 (W 0.00870022) | - | · | - | `*` one row has no measurement here | 0.815047 ± 0.00773443 (W 0.0103108) | 0.817843 ± 0.00856896 (W 0.0106076) | - | · | - | `*` one row has no measurement here | 0.811312 ± 0.00136262 (W 0.0107782) | 0.812604 ± 0.00387324 (W 0.00771753) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 49.3248 ± 0.266076 (W 0.124058) | 53.2907 ± 0.697016 (W 0.568279) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 19.9327 ± 0.0346125 (W 0.194631) | 24.1009 ± 1.15575 (W 0.167633) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 15.886 ± 0.106437 (W 0.136123) | 19.581 ± 0.139916 (W 0.190092) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 75.706 ± 0.988733 (W 0.196003) | 77.7444 ± 1.04943 (W 0.35603) | - | · | - | `*` one row has no measurement here | 37.3496 ± 0.503337 (W 0.111144) | 40.4659 ± 1.03194 (W 0.226297) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 32.9018 ± 0.078932 (W 0.169294) | 34.9391 ± 0.17264 (W 0.220446) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.12431 ± 0.00942842 (W 0.00489028) | 1.2626 ± 0.0198473 (W 0.00476121) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.13099 ± 0.0065879 (W 0.00854778) | 1.25757 ± 0.29509 (W 0.00324413) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.12946 ± 0.00810288 (W 0.00434929) | 1.25534 ± 0.00973505 (W 0.00349581) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003537 ± 2.12211e-05 (W 4.84283e-05) | 0.003256 ± 0.000191572 (W 2.70185e-05) | 0.004188 ± 8.14453e-05 (W 4.08326e-05) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003517 ± 3.5171e-05 (W 4.3397e-05) | 0.003247 ± 2.62742e-05 (W 3.1372e-05) | 0.004268 ± 5.85947e-05 (W 4.15933e-05) | 🔴 faer-fork 1.08× slower than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.003517 ± 6.37992e-05 (W 4.04005e-05) | 0.003246 ± 0.000160053 (W 3.92849e-05) | 0.004288 ± 4e-05 (W 5.04975e-05) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.016771 ± 0.000168622 (W 5.1305e-05) | 0.015078 ± 0.00116253 (W 3.49285e-05) | 0.016891 ± 5.50757e-05 (W 4.81996e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016571 ± 0.000221886 (W 6.24924e-05) | 0.015028 ± 4.87545e-05 (W 4.3359e-05) | 0.016811 ± 0.000115326 (W 4.0141e-05) | 🔴 faer-fork 1.10× slower than `faer-upstream` | · | dispatch-dominated (row under 20 us) | 0.016791 ± 0.000163239 (W 4.07099e-05) | 0.015078 ± 0.00120032 (W 4.27785e-05) | 0.016791 ± 5.07642e-05 (W 9.58029e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.03271 ± 0.00220249 (W 4.7225e-05) | 0.030868 ± 0.0014431 (W 6.04152e-05) | 0.048239 ± 0.000188072 (W 0.000102026) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` | `!` between-start range over 5% | 0.050333 ± 0.000875022 (W 0.00243532) | 0.061284 ± 0.00413732 (W 0.00432086) | 0.04877 ± 0.000249081 (W 0.000130043) | 🔵 faer-fork 1.22× faster than `faer-upstream` (marginal: spread 0.72 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.057808 ± 0.00276678 (W 0.00254241) | 0.070922 ± 0.00183121 (W 0.00287973) | 0.04835 ± 9.11062e-05 (W 0.000182327) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.06978 ± 0.000352406 (W 0.00124286) | 0.066916 ± 0.000351204 (W 0.00051225) | 0.115135 ± 0.000980157 (W 0.000609873) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.087623 ± 0.00117539 (W 0.000905921) | 0.103103 ± 0.00180277 (W 0.0053383) | 0.113953 ± 9.82242e-05 (W 0.00144017) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 0.092492 ± 0.00132295 (W 0.00344005) | 0.101619 ± 0.00100325 (W 0.00251132) | 0.114995 ± 0.000798869 (W 0.000704852) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 0.387558 ± 0.00425534 (W 0.00172869) | 0.381848 ± 0.00280021 (W 0.00232981) | 0.639392 ± 0.00149449 (W 0.00397095) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.411053 ± 0.00161231 (W 0.0132963) | 0.410322 ± 0.00547367 (W 0.0172055) | 0.411114 ± 0.00434871 (W 0.00414151) | · | · |  | 0.393796 ± 0.0187918 (W 0.0248556) | 0.463963 ± 0.0136913 (W 0.0258835) | 0.35991 ± 0.00262786 (W 0.00300063) | 🔵 faer-fork 1.18× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.53019 ± 0.00910776 (W 0.0053335) | 2.51679 ± 0.00878333 (W 0.00530089) | 4.02235 ± 0.00924078 (W 0.0132488) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 1.59619 ± 0.0267752 (W 0.0203282) | 1.67686 ± 0.0532957 (W 0.0542983) | 1.92431 ± 0.0204709 (W 0.0235) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` | `!` between-start range over 5% | 1.53128 ± 0.0139266 (W 0.0344295) | 1.64308 ± 0.00437192 (W 0.0388152) | 1.45634 ± 0.0159728 (W 0.0114831) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000662 ± 5.50757e-06 (W 8.56154e-06) | 0.000671 ± 5.7735e-07 (W 8.43801e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000681 ± 1.1547e-05 (W 1.51063e-05) | 0.000662 ± 5.7735e-07 (W 1.08766e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000661 ± 5.7735e-07 (W 8.3666e-06) | 0.000662 ± 5.7735e-07 (W 1.2054e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001463 ± 6.69104e-05 (W 4.82701e-06) | 0.001463 ± 3.4641e-05 (W 4.91935e-06) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001473 ± 1.52753e-05 (W 1.88494e-05) | 0.001473 ± 2.64575e-05 (W 1.81659e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001463 ± 2.82902e-05 (W 1.64712e-05) | 0.001493 ± 2.64575e-05 (W 1.31605e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002715 ± 0.000110604 (W 2.40832e-05) | 0.002625 ± 8.62168e-05 (W 5.35724e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002614 ± 4.0501e-05 (W 1.58114e-05) | 0.002585 ± 1.1547e-05 (W 2.30217e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002555 ± 5.7735e-05 (W 3.37964e-05) | 0.002584 ± 1.18462e-05 (W 3.52463e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004078 ± 5.7735e-06 (W 3.01877e-05) | 0.004077 ± 0.000169195 (W 5.19837e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003657 ± 0.000157735 (W 3.39013e-05) | 0.003707 ± 0.000151767 (W 4.71625e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003707 ± 0.000121655 (W 2.70185e-05) | 0.003697 ± 0.000147986 (W 2.40042e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.009979 ± 0.000647931 (W 5.57333e-05) | 0.010129 ± 0.000532586 (W 7.80276e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011061 ± 0.000780312 (W 4.41735e-05) | 0.011121 ± 0.000754127 (W 6.61816e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0111 ± 0.000679852 (W 7.6533e-05) | 0.011121 ± 0.000529454 (W 9.36547e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.03699 ± 0.000298443 (W 0.000183995) | 0.037249 ± 0.000293055 (W 0.000213261) | - | · | - | `*` one row has no measurement here | 0.036759 ± 0.00355767 (W 0.00358198) | 0.041267 ± 0.00283879 (W 0.00240939) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.03738 ± 0.000453072 (W 0.00084451) | 0.039394 ± 0.00336796 (W 0.00127906) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009657 ± 0.000113993 (W 7.43115e-05) | 0.008295 ± 0.000115023 (W 0.000207438) | 0.012754 ± 3.78594e-05 (W 5.31159e-05) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.009558 ± 7.57188e-05 (W 6.97854e-05) | 0.008215 ± 3.25115e-05 (W 5.34911e-05) | 0.012804 ± 7.82326e-05 (W 3.53171e-05) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.009498 ± 3.51188e-05 (W 4.52139e-05) | 0.008275 ± 0.000188247 (W 0.000181764) | 0.012754 ± 3.05505e-05 (W 2.91084e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031929 ± 0.000366446 (W 0.000173976) | 0.027661 ± 0.000182812 (W 0.000102246) | 0.043751 ± 0.000238607 (W 0.00140531) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 0.031419 ± 0.000130309 (W 0.000149566) | 0.044803 ± 0.000904712 (W 0.00277647) | 0.043422 ± 8.10021e-05 (W 7.70065e-05) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.031729 ± 0.000342394 (W 0.000155275) | 0.05336 ± 0.000789942 (W 0.00360199) | 0.04354 ± 0.000166164 (W 0.00122133) | 🔵 faer-fork 1.68× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.084077 ± 0.00232645 (W 0.00240141) | 0.073396 ± 0.00276945 (W 0.000605543) | 0.104042 ± 0.000144369 (W 0.000213212) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` | `!` between-start range over 5% | 0.078056 ± 0.000946284 (W 0.00246808) | 0.10205 ± 0.00477732 (W 0.00650724) | 0.087754 ± 0.000417026 (W 0.000152834) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5% | 0.071482 ± 0.00372017 (W 0.00115781) | 0.111427 ± 0.00540887 (W 0.00635452) | 0.085339 ± 0.000284911 (W 0.00132275) | 🔵 faer-fork 1.56× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` | `!` between-start range over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.133297 ± 0.000680369 (W 0.0017617) | 0.136576 ± 0.00136472 (W 0.00158816) | 0.170308 ± 0.000405545 (W 0.00159706) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.134392 ± 0.00130938 (W 0.00179769) | 0.2042 ± 0.00345197 (W 0.00470157) | 0.15031 ± 0.00051844 (W 0.00149983) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.135152 ± 0.000691407 (W 0.00124919) | 0.206696 ± 0.00138417 (W 0.00734949) | 0.146142 ± 0.000517742 (W 0.00112648) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.749317 ± 0.00293861 (W 0.00533744) | 0.808563 ± 0.00154543 (W 0.00277359) | 0.970139 ± 0.00533786 (W 0.00224504) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.757657 ± 0.00462888 (W 0.00322097) | 0.919329 ± 0.023924 (W 0.021776) | 0.366553 ± 0.00130989 (W 0.00173362) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 2.07× slower than `lapack-mkl` |  | 0.760104 ± 0.00235304 (W 0.00260672) | 0.954304 ± 0.0138502 (W 0.0265697) | 0.334435 ± 0.0029215 (W 0.00245673) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 2.27× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 6.56945 ± 0.0391513 (W 0.0195091) | 7.13224 ± 0.0393814 (W 0.0139744) | 5.98325 ± 0.0257276 (W 0.00773948) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 4.7475 ± 0.0187187 (W 0.0742417) | 5.42299 ± 0.0172132 (W 0.0375256) | 1.83087 ± 0.00650491 (W 0.00353117) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 2.59× slower than `lapack-mkl` |  | 4.60754 ± 0.0444953 (W 0.0273131) | 5.56287 ± 0.109815 (W 0.0861122) | 1.30237 ± 0.0146094 (W 0.00764061) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 3.54× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.021931 ± 0.000119709 (W 0.000131149) | 0.028723 ± 4.50925e-05 (W 0.000118197) | 0.014306 ± 6.5041e-05 (W 6.65372e-05) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 0.04265 ± 0.00448066 (W 0.000619658) | 0.089665 ± 0.00191603 (W 0.0036347) | 0.014136 ± 9.11062e-05 (W 7.29541e-05) | 🔵 faer-fork 2.10× faster than `faer-upstream` | 🔴 faer-fork 3.02× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.040374 ± 0.000450516 (W 0.000729827) | 0.120823 ± 0.0041728 (W 0.00617937) | 0.014186 ± 3.10966e-05 (W 6.98233e-05) | 🔵 faer-fork 2.99× faster than `faer-upstream` | 🔴 faer-fork 2.85× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.088757 ± 0.000280707 (W 0.000155629) | 0.132385 ± 0.000559452 (W 0.000312892) | 0.298682 ± 0.13387 (W 0.00131323) | 🔵 faer-fork 1.49× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.127688 ± 0.0136841 (W 0.01059) | 0.482704 ± 0.00623862 (W 0.0147372) | 0.298192 ± 0.134041 (W 0.00151897) | 🔵 faer-fork 3.78× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.118531 ± 0.00512858 (W 0.00142214) | 0.628356 ± 0.0101861 (W 0.0180219) | 0.298496 ± 0.134327 (W 0.00156158) | 🔵 faer-fork 5.30× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.194769 ± 0.000614437 (W 0.00148007) | 0.289073 ± 0.00100777 (W 0.00149871) | 0.205299 ± 0.000869024 (W 0.00161154) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 0.24825 ± 0.0130865 (W 0.0137083) | 0.96576 ± 0.003486 (W 0.0140569) | 0.941183 ± 0.00109581 (W 0.00139579) | 🔵 faer-fork 3.89× faster than `faer-upstream` | 🔵 faer-fork 3.79× faster than `lapack-mkl` | `!` between-start range over 5% | 0.228087 ± 0.00352653 (W 0.00946445) | 1.28615 ± 0.0066087 (W 0.0160637) | 0.938146 ± 0.000611635 (W 0.000919838) | 🔵 faer-fork 5.64× faster than `faer-upstream` | 🔵 faer-fork 4.11× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.332522 ± 0.00277963 (W 0.00193772) | 0.536916 ± 0.00150164 (W 0.00345459) | 0.37001 ± 0.0027371 (W 0.00194347) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.436321 ± 0.0489904 (W 0.012144) | 1.46912 ± 0.0177282 (W 0.00841402) | 0.195984 ± 0.00136067 (W 0.00160877) | 🔵 faer-fork 3.37× faster than `faer-upstream` | 🔴 faer-fork 2.23× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.371481 ± 0.0143948 (W 0.00836284) | 1.95103 ± 0.0316183 (W 0.0306924) | 0.157283 ± 0.000333797 (W 0.00151034) | 🔵 faer-fork 5.25× faster than `faer-upstream` | 🔴 faer-fork 2.36× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.59466 ± 0.00142001 (W 0.00281901) | 2.89434 ± 0.00723883 (W 0.00551489) | 2.04438 ± 0.00763881 (W 0.00550525) | 🔵 faer-fork 1.82× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 1.43665 ± 0.0179044 (W 0.0208248) | 5.60135 ± 0.0369626 (W 0.0409159) | 0.672213 ± 0.000900775 (W 0.00254874) | 🔵 faer-fork 3.90× faster than `faer-upstream` | 🔴 faer-fork 2.14× slower than `lapack-mkl` |  | 1.39924 ± 0.00243188 (W 0.0154849) | 6.58502 ± 0.0570266 (W 0.0758626) | 0.577249 ± 0.00112946 (W 0.002696) | 🔵 faer-fork 4.71× faster than `faer-upstream` | 🔴 faer-fork 2.42× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 8.86228 ± 0.021104 (W 0.0198323) | 17.6045 ± 0.0115158 (W 0.0612065) | 14.2273 ± 0.0445592 (W 0.0512996) | 🔵 faer-fork 1.99× faster than `faer-upstream` | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 5.13641 ± 0.051408 (W 0.037979) | 22.0646 ± 0.110094 (W 0.0695843) | 3.86018 ± 0.00280379 (W 0.00709035) | 🔵 faer-fork 4.30× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 4.80947 ± 0.00746799 (W 0.0248277) | 24.9966 ± 0.114652 (W 0.0968406) | 2.31503 ± 0.00433885 (W 0.00353708) | 🔵 faer-fork 5.20× faster than `faer-upstream` | 🔴 faer-fork 2.08× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.04041 ± 0.00272783 (W 0.00178047) | 1.86047 ± 0.0015522 (W 0.00428406) | 0.911179 ± 0.00241048 (W 0.00191862) | 🔵 faer-fork 1.79× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 1.02783 ± 0.00946702 (W 0.0133006) | 3.92979 ± 0.0873619 (W 0.174284) | 0.461873 ± 0.00605149 (W 0.00787505) | 🔵 faer-fork 3.82× faster than `faer-upstream` | 🔴 faer-fork 2.23× slower than `lapack-mkl` |  | 1.10774 ± 0.00463973 (W 0.0180033) | 4.34868 ± 0.0683158 (W 0.143406) | 0.322285 ± 0.000604921 (W 0.00239977) | 🔵 faer-fork 3.93× faster than `faer-upstream` | 🔴 faer-fork 3.44× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 31.4458 ± 0.510477 (W 0.136609) | 77.9743 ± 0.265436 (W 0.0755872) | 34.9727 ± 0.382441 (W 0.108003) | 🔵 faer-fork 2.48× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 15.6768 ± 0.152001 (W 0.184875) | 77.3439 ± 0.519728 (W 0.335824) | 12.6321 ± 0.0407915 (W 0.0698184) | 🔵 faer-fork 4.93× faster than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 12.811 ± 0.0633877 (W 0.0886306) | 76.3403 ± 0.256094 (W 0.270848) | 7.36435 ± 0.0418616 (W 0.0404834) | 🔵 faer-fork 5.96× faster than `faer-upstream` | 🔴 faer-fork 1.74× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 27.0146 ± 0.363546 (W 0.0386631) | 27.6986 ± 0.409347 (W 0.0244654) | 58.7653 ± 2.05808 (W 0.167966) | · | 🔵 faer-fork 2.18× faster than `lapack-mkl` | `!` between-start range over 5% | 10.4076 ± 0.246857 (W 0.0642242) | 12.5019 ± 0.30651 (W 0.0447702) | 13.4065 ± 0.046341 (W 0.0119956) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 7.7453 ± 0.273937 (W 0.0379748) | 11.1675 ± 0.300471 (W 0.860167) | 6.99402 ± 0.0213087 (W 0.023808) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.999872 ± 0.0264259 (W 0.00468697) | 1.01296 ± 0.0265926 (W 0.00333523) | 1.34426 ± 0.00225805 (W 0.00363014) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 0.672989 ± 0.00314296 (W 0.00602945) | 0.911999 ± 0.0189567 (W 0.0186685) | 0.43128 ± 0.00362207 (W 0.00250333) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 0.609135 ± 0.0137039 (W 0.00733503) | 1.08892 ± 0.0215335 (W 0.0232022) | 0.258987 ± 0.00169659 (W 0.00290447) | 🔵 faer-fork 1.79× faster than `faer-upstream` | 🔴 faer-fork 2.35× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.032862 ± 9.23418e-05 (W 0.000167873) | 0.03249 ± 9.95004e-05 (W 0.000247727) | 0.026639 ± 0.033509 (W 0.000115227) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.032841 ± 8.46778e-05 (W 0.000106199) | 0.108133 ± 0.00755139 (W 0.00757101) | 0.026339 ± 0.0336302 (W 8.02702e-05) | 🔵 faer-fork 3.29× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.032911 ± 0.000148987 (W 0.000109582) | 0.140281 ± 0.00158603 (W 0.00316544) | 0.026529 ± 0.0335672 (W 9.92472e-05) | 🔵 faer-fork 4.26× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n64/b1` | 0.122217 ± 0.000242835 (W 0.00131903) | 0.120925 ± 0.00194846 (W 0.00095124) | 0.134248 ± 0.000374996 (W 0.000397327) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.168253 ± 0.00307536 (W 0.00369824) | 0.481742 ± 0.0128646 (W 0.00958974) | 0.145102 ± 0.000284613 (W 0.00132833) | 🔵 faer-fork 2.86× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5% | 0.170197 ± 0.00990454 (W 0.00890155) | 0.670009 ± 0.0115777 (W 0.0216531) | 0.158884 ± 0.00115651 (W 0.00186402) | 🔵 faer-fork 3.94× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `qr/n96/b1` | 0.305222 ± 0.00251507 (W 0.00287145) | 0.299431 ± 0.000403397 (W 0.0031298) | 0.406759 ± 0.000385625 (W 0.00217058) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 0.399578 ± 0.0262095 (W 0.0166061) | 1.02376 ± 0.0148951 (W 0.0143547) | 0.33118 ± 0.00295915 (W 0.00550091) | 🔵 faer-fork 2.56× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5% | 0.411968 ± 0.0153503 (W 0.0257532) | 1.39756 ± 0.0302971 (W 0.02373) | 0.325693 ± 0.00830507 (W 0.00296051) | 🔵 faer-fork 3.39× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.518306 ± 0.00300213 (W 0.00198724) | 0.522417 ± 0.00283086 (W 0.00397816) | 0.747829 ± 0.00094651 (W 0.00377618) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.608293 ± 0.0172293 (W 0.0336038) | 1.40407 ± 0.0185324 (W 0.0236777) | 0.480198 ± 0.00200936 (W 0.00204921) | 🔵 faer-fork 2.31× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` | `!` between-start range over 5% | 0.612335 ± 0.0171505 (W 0.021023) | 1.89691 ± 0.00958707 (W 0.018246) | 0.432484 ± 0.002531 (W 0.0034676) | 🔵 faer-fork 3.10× faster than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n256/b1` | 2.89554 ± 0.00604461 (W 0.0101357) | 2.95691 ± 0.00478287 (W 0.00977672) | 4.3222 ± 0.0101413 (W 0.0154496) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 1.96831 ± 0.0144527 (W 0.0221799) | 3.79141 ± 0.0713161 (W 0.0892924) | 2.01439 ± 0.00238505 (W 0.00995631) | 🔵 faer-fork 1.93× faster than `faer-upstream` | · |  | 1.80963 ± 0.0128477 (W 0.015924) | 4.75347 ± 0.0383819 (W 0.0656787) | 1.79445 ± 0.00589579 (W 0.00466804) | 🔵 faer-fork 2.63× faster than `faer-upstream` | · |  |
| `qr/n512/b1` | 20.2162 ± 0.0260036 (W 0.0569989) | 20.896 ± 0.0203233 (W 0.0330504) | 30.6252 ± 0.0605781 (W 0.0752431) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 10.1529 ± 0.0987764 (W 0.0855605) | 14.2601 ± 0.144598 (W 0.130554) | 12.0594 ± 0.0634718 (W 0.0208144) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.79124 ± 0.103748 (W 0.088888) | 15.5902 ± 0.132558 (W 0.163449) | 8.99613 ± 0.0947828 (W 0.0305051) | 🔵 faer-fork 1.77× faster than `faer-upstream` | · |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.5726 ± 0.00910815 (W 0.00330567) | 1.55253 ± 0.00191767 (W 0.0034865) | 1.86879 ± 0.00482773 (W 0.00447236) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.259 ± 0.0079549 (W 0.0130206) | 1.6933 ± 0.0230914 (W 0.0160284) | 1.05884 ± 0.00789011 (W 0.0048535) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  | 1.38497 ± 0.0123816 (W 0.0135121) | 1.9933 ± 0.0214101 (W 0.0390775) | 0.886632 ± 0.00293452 (W 0.00344442) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 70.9077 ± 2.54409 (W 0.268728) | 74.0339 ± 2.33277 (W 0.10778) | 81.2535 ± 0.40877 (W 0.236035) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 28.1686 ± 0.00674493 (W 0.183002) | 35.467 ± 0.121453 (W 0.170817) | 30.0378 ± 0.255888 (W 0.0514761) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 21.9875 ± 0.0528933 (W 0.17601) | 35.6649 ± 0.431855 (W 0.708956) | 20.9361 ± 0.291761 (W 0.12643) | 🔵 faer-fork 1.62× faster than `faer-upstream` | · |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 31.248 ± 0.0796727 (W 0.177971) | 32.6225 ± 0.209503 (W 0.146494) | 63.6424 ± 1.38013 (W 1.71872) | · | 🔵 faer-fork 2.04× faster than `lapack-mkl` |  | 11.3737 ± 0.053661 (W 0.288099) | 14.602 ± 0.192648 (W 0.0569529) | 16.713 ± 0.198464 (W 0.154338) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 8.20863 ± 0.137341 (W 0.2644) | 12.9282 ± 0.522454 (W 0.335321) | 10.2048 ± 0.0661702 (W 0.0865691) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.745689 ± 0.00618536 (W 0.00187453) | 0.834976 ± 0.00674356 (W 0.00189852) | 1.52022 ± 0.0348464 (W 0.00748536) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 2.04× faster than `lapack-mkl` |  | 0.442845 ± 0.00444714 (W 0.00484672) | 0.77452 ± 0.0228907 (W 0.0160863) | 0.612026 ± 0.00196544 (W 0.0096515) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` | `!` between-start range over 5% | 0.390986 ± 0.0112464 (W 0.00392851) | 0.919604 ± 0.00259413 (W 0.0294148) | 0.451331 ± 0.00267212 (W 0.0115234) | 🔵 faer-fork 2.35× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.141123 ± 0.000389791 (W 0.00116207) | 0.141353 ± 0.0002982 (W 0.0013635) | 0.06432 ± 0.0429869 (W 0.000119286) | · | 🔴 faer-fork 2.19× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.140791 ± 0.000300814 (W 0.00018628) | 0.141203 ± 0.000251418 (W 0.00146516) | 0.064118 ± 0.0433599 (W 8.68694e-05) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.141364 ± 0.00083759 (W 0.0014138) | 0.141134 ± 0.00136792 (W 0.00158939) | 0.064159 ± 0.0431774 (W 0.000228845) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n64/b1` | 0.519307 ± 0.00201905 (W 0.00192494) | 0.519423 ± 0.00117224 (W 0.00204165) | 0.264867 ± 0.000896584 (W 0.00170972) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 0.519602 ± 0.00256259 (W 0.00214406) | 0.520042 ± 0.000429708 (W 0.00218589) | 0.269324 ± 0.000541166 (W 0.00157962) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  | 0.51796 ± 0.000579538 (W 0.00415561) | 0.52044 ± 0.00195756 (W 0.00185402) | 0.27002 ± 0.000805705 (W 0.00185482) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.18693 ± 0.000761789 (W 0.00205605) | 1.18749 ± 0.00190985 (W 0.00120446) | 0.642418 ± 0.00872538 (W 0.00263584) | · | 🔴 faer-fork 1.85× slower than `lapack-mkl` |  | 1.18518 ± 0.00165929 (W 0.00207943) | 1.18564 ± 0.00125469 (W 0.00207554) | 0.603986 ± 0.00233995 (W 0.00201007) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 1.18493 ± 0.0082485 (W 0.00243131) | 1.18934 ± 0.00266961 (W 0.00201056) | 0.598117 ± 0.000599566 (W 0.00213934) | · | 🔴 faer-fork 1.98× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.6922 ± 0.00230797 (W 0.00324547) | 2.68984 ± 0.00271537 (W 0.00595545) | 1.19968 ± 0.00139076 (W 0.00262338) | · | 🔴 faer-fork 2.24× slower than `lapack-mkl` |  | 2.23246 ± 0.00689831 (W 0.00195705) | 2.22494 ± 0.00960274 (W 0.00698914) | 1.13772 ± 0.00486624 (W 0.0016961) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 2.21929 ± 0.05069 (W 0.00401675) | 2.21507 ± 0.0456722 (W 0.0129428) | 1.12958 ± 0.00437169 (W 0.00265477) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.4279 ± 0.025215 (W 0.0185251) | 12.4568 ± 0.0158036 (W 0.0176516) | 6.96807 ± 0.00651403 (W 0.0162973) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  | 10.9057 ± 0.0596339 (W 0.0406935) | 10.8408 ± 0.0053196 (W 0.0490097) | 6.14126 ± 0.0236432 (W 0.00900878) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  | 10.991 ± 0.0243639 (W 0.0178887) | 10.9696 ± 0.0337845 (W 0.0292156) | 5.99749 ± 0.0197162 (W 0.0102834) | · | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 66.2473 ± 0.346623 (W 0.054978) | 66.3036 ± 0.0831047 (W 0.0702119) | 47.6928 ± 0.155067 (W 0.0701238) | · | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  | 48.3052 ± 0.307156 (W 0.196148) | 47.9213 ± 0.238324 (W 0.236534) | 25.7915 ± 0.0566968 (W 0.0371113) | · | 🔴 faer-fork 1.87× slower than `lapack-mkl` |  | 49.5302 ± 0.557605 (W 0.397398) | 49.5773 ± 0.57058 (W 0.543515) | 22.5602 ± 0.373122 (W 0.0206632) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.48587 ± 0.00471473 (W 0.00473797) | 1.49733 ± 0.00526564 (W 0.00694681) | 1.3932 ± 0.0041686 (W 0.00274052) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 1.63457 ± 0.0219827 (W 0.0192951) | 2.09621 ± 0.0133251 (W 0.012767) | 0.947266 ± 0.00234497 (W 0.00336586) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  | 1.77056 ± 0.0117358 (W 0.0316673) | 2.47646 ± 0.01152 (W 0.0286998) | 0.812814 ± 0.00116719 (W 0.00233817) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔴 faer-fork 2.18× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 44.9689 ± 0.633068 (W 0.0603378) | 45.1436 ± 0.608171 (W 0.458362) | 46.394 ± 0.293303 (W 0.078739) | · | · |  | 31.1167 ± 0.0836229 (W 0.192776) | 35.5076 ± 0.0673603 (W 0.130698) | 22.7507 ± 0.092888 (W 0.0754864) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 29.6695 ± 0.0191047 (W 0.117777) | 37.268 ± 0.0672859 (W 0.20582) | 16.9329 ± 0.264995 (W 0.0611515) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 39.131 ± 0.14759 (W 0.0505657) | 39.1441 ± 0.0860001 (W 0.0401494) | 183.284 ± 0.165887 (W 2.93993) | · | 🔵 faer-fork 4.68× faster than `lapack-mkl` |  | 25.5283 ± 0.196353 (W 0.13275) | 29.7354 ± 0.0540966 (W 0.0789569) | 93.1207 ± 1.43803 (W 0.281812) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 3.65× faster than `lapack-mkl` |  | 24.0173 ± 0.0279517 (W 0.0682685) | 31.6771 ± 0.0771553 (W 1.03632) | 79.7123 ± 0.329577 (W 0.196171) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 3.32× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.41065 ± 0.00304518 (W 0.00313789) | 1.42225 ± 0.00454783 (W 0.00473073) | 2.64343 ± 0.0766309 (W 0.00609416) | · | 🔵 faer-fork 1.87× faster than `lapack-mkl` | `!` between-start range over 5% | 1.58143 ± 0.00610687 (W 0.0207439) | 2.02048 ± 0.016453 (W 0.032884) | 2.09832 ± 0.0120957 (W 0.00346241) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 1.70325 ± 0.0135394 (W 0.0241416) | 2.38872 ± 0.0287965 (W 0.0277718) | 2.07092 ± 0.00926778 (W 0.00774385) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.185948 ± 0.010632 (W 0.00148409) | 0.186248 ± 0.0116084 (W 0.00131871) | 0.177497 ± 0.000169004 (W 0.0012953) | · | · | `!` between-start range over 5% | 0.184795 ± 0.0131476 (W 0.00175195) | 0.185867 ± 0.00136962 (W 0.00140856) | 0.185563 ± 0.000217155 (W 0.00133731) | · | · | `!` between-start range over 5% | 0.183554 ± 0.000621846 (W 0.00143639) | 0.184242 ± 0.000111122 (W 0.00161005) | 0.187217 ± 0.000593822 (W 0.000981494) | · | · |  |
| `svd_thin/n64/b1` | 0.914264 ± 0.00391597 (W 0.00249115) | 0.914924 ± 0.00474607 (W 0.000779907) | 0.746601 ± 0.000672364 (W 0.0052286) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 0.950969 ± 0.0035295 (W 0.00353748) | 0.952184 ± 0.00153805 (W 0.00246938) | 0.667454 ± 0.006381 (W 0.00178248) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 0.963124 ± 0.00427166 (W 0.00451977) | 0.963413 ± 0.00319469 (W 0.0050772) | 0.661803 ± 0.0050654 (W 0.00541811) | · | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.21693 ± 0.0430543 (W 0.00307252) | 2.22193 ± 0.00537231 (W 0.00272314) | 1.68946 ± 0.0622417 (W 0.00618501) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` | `!` between-start range over 5% | 2.3238 ± 0.014354 (W 0.0169865) | 2.25287 ± 0.0502236 (W 0.0253794) | 1.41109 ± 0.0505173 (W 0.00389241) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` | `!` between-start range over 5% | 2.30497 ± 0.0339005 (W 0.0140402) | 2.30606 ± 0.0132126 (W 0.0122523) | 1.36904 ± 0.0479411 (W 0.00591794) | · | 🔴 faer-fork 1.68× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.6997 ± 0.00708482 (W 0.00592824) | 3.6985 ± 0.00532597 (W 0.00630109) | 3.40733 ± 0.0269894 (W 0.0187039) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 3.0435 ± 0.0485848 (W 0.0173521) | 3.0339 ± 0.0371116 (W 0.0381459) | 2.63271 ± 0.00651746 (W 0.00534171) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 3.0321 ± 0.010956 (W 0.0119834) | 3.0988 ± 0.0312955 (W 0.016734) | 2.51996 ± 0.0106393 (W 0.0094848) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.4797 ± 0.0613198 (W 0.0185238) | 18.4804 ± 0.0456229 (W 0.0701742) | 18.1401 ± 0.0425973 (W 0.0635253) | · | · |  | 13.6759 ± 0.0327362 (W 0.0285545) | 13.6855 ± 0.0225379 (W 0.0784837) | 12.4855 ± 0.0259003 (W 0.0219048) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 13.458 ± 0.0542197 (W 0.0364541) | 13.8034 ± 0.0950775 (W 0.0613756) | 11.4968 ± 0.0613666 (W 0.0129433) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.795 ± 0.121104 (W 0.0582745) | 105.731 ± 0.0241225 (W 0.0731431) | 117.02 ± 0.494578 (W 0.375383) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 61.5873 ± 0.112521 (W 0.210793) | 61.7037 ± 0.337649 (W 0.322589) | 57.6917 ± 2.30389 (W 0.0817486) | · | · | `!` between-start range over 5% | 59.3765 ± 0.196605 (W 0.384117) | 60.8468 ± 0.305733 (W 0.333733) | 49.0817 ± 2.20374 (W 0.246133) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.50358 ± 0.00407685 (W 0.00450184) | 2.51114 ± 0.00866005 (W 0.00343653) | 3.05097 ± 0.00753047 (W 0.00392965) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 2.37299 ± 0.016378 (W 0.016195) | 2.80066 ± 0.00569242 (W 0.0231671) | 1.89295 ± 0.0045709 (W 0.00474607) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 2.51371 ± 0.0210916 (W 0.0260874) | 3.1461 ± 0.0182989 (W 0.0395276) | 1.67351 ± 0.00201702 (W 0.00608134) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 88.2232 ± 0.460967 (W 0.129845) | 88.2145 ± 0.401712 (W 0.140829) | 120.752 ± 0.15753 (W 0.112666) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 46.7845 ± 0.072407 (W 0.166816) | 50.3638 ± 0.00700991 (W 0.857386) | 48.7268 ± 2.32985 (W 0.153486) | 🔵 faer-fork 1.08× faster than `faer-upstream` | · | `!` between-start range over 5% | 40.5871 ± 0.112097 (W 0.0847445) | 50.4496 ± 0.418715 (W 1.02526) | 36.5586 ± 0.182442 (W 0.082697) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 83.1817 ± 0.322263 (W 0.0803982) | 83.0052 ± 0.26274 (W 0.207065) | 238.343 ± 6.91556 (W 0.9611) | · | 🔵 faer-fork 2.87× faster than `lapack-mkl` | `!` between-start range over 5% | 41.2569 ± 0.191761 (W 0.189246) | 44.679 ± 0.249553 (W 0.169727) | 123.581 ± 1.55451 (W 0.88384) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 3.00× faster than `lapack-mkl` |  | 35.1903 ± 0.109577 (W 0.130439) | 44.8579 ± 0.615064 (W 0.799491) | 103.661 ± 0.779919 (W 0.338727) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 2.95× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 2.45458 ± 0.0094933 (W 0.00646183) | 2.46223 ± 0.00377263 (W 0.00454859) | 4.19093 ± 0.00718327 (W 0.00427877) | · | 🔵 faer-fork 1.71× faster than `lapack-mkl` |  | 2.31403 ± 0.0463872 (W 0.0373738) | 2.7145 ± 0.107123 (W 0.0185693) | 3.04774 ± 0.0158148 (W 0.0197589) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | `!` between-start range over 5% | 2.47402 ± 0.0217434 (W 0.0142418) | 3.08998 ± 0.0138806 (W 0.0288968) | 2.91771 ± 0.0144521 (W 0.00737577) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.114872 ± 0.000283451 (W 0.00144236) | 0.113261 ± 0.000485466 (W 0.000156832) | 0.100548 ± 0.000147279 (W 0.00155295) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 0.114223 ± 0.000524478 (W 0.00185039) | 0.113553 ± 0.000447341 (W 0.00135272) | 0.105247 ± 0.000236184 (W 0.000259311) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 0.114532 ± 0.000370065 (W 0.000247246) | 0.113232 ± 0.000323548 (W 0.00125215) | 0.106539 ± 0.000476105 (W 0.00147884) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.489843 ± 0.000589773 (W 0.00197951) | 0.486472 ± 0.00182146 (W 0.00187299) | 0.394705 ± 0.000903397 (W 0.0017059) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 0.505893 ± 0.00231548 (W 0.00217344) | 0.500676 ± 0.0302411 (W 0.00335106) | 0.271208 ± 0.000718716 (W 0.00127627) | · | 🔴 faer-fork 1.87× slower than `lapack-mkl` | `!` between-start range over 5% | 0.512355 ± 0.00174046 (W 0.00324232) | 0.506859 ± 0.00451993 (W 0.00419018) | 0.261555 ± 0.0016913 (W 0.00176042) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.16673 ± 0.00393873 (W 0.00213187) | 1.15784 ± 0.00146157 (W 0.00243558) | 0.909025 ± 0.00326517 (W 0.00706144) | · | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 1.22054 ± 0.0205322 (W 0.0259474) | 1.21957 ± 0.00420962 (W 0.0257116) | 0.591137 ± 0.00245331 (W 0.00210208) | · | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  | 1.24564 ± 0.00490147 (W 0.014562) | 1.27834 ± 0.0194775 (W 0.0118563) | 0.575783 ± 0.00206383 (W 0.00234309) | · | 🔴 faer-fork 2.16× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.26412 ± 0.00783594 (W 0.00334796) | 2.25306 ± 0.00470927 (W 0.00185617) | 1.86939 ± 0.00972255 (W 0.0070638) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 2.32164 ± 0.0154716 (W 0.0326628) | 2.33362 ± 0.0235224 (W 0.0422971) | 1.07368 ± 0.0655827 (W 0.00524985) | · | 🔴 faer-fork 2.16× slower than `lapack-mkl` | `!` between-start range over 5% | 2.3782 ± 0.0377761 (W 0.0419403) | 2.321 ± 0.016875 (W 0.0187025) | 1.00597 ± 0.00321578 (W 0.00374744) | · | 🔴 faer-fork 2.36× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.81864 ± 0.0392171 (W 0.0121591) | 9.8067 ± 0.0163615 (W 0.0147224) | 10.0263 ± 0.00708295 (W 0.0122736) | · | · |  | 7.01551 ± 0.0359245 (W 0.0350648) | 6.96095 ± 0.0347743 (W 0.0500478) | 4.7871 ± 0.0128865 (W 0.00761726) | · | 🔴 faer-fork 1.47× slower than `lapack-mkl` |  | 6.90524 ± 0.0335751 (W 0.0319925) | 7.04601 ± 0.0148922 (W 0.0378386) | 4.01437 ± 0.0072799 (W 0.00895741) | · | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 48.8467 ± 0.291842 (W 0.0569289) | 48.9348 ± 0.4129 (W 0.0203272) | 61.1971 ± 0.0615074 (W 0.124721) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 26.1774 ± 0.235796 (W 0.0563109) | 26.0817 ± 0.228266 (W 0.0722356) | 21.6924 ± 0.0786998 (W 0.0415119) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 24.4234 ± 0.147554 (W 0.0417913) | 25.1217 ± 0.190374 (W 0.115665) | 15.271 ± 0.0341265 (W 0.0359648) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008236 ± 3.50761e-05 (W 5.68331e-05) | 0.008255 ± 5.31068e-05 (W 4.30836e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008315 ± 4.16333e-05 (W 6.03763e-05) | 0.008475 ± 1.00167e-05 (W 8.93376e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008416 ± 0.000151889 (W 4.74795e-05) | 0.008506 ± 5.97523e-05 (W 0.000145705) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008225 ± 3.06649e-05 (W 4.87063e-05) | 0.008286 ± 4.08697e-05 (W 3.78457e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008355 ± 0.000115889 (W 6.6282e-05) | 0.008516 ± 4.32474e-05 (W 0.000109737) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008406 ± 0.000172143 (W 4.95096e-05) | 0.008425 ± 0.000123977 (W 8.91532e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040365 ± 5.34821e-05 (W 0.000128192) | 0.040506 ± 0.000439129 (W 0.00161403) | - | · | - | `*` one row has no measurement here | 0.024085 ± 0.000321762 (W 0.000377047) | 0.023815 ± 0.00102016 (W 0.00105715) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.019777 ± 0.000560607 (W 0.00185349) | 0.027131 ± 0.000759292 (W 0.00154803) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040475 ± 0.000139177 (W 5.89067e-05) | 0.040747 ± 0.000154507 (W 0.000112917) | - | · | - | `*` one row has no measurement here | 0.024607 ± 0.000510021 (W 0.00129639) | 0.023905 ± 0.00040726 (W 0.000519892) | - | · | - | `*` one row has no measurement here | 0.019716 ± 0.000532772 (W 0.000619533) | 0.027151 ± 0.00174578 (W 0.00306275) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.120695 ± 0.000189352 (W 9.40223e-05) | 0.120753 ± 0.0002452 (W 0.00165641) | - | · | - | `*` one row has no measurement here | 0.049062 ± 0.000127071 (W 0.000469148) | 0.049332 ± 0.000426244 (W 0.00127708) | - | · | - | `*` one row has no measurement here | 0.03803 ± 0.000794823 (W 0.00100382) | 0.061725 ± 0.00214784 (W 0.0018159) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.120935 ± 0.000215806 (W 0.00189445) | 0.121127 ± 0.00052846 (W 0.000149014) | - | · | - | `*` one row has no measurement here | 0.049904 ± 0.000441355 (W 0.000841096) | 0.049642 ± 0.00156144 (W 0.00166673) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.037108 ± 0.000563447 (W 0.000806677) | 0.062145 ± 0.00194712 (W 0.00224887) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.258432 ± 0.000721328 (W 0.00202577) | 0.259431 ± 0.000855635 (W 0.0017329) | - | · | - | `*` one row has no measurement here | 0.085009 ± 0.000601207 (W 0.000713842) | 0.084076 ± 0.00138458 (W 0.000780921) | - | · | - | `*` one row has no measurement here | 0.060342 ± 0.00116332 (W 0.00158265) | 0.10165 ± 0.00126796 (W 0.00178664) | - | 🔵 faer-fork 1.68× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.260053 ± 0.000374193 (W 0.0018168) | 0.259554 ± 0.000383715 (W 0.00222744) | - | · | - | `*` one row has no measurement here | 0.085128 ± 0.00193197 (W 0.000761493) | 0.085349 ± 0.00084065 (W 0.00149379) | - | · | - | `*` one row has no measurement here | 0.061805 ± 0.00190734 (W 0.00171457) | 0.102921 ± 0.00210951 (W 0.00199093) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.90595 ± 0.00738667 (W 0.00351415) | 1.91136 ± 0.00708239 (W 0.00816368) | - | · | - | `*` one row has no measurement here | 0.526665 ± 0.00211214 (W 0.00330873) | 0.524558 ± 0.00391294 (W 0.00318094) | - | · | - | `*` one row has no measurement here | 0.286445 ± 0.00340216 (W 0.00215282) | 0.414062 ± 0.012908 (W 0.0207255) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.91481 ± 0.00388538 (W 0.00223382) | 1.91266 ± 0.00214833 (W 0.00278333) | - | · | - | `*` one row has no measurement here | 0.526835 ± 0.00336497 (W 0.0080245) | 0.528562 ± 0.00463409 (W 0.0046241) | - | · | - | `*` one row has no measurement here | 0.291752 ± 0.000801243 (W 0.00491764) | 0.404965 ± 0.0121052 (W 0.0188025) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.8871 ± 0.0329637 (W 0.0170185) | 15.8259 ± 0.0225637 (W 0.0363356) | - | · | - | `*` one row has no measurement here | 4.15041 ± 0.0150901 (W 0.0211476) | 4.08299 ± 0.00779646 (W 0.0103511) | - | · | - | `*` one row has no measurement here | 2.26966 ± 0.00926821 (W 0.00993802) | 2.53628 ± 0.0170211 (W 0.164652) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.9391 ± 0.0295444 (W 0.0319341) | 15.8769 ± 0.0235653 (W 0.0260846) | - | · | - | `*` one row has no measurement here | 4.17727 ± 0.0179443 (W 0.0107624) | 4.15768 ± 0.033883 (W 0.0236863) | - | · | - | `*` one row has no measurement here | 2.26672 ± 0.018919 (W 0.0141509) | 2.59382 ± 0.0887071 (W 0.155885) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.556039 ± 0.000194613 (W 0.0018528) | 0.565394 ± 0.00932327 (W 0.00252193) | - | · | - | `*` one row has no measurement here | 0.18206 ± 0.0107228 (W 0.00190965) | 0.160228 ± 0.000893624 (W 0.00174607) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.154024 ± 0.0034114 (W 0.00574474) | 0.137655 ± 0.00160358 (W 0.00248502) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.555165 ± 0.0017663 (W 0.00189004) | 0.556079 ± 0.0120924 (W 0.00171558) | - | · | - | `*` one row has no measurement here | 0.183812 ± 0.00452348 (W 0.00202626) | 0.163585 ± 0.0030017 (W 0.00180455) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.152985 ± 0.00163489 (W 0.00502584) | 0.136053 ± 0.000220076 (W 0.00264741) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.0409 ± 0.0472299 (W 0.0336189) | 35.0374 ± 0.101241 (W 0.0507257) | - | · | - | `*` one row has no measurement here | 10.0659 ± 0.132273 (W 0.0850683) | 9.40534 ± 0.0717176 (W 0.0476562) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 6.48192 ± 0.0207009 (W 0.0534668) | 5.00519 ± 0.0527661 (W 0.131946) | - | 🔴 faer-fork 1.30× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.0989 ± 0.0834798 (W 0.0283458) | 35.058 ± 0.0921076 (W 0.0498694) | - | · | - | `*` one row has no measurement here | 10.0218 ± 0.225377 (W 0.0615101) | 9.41935 ± 0.076621 (W 0.0388262) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here | 6.56524 ± 0.0596931 (W 0.135981) | 5.0511 ± 0.0223198 (W 0.0314819) | - | 🔴 faer-fork 1.30× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007113 ± 7e-05 (W 3.22366e-05) | 0.007103 ± 5.68624e-05 (W 4.08656e-05) | 0.009828 ± 4.6188e-05 (W 5.63498e-05) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007003 ± 0.000118874 (W 2.63875e-05) | 0.006993 ± 0.000108167 (W 3.94107e-05) | 0.009698 ± 6.70099e-05 (W 5.81145e-05) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007053 ± 9.0185e-05 (W 4.69042e-05) | 0.006963 ± 8.0829e-05 (W 3.19734e-05) | 0.009778 ± 0.000111879 (W 7.85704e-05) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.025979 ± 0.000185203 (W 0.000132504) | 0.025718 ± 8.59089e-05 (W 0.000212177) | 0.033942 ± 0.000107462 (W 0.00122578) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 0.025718 ± 0.000190553 (W 0.000235479) | 0.04277 ± 0.000671461 (W 0.00265601) | 0.033463 ± 6.7159e-05 (W 8.53229e-05) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 0.025888 ± 0.000286131 (W 0.000161989) | 0.052206 ± 0.0012604 (W 0.00334214) | 0.033652 ± 0.000231467 (W 0.000146704) | 🔵 faer-fork 2.02× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.067404 ± 0.0028967 (W 0.00229438) | 0.067365 ± 0.00241959 (W 0.00236036) | 0.074478 ± 0.000116453 (W 0.000117955) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` (marginal: spread 0.80 of the difference) | `!` between-start range over 5% | 0.063218 ± 0.000248154 (W 0.00221471) | 0.096338 ± 0.00235274 (W 0.00478552) | 0.074409 ± 0.000106068 (W 0.000245795) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.05923 ± 0.00209414 (W 0.000139134) | 0.116367 ± 0.00582099 (W 0.00487551) | 0.073748 ± 0.000319427 (W 0.000136675) | 🔵 faer-fork 1.96× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.145119 ± 0.00106495 (W 0.00149878) | 0.14469 ± 0.000396572 (W 0.00244261) | 0.133828 ± 0.000273942 (W 0.00171996) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 0.14543 ± 0.0017979 (W 0.00248353) | 0.220261 ± 0.00283865 (W 0.00431997) | 0.132698 ± 7.5831e-05 (W 0.000187511) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 0.145733 ± 0.000347278 (W 0.00143525) | 0.224447 ± 0.0205344 (W 0.00540221) | 0.132747 ± 0.000423406 (W 0.000373941) | 🔵 faer-fork 1.54× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1` | 0.697463 ± 0.112737 (W 0.00316362) | 0.702182 ± 0.11207 (W 0.00129632) | 0.816878 ± 0.000878417 (W 0.0017989) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.703507 ± 0.117432 (W 0.00500049) | 0.84798 ± 0.103491 (W 0.0146955) | 0.327168 ± 0.00281636 (W 0.00228916) | · | 🔴 faer-fork 2.15× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.708331 ± 0.119432 (W 0.00530326) | 0.937564 ± 0.114223 (W 0.0266516) | 0.316319 ± 0.00346775 (W 0.00256591) | · | 🔴 faer-fork 2.24× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 6.11857 ± 0.0175697 (W 0.00961598) | 6.13516 ± 0.0107909 (W 0.0109155) | 5.23459 ± 0.0329165 (W 0.0151478) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 4.30421 ± 0.0726587 (W 0.0774686) | 4.5822 ± 0.0407653 (W 0.0737616) | 1.62809 ± 0.0152304 (W 0.00483017) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 2.64× slower than `lapack-mkl` |  | 4.14213 ± 0.037875 (W 0.0304219) | 4.75914 ± 0.0496226 (W 0.053172) | 1.23225 ± 0.00167161 (W 0.00623495) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 3.36× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.383727 ± 0.00084868 (W 0.00254619) | 0.380949 ± 0.00145869 (W 0.00345655) | 0.285771 ± 0.00032754 (W 0.00225483) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 0.404736 ± 0.00781867 (W 0.0106174) | 0.42905 ± 0.000794278 (W 0.00659246) | 0.286694 ± 0.001234 (W 0.00262401) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 0.390992 ± 0.00264886 (W 0.00367246) | 0.445964 ± 0.00339851 (W 0.00833058) | 0.285603 ± 0.00111419 (W 0.00210257) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  |
| `lu/4096x256/b1` | 13.2891 ± 0.02711 (W 0.031699) | 13.2883 ± 0.0170643 (W 0.0403693) | 11.6397 ± 0.0139772 (W 0.0144188) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 7.35458 ± 0.0132619 (W 0.0215157) | 7.37286 ± 0.0256865 (W 0.0279519) | 11.6026 ± 0.0132405 (W 0.0257813) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 6.65069 ± 0.0326923 (W 0.0178265) | 6.71395 ± 0.0581901 (W 0.0185365) | 3.12502 ± 0.0144239 (W 0.00804013) | · | 🔴 faer-fork 2.13× slower than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 13.307 ± 0.0217771 (W 0.0289575) | 13.3253 ± 0.0252949 (W 0.0219523) | 209.781 ± 0.319147 (W 0.0825487) | · | 🔵 faer-fork 15.76× faster than `lapack-mkl` |  | 4.39215 ± 0.0108092 (W 0.0227933) | 4.67563 ± 0.017869 (W 0.0322076) | 5.32059 ± 0.0460729 (W 0.0117332) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 2.91557 ± 0.00294697 (W 0.038235) | 3.3671 ± 0.0302065 (W 0.049412) | 3.17604 ± 0.0194747 (W 0.00540187) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.310829 ± 0.000707672 (W 0.00214898) | 0.310846 ± 0.00134011 (W 0.00133982) | 3.13113 ± 0.0200906 (W 0.00220963) | · | 🔵 faer-fork 10.07× faster than `lapack-mkl` |  | 0.135506 ± 0.00237178 (W 0.00331332) | 0.169825 ± 0.00115682 (W 0.00544018) | 0.238154 ± 0.00200097 (W 0.00414746) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.76× faster than `lapack-mkl` |  | 0.114665 ± 0.001561 (W 0.00157214) | 0.154882 ± 0.00144676 (W 0.00481365) | 0.132547 ± 0.00178159 (W 0.0016382) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010449 ± 9.56574e-05 (W 6.55225e-05) | 0.010609 ± 0.000158652 (W 5.83121e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01039 ± 0.000225382 (W 0.00019773) | 0.01058 ± 0.000112829 (W 6.38216e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01082 ± 0.000312389 (W 8.75631e-05) | 0.01037 ± 0.000142584 (W 3.87066e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.045885 ± 0.000339907 (W 0.000231107) | 0.046135 ± 0.000179651 (W 0.000168464) | - | · | - | `*` one row has no measurement here | 0.045846 ± 0.000116663 (W 0.00092226) | 0.045906 ± 0.000545992 (W 0.00020293) | - | · | - | `*` one row has no measurement here | 0.045834 ± 0.000336441 (W 0.000283814) | 0.045675 ± 0.000445945 (W 0.000163855) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.135212 ± 0.00248934 (W 0.00241425) | 0.135681 ± 0.00163107 (W 0.000518265) | - | · | - | `*` one row has no measurement here | 0.132356 ± 0.000722103 (W 0.00195482) | 0.132037 ± 0.000299246 (W 0.00217892) | - | · | - | `*` one row has no measurement here | 0.127215 ± 0.00274014 (W 0.00149232) | 0.127156 ± 0.00378378 (W 0.00181869) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.292127 ± 0.00106124 (W 0.00196503) | 0.28987 ± 0.000199229 (W 0.0018264) | - | · | - | `*` one row has no measurement here | 0.289137 ± 0.00085745 (W 0.00252135) | 0.288869 ± 0.00252178 (W 0.00194694) | - | · | - | `*` one row has no measurement here | 0.287805 ± 0.000698961 (W 0.00201086) | 0.289479 ± 0.00138975 (W 0.00176543) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.61747 ± 0.0168268 (W 0.007789) | 2.61415 ± 0.0129633 (W 0.00970717) | - | · | - | `*` one row has no measurement here | 2.61165 ± 0.00656335 (W 0.00736624) | 2.61619 ± 0.00340145 (W 0.00878863) | - | · | - | `*` one row has no measurement here | 2.63391 ± 0.022588 (W 0.00964716) | 2.61872 ± 0.0156068 (W 0.00641181) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.4702 ± 0.12324 (W 0.0374968) | 21.4585 ± 0.105887 (W 0.0270549) | - | · | - | `*` one row has no measurement here | 17.0535 ± 0.227767 (W 0.207356) | 16.9726 ± 0.0468543 (W 0.133741) | - | · | - | `*` one row has no measurement here | 16.6693 ± 0.12668 (W 0.114482) | 16.8342 ± 0.0807006 (W 0.0728058) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.732203 ± 0.00151634 (W 0.00203038) | 0.733076 ± 0.00341474 (W 0.0102875) | - | · | - | `*` one row has no measurement here | 0.731226 ± 0.00157288 (W 0.00300683) | 0.73015 ± 0.000385172 (W 0.00199249) | - | · | - | `*` one row has no measurement here | 0.731042 ± 0.00297566 (W 0.0068927) | 0.730502 ± 0.000730097 (W 0.00629875) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 47.0399 ± 0.318404 (W 0.164123) | 47.0657 ± 0.975903 (W 0.163478) | - | · | - | `*` one row has no measurement here | 17.6977 ± 0.0667053 (W 0.109663) | 17.6578 ± 0.0622179 (W 0.137436) | - | · | - | `*` one row has no measurement here | 13.6831 ± 0.120983 (W 0.071811) | 13.7097 ± 0.08451 (W 0.0960488) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 73.2744 ± 1.17308 (W 0.272335) | 72.8919 ± 0.814807 (W 0.293179) | - | · | - | `*` one row has no measurement here | 35.2367 ± 0.403736 (W 0.194033) | 35.2636 ± 0.658806 (W 0.254924) | - | · | - | `*` one row has no measurement here | 30.3552 ± 0.124871 (W 0.14464) | 30.2133 ± 0.211278 (W 0.161992) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.05419 ± 0.00392714 (W 0.00710961) | 1.06429 ± 0.00507535 (W 0.00399554) | - | · | - | `*` one row has no measurement here | 1.05372 ± 0.0015582 (W 0.00212858) | 1.04812 ± 0.27807 (W 0.00216524) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.06409 ± 0.00263053 (W 0.00389815) | 1.05132 ± 0.00621734 (W 0.00247254) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003396 ± 2.70247e-05 (W 4.94085e-05) | 0.003186 ± 0.00015308 (W 2.07364e-05) | 0.003337 ± 3.23574e-05 (W 4.15933e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003356 ± 3.05505e-05 (W 4.36715e-05) | 0.003096 ± 7.81025e-05 (W 2.52824e-05) | 0.003317 ± 1.58219e-05 (W 1.41527e-05) | 🔴 faer-fork 1.08× slower than `faer-upstream` | · | dispatch-dominated (row under 20 us) | 0.003336 ± 6.68356e-05 (W 3.29135e-05) | 0.003156 ± 0.000208567 (W 3.08221e-05) | 0.003336 ± 2.08167e-05 (W 2.40832e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.016291 ± 0.000106927 (W 3.69621e-05) | 0.014648 ± 0.00118271 (W 3.09241e-05) | 0.014027 ± 0.000238957 (W 5.54977e-05) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.01602 ± 0.000167004 (W 5.1897e-05) | 0.014658 ± 1.76163e-05 (W 5.70465e-05) | 0.014166 ± 0.00012108 (W 3.39116e-05) | 🔴 faer-fork 1.09× slower than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.016351 ± 8.50314e-05 (W 6.22093e-05) | 0.015088 ± 0.00117504 (W 2.83602e-05) | 0.013876 ± 0.000186388 (W 3.99662e-05) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.032111 ± 0.00225864 (W 7.68778e-05) | 0.030095 ± 0.00148749 (W 6.6778e-05) | 0.03804 ± 0.000422034 (W 0.000119797) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5% | 0.050423 ± 0.000725039 (W 0.00310722) | 0.061934 ± 0.0029908 (W 0.00532983) | 0.037982 ± 0.000104504 (W 5.73167e-05) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` | `!` between-start range over 5% | 0.057356 ± 0.000338394 (W 0.00283649) | 0.070291 ± 0.00212631 (W 0.00204717) | 0.038071 ± 0.000232143 (W 9.92472e-05) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.063659 ± 0.000339559 (W 0.000139453) | 0.060263 ± 0.000160376 (W 0.000146015) | 0.093583 ± 0.000410903 (W 0.000134604) | 🔴 faer-fork 1.06× slower than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 0.08117 ± 0.00307259 (W 0.00316619) | 0.100268 ± 0.00231576 (W 0.00319577) | 0.093314 ± 0.00113075 (W 0.000618093) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 0.087272 ± 0.000460248 (W 0.00391994) | 0.095858 ± 0.00140579 (W 0.00270436) | 0.091711 ± 0.000570919 (W 0.00135158) | 🔵 faer-fork 1.10× faster than `faer-upstream` | · |  |
| `cholesky/n256/b1` | 0.32398 ± 0.00460962 (W 0.00243333) | 0.316827 ± 0.00105192 (W 0.00392975) | 0.448406 ± 0.00110998 (W 0.00353647) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.34831 ± 0.00352181 (W 0.0341971) | 0.347085 ± 0.00821692 (W 0.0206179) | 0.242584 ± 0.0157204 (W 0.00403694) | · | 🔴 faer-fork 1.44× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.339522 ± 0.0115218 (W 0.0134689) | 0.380912 ± 0.00673677 (W 0.0217915) | 0.194374 ± 0.001397 (W 0.00157762) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.06662 ± 0.0030511 (W 0.00133201) | 2.06233 ± 0.00143088 (W 0.00331605) | 3.35353 ± 0.0232085 (W 0.0754398) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 1.12479 ± 0.0262677 (W 0.018448) | 1.20937 ± 0.0217362 (W 0.0653633) | 1.42029 ± 0.0136579 (W 0.0132067) | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.77 of the difference) | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 1.06628 ± 0.0139821 (W 0.0321013) | 1.201 ± 0.0144845 (W 0.0220119) | 0.958332 ± 0.00618734 (W 0.0103656) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000742 ± 7.75263e-05 (W 1.10589e-05) | 0.000761 ± 4.93288e-05 (W 1.86896e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000741 ± 1.73205e-05 (W 4.9295e-06) | 0.000771 ± 2.95014e-05 (W 1.4639e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000761 ± 1.78979e-05 (W 1.99825e-05) | 0.000781 ± 3.21455e-05 (W 1.81659e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001833 ± 0.000119876 (W 2.39625e-05) | 0.001743 ± 0.000160053 (W 2.66889e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001814 ± 2.0502e-05 (W 1.28919e-05) | 0.001793 ± 2.60832e-05 (W 1.81659e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001844 ± 9.13072e-05 (W 3.56132e-05) | 0.001723 ± 3.51188e-05 (W 1.17132e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.003136 ± 6.11583e-05 (W 2.70185e-05) | 0.003125 ± 8.41249e-05 (W 3.96232e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003095 ± 0.000136847 (W 2.96648e-05) | 0.003036 ± 0.000143493 (W 1.17558e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003056 ± 0.000207632 (W 1.8061e-05) | 0.002875 ± 0.000130577 (W 2.81833e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004879 ± 0.000365514 (W 2.18701e-05) | 0.004979 ± 0.000170098 (W 3.19578e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004247 ± 0.000232625 (W 2.66889e-05) | 0.004208 ± 0.000277885 (W 3.01048e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004718 ± 0.000289155 (W 3.87208e-05) | 0.004207 ± 2.04206e-05 (W 3.1305e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011391 ± 0.000848152 (W 5.53742e-05) | 0.011471 ± 0.000958532 (W 4.85829e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012453 ± 0.000991796 (W 6.07141e-05) | 0.012473 ± 0.000802069 (W 6.06737e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012643 ± 0.00209776 (W 7.00593e-05) | 0.012654 ± 0.00226672 (W 4.48576e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.04316 ± 0.000442034 (W 0.00156978) | 0.04277 ± 0.000495864 (W 0.00214003) | - | · | - | `*` one row has no measurement here | 0.042699 ± 0.00202207 (W 0.000589156) | 0.040306 ± 0.00077644 (W 0.000465492) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.049653 ± 0.00305476 (W 0.00342338) | 0.048731 ± 0.00343022 (W 0.00308356) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007915 ± 0.000118154 (W 4.91752e-05) | 0.007995 ± 0.000186815 (W 4e-05) | 0.009838 ± 0.000107503 (W 5.35649e-05) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007825 ± 8.56174e-05 (W 4.59815e-05) | 0.007945 ± 0.000264016 (W 3.14197e-05) | 0.009848 ± 6.4291e-05 (W 0.000101194) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007695 ± 5.89661e-05 (W 3.60735e-05) | 0.007784 ± 0.000162235 (W 3.93865e-05) | 0.009849 ± 5.00033e-05 (W 5.01996e-05) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026159 ± 0.000171885 (W 0.000179714) | 0.02684 ± 0.000470252 (W 0.000139758) | 0.033832 ± 0.000268937 (W 0.000116061) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.026059 ± 0.000157162 (W 0.000142892) | 0.044974 ± 0.000716597 (W 0.00252639) | 0.033602 ± 0.000166304 (W 6.08457e-05) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.025948 ± 0.000312714 (W 9.61208e-05) | 0.052767 ± 0.000875986 (W 0.00267237) | 0.033422 ± 0.0003104 (W 0.000107802) | 🔵 faer-fork 2.03× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.071201 ± 0.00259018 (W 0.0028244) | 0.071653 ± 0.00279123 (W 0.0021447) | 0.073726 ± 0.000341002 (W 0.000188335) | · | · | `!` between-start range over 5% | 0.065553 ± 0.0010636 (W 0.00224953) | 0.106099 ± 0.00304425 (W 0.00368196) | 0.073648 ± 0.000141952 (W 7.63629e-05) | 🔵 faer-fork 1.62× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5% | 0.059 ± 0.00372669 (W 0.00128943) | 0.113843 ± 0.00435189 (W 0.00664519) | 0.073387 ± 9.84226e-05 (W 0.000182676) | 🔵 faer-fork 1.93× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111467 ± 0.000465276 (W 0.00188292) | 0.112751 ± 0.000799521 (W 0.000646739) | 0.132606 ± 9.942e-05 (W 0.00159052) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.111848 ± 0.000727689 (W 0.000286968) | 0.177261 ± 0.005874 (W 0.00704985) | 0.132047 ± 4.0129e-05 (W 0.00143802) | 🔵 faer-fork 1.58× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% | 0.113211 ± 0.00129429 (W 0.00196399) | 0.182111 ± 0.00355853 (W 0.0058041) | 0.131324 ± 0.000411033 (W 0.00194921) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.661162 ± 0.00126821 (W 0.00331043) | 0.663491 ± 0.0011788 (W 0.0016095) | 0.813507 ± 0.00165966 (W 0.00567084) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.670429 ± 0.00407672 (W 0.00455731) | 0.757993 ± 0.0220562 (W 0.0143104) | 0.311893 ± 0.00107011 (W 0.00237325) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 2.15× slower than `lapack-mkl` | `!` between-start range over 5% | 0.675639 ± 0.00589073 (W 0.00222923) | 0.789531 ± 0.0201534 (W 0.0263227) | 0.303726 ± 0.00266448 (W 0.00269847) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 2.22× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1` | 6.09025 ± 0.00728143 (W 0.0207128) | 6.07711 ± 0.0101456 (W 0.014741) | 5.2299 ± 0.0110145 (W 0.00901475) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 4.2299 ± 0.0291616 (W 0.0300483) | 4.43994 ± 0.0656495 (W 0.0265474) | 1.61575 ± 0.0187973 (W 0.00404746) | · | 🔴 faer-fork 2.62× slower than `lapack-mkl` |  | 4.04971 ± 0.00814715 (W 0.0249284) | 4.50297 ± 0.0578288 (W 0.0638422) | 1.20281 ± 0.0103797 (W 0.0049979) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 3.37× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.017874 ± 4.74377e-05 (W 0.000100962) | 0.018574 ± 0.000273008 (W 0.0001105) | 0.011732 ± 0.000148436 (W 5.86191e-05) | · | 🔴 faer-fork 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017693 ± 0.000164621 (W 9.98609e-05) | 0.080098 ± 0.00312237 (W 0.00337281) | 0.011582 ± 9.06661e-05 (W 3.06317e-05) | 🔵 faer-fork 4.53× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017753 ± 0.00020108 (W 0.000115845) | 0.109124 ± 0.00287849 (W 0.00260717) | 0.011561 ± 5.80259e-05 (W 5.02524e-05) | 🔵 faer-fork 6.15× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.07471 ± 0.00101781 (W 0.000120231) | 0.076974 ± 8.10987e-05 (W 0.000183766) | 0.289755 ± 0.00034822 (W 0.00164035) | · | 🔵 faer-fork 3.88× faster than `lapack-mkl` |  | 0.088856 ± 0.00488877 (W 0.00141223) | 0.411917 ± 0.00417922 (W 0.00753465) | 0.289462 ± 0.000265987 (W 0.00164116) | 🔵 faer-fork 4.64× faster than `faer-upstream` | 🔵 faer-fork 3.26× faster than `lapack-mkl` | `!` between-start range over 5% | 0.094205 ± 0.000282985 (W 0.00134728) | 0.580416 ± 0.0074926 (W 0.0169757) | 0.289416 ± 0.000203657 (W 0.00156314) | 🔵 faer-fork 6.16× faster than `faer-upstream` | 🔵 faer-fork 3.07× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.164136 ± 0.00251724 (W 0.000871549) | 0.167673 ± 0.000480596 (W 0.00138896) | 0.930818 ± 0.00132671 (W 0.00160914) | · | 🔵 faer-fork 5.67× faster than `lapack-mkl` |  | 0.220132 ± 0.0171179 (W 0.0114646) | 0.852497 ± 0.0231589 (W 0.0098481) | 0.93006 ± 0.000786393 (W 0.00161901) | 🔵 faer-fork 3.87× faster than `faer-upstream` | 🔵 faer-fork 4.23× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.205142 ± 0.0150915 (W 0.00802004) | 1.15517 ± 0.0219646 (W 0.0148483) | 0.929961 ± 0.000438291 (W 0.000685486) | 🔵 faer-fork 5.63× faster than `faer-upstream` | 🔵 faer-fork 4.53× faster than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.280062 ± 0.00253193 (W 0.00183739) | 0.286331 ± 0.000523364 (W 0.00121333) | 0.332807 ± 0.00128725 (W 0.00318975) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.365922 ± 0.0302564 (W 0.00970719) | 1.14773 ± 0.0283223 (W 0.0110802) | 0.183233 ± 0.00160749 (W 0.00111152) | 🔵 faer-fork 3.14× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` | `!` between-start range over 5% | 0.34841 ± 0.0168622 (W 0.00783528) | 1.55927 ± 0.0301889 (W 0.0212484) | 0.145522 ± 0.000666144 (W 0.00172255) | 🔵 faer-fork 4.48× faster than `faer-upstream` | 🔴 faer-fork 2.39× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.37346 ± 0.007461 (W 0.00519265) | 1.39402 ± 0.00897758 (W 0.00257616) | 1.90118 ± 0.00285924 (W 0.00782002) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 1.32537 ± 0.0301896 (W 0.0253364) | 2.99347 ± 0.0284677 (W 0.0460187) | 0.621094 ± 0.00159034 (W 0.00356887) | 🔵 faer-fork 2.26× faster than `faer-upstream` | 🔴 faer-fork 2.13× slower than `lapack-mkl` |  | 1.31446 ± 0.00697526 (W 0.00787616) | 4.00627 ± 0.0363736 (W 0.0317159) | 0.542048 ± 0.00245267 (W 0.00369848) | 🔵 faer-fork 3.05× faster than `faer-upstream` | 🔴 faer-fork 2.42× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 7.96715 ± 0.039093 (W 0.0140604) | 8.02581 ± 0.0167361 (W 0.0129889) | 13.3764 ± 0.0250621 (W 0.0203227) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 4.75869 ± 0.0331083 (W 0.028929) | 8.40417 ± 0.0406543 (W 0.0540318) | 3.66032 ± 0.00666216 (W 0.00798516) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 4.51866 ± 0.0203845 (W 0.0215363) | 9.99718 ± 0.0340006 (W 0.141805) | 2.19879 ± 0.00644177 (W 0.00290428) | 🔵 faer-fork 2.21× faster than `faer-upstream` | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.772554 ± 0.00453962 (W 0.00326855) | 0.780503 ± 0.00267516 (W 0.00165276) | 0.770049 ± 0.00227527 (W 0.00466757) | · | · |  | 0.883848 ± 0.00526513 (W 0.00737203) | 1.33739 ± 0.0217342 (W 0.0190219) | 0.421598 ± 0.00595149 (W 0.00941539) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  | 1.02667 ± 0.0199999 (W 0.0217713) | 1.64831 ± 0.0146163 (W 0.0432827) | 0.301993 ± 0.00236886 (W 0.0023573) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔴 faer-fork 3.40× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 25.9804 ± 0.00456163 (W 0.0456141) | 25.9854 ± 0.00947031 (W 0.0181809) | 29.0672 ± 0.021238 (W 0.0164841) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 13.5485 ± 0.141091 (W 0.215928) | 17.8261 ± 0.280894 (W 0.128113) | 11.3092 ± 0.130662 (W 0.0881867) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 11.5191 ± 0.0548557 (W 0.0290271) | 19.2203 ± 0.0933336 (W 0.0877872) | 6.49934 ± 0.0453429 (W 0.0543731) | 🔵 faer-fork 1.67× faster than `faer-upstream` | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 25.0632 ± 0.736176 (W 0.0475596) | 25.4746 ± 0.243461 (W 0.0508247) | 52.2686 ± 0.788633 (W 0.432969) | · | 🔵 faer-fork 2.09× faster than `lapack-mkl` | `!` between-start range over 5% | 7.26308 ± 0.0341416 (W 0.0411555) | 8.53112 ± 0.0601679 (W 0.0495102) | 11.3096 ± 0.0196048 (W 0.0170586) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 4.24625 ± 0.0178394 (W 0.0231885) | 7.40727 ± 0.169122 (W 0.328911) | 5.88657 ± 0.0223962 (W 0.00477891) | 🔵 faer-fork 1.74× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.564462 ± 0.0058438 (W 0.00271719) | 0.571505 ± 0.0019596 (W 0.00250869) | 6.29975 ± 0.00511725 (W 0.0055134) | · | 🔵 faer-fork 11.16× faster than `lapack-mkl` |  | 0.255955 ± 0.0113177 (W 0.00649499) | 0.476919 ± 0.00428622 (W 0.00780654) | 0.369977 ± 0.00149732 (W 0.00164098) | 🔵 faer-fork 1.86× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` | `!` between-start range over 5% | 0.198012 ± 0.00109072 (W 0.002018) | 0.643791 ± 0.00618398 (W 0.0156527) | 0.217099 ± 0.000993727 (W 0.00230554) | 🔵 faer-fork 3.25× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.031248 ± 0.000208806 (W 8.25609e-05) | 0.032261 ± 0.000188486 (W 0.000137139) | 0.02145 ± 0.000347247 (W 7.03562e-05) | · | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  | 0.031148 ± 0.000140358 (W 0.000154481) | 0.114893 ± 0.00429628 (W 0.00948287) | 0.021099 ± 0.000154079 (W 9.73139e-05) | 🔵 faer-fork 3.69× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` | `!` between-start range over 5% | 0.031339 ± 0.000160459 (W 0.000132035) | 0.141714 ± 0.0019422 (W 0.00813108) | 0.02116 ± 0.000123843 (W 9.37459e-05) | 🔵 faer-fork 4.52× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.115246 ± 0.000946525 (W 0.000257702) | 0.118261 ± 0.00175311 (W 0.0013896) | 0.115516 ± 0.000382563 (W 0.00125271) | · | · |  | 0.150522 ± 0.00113656 (W 0.00264487) | 0.480469 ± 0.0150121 (W 0.00745747) | 0.127208 ± 0.00109691 (W 0.00099521) | 🔵 faer-fork 3.19× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` | `!` between-start range over 5% | 0.146684 ± 0.00142569 (W 0.00107825) | 0.675298 ± 0.0118694 (W 0.0230626) | 0.139599 ± 0.000962186 (W 0.00161308) | 🔵 faer-fork 4.60× faster than `faer-upstream` | · |  |
| `qr/n96/b1` | 0.290581 ± 0.00281636 (W 0.00413487) | 0.294562 ± 0.000924481 (W 0.0034539) | 0.341977 ± 0.00168673 (W 0.00152604) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.38096 ± 0.0226815 (W 0.0222134) | 1.01984 ± 0.015936 (W 0.0136677) | 0.294669 ± 0.000545587 (W 0.00207496) | 🔵 faer-fork 2.68× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` | `!` between-start range over 5% | 0.381787 ± 0.00444988 (W 0.0108971) | 1.36964 ± 0.026281 (W 0.0374304) | 0.306611 ± 0.00463176 (W 0.0023842) | 🔵 faer-fork 3.59× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.489086 ± 0.00112663 (W 0.00152605) | 0.498935 ± 0.00144567 (W 0.0021747) | 0.718128 ± 0.0225151 (W 0.00223008) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` | `!` between-start range over 5% | 0.595052 ± 0.0406838 (W 0.0412289) | 1.41017 ± 0.0242093 (W 0.0204384) | 0.450928 ± 0.00451462 (W 0.00600518) | 🔵 faer-fork 2.37× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.573709 ± 0.00686625 (W 0.0165883) | 1.86838 ± 0.00994244 (W 0.019671) | 0.415828 ± 0.00212396 (W 0.00519677) | 🔵 faer-fork 3.26× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 2.78914 ± 0.00676363 (W 0.00640383) | 2.80836 ± 0.00365667 (W 0.00365147) | 4.32765 ± 0.00985157 (W 0.0127478) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 1.89137 ± 0.00688122 (W 0.0258193) | 3.59599 ± 0.0602317 (W 0.0406241) | 2.18234 ± 0.00702824 (W 0.00422958) | 🔵 faer-fork 1.90× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 1.70366 ± 0.00885284 (W 0.0151582) | 4.60494 ± 0.0357087 (W 0.0659661) | 2.02776 ± 0.0132183 (W 0.00820763) | 🔵 faer-fork 2.70× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 19.6273 ± 0.0640488 (W 0.0340292) | 19.6944 ± 0.142718 (W 0.0387655) | 30.1807 ± 0.076968 (W 0.0331367) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 9.60873 ± 0.0132152 (W 0.135056) | 13.2843 ± 0.112285 (W 0.140234) | 13.0923 ± 0.0541014 (W 0.0316951) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 8.26925 ± 0.0113698 (W 0.0862454) | 14.7655 ± 0.069868 (W 0.384886) | 10.3407 ± 0.0539238 (W 0.0153961) | 🔵 faer-fork 1.79× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.45613 ± 0.00250619 (W 0.00290015) | 1.46923 ± 0.00341504 (W 0.00344705) | 1.58593 ± 0.00237816 (W 0.00529729) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 1.17543 ± 0.00878079 (W 0.0100219) | 1.61843 ± 0.00811463 (W 0.0104477) | 0.994864 ± 0.00556321 (W 0.00758538) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 1.3151 ± 0.00911504 (W 0.0171656) | 1.92363 ± 0.0103717 (W 0.0248805) | 0.845483 ± 0.00130957 (W 0.00283197) | 🔵 faer-fork 1.46× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 68.356 ± 2.54559 (W 0.142875) | 68.5446 ± 2.61014 (W 0.0926507) | 69.7641 ± 0.164634 (W 0.371778) | · | · | `!` between-start range over 5% | 26.0132 ± 0.173778 (W 0.288075) | 29.6809 ± 0.107915 (W 0.0956614) | 26.7588 ± 0.130223 (W 0.0716009) | 🔵 faer-fork 1.14× faster than `faer-upstream` | · |  | 19.6822 ± 0.110339 (W 0.122872) | 29.6316 ± 0.628079 (W 0.505652) | 19.2552 ± 0.306014 (W 0.0260729) | 🔵 faer-fork 1.51× faster than `faer-upstream` | · |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 27.9909 ± 0.0569029 (W 0.415432) | 27.9324 ± 0.264673 (W 0.155629) | 67.3022 ± 1.42941 (W 0.612887) | · | 🔵 faer-fork 2.40× faster than `lapack-mkl` |  | 8.28501 ± 0.0288647 (W 0.0416715) | 9.59126 ± 0.0288384 (W 0.0686639) | 26.6587 ± 0.062384 (W 0.0275438) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 3.22× faster than `lapack-mkl` |  | 5.11351 ± 0.06931 (W 0.0347721) | 8.48627 ± 0.14155 (W 0.241183) | 19.0243 ± 0.0954996 (W 0.0246312) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 3.72× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 0.63345 ± 0.00306675 (W 0.00233343) | 0.632919 ± 0.00179726 (W 0.00358653) | 1.46228 ± 0.0507935 (W 0.0154346) | · | 🔵 faer-fork 2.31× faster than `lapack-mkl` | `!` between-start range over 5% | 0.307019 ± 0.0182026 (W 0.00265878) | 0.563505 ± 0.00817365 (W 0.00671306) | 0.610418 ± 0.00136227 (W 0.00240197) | 🔵 faer-fork 1.84× faster than `faer-upstream` | 🔵 faer-fork 1.99× faster than `lapack-mkl` | `!` between-start range over 5% | 0.274316 ± 0.00335546 (W 0.00288299) | 0.714898 ± 0.0233474 (W 0.0239565) | 0.47406 ± 0.00171382 (W 0.00233754) | 🔵 faer-fork 2.61× faster than `faer-upstream` | 🔵 faer-fork 1.73× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.142654 ± 0.000166145 (W 0.00124592) | 0.142683 ± 0.000201456 (W 0.00154041) | 0.05959 ± 0.00048724 (W 0.000124961) | · | 🔴 faer-fork 2.39× slower than `lapack-mkl` |  | 0.142426 ± 0.000391489 (W 0.00118687) | 0.142694 ± 0.000279161 (W 0.00139756) | 0.059079 ± 6.13297e-05 (W 6.99657e-05) | · | 🔴 faer-fork 2.41× slower than `lapack-mkl` |  | 0.142634 ± 0.000962519 (W 0.00137867) | 0.143285 ± 0.000847893 (W 0.00174705) | 0.05928 ± 0.000172541 (W 7.85493e-05) | · | 🔴 faer-fork 2.41× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.539477 ± 0.00112583 (W 0.00152509) | 0.540599 ± 0.0011122 (W 0.00151474) | 0.254978 ± 0.000213266 (W 0.00148649) | · | 🔴 faer-fork 2.12× slower than `lapack-mkl` |  | 0.538589 ± 0.00210355 (W 0.00197326) | 0.538227 ± 0.001173 (W 0.00184614) | 0.257887 ± 0.000641684 (W 0.00150346) | · | 🔴 faer-fork 2.09× slower than `lapack-mkl` |  | 0.538317 ± 0.00133986 (W 0.00213482) | 0.541403 ± 0.000621159 (W 0.00223165) | 0.258504 ± 0.000808878 (W 0.00116606) | · | 🔴 faer-fork 2.08× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.19246 ± 0.00066946 (W 0.00141218) | 1.19483 ± 0.00234151 (W 0.00395518) | 0.608911 ± 0.00149667 (W 0.0023932) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 1.19344 ± 0.0019859 (W 0.00157125) | 1.19249 ± 0.00106136 (W 0.00312472) | 0.601186 ± 0.000633487 (W 0.00149779) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  | 1.19221 ± 0.00286213 (W 0.00194922) | 1.19426 ± 0.00311209 (W 0.00175096) | 0.597538 ± 0.000690018 (W 0.00180225) | · | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.60948 ± 0.00593099 (W 0.00417054) | 2.61088 ± 0.0043957 (W 0.00576241) | 1.16201 ± 0.00491088 (W 0.00206963) | · | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 2.15625 ± 0.0116771 (W 0.00459864) | 2.16247 ± 0.00696167 (W 0.00636824) | 1.12226 ± 0.00602002 (W 0.00344038) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  | 2.18917 ± 0.0419786 (W 0.00624828) | 2.15549 ± 0.0453412 (W 0.00530766) | 1.11391 ± 0.00120969 (W 0.00224101) | · | 🔴 faer-fork 1.97× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.2747 ± 0.0134841 (W 0.0177473) | 12.2945 ± 0.0185835 (W 0.0182174) | 6.86473 ± 0.0162059 (W 0.0163148) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 10.6584 ± 0.0232289 (W 0.025537) | 10.6523 ± 0.057197 (W 0.0434162) | 6.10139 ± 0.0319359 (W 0.0075887) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  | 10.8051 ± 0.0208177 (W 0.0381728) | 10.8208 ± 0.014934 (W 0.0231064) | 6.00213 ± 0.0373927 (W 0.0087052) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 65.2114 ± 0.203761 (W 0.0415558) | 65.1658 ± 0.0674925 (W 0.047996) | 47.5131 ± 0.524221 (W 0.0468305) | · | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 47.1371 ± 0.287967 (W 0.279802) | 47.1796 ± 0.309367 (W 0.355618) | 25.6894 ± 0.112415 (W 0.0533644) | · | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 48.2881 ± 0.30856 (W 0.487424) | 48.5918 ± 0.387714 (W 0.35592) | 22.4002 ± 0.108402 (W 0.0241733) | · | 🔴 faer-fork 2.16× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.39989 ± 0.00206786 (W 0.00221038) | 1.40833 ± 0.00106249 (W 0.00227617) | 1.24459 ± 0.00129914 (W 0.00285299) | · | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  | 1.55028 ± 0.0168673 (W 0.0110144) | 2.01232 ± 0.0267152 (W 0.0156991) | 0.908101 ± 0.00446083 (W 0.00617876) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔴 faer-fork 1.71× slower than `lapack-mkl` |  | 1.68906 ± 0.0159391 (W 0.0257442) | 2.38465 ± 0.0280683 (W 0.0338099) | 0.787507 ± 0.00151567 (W 0.00425669) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔴 faer-fork 2.14× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 39.2638 ± 0.101564 (W 0.0700738) | 39.3678 ± 0.226712 (W 0.0381041) | 40.445 ± 0.0470896 (W 0.128177) | · | · |  | 25.5721 ± 0.181734 (W 0.102751) | 29.8199 ± 0.150371 (W 0.196089) | 20.9758 ± 0.0386936 (W 0.0978304) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 24.0284 ± 0.187883 (W 0.0799045) | 31.6884 ± 0.147185 (W 0.0707476) | 15.7917 ± 0.0381188 (W 0.0418672) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 44.9458 ± 0.0735139 (W 0.0429915) | 44.987 ± 0.0886067 (W 0.0675681) | 167.642 ± 2.33169 (W 0.776119) | · | 🔵 faer-fork 3.73× faster than `lapack-mkl` |  | 31.2583 ± 0.184369 (W 0.203991) | 35.5662 ± 0.0931512 (W 0.703117) | 92.3444 ± 2.40286 (W 0.284758) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 2.95× faster than `lapack-mkl` |  | 29.7459 ± 0.0139554 (W 0.077989) | 37.3976 ± 0.0592919 (W 0.0631814) | 77.7493 ± 0.362143 (W 0.101504) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 2.61× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.47172 ± 0.00137994 (W 0.00668735) | 1.48369 ± 0.00444181 (W 0.00720635) | 2.48268 ± 0.0278635 (W 0.00408246) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 1.6279 ± 0.0113416 (W 0.0236034) | 2.08741 ± 0.00177379 (W 0.0269149) | 2.03238 ± 0.0125525 (W 0.00625402) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 1.74346 ± 0.00998811 (W 0.022036) | 2.46154 ± 0.0254549 (W 0.0336925) | 2.02927 ± 0.00199506 (W 0.0130094) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.187001 ± 0.0118374 (W 0.0013916) | 0.195681 ± 0.00962442 (W 0.00251209) | 0.167893 ± 0.000261421 (W 0.00119976) | · | · | `!` between-start range over 5% | 0.185544 ± 0.000353984 (W 0.00172815) | 0.186886 ± 0.0131242 (W 0.00270401) | 0.176256 ± 8.95786e-05 (W 0.00114828) | · | 🔴 faer-fork 1.05× slower than `lapack-mkl` | `!` between-start range over 5% | 0.185884 ± 0.000395556 (W 0.00151039) | 0.185527 ± 0.000230049 (W 0.00196031) | 0.177451 ± 0.000910073 (W 0.00150197) | · | · |  |
| `svd_thin/n64/b1` | 0.958526 ± 0.00410796 (W 0.00106112) | 0.963665 ± 0.00345293 (W 0.0013781) | 0.696688 ± 0.00199607 (W 0.00196107) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 0.995161 ± 0.00336174 (W 0.00221117) | 0.995101 ± 0.00363173 (W 0.00145086) | 0.640519 ± 0.00286717 (W 0.00405496) | · | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 1.00476 ± 0.0057641 (W 0.00312401) | 1.01313 ± 0.00557428 (W 0.00502163) | 0.630586 ± 0.00141581 (W 0.00244654) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.15037 ± 0.00880042 (W 0.00196881) | 2.15589 ± 0.00485752 (W 0.00614517) | 1.62398 ± 0.0114602 (W 0.00442633) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 2.30964 ± 0.0126818 (W 0.0149027) | 2.28233 ± 0.0454861 (W 0.0212183) | 1.37471 ± 0.00218046 (W 0.00269004) | · | 🔴 faer-fork 1.68× slower than `lapack-mkl` |  | 2.30883 ± 0.0284419 (W 0.0195578) | 2.29928 ± 0.0111868 (W 0.00795537) | 1.32621 ± 0.00458162 (W 0.00616726) | · | 🔴 faer-fork 1.74× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.69119 ± 0.00461309 (W 0.0044052) | 3.69426 ± 0.00144927 (W 0.00545433) | 3.33046 ± 0.0177843 (W 0.0111917) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 3.00904 ± 0.0494749 (W 0.0210006) | 3.01149 ± 0.0553094 (W 0.0258331) | 2.59192 ± 0.00233776 (W 0.00523774) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 3.03118 ± 0.0150004 (W 0.01359) | 3.08337 ± 0.015299 (W 0.0136594) | 2.46655 ± 0.0159228 (W 0.00594632) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.3495 ± 0.0739617 (W 0.0291631) | 18.3486 ± 0.0664644 (W 0.0167466) | 17.7931 ± 0.0423644 (W 0.0433184) | · | · |  | 13.5667 ± 0.0384209 (W 0.0482827) | 13.621 ± 0.0091807 (W 0.0598933) | 12.3371 ± 0.0931193 (W 0.0185481) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 13.3592 ± 0.0395951 (W 0.0431014) | 13.6615 ± 0.0422737 (W 0.0545484) | 11.3811 ± 0.0490152 (W 0.0300119) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.275 ± 0.1132 (W 0.0786419) | 104.969 ± 0.106869 (W 0.105599) | 117.082 ± 0.83016 (W 0.441072) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 60.4764 ± 0.138278 (W 0.283022) | 60.7761 ± 0.534118 (W 0.255757) | 56.678 ± 0.500847 (W 0.0457258) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 58.2725 ± 0.155392 (W 0.314407) | 59.8546 ± 0.0288369 (W 0.572855) | 47.9728 ± 0.581789 (W 0.337239) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.44944 ± 0.00518561 (W 0.00392999) | 2.45707 ± 0.00532185 (W 0.00361636) | 2.83173 ± 0.00825839 (W 0.00462125) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 2.32081 ± 0.0178065 (W 0.0262575) | 2.73231 ± 0.0150256 (W 0.025944) | 1.82076 ± 0.00246701 (W 0.00905709) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 2.45058 ± 0.0145359 (W 0.0121873) | 3.10401 ± 0.0465171 (W 0.032536) | 1.63633 ± 0.00578169 (W 0.00482825) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 82.7389 ± 0.353426 (W 0.126855) | 82.898 ± 0.329743 (W 0.0663143) | 109.595 ± 0.182295 (W 0.0985291) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 41.0631 ± 0.0972496 (W 0.178208) | 44.5756 ± 0.092782 (W 0.13342) | 45.8062 ± 0.118456 (W 0.060209) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 34.9608 ± 0.0951988 (W 0.116172) | 44.7303 ± 0.300258 (W 0.424469) | 34.5286 ± 0.102881 (W 0.0836508) | 🔵 faer-fork 1.28× faster than `faer-upstream` | · |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 88.4113 ± 0.34662 (W 0.0644939) | 88.3531 ± 0.334468 (W 0.096961) | 228.28 ± 4.47009 (W 0.52708) | · | 🔵 faer-fork 2.58× faster than `lapack-mkl` |  | 46.9048 ± 0.0987836 (W 0.103381) | 50.5086 ± 0.154394 (W 0.111487) | 114.57 ± 4.03456 (W 0.457934) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 2.44× faster than `lapack-mkl` | `!` between-start range over 5% | 40.7947 ± 0.0766906 (W 0.076512) | 50.6561 ± 0.978156 (W 1.01295) | 99.7566 ± 1.71131 (W 0.430681) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 2.45× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 2.51503 ± 0.0029854 (W 0.00613278) | 2.52486 ± 0.00774346 (W 0.00720313) | 3.97443 ± 0.080227 (W 0.00378838) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 2.3727 ± 0.0142975 (W 0.0238283) | 2.79526 ± 0.0151747 (W 0.0284461) | 2.93328 ± 0.183165 (W 0.0179408) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` | `!` between-start range over 5% | 2.51768 ± 0.0125393 (W 0.0251245) | 3.16884 ± 0.0410771 (W 0.0414114) | 2.84077 ± 0.00442184 (W 0.0138461) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.114344 ± 0.000222613 (W 0.00100053) | 0.113231 ± 0.000157239 (W 0.0013038) | 0.098795 ± 0.000249207 (W 0.000132711) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 0.114332 ± 0.000220686 (W 0.000194731) | 0.113421 ± 0.000198021 (W 0.00142536) | 0.103463 ± 0.000251933 (W 0.00156246) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 0.114545 ± 0.000340219 (W 0.000190007) | 0.113551 ± 0.000352242 (W 0.00158538) | 0.104435 ± 0.000342059 (W 0.00125265) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.49068 ± 0.0034829 (W 0.00242004) | 0.483794 ± 0.000823569 (W 0.00221163) | 0.387893 ± 0.00224825 (W 0.00209972) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.507957 ± 0.00204498 (W 0.00313949) | 0.501224 ± 0.000275904 (W 0.00191687) | 0.266263 ± 0.00057487 (W 0.00126529) | · | 🔴 faer-fork 1.91× slower than `lapack-mkl` |  | 0.51237 ± 0.00211053 (W 0.00275746) | 0.508622 ± 0.00205711 (W 0.00546816) | 0.257231 ± 0.00124021 (W 0.0014948) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.16389 ± 0.00468159 (W 0.0011394) | 1.16201 ± 0.00412998 (W 0.00204387) | 0.895023 ± 0.00335837 (W 0.00553573) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 1.21602 ± 0.0160688 (W 0.0188414) | 1.20645 ± 0.00244633 (W 0.0244528) | 0.579189 ± 0.000199121 (W 0.0020144) | · | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  | 1.24287 ± 0.016246 (W 0.0184098) | 1.23605 ± 0.0148007 (W 0.014246) | 0.562378 ± 0.00136368 (W 0.00137465) | · | 🔴 faer-fork 2.21× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.26114 ± 0.00546832 (W 0.00242339) | 2.25193 ± 0.00493088 (W 0.00604657) | 1.82345 ± 0.009087 (W 0.00549257) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 2.31064 ± 0.0164803 (W 0.0242872) | 2.32522 ± 0.0539842 (W 0.037111) | 1.05003 ± 0.003369 (W 0.00377055) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  | 2.39815 ± 0.0589863 (W 0.0355913) | 2.3075 ± 0.0189491 (W 0.0251961) | 0.985913 ± 0.00353419 (W 0.0031476) | · | 🔴 faer-fork 2.43× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.77556 ± 0.046837 (W 0.0147431) | 9.76773 ± 0.0360123 (W 0.0114368) | 9.88573 ± 0.000154578 (W 0.0136513) | · | · |  | 6.98356 ± 0.0288126 (W 0.0288385) | 6.95608 ± 0.0603245 (W 0.0435445) | 4.67363 ± 0.0128497 (W 0.00852545) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 6.83274 ± 0.0239159 (W 0.02197) | 7.00096 ± 0.0298001 (W 0.0423489) | 3.90205 ± 0.0104655 (W 0.014471) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 48.4034 ± 0.308471 (W 0.0504548) | 48.2917 ± 0.0394798 (W 0.057055) | 60.137 ± 0.140804 (W 0.083348) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 25.8366 ± 0.190799 (W 0.062786) | 25.6679 ± 0.230351 (W 0.0594785) | 21.2108 ± 0.0172235 (W 0.400155) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 23.7743 ± 0.159849 (W 0.0666977) | 24.511 ± 0.131046 (W 0.0840243) | 14.8738 ± 0.0335494 (W 0.0454068) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008245 ± 3.00056e-05 (W 3.31843e-05) | 0.008375 ± 3.82143e-05 (W 3.87466e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008336 ± 5.62168e-05 (W 8.53475e-05) | 0.008496 ± 8.544e-05 (W 2.3776e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008155 ± 4.72582e-05 (W 4.16557e-05) | 0.008486 ± 7e-05 (W 7.71317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008245 ± 2.88675e-05 (W 3.31406e-05) | 0.008415 ± 4.59384e-05 (W 3.68008e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008436 ± 0.000106927 (W 4.67568e-05) | 0.008626 ± 0.000141846 (W 7.80141e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008196 ± 3.00056e-05 (W 4.18246e-05) | 0.008476 ± 4.04145e-05 (W 0.000145774) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.039985 ± 0.000119151 (W 0.000105024) | 0.040325 ± 0.000561845 (W 0.00111463) | - | · | - | `*` one row has no measurement here | 0.034495 ± 6.11583e-05 (W 0.00334934) | 0.023835 ± 0.000271177 (W 0.00120401) | - | 🔴 faer-fork 1.45× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.027812 ± 0.000435431 (W 0.00129421) | 0.026911 ± 0.000560608 (W 0.000664899) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040315 ± 0.000160365 (W 6.71282e-05) | 0.040525 ± 9.45163e-05 (W 0.00133134) | - | · | - | `*` one row has no measurement here | 0.034253 ± 0.00029104 (W 0.000494795) | 0.023764 ± 9.96845e-05 (W 0.000833162) | - | 🔴 faer-fork 1.44× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.027512 ± 0.000371543 (W 0.00102329) | 0.027491 ± 0.000327689 (W 0.00172651) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.12303 ± 0.000143816 (W 0.00116642) | 0.123038 ± 0.000285799 (W 0.000275316) | - | · | - | `*` one row has no measurement here | 0.05907 ± 0.000226775 (W 0.00191587) | 0.050053 ± 0.0011837 (W 0.0016701) | - | 🔴 faer-fork 1.18× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.049442 ± 0.000448629 (W 0.00370979) | 0.060794 ± 0.00143248 (W 0.00190296) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.12293 ± 0.000280609 (W 0.000130623) | 0.123448 ± 0.00041558 (W 0.00165255) | - | · | - | `*` one row has no measurement here | 0.05948 ± 0.000613194 (W 0.00185993) | 0.049601 ± 0.000852587 (W 0.00188367) | - | 🔴 faer-fork 1.20× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.048951 ± 0.00397554 (W 0.00389871) | 0.063849 ± 0.00151043 (W 0.00236872) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.254195 ± 0.000577151 (W 0.00161971) | 0.254676 ± 0.00170599 (W 0.00234855) | - | · | - | `*` one row has no measurement here | 0.094486 ± 0.000740468 (W 0.00129929) | 0.084117 ± 0.00051213 (W 0.000366743) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.069239 ± 0.00134901 (W 0.00412906) | 0.104515 ± 0.00169895 (W 0.002804) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.256508 ± 0.0014383 (W 0.00194362) | 0.256608 ± 0.000940381 (W 0.00144002) | - | · | - | `*` one row has no measurement here | 0.09619 ± 0.000508529 (W 0.00292619) | 0.085008 ± 0.000579878 (W 0.00101463) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.068718 ± 0.000481118 (W 0.000801961) | 0.103233 ± 0.00127804 (W 0.00291017) | - | 🔵 faer-fork 1.50× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.87361 ± 0.00232814 (W 0.00506616) | 1.87134 ± 0.00319123 (W 0.00448613) | - | · | - | `*` one row has no measurement here | 0.529013 ± 0.00162135 (W 0.00504928) | 0.521525 ± 0.001306 (W 0.00215049) | - | · | - | `*` one row has no measurement here | 0.295953 ± 0.00110279 (W 0.00257082) | 0.383734 ± 0.00774085 (W 0.0150094) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.88799 ± 0.000259671 (W 0.00364958) | 1.88803 ± 0.00110167 (W 0.00502217) | - | · | - | `*` one row has no measurement here | 0.532275 ± 0.00242036 (W 0.00331062) | 0.525783 ± 0.0032368 (W 0.00231685) | - | · | - | `*` one row has no measurement here | 0.303586 ± 0.00347845 (W 0.00250764) | 0.385328 ± 0.0205897 (W 0.0171508) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.5876 ± 0.0982765 (W 0.026829) | 15.5721 ± 0.100008 (W 0.0399594) | - | · | - | `*` one row has no measurement here | 4.10079 ± 0.0234817 (W 0.41399) | 4.10113 ± 0.0137633 (W 0.00945641) | - | · | - | `*` one row has no measurement here | 2.23845 ± 0.00470638 (W 0.0144903) | 2.73069 ± 0.145886 (W 0.176074) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.7718 ± 0.0220905 (W 0.0240361) | 15.7502 ± 0.0306189 (W 0.0480217) | - | · | - | `*` one row has no measurement here | 4.10725 ± 0.00153574 (W 0.015717) | 4.10941 ± 0.00107382 (W 0.013244) | - | · | - | `*` one row has no measurement here | 2.25842 ± 0.0057129 (W 0.014285) | 2.54092 ± 0.123389 (W 0.176811) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.602132 ± 0.00484397 (W 0.0013904) | 0.603505 ± 0.00617468 (W 0.00234434) | - | · | - | `*` one row has no measurement here | 0.188672 ± 0.00662669 (W 0.00237425) | 0.178152 ± 0.00216051 (W 0.00160206) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.158104 ± 0.00374359 (W 0.00517862) | 0.158095 ± 0.0028231 (W 0.00247002) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.596875 ± 0.00736224 (W 0.00173225) | 0.595743 ± 0.00527801 (W 0.00216543) | - | · | - | `*` one row has no measurement here | 0.2032 ± 0.00874322 (W 0.00168395) | 0.20375 ± 0.0166162 (W 0.00126494) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.157822 ± 0.0037117 (W 0.00337443) | 0.157854 ± 0.000273381 (W 0.00225692) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.3605 ± 0.137781 (W 0.0409134) | 35.3313 ± 0.101761 (W 0.0612314) | - | · | - | `*` one row has no measurement here | 11.2416 ± 0.0440089 (W 0.0346319) | 10.9086 ± 0.208069 (W 0.0117006) | - | · | - | `*` one row has no measurement here | 7.56635 ± 0.058633 (W 0.0737245) | 6.59899 ± 0.231856 (W 0.179789) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.3772 ± 0.207608 (W 0.0295578) | 35.3121 ± 0.217531 (W 0.0537561) | - | · | - | `*` one row has no measurement here | 11.3049 ± 0.0666559 (W 0.0335671) | 11.1851 ± 0.0292387 (W 0.0208379) | - | · | - | `*` one row has no measurement here | 7.67368 ± 1.1865 (W 0.156598) | 6.83235 ± 0.238376 (W 0.934615) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.013094 ± 0.0001005 (W 0.000117492) | 0.011151 ± 8.5049e-05 (W 8.61586e-05) | 0.019917 ± 5.78302e-05 (W 5.44812e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013064 ± 2.3388e-05 (W 9.33236e-05) | 0.01117 ± 0.000159124 (W 6.78476e-05) | 0.019857 ± 5.50757e-05 (W 7.70065e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013105 ± 5.54106e-05 (W 8.43991e-05) | 0.011311 ± 4.50925e-05 (W 0.000132813) | 0.019908 ± 0.000182467 (W 0.000110142) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.058009 ± 0.000151218 (W 0.00016453) | 0.052558 ± 0.00023388 (W 0.000317338) | 0.09649 ± 0.000317286 (W 0.00158032) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.66× faster than `lapack-mkl` |  | 0.058509 ± 0.000402516 (W 0.00135522) | 0.052698 ± 0.000185203 (W 0.000314806) | 0.095639 ± 0.000155888 (W 0.00171511) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  | 0.058109 ± 0.000338364 (W 0.000270871) | 0.052808 ± 5.85947e-05 (W 0.000178942) | 0.095318 ± 0.000807071 (W 0.000832848) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.151744 ± 0.000153735 (W 0.0014665) | 0.142826 ± 0.00281483 (W 0.00238844) | 0.259216 ± 0.000515586 (W 0.00235453) | 🔴 faer-fork 1.06× slower than `faer-upstream` | 🔵 faer-fork 1.71× faster than `lapack-mkl` |  | 0.151663 ± 4.71275e-05 (W 0.00157397) | 0.153085 ± 0.000840972 (W 0.00115095) | 0.243792 ± 0.000473634 (W 0.00115674) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.151995 ± 0.000694919 (W 0.00171123) | 0.164818 ± 0.000357024 (W 0.00487265) | 0.243601 ± 0.000386174 (W 0.00176545) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.323345 ± 0.000848417 (W 0.00180849) | 0.327513 ± 0.00167601 (W 0.00456789) | 0.502121 ± 0.000528135 (W 0.00295208) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.323581 ± 0.000185627 (W 0.00232528) | 0.342168 ± 0.00388062 (W 0.00496607) | 0.481415 ± 0.00170619 (W 0.00263871) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.326759 ± 0.00188012 (W 0.00205772) | 0.367363 ± 0.00272543 (W 0.00579056) | 0.484291 ± 0.00210852 (W 0.00242943) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 2.10984 ± 0.00726142 (W 0.00375567) | 2.2091 ± 0.00526923 (W 0.00344895) | 3.32184 ± 0.00493078 (W 0.009005) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 2.12823 ± 0.00705803 (W 0.0127841) | 1.69105 ± 0.0200048 (W 0.0235814) | 1.0243 ± 0.00463535 (W 0.00247721) | 🔴 faer-fork 1.26× slower than `faer-upstream` | 🔴 faer-fork 2.08× slower than `lapack-mkl` |  | 2.14199 ± 0.0102832 (W 0.027716) | 1.67003 ± 0.00478739 (W 0.0163852) | 0.69904 ± 0.00488923 (W 0.0073557) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔴 faer-fork 3.06× slower than `lapack-mkl` |  |
| `lu/n512/b1` | 14.6279 ± 0.0691807 (W 0.0475285) | 14.9258 ± 0.0336924 (W 0.03956) | 21.1512 ± 0.0683033 (W 0.038414) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 8.01937 ± 0.0116481 (W 0.0351863) | 7.4993 ± 0.0198485 (W 0.0305108) | 6.14026 ± 0.0458518 (W 0.0160275) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 6.95463 ± 0.0288774 (W 0.0215589) | 6.46962 ± 0.149021 (W 0.0436317) | 3.59758 ± 0.0141529 (W 0.00943269) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.990033 ± 0.00635365 (W 0.0022702) | 0.998781 ± 0.000596881 (W 0.00236606) | 1.22867 ± 0.0211736 (W 0.00325838) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.86956 ± 0.0195471 (W 0.0143578) | 0.827767 ± 0.015114 (W 0.0149447) | 1.09251 ± 0.00443058 (W 0.00246014) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.835517 ± 0.00767905 (W 0.0129308) | 0.794099 ± 0.00712147 (W 0.0126026) | 1.08464 ± 0.00385082 (W 0.00249528) | 🔴 faer-fork 1.05× slower than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 46.4892 ± 0.0740681 (W 0.147326) | 53.689 ± 0.0491455 (W 0.0552307) | 67.0262 ± 0.163701 (W 0.148334) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 22.8214 ± 0.173132 (W 0.159124) | 29.7345 ± 0.0551044 (W 0.0555075) | 59.0475 ± 0.178422 (W 0.118242) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 2.59× faster than `lapack-mkl` |  | 18.7921 ± 0.334977 (W 0.120136) | 25.8363 ± 0.0267287 (W 0.0545704) | 52.6295 ± 2.89854 (W 0.0577747) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 2.80× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 45.7018 ± 0.0532197 (W 0.10737) | 46.4304 ± 0.137888 (W 0.373071) | 89.2189 ± 0.504554 (W 0.25917) | · | 🔵 faer-fork 1.95× faster than `lapack-mkl` |  | 17.5824 ± 0.068642 (W 0.142872) | 17.964 ± 0.238857 (W 0.109764) | 29.2845 ± 0.0530581 (W 0.0955085) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 12.7917 ± 0.0892217 (W 0.0948915) | 12.3468 ± 0.0992154 (W 0.0311778) | 18.5379 ± 0.106775 (W 0.115361) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 1.00601 ± 0.00428559 (W 0.00344208) | 1.05569 ± 0.00304977 (W 0.00376784) | 2.2925 ± 0.0213506 (W 0.00447154) | · | 🔵 faer-fork 2.28× faster than `lapack-mkl` |  | 0.432794 ± 0.00270765 (W 0.00469703) | 0.489883 ± 0.00659599 (W 0.00341888) | 0.638665 ± 0.00272568 (W 0.00253827) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  | 0.350433 ± 0.00143378 (W 0.005769) | 0.403782 ± 0.00147398 (W 0.0023073) | 0.449157 ± 0.00400315 (W 0.00194366) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.017874 ± 0.000138156 (W 7.70065e-05) | 0.01573 ± 6.45781e-05 (W 6.54309e-05) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017673 ± 0.000132035 (W 8.30313e-05) | 0.01582 ± 0.00250444 (W 8.98399e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017742 ± 9.66454e-05 (W 0.000134648) | 0.01585 ± 2.04206e-05 (W 5.54977e-05) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.097282 ± 0.000311352 (W 0.00033883) | 0.092122 ± 0.000638788 (W 0.000454645) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.097182 ± 0.000456837 (W 0.000571232) | 0.091971 ± 0.00909459 (W 0.000920936) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.097733 ± 0.000471375 (W 0.00154445) | 0.091239 ± 0.000643197 (W 0.00154605) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.280666 ± 0.00102706 (W 0.00162705) | 0.267742 ± 0.000652387 (W 0.00187604) | - | · | - | `*` one row has no measurement here | 0.279541 ± 0.000638418 (W 0.00166512) | 0.267285 ± 0.021378 (W 0.00150113) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.279263 ± 0.000237085 (W 0.00208651) | 0.266874 ± 0.00110234 (W 0.0018736) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.771508 ± 0.00646683 (W 0.00596116) | 0.778665 ± 0.00633246 (W 0.00454009) | - | · | - | `*` one row has no measurement here | 0.771993 ± 0.00446555 (W 0.0051017) | 0.7749 ± 0.00265995 (W 0.00477169) | - | · | - | `*` one row has no measurement here | 0.771075 ± 0.00756158 (W 0.00491835) | 0.77939 ± 0.00289229 (W 0.00663694) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.91552 ± 0.0312936 (W 0.0100657) | 6.06673 ± 0.0320632 (W 0.0151158) | - | · | - | `*` one row has no measurement here | 5.86725 ± 0.0324667 (W 0.0113852) | 6.05268 ± 0.0278642 (W 0.0165997) | - | · | - | `*` one row has no measurement here | 5.88409 ± 0.00324184 (W 0.0128648) | 6.02864 ± 0.0165066 (W 0.0246005) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 40.5417 ± 0.18071 (W 0.051594) | 40.892 ± 0.138098 (W 0.0457319) | - | · | - | `*` one row has no measurement here | 26.9804 ± 0.0703277 (W 0.043992) | 27.3647 ± 3.09911 (W 0.145694) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 25.2105 ± 0.0851952 (W 0.0714432) | 25.6283 ± 0.0447274 (W 0.103312) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.77932 ± 0.00622304 (W 0.00325244) | 1.84299 ± 0.0056828 (W 0.00284152) | - | · | - | `*` one row has no measurement here | 1.77803 ± 0.00811012 (W 0.00299042) | 1.85717 ± 0.0152764 (W 0.0022738) | - | · | - | `*` one row has no measurement here | 1.77536 ± 0.00417717 (W 0.0040304) | 1.81677 ± 0.0323988 (W 0.00347443) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 148.52 ± 0.526281 (W 0.423989) | 156.491 ± 1.2698 (W 1.71199) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here | 58.1007 ± 0.940168 (W 0.556348) | 67.1498 ± 0.931483 (W 1.35837) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here | 34.794 ± 0.662275 (W 0.330624) | 41.6456 ± 0.226439 (W 0.383888) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 221.09 ± 1.59521 (W 1.01729) | 222.569 ± 0.203729 (W 0.562056) | - | · | - | `*` one row has no measurement here | 97.309 ± 2.17864 (W 0.376959) | 97.7455 ± 2.37666 (W 0.277449) | - | · | - | `*` one row has no measurement here | 69.7907 ± 1.51871 (W 0.454137) | 69.2975 ± 1.43502 (W 0.488063) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.44448 ± 0.0323954 (W 0.00651738) | 2.575 ± 0.0971026 (W 0.00971334) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.43591 ± 0.0433353 (W 0.00631904) | 2.5418 ± 0.0369588 (W 0.00919131) | - | · | - | `*` one row has no measurement here | 2.41955 ± 0.0126143 (W 0.0125586) | 2.51048 ± 0.0258355 (W 0.00549626) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00524 ± 2.51661e-05 (W 4.77493e-05) | 0.005169 ± 4.30155e-05 (W 3.87853e-05) | 0.009026 ± 7.25282e-05 (W 4.60359e-05) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00522 ± 0.000156781 (W 2.96648e-05) | 0.005189 ± 6.0803e-05 (W 4.08656e-05) | 0.008987 ± 3.66106e-05 (W 3.70135e-05) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00523 ± 6.55744e-05 (W 3.57113e-05) | 0.0052 ± 2.51064e-05 (W 3.9802e-05) | 0.008866 ± 0.000127986 (W 4.25359e-05) | · | 🔵 faer-fork 1.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.030256 ± 7.0713e-05 (W 6.68603e-05) | 0.030096 ± 0.000211369 (W 7.2043e-05) | 0.050764 ± 0.000572085 (W 0.000235808) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.030217 ± 0.000110546 (W 0.00119204) | 0.030207 ± 2.12211e-05 (W 0.000124841) | 0.051475 ± 0.000312929 (W 0.000396496) | · | 🔵 faer-fork 1.70× faster than `lapack-mkl` |  | 0.030327 ± 0.000104644 (W 8.73911e-05) | 0.030306 ± 0.000247266 (W 6.60772e-05) | 0.051405 ± 0.000957633 (W 0.000215675) | · | 🔵 faer-fork 1.70× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.084077 ± 0.00013602 (W 0.000135536) | 0.083997 ± 0.000310902 (W 0.000160736) | 0.138646 ± 0.000643047 (W 0.00166963) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.102301 ± 0.00174447 (W 0.00141961) | 0.103241 ± 0.000114605 (W 0.000848521) | 0.13853 ± 0.000644888 (W 0.000325479) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.112318 ± 0.000428956 (W 0.00432718) | 0.110467 ± 0.00363703 (W 0.00416656) | 0.140633 ± 0.000294171 (W 0.0010771) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.1878 ± 0.000152438 (W 0.00107209) | 0.18731 ± 9.77053e-05 (W 0.00121903) | 0.477693 ± 0.00207334 (W 0.00254053) | · | 🔵 faer-fork 2.54× faster than `lapack-mkl` |  | 0.189223 ± 0.000705476 (W 0.00299661) | 0.203441 ± 0.000435645 (W 0.00431605) | 0.475646 ± 0.000771996 (W 0.00323456) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 2.51× faster than `lapack-mkl` |  | 0.194173 ± 0.00110177 (W 0.00288725) | 0.213798 ± 0.0021694 (W 0.0065386) | 0.474354 ± 0.00364407 (W 0.00184882) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 2.44× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 1.23919 ± 0.00998401 (W 0.00182384) | 1.23557 ± 0.0101449 (W 0.00178022) | 1.84902 ± 0.0186925 (W 0.00562531) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.85576 ± 0.0155198 (W 0.00965605) | 0.908464 ± 0.0211059 (W 0.00977656) | 0.797972 ± 0.00375657 (W 0.00814521) | 🔵 faer-fork 1.06× faster than `faer-upstream` (marginal: spread 0.74 of the difference) | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.853711 ± 0.011831 (W 0.0232179) | 0.88149 ± 0.011707 (W 0.0129503) | 0.661032 ± 0.00590654 (W 0.00298092) | · | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.91401 ± 0.0164617 (W 0.0143372) | 7.91781 ± 0.0156427 (W 0.00790062) | 11.3992 ± 0.0248254 (W 0.0264696) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 3.3914 ± 0.123498 (W 0.0199903) | 3.41627 ± 0.378257 (W 0.0355598) | 3.65708 ± 0.00626498 (W 0.0107394) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 2.78856 ± 0.331143 (W 0.331597) | 2.86807 ± 0.111648 (W 0.0235308) | 2.29252 ± 0.0262339 (W 0.012956) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001072 ± 1.52753e-05 (W 1.51658e-05) | 0.001062 ± 1e-05 (W 1.81659e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001052 ± 2.08167e-05 (W 1.78885e-05) | 0.001072 ± 2.08167e-05 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001052 ± 1.52753e-05 (W 1.78885e-05) | 0.001082 ± 5.7735e-06 (W 2.40832e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002694 ± 2.52389e-05 (W 2.09093e-05) | 0.002695 ± 1.78979e-05 (W 3.52463e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002685 ± 6.08276e-06 (W 1.30384e-05) | 0.002685 ± 2.08167e-05 (W 2.50998e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002675 ± 5.7735e-06 (W 2.76622e-05) | 0.002685 ± 2.08167e-05 (W 2.60768e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.004999 ± 4.7648e-05 (W 3.46309e-05) | 0.004959 ± 9.21973e-05 (W 3.27109e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004919 ± 1.52753e-05 (W 5.38516e-05) | 0.004879 ± 4.32474e-05 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004899 ± 5.7735e-06 (W 3.21279e-05) | 0.004909 ± 1.48436e-05 (W 2.02534e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007644 ± 5.2915e-05 (W 4.39318e-05) | 0.007645 ± 9.11062e-05 (W 4.44218e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007594 ± 2.64575e-05 (W 2.62336e-05) | 0.007564 ± 3.21455e-05 (W 4.08656e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007584 ± 5.50757e-05 (W 3.42958e-05) | 0.007564 ± 5.47449e-05 (W 5.48662e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.023804 ± 8.94446e-05 (W 0.000102846) | 0.023924 ± 9.84886e-05 (W 0.000101352) | - | · | - | `*` one row has no measurement here | 0.023464 ± 0.000151725 (W 0.00010038) | 0.023574 ± 0.000253693 (W 7.68915e-05) | - | · | - | `*` one row has no measurement here | 0.023313 ± 7.02163e-05 (W 6.02495e-05) | 0.023314 ± 0.000168049 (W 7.18763e-05) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.088936 ± 0.00310718 (W 0.00128216) | 0.088686 ± 0.00272875 (W 0.00178128) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.068858 ± 0.00556624 (W 0.00095704) | 0.070581 ± 0.00208813 (W 0.00189496) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.071373 ± 0.0036704 (W 0.00133838) | 0.073396 ± 0.00200781 (W 0.00263892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.014297 ± 8.5049e-05 (W 4.9295e-05) | 0.012473 ± 1.73205e-05 (W 7.01427e-05) | 0.020368 ± 5.34821e-05 (W 7.25341e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.014507 ± 0.000120968 (W 9.61769e-05) | 0.012413 ± 7e-05 (W 0.000140671) | 0.020238 ± 2.88675e-05 (W 5.27257e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.014397 ± 7.37111e-05 (W 0.000102957) | 0.012403 ± 2.08167e-05 (W 4.76445e-05) | 0.020328 ± 8e-05 (W 0.000163739) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.060071 ± 0.00029665 (W 0.000124499) | 0.054652 ± 0.000394513 (W 0.000249786) | 0.094837 ± 0.000155396 (W 0.00125813) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 0.060171 ± 0.000402916 (W 0.000175295) | 0.054932 ± 0.000321046 (W 0.000306351) | 0.092831 ± 0.000150839 (W 0.00110187) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 0.060143 ± 4.51331e-05 (W 9.50963e-05) | 0.054742 ± 0.000388931 (W 0.000271359) | 0.093455 ± 0.000214687 (W 0.0013) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.156303 ± 0.000365287 (W 0.00170672) | 0.142764 ± 0.000275344 (W 0.00176228) | 0.253134 ± 0.00069642 (W 0.00164482) | 🔴 faer-fork 1.09× slower than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.155621 ± 0.00060579 (W 0.0017141) | 0.155678 ± 0.00429219 (W 0.00432808) | 0.23606 ± 0.000944849 (W 0.0017251) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` | `!` between-start range over 5% | 0.156011 ± 0.000517201 (W 0.00152742) | 0.168392 ± 0.00265812 (W 0.00229344) | 0.235809 ± 0.000506342 (W 0.00149353) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.322002 ± 0.000780882 (W 0.00293062) | 0.324176 ± 0.00224731 (W 0.00412604) | 0.491759 ± 0.00164648 (W 0.00312729) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.319537 ± 0.000495823 (W 0.001964) | 0.338212 ± 0.000856215 (W 0.00628419) | 0.469245 ± 0.00130904 (W 0.00263009) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 0.320718 ± 0.0012364 (W 0.00355734) | 0.354371 ± 0.00808762 (W 0.00374582) | 0.471558 ± 0.000224408 (W 0.00188556) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 2.04844 ± 0.00458392 (W 0.002734) | 2.14223 ± 0.00683943 (W 0.00391205) | 2.82876 ± 0.0014449 (W 0.0069723) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 2.06683 ± 0.00580508 (W 0.0178415) | 1.5573 ± 0.00839323 (W 0.022541) | 0.900719 ± 0.00160823 (W 0.00292955) | 🔴 faer-fork 1.33× slower than `faer-upstream` | 🔴 faer-fork 2.29× slower than `lapack-mkl` |  | 2.0819 ± 0.0119184 (W 0.0126652) | 1.537 ± 0.0184031 (W 0.0247991) | 0.667758 ± 0.00403244 (W 0.00360748) | 🔴 faer-fork 1.35× slower than `faer-upstream` | 🔴 faer-fork 3.12× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 14.5932 ± 0.121491 (W 0.0567102) | 14.7861 ± 0.0214418 (W 0.0232203) | 18.7978 ± 0.0517588 (W 0.0773426) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 7.99385 ± 0.0138314 (W 0.0412601) | 7.78373 ± 0.556394 (W 0.0306285) | 5.66038 ± 0.0433818 (W 0.0150379) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 6.96661 ± 0.0320332 (W 0.0390732) | 6.25045 ± 0.456796 (W 0.0231647) | 3.43967 ± 0.0139352 (W 0.00520764) | · | 🔴 faer-fork 2.03× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.039133 ± 0.000140119 (W 0.00022153) | 0.046376 ± 4.98029e-05 (W 0.000251283) | 0.028693 ± 4e-05 (W 4.26615e-05) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 0.052889 ± 0.0037021 (W 0.00158951) | 0.109623 ± 0.00215147 (W 0.00203517) | 0.028833 ± 0.000185014 (W 7.2645e-05) | 🔵 faer-fork 2.07× faster than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.057387 ± 0.000928893 (W 0.00171676) | 0.138126 ± 0.00235496 (W 0.00300935) | 0.028723 ± 4.0501e-05 (W 4.9992e-05) | 🔵 faer-fork 2.41× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.180918 ± 0.000550916 (W 0.00143109) | 0.238296 ± 0.000156129 (W 0.00187499) | 0.166109 ± 0.000678965 (W 0.00166529) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 0.1935 ± 0.00848906 (W 0.0118059) | 0.600351 ± 0.00725413 (W 0.00948023) | 0.761229 ± 0.345443 (W 0.00109871) | 🔵 faer-fork 3.10× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.180057 ± 0.00108188 (W 0.00348263) | 0.761091 ± 0.00776973 (W 0.0125275) | 0.762313 ± 0.345984 (W 0.00117969) | 🔵 faer-fork 4.23× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.435501 ± 0.00225098 (W 0.00286497) | 0.53654 ± 0.000334399 (W 0.0014727) | 0.516172 ± 0.000442097 (W 0.00190649) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.378328 ± 0.0028342 (W 0.0111801) | 1.14632 ± 0.00316561 (W 0.0106664) | 2.45156 ± 0.00242657 (W 0.00181787) | 🔵 faer-fork 3.03× faster than `faer-upstream` | 🔵 faer-fork 6.48× faster than `lapack-mkl` |  | 0.395684 ± 0.00256613 (W 0.00603393) | 1.50222 ± 0.0178366 (W 0.0303132) | 2.45051 ± 0.000636221 (W 0.00148247) | 🔵 faer-fork 3.80× faster than `faer-upstream` | 🔵 faer-fork 6.19× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.826105 ± 0.00195654 (W 0.00264555) | 1.06732 ± 0.00200246 (W 0.00599476) | 0.954752 ± 0.00380475 (W 0.0031291) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 0.610037 ± 0.0734533 (W 0.00520085) | 1.80722 ± 0.0255296 (W 0.0185201) | 0.454086 ± 0.00259312 (W 0.00224811) | 🔵 faer-fork 2.96× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.616229 ± 0.00571396 (W 0.00349803) | 2.30396 ± 0.0203157 (W 0.0183979) | 0.323152 ± 0.00141158 (W 0.00206605) | 🔵 faer-fork 3.74× faster than `faer-upstream` | 🔴 faer-fork 1.91× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.83435 ± 0.0195277 (W 0.00380607) | 6.49921 ± 0.0451316 (W 0.00787354) | 5.66378 ± 0.0037356 (W 0.0135062) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 2.93051 ± 0.0136197 (W 0.0162724) | 7.3929 ± 0.0536757 (W 0.0593561) | 1.63975 ± 0.00457823 (W 0.00303069) | 🔵 faer-fork 2.52× faster than `faer-upstream` | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 2.45232 ± 0.0223322 (W 0.0189088) | 8.4285 ± 0.0290665 (W 0.0876056) | 1.62555 ± 0.0028354 (W 0.00233312) | 🔵 faer-fork 3.44× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 30.6362 ± 0.178531 (W 0.0467452) | 37.5637 ± 0.315227 (W 0.0451294) | 39.0617 ± 0.0262404 (W 0.0381469) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 11.977 ± 0.0393904 (W 0.0601914) | 28.3908 ± 1.07226 (W 0.16065) | 11.4433 ± 0.00494133 (W 0.0119646) | 🔵 faer-fork 2.37× faster than `faer-upstream` | · | `!` between-start range over 5% | 9.27466 ± 0.0415863 (W 0.0454375) | 27.7629 ± 0.35548 (W 0.137074) | 5.82415 ± 0.0139478 (W 0.00835505) | 🔵 faer-fork 2.99× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.50328 ± 0.0215658 (W 0.00322825) | 4.00461 ± 0.159363 (W 0.0127516) | 2.38609 ± 0.00209272 (W 0.010089) | 🔵 faer-fork 1.60× faster than `faer-upstream` | · | `!` between-start range over 5% | 1.91592 ± 0.0161974 (W 0.0220892) | 4.62828 ± 0.0291197 (W 0.069762) | 1.38852 ± 0.00425596 (W 0.00352397) | 🔵 faer-fork 2.42× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 1.83899 ± 0.0051776 (W 0.00785691) | 4.92613 ± 0.116413 (W 0.0920337) | 0.873187 ± 0.00320075 (W 0.00182238) | 🔵 faer-fork 2.68× faster than `faer-upstream` | 🔴 faer-fork 2.11× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 100.892 ± 0.0941341 (W 0.199617) | 176.202 ± 0.561171 (W 0.361475) | 110.444 ± 0.358942 (W 0.354218) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 40.5547 ± 0.274638 (W 0.148901) | 125.06 ± 0.910958 (W 0.298002) | 34.2231 ± 0.33746 (W 0.162348) | 🔵 faer-fork 3.08× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  | 30.2989 ± 0.192386 (W 0.0590623) | 122.335 ± 1.18196 (W 0.444601) | 19.6906 ± 0.0392125 (W 0.0734156) | 🔵 faer-fork 4.04× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.8665 ± 0.124996 (W 0.193164) | 97.5168 ± 0.146495 (W 0.459285) | 159.051 ± 1.36719 (W 0.941602) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  | 28.6425 ± 0.363936 (W 0.0903446) | 30.6848 ± 0.231718 (W 0.0732509) | 39.2225 ± 0.0189278 (W 0.0503162) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 17.1393 ± 0.0299389 (W 0.0579327) | 22.3526 ± 0.439853 (W 2.94135) | 21.077 ± 0.0543641 (W 0.0318893) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 2.57523 ± 0.0102982 (W 0.00458479) | 2.61434 ± 0.00564401 (W 0.00716936) | 3.57396 ± 0.050081 (W 0.00378202) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.02874 ± 0.00258252 (W 0.0118233) | 1.32669 ± 0.0127036 (W 0.0204965) | 1.36113 ± 0.0056617 (W 0.00301105) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 0.782278 ± 0.0437908 (W 0.00524071) | 1.39777 ± 0.0116854 (W 0.014521) | 0.7618 ± 0.00512207 (W 0.00140697) | 🔵 faer-fork 1.79× faster than `faer-upstream` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.070452 ± 0.000476652 (W 0.000395102) | 0.069189 ± 0.000435728 (W 0.000306826) | 0.053599 ± 0.08988 (W 5.20317e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.070111 ± 0.000216019 (W 0.00176511) | 0.147947 ± 0.0205361 (W 0.0227875) | 0.053379 ± 0.0898109 (W 0.00148221) | 🔵 faer-fork 2.11× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.07021 ± 0.000245174 (W 0.000236147) | 0.18276 ± 0.00622122 (W 0.0126585) | 0.053289 ± 0.0898773 (W 0.00133194) | 🔵 faer-fork 2.60× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n64/b1` | 0.31945 ± 0.000373168 (W 0.00189396) | 0.316824 ± 0.000484005 (W 0.00161045) | 0.340117 ± 0.000322974 (W 0.00151262) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.300543 ± 0.00703631 (W 0.00548042) | 0.648871 ± 0.0018264 (W 0.00686627) | 0.305245 ± 0.00103207 (W 0.00185931) | 🔵 faer-fork 2.16× faster than `faer-upstream` | · |  | 0.311941 ± 0.00181693 (W 0.00613919) | 0.875138 ± 0.0139476 (W 0.00955164) | 0.284047 ± 0.000219008 (W 0.00138858) | 🔵 faer-fork 2.81× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `qr/n96/b1` | 0.781233 ± 0.00367602 (W 0.00196144) | 0.776325 ± 0.00104162 (W 0.00125812) | 0.9982 ± 0.00115325 (W 0.000809093) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.614768 ± 0.0496419 (W 0.0226646) | 1.30126 ± 0.0512281 (W 0.02794) | 0.767497 ± 0.000456527 (W 0.00225432) | 🔵 faer-fork 2.12× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5% | 0.625009 ± 0.045144 (W 0.00479398) | 1.6872 ± 0.087909 (W 0.0356463) | 0.70101 ± 0.000677239 (W 0.00204779) | 🔵 faer-fork 2.70× faster than `faer-upstream` | · | `!` between-start range over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.5721 ± 0.00193511 (W 0.00264384) | 1.58802 ± 0.00432129 (W 0.00203145) | 1.99501 ± 0.00488718 (W 0.00465323) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 1.02161 ± 0.00500739 (W 0.0091076) | 1.90262 ± 0.0193828 (W 0.0130155) | 1.03929 ± 0.00124989 (W 0.00184774) | 🔵 faer-fork 1.86× faster than `faer-upstream` | · |  | 0.980855 ± 0.00349223 (W 0.0165226) | 2.46318 ± 0.00664618 (W 0.0344223) | 0.779527 ± 0.00619823 (W 0.00341692) | 🔵 faer-fork 2.51× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 10.1808 ± 0.0148248 (W 0.0109397) | 10.336 ± 0.0565334 (W 0.0146283) | 12.3617 ± 0.0197365 (W 0.0220021) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 4.5704 ± 0.0122229 (W 0.0429841) | 6.18278 ± 0.0134624 (W 0.0379851) | 4.78878 ± 0.0184754 (W 0.00871024) | 🔵 faer-fork 1.35× faster than `faer-upstream` | · |  | 3.43556 ± 0.0126348 (W 0.013439) | 6.96126 ± 0.0816983 (W 0.107285) | 3.84625 ± 0.0138191 (W 0.033829) | 🔵 faer-fork 2.03× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 69.7051 ± 0.150013 (W 0.0427838) | 70.0449 ± 0.228363 (W 0.0348528) | 80.908 ± 0.11194 (W 0.0992909) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 23.355 ± 0.16844 (W 0.0949441) | 27.7668 ± 0.824979 (W 0.0960305) | 28.6656 ± 0.155547 (W 0.0400277) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` | `!` between-start range over 5% | 15.9499 ± 0.0443667 (W 0.0342579) | 23.513 ± 0.846343 (W 0.156855) | 16.0654 ± 0.120166 (W 0.0462891) | 🔵 faer-fork 1.47× faster than `faer-upstream` | · | `!` between-start range over 5% |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.72768 ± 0.0162031 (W 0.00499076) | 4.75129 ± 0.0123896 (W 0.0129608) | 5.10727 ± 0.00686653 (W 0.00697702) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 2.67075 ± 0.0215137 (W 0.0521714) | 3.03391 ± 0.0198366 (W 0.0172145) | 3.11735 ± 0.00193833 (W 0.0348922) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 2.44448 ± 0.0100305 (W 0.0192717) | 3.21312 ± 0.0186746 (W 0.030367) | 2.32017 ± 0.00158395 (W 0.00395873) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 249.586 ± 0.567501 (W 0.299325) | 255.39 ± 0.525471 (W 0.154191) | 238.088 ± 0.533257 (W 0.544016) | · | · |  | 83.9549 ± 0.0670119 (W 0.176669) | 98.7242 ± 0.471148 (W 0.423259) | 80.0894 ± 0.172429 (W 0.294602) | 🔵 faer-fork 1.18× faster than `faer-upstream` | · |  | 57.6672 ± 0.169155 (W 0.185812) | 82.0845 ± 0.403147 (W 1.34286) | 45.519 ± 0.214002 (W 0.180619) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 107.785 ± 0.50051 (W 0.607892) | 108.036 ± 0.166151 (W 0.27004) | 177.26 ± 5.7341 (W 1.78942) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` | `!` between-start range over 5% | 33.4617 ± 0.0197226 (W 0.170298) | 34.6595 ± 0.479828 (W 0.207376) | 45.4846 ± 0.0923225 (W 0.0519072) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 21.0125 ± 0.0593686 (W 0.143984) | 25.5712 ± 0.172326 (W 0.505261) | 26.4927 ± 0.129067 (W 0.0384889) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 2.52886 ± 0.0140788 (W 0.00456214) | 2.66367 ± 0.0669152 (W 0.00673003) | 3.86646 ± 0.0284505 (W 0.00673262) | 🔵 faer-fork 1.05× faster than `faer-upstream` (marginal: spread 0.98 of the difference) | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.980757 ± 0.00671532 (W 0.00291192) | 1.30657 ± 0.0169163 (W 0.00754245) | 1.64783 ± 0.0110345 (W 0.00530305) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.776768 ± 0.021498 (W 0.0177713) | 1.36682 ± 0.013669 (W 0.0214566) | 1.05183 ± 0.0146698 (W 0.00227439) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.160797 ± 0.000544584 (W 0.00148496) | 0.160731 ± 0.000255155 (W 0.001219) | 0.10273 ± 0.121586 (W 0.00152916) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.160827 ± 0.000178225 (W 0.00170005) | 0.161149 ± 0.00019381 (W 0.00149927) | 0.10267 ± 0.122164 (W 0.00167333) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.161151 ± 0.000873636 (W 0.0003597) | 0.16114 ± 0.000505939 (W 0.00133535) | 0.10223 ± 0.121727 (W 0.00168829) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n64/b1` | 0.652055 ± 0.00011898 (W 0.00138764) | 0.651935 ± 0.000915215 (W 0.00153109) | 0.491852 ± 0.00373211 (W 0.002069) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.651737 ± 0.00014583 (W 0.00194317) | 0.652922 ± 0.00133192 (W 0.00219255) | 0.490083 ± 0.000426283 (W 0.00182835) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.652055 ± 0.000154597 (W 0.00162261) | 0.652119 ± 0.000359693 (W 0.00274529) | 0.489683 ± 0.000859024 (W 0.00148934) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.51016 ± 0.00154177 (W 0.00192966) | 1.51298 ± 0.00113569 (W 0.00195699) | 1.37196 ± 0.00597448 (W 0.00173402) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 1.50951 ± 0.00245221 (W 0.00223389) | 1.50988 ± 0.00376594 (W 0.00219848) | 1.35802 ± 0.00214785 (W 0.0026942) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.50773 ± 0.0016089 (W 0.00205753) | 1.51227 ± 0.00174536 (W 0.0032442) | 1.35397 ± 0.00227545 (W 0.00195693) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.46927 ± 0.00734568 (W 0.00433299) | 3.46903 ± 0.00854938 (W 0.0128146) | 2.75874 ± 0.00534624 (W 0.00604041) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 3.03789 ± 0.00414753 (W 0.00702968) | 3.0491 ± 0.0273455 (W 0.00737237) | 2.0475 ± 0.0165638 (W 0.00424443) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 3.08304 ± 0.0313796 (W 0.00616908) | 3.07552 ± 0.020951 (W 0.0103929) | 1.91454 ± 0.00235513 (W 0.00610405) | · | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 19.3482 ± 0.0405917 (W 0.056275) | 19.326 ± 0.0460677 (W 0.0334453) | 18.1178 ± 0.0245436 (W 0.0274993) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 17.0217 ± 0.0425202 (W 0.0990534) | 17.0405 ± 0.0270626 (W 0.0781851) | 10.9917 ± 0.0310722 (W 0.0172097) | · | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 17.263 ± 0.0631187 (W 0.0417669) | 17.2218 ± 0.0703026 (W 0.0644428) | 9.6364 ± 0.00750753 (W 0.00970243) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 110.33 ± 0.158984 (W 0.41865) | 110.487 ± 0.229838 (W 0.498413) | 122.198 ± 0.49501 (W 0.123739) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 67.3038 ± 1.04908 (W 0.301726) | 67.5844 ± 1.38872 (W 0.781659) | 56.0237 ± 0.0928241 (W 0.0531953) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 63.8215 ± 0.485908 (W 0.35743) | 64.1723 ± 0.689089 (W 0.345243) | 43.0295 ± 0.477426 (W 0.0715921) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 3.07217 ± 0.0199096 (W 0.00665495) | 3.08828 ± 0.00259642 (W 0.00398254) | 3.78593 ± 0.0104124 (W 0.00273153) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.63864 ± 0.0113739 (W 0.0163101) | 3.05496 ± 0.0281764 (W 0.0276551) | 2.82333 ± 0.0166933 (W 0.00282494) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 2.61676 ± 0.00995943 (W 0.0175257) | 3.35179 ± 0.0263742 (W 0.0258009) | 2.31102 ± 0.0390874 (W 0.00453019) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 122.266 ± 0.0596106 (W 0.346279) | 122.679 ± 0.0817593 (W 0.361994) | 144.563 ± 7.01282 (W 0.245624) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% | 66.5667 ± 0.212221 (W 0.105719) | 75.3575 ± 2.63488 (W 0.490313) | 51.2855 ± 0.169977 (W 0.181004) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` | `!` between-start range over 5% | 58.382 ± 0.0356413 (W 0.211369) | 72.8713 ± 0.180819 (W 0.37867) | 33.9299 ± 0.329524 (W 0.0896372) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 110.147 ± 0.2379 (W 0.133243) | 110.451 ± 0.13591 (W 0.0582868) | 204.692 ± 8.17763 (W 1.91378) | · | 🔵 faer-fork 1.86× faster than `lapack-mkl` | `!` between-start range over 5% | 54.7792 ± 0.0878364 (W 0.212848) | 63.4613 ± 0.0376002 (W 0.113176) | 91.6996 ± 0.709898 (W 0.720162) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 47.0268 ± 0.110132 (W 0.120636) | 61.2271 ± 0.0851207 (W 0.604357) | 56.6904 ± 0.155552 (W 0.126067) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 2.94312 ± 0.00841291 (W 0.00268554) | 2.96937 ± 0.00528406 (W 0.00193739) | 5.61145 ± 0.0769189 (W 0.0145382) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 2.53376 ± 0.01701 (W 0.0373657) | 2.91956 ± 0.0247018 (W 0.0122925) | 3.66938 ± 0.0279117 (W 0.019065) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 2.53299 ± 0.0110094 (W 0.0143311) | 3.26347 ± 0.00748929 (W 0.0266447) | 3.26715 ± 0.0406966 (W 0.017396) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.234579 ± 0.000570544 (W 0.00186631) | 0.234874 ± 0.000219523 (W 0.00090831) | 0.252884 ± 0.00074157 (W 0.00153293) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.234359 ± 0.0037292 (W 0.0014313) | 0.234619 ± 0.00459952 (W 0.00152852) | 0.261193 ± 0.000412553 (W 0.00139083) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.235005 ± 0.000622513 (W 0.00151388) | 0.234539 ± 0.00211508 (W 0.00220951) | 0.262993 ± 0.00111247 (W 0.00142666) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.22294 ± 0.000693839 (W 0.00190355) | 1.22428 ± 0.00135073 (W 0.00184362) | 1.34005 ± 0.00178992 (W 0.00259766) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 1.19944 ± 0.00165643 (W 0.00247387) | 1.20029 ± 0.00426274 (W 0.00178003) | 1.03088 ± 0.000484336 (W 0.00159442) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 1.20544 ± 0.000745564 (W 0.00426376) | 1.2193 ± 0.00188855 (W 0.00403753) | 0.990676 ± 0.00114246 (W 0.00227902) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.12732 ± 0.00328041 (W 0.00276216) | 3.13331 ± 0.00274333 (W 0.00163909) | 3.50787 ± 0.0552043 (W 0.00869266) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 2.96716 ± 0.0127336 (W 0.0345172) | 2.96249 ± 0.0133945 (W 0.0186297) | 2.52544 ± 0.00166853 (W 0.00238781) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 2.96518 ± 0.00851491 (W 0.0189128) | 3.07326 ± 0.00702086 (W 0.0200446) | 2.34192 ± 0.00306251 (W 0.00245511) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.74489 ± 0.00942089 (W 0.00703173) | 5.73919 ± 0.011676 (W 0.00566332) | 7.05319 ± 0.00686198 (W 0.00862499) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 4.36044 ± 0.0121621 (W 0.0162035) | 4.34004 ± 0.00588279 (W 0.0112098) | 4.16745 ± 0.0157942 (W 0.00683269) | · | · |  | 4.25241 ± 0.00867341 (W 0.0245377) | 4.48169 ± 0.0234216 (W 0.0205808) | 3.65152 ± 0.0110014 (W 0.0128903) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 34.1142 ± 0.0269635 (W 0.037438) | 34.122 ± 0.0792611 (W 0.028962) | 43.7815 ± 0.0923527 (W 0.0943687) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 22.6186 ± 0.105136 (W 0.0808876) | 22.6624 ± 0.0655213 (W 0.0736967) | 21.6364 ± 0.0966408 (W 0.0377713) | · | · |  | 21.4591 ± 0.171439 (W 0.0536824) | 21.9952 ± 0.21887 (W 0.0650092) | 17.6137 ± 0.132754 (W 0.0208438) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 209.733 ± 0.394973 (W 0.381029) | 209.713 ± 0.319242 (W 0.51336) | 275.756 ± 1.18767 (W 0.805965) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 97.7478 ± 0.71368 (W 0.458672) | 97.675 ± 1.60248 (W 0.404487) | 121.47 ± 2.17728 (W 1.93024) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 81.796 ± 0.682168 (W 0.203765) | 83.2732 ± 0.915537 (W 0.560817) | 88.3101 ± 0.776459 (W 0.114486) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 6.02335 ± 0.0205154 (W 0.00450902) | 6.00718 ± 0.00387583 (W 0.00329795) | 8.77285 ± 0.0500176 (W 0.049837) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 4.02141 ± 0.084158 (W 0.104603) | 4.38944 ± 0.0301268 (W 0.0346954) | 5.49614 ± 0.0047784 (W 0.0157393) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 3.82447 ± 0.0212042 (W 0.0350442) | 4.62364 ± 0.0259283 (W 0.0355257) | 4.49316 ± 0.0121574 (W 0.00682803) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 280.378 ± 0.180103 (W 1.098) | 281.134 ± 0.224753 (W 0.607972) | 379.401 ± 0.188071 (W 0.468538) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 114.883 ± 0.203144 (W 0.193036) | 122.693 ± 0.174219 (W 0.164038) | 140.641 ± 0.408763 (W 0.525993) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 87.8606 ± 0.160541 (W 0.186708) | 105.475 ± 0.290866 (W 1.0013) | 77.4904 ± 3.36086 (W 0.248171) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 269.422 ± 0.470815 (W 3.04552) | 269.976 ± 0.581193 (W 0.539109) | 543.163 ± 1.65931 (W 4.03264) | · | 🔵 faer-fork 2.02× faster than `lapack-mkl` |  | 103.173 ± 0.211588 (W 0.183384) | 111.502 ± 0.299088 (W 0.325387) | 192.429 ± 0.830226 (W 0.560461) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.87× faster than `lapack-mkl` |  | 76.7524 ± 0.0546982 (W 0.285627) | 94.1127 ± 0.0406457 (W 0.809463) | 117.402 ± 2.69869 (W 0.411526) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 5.92181 ± 0.0065477 (W 0.00984166) | 5.9362 ± 0.0131891 (W 0.00437354) | 12.1928 ± 0.109532 (W 0.0360379) | · | 🔵 faer-fork 2.06× faster than `lapack-mkl` |  | 4.10455 ± 0.0572233 (W 0.0993698) | 4.26799 ± 0.0130468 (W 0.0346526) | 7.40006 ± 0.0271847 (W 0.0123475) | · | 🔵 faer-fork 1.80× faster than `lapack-mkl` |  | 3.76541 ± 0.00852329 (W 0.0173223) | 4.5193 ± 0.0434838 (W 0.0299109) | 6.11094 ± 0.122241 (W 0.0218615) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.142938 ± 0.000332064 (W 0.00162708) | 0.141525 ± 0.00033332 (W 0.00138632) | 0.150701 ± 0.000446379 (W 0.00176525) | · | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 0.143669 ± 0.00088496 (W 0.0015742) | 0.141472 ± 0.000496854 (W 0.00148673) | 0.155899 ± 5.45191e-05 (W 0.00113309) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.142267 ± 0.000406158 (W 0.00151542) | 0.141405 ± 0.00014677 (W 0.00134921) | 0.156923 ± 0.000371162 (W 0.00151392) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.652636 ± 0.000215836 (W 0.00225502) | 0.649326 ± 0.000836036 (W 0.00183807) | 0.810748 ± 0.00320768 (W 0.002114) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.642568 ± 0.00221302 (W 0.00303584) | 0.63521 ± 0.0044511 (W 0.00262493) | 0.565507 ± 0.00104964 (W 0.00185917) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 0.648489 ± 0.0026693 (W 0.00364651) | 0.642391 ± 0.00427086 (W 0.00333697) | 0.538488 ± 0.00111065 (W 0.0021806) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.62364 ± 0.00304095 (W 0.00354141) | 1.61331 ± 0.000263307 (W 0.0025427) | 2.03112 ± 0.00349259 (W 0.00252268) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 1.55456 ± 0.00216929 (W 0.0157113) | 1.54575 ± 0.00857154 (W 0.0159916) | 1.15585 ± 0.00142189 (W 0.0030134) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 1.5384 ± 0.00707928 (W 0.01675) | 1.59849 ± 0.00577144 (W 0.0155003) | 1.03909 ± 0.00261864 (W 0.00480227) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.28475 ± 0.00585418 (W 0.00204059) | 3.27408 ± 0.00806213 (W 0.00839239) | 4.41844 ± 0.0095521 (W 0.0038618) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 2.98072 ± 0.0463217 (W 0.0130559) | 2.94885 ± 0.0233758 (W 0.019587) | 2.04418 ± 0.00214606 (W 0.00410292) | · | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  | 2.91102 ± 0.02243 (W 0.0335101) | 3.00426 ± 0.0120979 (W 0.0179346) | 1.70702 ± 0.00513552 (W 0.00495692) | · | 🔴 faer-fork 1.71× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 17.4714 ± 0.032616 (W 0.0177407) | 17.4046 ± 0.0507948 (W 0.0139985) | 26.4593 ± 0.0910374 (W 0.0235148) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 11.464 ± 0.0465172 (W 0.0551718) | 11.4555 ± 0.0119419 (W 0.114124) | 10.1565 ± 0.0281315 (W 0.00618492) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 10.857 ± 0.0214531 (W 0.0402463) | 11.1326 ± 0.0509145 (W 0.0213685) | 8.03294 ± 0.0119836 (W 0.0103569) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 105.789 ± 0.276824 (W 0.0768921) | 105.565 ± 0.204409 (W 0.374911) | 170.996 ± 0.431808 (W 0.140585) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 47.1772 ± 0.341836 (W 0.111519) | 47.1648 ± 0.311528 (W 0.087639) | 53.1383 ± 0.0804045 (W 0.0426066) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 39.563 ± 0.184938 (W 0.0923875) | 40.327 ± 0.125027 (W 0.134091) | 37.257 ± 1.35307 (W 0.0667723) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028043 ± 0.000147615 (W 0.000131378) | 0.028002 ± 7.13933e-05 (W 7.59625e-05) | - | · | - | `*` one row has no measurement here | 0.028193 ± 7.02875e-05 (W 5.88914e-05) | 0.028402 ± 2.51064e-05 (W 9.71082e-05) | - | · | - | `*` one row has no measurement here | 0.028182 ± 0.000172309 (W 7.88752e-05) | 0.028443 ± 0.000148436 (W 7.73305e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028072 ± 0.000119862 (W 6.21555e-05) | 0.028152 ± 5.74485e-05 (W 5.36405e-05) | - | · | - | `*` one row has no measurement here | 0.028373 ± 0.000115803 (W 9.01183e-05) | 0.028513 ± 0.00014 (W 6.58582e-05) | - | · | - | `*` one row has no measurement here | 0.028272 ± 9.50438e-05 (W 0.000140222) | 0.028413 ± 0.00015 (W 5.33976e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.159276 ± 0.000877232 (W 0.00192912) | 0.159018 ± 0.000331446 (W 0.000159312) | - | · | - | `*` one row has no measurement here | 0.065593 ± 0.000370379 (W 0.000959826) | 0.067376 ± 0.000240306 (W 0.00225227) | - | · | - | `*` one row has no measurement here | 0.041788 ± 0.000220817 (W 0.000648272) | 0.071534 ± 0.00127808 (W 0.00316443) | - | 🔵 faer-fork 1.71× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.159755 ± 0.000358811 (W 0.00158209) | 0.159595 ± 0.000368582 (W 0.00128224) | - | · | - | `*` one row has no measurement here | 0.065432 ± 0.000311043 (W 0.000501319) | 0.066333 ± 0.000957957 (W 0.000828446) | - | · | - | `*` one row has no measurement here | 0.042719 ± 0.000533217 (W 0.00119408) | 0.072175 ± 0.0015478 (W 0.0033135) | - | 🔵 faer-fork 1.69× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.469399 ± 0.00214339 (W 0.000448069) | 0.46691 ± 0.00184434 (W 0.00214134) | - | · | - | `*` one row has no measurement here | 0.15484 ± 0.000422881 (W 0.00155795) | 0.153805 ± 0.00150543 (W 0.00169661) | - | · | - | `*` one row has no measurement here | 0.090569 ± 0.00039522 (W 0.00163623) | 0.161079 ± 0.000739726 (W 0.00186657) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.472461 ± 0.000733595 (W 0.000440192) | 0.467782 ± 0.00187174 (W 0.0015206) | - | · | - | `*` one row has no measurement here | 0.154977 ± 0.000846032 (W 0.00182754) | 0.156051 ± 0.0024415 (W 0.0020085) | - | · | - | `*` one row has no measurement here | 0.091461 ± 0.000541259 (W 0.00184034) | 0.160537 ± 0.000350532 (W 0.00196567) | - | 🔵 faer-fork 1.76× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.05049 ± 0.00736273 (W 0.00499817) | 1.04956 ± 0.00784706 (W 0.00132976) | - | · | - | `*` one row has no measurement here | 0.288035 ± 0.00182582 (W 0.00231955) | 0.287306 ± 0.00250667 (W 0.000729) | - | · | - | `*` one row has no measurement here | 0.185717 ± 0.00194827 (W 0.00255017) | 0.272079 ± 0.00252195 (W 0.00179456) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.05151 ± 0.00249569 (W 0.00158583) | 1.05567 ± 0.0040756 (W 0.00118804) | - | · | - | `*` one row has no measurement here | 0.289671 ± 0.00120383 (W 0.00240175) | 0.289652 ± 0.00018627 (W 0.00103244) | - | · | - | `*` one row has no measurement here | 0.185435 ± 0.000764252 (W 0.00464503) | 0.271365 ± 0.00087107 (W 0.00246949) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.49581 ± 0.00608773 (W 0.0195536) | 7.49759 ± 0.00866925 (W 0.0136694) | - | · | - | `*` one row has no measurement here | 1.93966 ± 0.00628916 (W 0.00671592) | 1.93315 ± 0.00719725 (W 0.0063358) | - | · | - | `*` one row has no measurement here | 1.01055 ± 0.00387102 (W 0.00275054) | 1.29473 ± 0.0135129 (W 0.0105046) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.53706 ± 0.0124082 (W 0.020673) | 7.51572 ± 0.0113488 (W 0.0159005) | - | · | - | `*` one row has no measurement here | 1.93486 ± 0.0108748 (W 0.00365585) | 1.93556 ± 0.0119878 (W 0.00409946) | - | · | - | `*` one row has no measurement here | 1.01007 ± 0.00273457 (W 0.00213591) | 1.29011 ± 0.0135813 (W 0.0660772) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.9291 ± 0.094557 (W 0.074098) | 57.0213 ± 0.0685407 (W 0.0638075) | - | · | - | `*` one row has no measurement here | 14.7255 ± 0.0493213 (W 0.0307913) | 14.629 ± 0.0665706 (W 0.0680971) | - | · | - | `*` one row has no measurement here | 8.10367 ± 0.0564247 (W 0.0572055) | 8.86298 ± 0.150723 (W 0.47984) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.969 ± 0.0953791 (W 0.0616042) | 57.0364 ± 0.0268873 (W 0.248403) | - | · | - | `*` one row has no measurement here | 14.7598 ± 0.0238511 (W 0.0209208) | 14.6859 ± 0.0131524 (W 0.0192913) | - | · | - | `*` one row has no measurement here | 8.13843 ± 0.072475 (W 0.0670356) | 7.9621 ± 0.429323 (W 0.626089) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.19702 ± 0.00562687 (W 0.00218584) | 2.20577 ± 0.0165049 (W 0.00278511) | - | · | - | `*` one row has no measurement here | 0.630284 ± 0.00770594 (W 0.00719284) | 0.580612 ± 0.0123382 (W 0.00195866) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.406517 ± 0.11683 (W 0.00676036) | 0.406082 ± 0.00424164 (W 0.00435333) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.20281 ± 0.00189839 (W 0.00200139) | 2.20195 ± 0.00251181 (W 0.00234148) | - | · | - | `*` one row has no measurement here | 0.639595 ± 0.00999298 (W 0.00959584) | 0.584879 ± 0.00698708 (W 0.00242668) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.403788 ± 0.00393304 (W 0.00620003) | 0.407574 ± 0.00567936 (W 0.00304253) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.121 ± 0.0791221 (W 0.141333) | 137.904 ± 0.124286 (W 0.378061) | - | · | - | `*` one row has no measurement here | 37.3045 ± 0.0950598 (W 0.134124) | 36.9354 ± 0.257313 (W 0.255506) | - | · | - | `*` one row has no measurement here | 21.5595 ± 0.161018 (W 0.143903) | 18.6935 ± 0.0714952 (W 0.119582) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 137.728 ± 0.217223 (W 0.392224) | 137.642 ± 0.0971185 (W 0.101407) | - | · | - | `*` one row has no measurement here | 37.1362 ± 0.108218 (W 0.171397) | 36.9986 ± 0.144123 (W 0.0584104) | - | · | - | `*` one row has no measurement here | 21.5529 ± 0.128321 (W 0.110055) | 18.7852 ± 4.85427 (W 3.87651) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.011201 ± 3.21455e-05 (W 4.54973e-05) | 0.011171 ± 4.72582e-05 (W 0.000107098) | 0.017422 ± 6.0803e-05 (W 0.00107568) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.011221 ± 6.4291e-05 (W 5.78792e-05) | 0.011281 ± 7.0946e-05 (W 0.00013359) | 0.017463 ± 5.50757e-06 (W 0.00143614) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.011321 ± 0.000110636 (W 6.94262e-05) | 0.011451 ± 0.000110151 (W 9.94987e-05) | 0.017422 ± 8.3668e-05 (W 6.69052e-05) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.050956 ± 0.000234052 (W 0.000141874) | 0.051176 ± 0.000306705 (W 0.000191231) | 0.085911 ± 9.31898e-05 (W 0.000215684) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 0.051005 ± 0.00027315 (W 0.00016585) | 0.050966 ± 0.000193031 (W 0.000215857) | 0.085449 ± 0.000145583 (W 0.000163442) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.051215 ± 0.000266391 (W 0.0013267) | 0.050945 ± 0.000292354 (W 0.000237466) | 0.085599 ± 0.000384751 (W 0.00132611) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.136164 ± 0.000210815 (W 0.00116283) | 0.136081 ± 0.000416685 (W 0.00186163) | 0.22511 ± 0.000913816 (W 0.00148848) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.136115 ± 0.000735333 (W 0.00156205) | 0.150751 ± 0.000156532 (W 0.00192409) | 0.225216 ± 0.000714583 (W 0.00146043) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.136295 ± 0.00044263 (W 0.00140384) | 0.161072 ± 0.00153453 (W 0.0040634) | 0.224258 ± 0.00281191 (W 0.00188308) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.29442 ± 0.000785953 (W 0.00183235) | 0.295168 ± 0.00157855 (W 0.00184342) | 0.459239 ± 0.0024341 (W 0.00257484) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 0.297474 ± 0.00101894 (W 0.00233262) | 0.313566 ± 0.00160151 (W 0.00396896) | 0.458034 ± 0.000906515 (W 0.00262586) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 0.296542 ± 0.0019638 (W 0.00193501) | 0.332411 ± 0.00156796 (W 0.00543455) | 0.456832 ± 0.000925463 (W 0.00219022) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 1.99853 ± 0.0108977 (W 0.00174461) | 1.99533 ± 0.0104168 (W 0.00260263) | 3.22889 ± 0.0446131 (W 0.0121706) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 2.01027 ± 0.0140458 (W 0.0113418) | 1.47614 ± 0.0193109 (W 0.0196592) | 0.976135 ± 0.0354966 (W 0.00326801) | 🔴 faer-fork 1.36× slower than `faer-upstream` | 🔴 faer-fork 2.06× slower than `lapack-mkl` | `!` between-start range over 5% | 2.0135 ± 0.0179982 (W 0.0242419) | 1.47404 ± 0.00369467 (W 0.018453) | 0.6765 ± 0.00297925 (W 0.00667017) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔴 faer-fork 2.98× slower than `lapack-mkl` |  |
| `lu/n512/b1` | 13.9087 ± 0.0647962 (W 0.0186003) | 13.8621 ± 0.0547469 (W 0.0209938) | 19.7842 ± 0.0278674 (W 0.0332109) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 7.26152 ± 0.0133063 (W 0.0423087) | 6.54606 ± 0.0313492 (W 0.0336596) | 5.81212 ± 0.05273 (W 0.00717501) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 6.20724 ± 0.00586737 (W 0.0317577) | 5.52551 ± 0.0187462 (W 0.0339279) | 3.46305 ± 0.0112099 (W 0.00675598) | 🔴 faer-fork 1.12× slower than `faer-upstream` | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.872506 ± 0.00158715 (W 0.00223259) | 0.872551 ± 0.00129702 (W 0.0104132) | 1.06295 ± 0.0177827 (W 0.00286195) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.755318 ± 0.00651133 (W 0.010635) | 0.70856 ± 0.00161031 (W 0.0126853) | 1.05673 ± 0.0104746 (W 0.00134372) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.716576 ± 0.00211517 (W 0.00726943) | 0.69225 ± 0.00143548 (W 0.00945593) | 1.06325 ± 0.0108043 (W 0.00143138) | · | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 41.5428 ± 0.0646764 (W 0.0913148) | 41.5955 ± 0.131625 (W 0.0518961) | 49.8169 ± 0.367701 (W 0.0672009) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 17.3584 ± 0.0232633 (W 0.0743916) | 17.3736 ± 0.0330969 (W 0.0531819) | 49.4655 ± 0.0637611 (W 0.0656171) | · | 🔵 faer-fork 2.85× faster than `lapack-mkl` |  | 13.4566 ± 0.0389989 (W 0.0567647) | 13.5546 ± 0.0492452 (W 0.0521254) | 49.4393 ± 0.0674598 (W 0.164088) | · | 🔵 faer-fork 3.67× faster than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 41.9247 ± 0.0705611 (W 0.0464011) | 41.8966 ± 0.102336 (W 0.0250605) | 73.1579 ± 1.06941 (W 0.128019) | · | 🔵 faer-fork 1.74× faster than `lapack-mkl` |  | 13.6214 ± 0.0892326 (W 0.128672) | 13.757 ± 0.102986 (W 0.0575896) | 20.5043 ± 0.0582935 (W 0.0242036) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 8.63344 ± 0.0157642 (W 0.0356724) | 8.31449 ± 0.0405613 (W 0.048848) | 11.295 ± 0.00663825 (W 0.0162608) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.892394 ± 0.00156167 (W 0.0011016) | 0.893746 ± 0.00240147 (W 0.00326028) | 2.12943 ± 0.00772285 (W 0.0106781) | · | 🔵 faer-fork 2.39× faster than `lapack-mkl` |  | 0.324282 ± 0.000690545 (W 0.00372085) | 0.324502 ± 0.00324437 (W 0.00388078) | 0.586924 ± 0.00217196 (W 0.00334163) | · | 🔵 faer-fork 1.81× faster than `lapack-mkl` |  | 0.241559 ± 0.000695273 (W 0.00226433) | 0.240027 ± 0.00087374 (W 0.00252587) | 0.415021 ± 0.00122993 (W 0.00249927) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01586 ± 5.05008e-05 (W 8.36319e-05) | 0.015759 ± 0.000122202 (W 6.01016e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01585 ± 0.000191808 (W 0.000120367) | 0.015729 ± 0.00255062 (W 6.17843e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.015719 ± 0.000119304 (W 0.00010015) | 0.01588 ± 0.000142163 (W 8.81487e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.090209 ± 0.000606545 (W 0.000238586) | 0.09037 ± 0.000492119 (W 0.000360218) | - | · | - | `*` one row has no measurement here | 0.089716 ± 0.000214314 (W 0.00038455) | 0.090377 ± 0.00858416 (W 0.000501247) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.090137 ± 0.000622544 (W 0.00013381) | 0.089886 ± 0.000698859 (W 0.000342517) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.264999 ± 0.00107923 (W 0.00200531) | 0.265124 ± 0.000837212 (W 0.00182991) | - | · | - | `*` one row has no measurement here | 0.263912 ± 0.000783019 (W 0.00215462) | 0.264759 ± 0.0213335 (W 0.00156891) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.264124 ± 0.0015879 (W 0.00221285) | 0.26445 ± 0.00059464 (W 0.00184699) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.742298 ± 0.00416616 (W 0.00733026) | 0.745644 ± 0.00769265 (W 0.00372524) | - | · | - | `*` one row has no measurement here | 0.745875 ± 0.00546427 (W 0.00440178) | 0.746035 ± 0.00195909 (W 0.0038619) | - | · | - | `*` one row has no measurement here | 0.744127 ± 0.00199088 (W 0.00854992) | 0.746966 ± 0.00152188 (W 0.00432913) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.7895 ± 0.0480649 (W 0.0114814) | 5.81685 ± 0.052157 (W 0.00984149) | - | · | - | `*` one row has no measurement here | 5.73137 ± 0.0205833 (W 0.0127508) | 5.74121 ± 0.0347493 (W 0.0134173) | - | · | - | `*` one row has no measurement here | 5.74162 ± 0.00660375 (W 0.0137634) | 5.75318 ± 0.0271336 (W 0.0307502) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 39.8608 ± 0.191205 (W 0.0692398) | 39.8699 ± 0.117981 (W 0.0457411) | - | · | - | `*` one row has no measurement here | 26.1075 ± 0.154451 (W 0.022891) | 26.2191 ± 0.104862 (W 0.432154) | - | · | - | `*` one row has no measurement here | 24.4356 ± 0.043594 (W 0.131846) | 24.5078 ± 0.0833375 (W 0.099406) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.66509 ± 0.00365966 (W 0.0041002) | 1.69433 ± 0.0022641 (W 0.0036937) | - | · | - | `*` one row has no measurement here | 1.66136 ± 0.00344749 (W 0.00420768) | 1.69527 ± 0.00294436 (W 0.00316282) | - | · | - | `*` one row has no measurement here | 1.66467 ± 0.00439354 (W 0.00343161) | 1.6966 ± 0.00387212 (W 0.00338325) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 142.855 ± 0.839489 (W 0.473903) | 144.273 ± 1.38985 (W 0.574404) | - | · | - | `*` one row has no measurement here | 52.0938 ± 0.817217 (W 0.803541) | 52.9985 ± 0.56544 (W 0.517856) | - | · | - | `*` one row has no measurement here | 28.6437 ± 0.38108 (W 0.252312) | 29.7178 ± 0.059278 (W 0.304703) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 218.653 ± 1.29868 (W 0.423755) | 217.638 ± 0.773195 (W 0.676307) | - | · | - | `*` one row has no measurement here | 92.9966 ± 2.74008 (W 0.541137) | 93.207 ± 2.68865 (W 0.621194) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 65.1363 ± 1.01032 (W 0.482456) | 64.8825 ± 1.11554 (W 0.526924) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.31062 ± 0.0167412 (W 0.00800954) | 2.31518 ± 0.00682483 (W 0.0117822) | - | · | - | `*` one row has no measurement here | 2.28816 ± 0.014009 (W 0.00781872) | 2.29277 ± 0.0288187 (W 0.0118301) | - | · | - | `*` one row has no measurement here | 2.29253 ± 0.01876 (W 0.00428744) | 2.27258 ± 0.0311561 (W 0.0080676) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.005229 ± 6.30106e-05 (W 4.1833e-05) | 0.00513 ± 5.95007e-05 (W 2.22778e-05) | 0.008095 ± 0.000184148 (W 9.00961e-05) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.005199 ± 3.25115e-05 (W 2.51655e-05) | 0.00509 ± 7.53459e-05 (W 1.65318e-05) | 0.008096 ± 7.38941e-05 (W 9.40744e-05) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.0052 ± 3.06649e-05 (W 2.94992e-05) | 0.005169 ± 1.73205e-05 (W 2.2634e-05) | 0.008136 ± 4.74377e-05 (W 6.16133e-05) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.029836 ± 7.05006e-05 (W 4.75111e-05) | 0.029755 ± 0.000130679 (W 2.96648e-05) | 0.0435 ± 0.000116509 (W 0.00146515) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 0.030036 ± 6.45006e-05 (W 7.90019e-05) | 0.029906 ± 0.000130997 (W 8.08084e-05) | 0.043321 ± 0.000318435 (W 0.000123609) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.030096 ± 0.000191251 (W 0.00129448) | 0.029936 ± 0.000145717 (W 0.000125965) | 0.043371 ± 0.000140475 (W 9.81326e-05) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.083327 ± 8.97905e-05 (W 0.0015013) | 0.083286 ± 0.000300367 (W 0.00130225) | 0.124712 ± 0.000343881 (W 0.0012936) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 0.101309 ± 0.000730505 (W 0.00252159) | 0.10205 ± 0.000368538 (W 0.0012428) | 0.124933 ± 0.000153245 (W 0.000477419) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.109875 ± 0.000846655 (W 0.0028116) | 0.109914 ± 0.00363256 (W 0.00365689) | 0.124653 ± 0.000334636 (W 0.0011752) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.174867 ± 0.000110991 (W 0.00151219) | 0.174757 ± 0.000327034 (W 0.00106899) | 0.407486 ± 0.00271759 (W 0.00382291) | · | 🔵 faer-fork 2.33× faster than `lapack-mkl` |  | 0.175606 ± 0.00323485 (W 0.00436707) | 0.18843 ± 0.00454351 (W 0.00423512) | 0.409371 ± 0.00297636 (W 0.00331714) | 🔵 faer-fork 1.07× faster than `faer-upstream` (marginal: spread 0.66 of the difference) | 🔵 faer-fork 2.33× faster than `lapack-mkl` |  | 0.182379 ± 0.00112524 (W 0.00155609) | 0.200554 ± 0.000845683 (W 0.00341615) | 0.40868 ± 0.00126183 (W 0.00261768) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 2.24× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 1.12954 ± 0.000894554 (W 0.00230087) | 1.12929 ± 0.000574399 (W 0.00100892) | 1.60859 ± 0.00629589 (W 0.00362821) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 0.764495 ± 0.00265072 (W 0.00823505) | 0.787638 ± 0.000481342 (W 0.0117236) | 0.599698 ± 0.0130268 (W 0.0131536) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 0.749782 ± 0.0111727 (W 0.0214257) | 0.787552 ± 0.00786699 (W 0.0104815) | 0.462602 ± 0.00445282 (W 0.00339281) | · | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.52709 ± 0.00506229 (W 0.00959486) | 7.54054 ± 0.00894486 (W 0.0143554) | 10.593 ± 0.872557 (W 0.0162255) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` | `!` between-start range over 5% | 3.01494 ± 0.0165683 (W 0.0220641) | 3.05409 ± 0.0350014 (W 0.0194357) | 3.23202 ± 0.0272225 (W 0.0111847) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 2.43764 ± 0.00929158 (W 0.0226446) | 2.48357 ± 0.0129277 (W 0.0176666) | 1.85694 ± 0.0050859 (W 0.016447) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001192 ± 1.47309e-05 (W 1.66193e-05) | 0.001192 ± 1.57162e-05 (W 1.90053e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001192 ± 1.52753e-05 (W 1.91885e-05) | 0.001192 ± 2.02567e-05 (W 2.12438e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001182 ± 0 (W 1.30384e-05) | 0.001202 ± 1.1547e-05 (W 2.0693e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002805 ± 1.52753e-05 (W 5.37615e-05) | 0.002795 ± 3.56417e-05 (W 1.51394e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003006 ± 0.000130424 (W 2.17532e-05) | 0.002806 ± 0.000326538 (W 1.91364e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002826 ± 0.000196291 (W 3.31089e-05) | 0.002795 ± 0.00012741 (W 1.58114e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00528 ± 0.000282011 (W 2.58844e-05) | 0.00533 ± 0.000254775 (W 3.52449e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004779 ± 0.00033866 (W 2.77489e-05) | 0.004819 ± 0.000312714 (W 2.58882e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004769 ± 0.000295127 (W 2.57352e-05) | 0.005189 ± 0.000259808 (W 2.17784e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.008155 ± 0.000387294 (W 4.2417e-05) | 0.008426 ± 0.000431498 (W 3.53553e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007244 ± 0.000459755 (W 2.98044e-05) | 0.007895 ± 0.000396141 (W 1.14018e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007934 ± 0.000500923 (W 2.84464e-05) | 0.007945 ± 0.000491706 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.022061 ± 0.0013943 (W 0.000146526) | 0.022171 ± 0.00126424 (W 0.00011806) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.023093 ± 0.00178142 (W 8.37449e-05) | 0.023143 ± 0.00177332 (W 8.56224e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.020438 ± 0.000200849 (W 7.85188e-05) | 0.020258 ± 0.000293606 (W 0.000117813) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.09135 ± 0.00568563 (W 0.000349012) | 0.09103 ± 0.00532123 (W 0.00177224) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.074339 ± 0.00436954 (W 0.0017576) | 0.076623 ± 0.0065219 (W 0.00352503) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.078887 ± 0.00294935 (W 0.00136) | 0.073717 ± 0.00470024 (W 0.000683931) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.012303 ± 9.0185e-05 (W 0.000131263) | 0.012413 ± 0.00013 (W 5.38516e-05) | 0.017342 ± 5.7735e-07 (W 0.000121532) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012473 ± 0.000136504 (W 0.000176011) | 0.012423 ± 4.20357e-05 (W 0.000158487) | 0.017202 ± 3.78594e-05 (W 3.97492e-05) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012352 ± 3.61985e-05 (W 4.74342e-05) | 0.012373 ± 0.000184148 (W 5.24519e-05) | 0.017192 ± 8.71799e-05 (W 5.20893e-05) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.052918 ± 0.000121162 (W 7.74164e-05) | 0.052748 ± 0.000179372 (W 0.000331595) | 0.083274 ± 0.000306161 (W 0.00150397) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.052769 ± 0.000162303 (W 0.000209065) | 0.052478 ± 0.000595332 (W 0.000248888) | 0.082923 ± 0.000147065 (W 0.000306169) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.052648 ± 0.00020652 (W 0.000136291) | 0.052748 ± 0.000207983 (W 0.00137622) | 0.082834 ± 0.000246307 (W 0.000199476) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.140413 ± 0.000362881 (W 0.000194307) | 0.13946 ± 0.000811478 (W 0.00182027) | 0.219235 ± 0.000275842 (W 0.00172914) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 0.139109 ± 0.000984365 (W 0.000293121) | 0.152846 ± 0.000257971 (W 0.000914824) | 0.217848 ± 0.000960976 (W 0.0017806) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.139659 ± 0.00026422 (W 0.00205622) | 0.166108 ± 0.000972716 (W 0.00183206) | 0.218575 ± 0.00025556 (W 0.00158822) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.291194 ± 0.00130503 (W 0.00177375) | 0.291591 ± 0.000772326 (W 0.001883) | 0.445199 ± 0.00142355 (W 0.00248618) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.292994 ± 0.00039848 (W 0.00179021) | 0.301153 ± 0.00145805 (W 0.00352612) | 0.444977 ± 0.00115478 (W 0.0026224) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.293988 ± 0.00149874 (W 0.00218824) | 0.325847 ± 0.00311305 (W 0.00641383) | 0.445429 ± 0.000672947 (W 0.00220664) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 1.93091 ± 0.00723701 (W 0.000691966) | 1.92908 ± 0.00290651 (W 0.00206252) | 2.66585 ± 0.00243295 (W 0.00506275) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 1.94441 ± 0.00343455 (W 0.00208921) | 1.33733 ± 0.00638442 (W 0.0138991) | 0.855008 ± 0.00348199 (W 0.00387873) | 🔴 faer-fork 1.45× slower than `faer-upstream` | 🔴 faer-fork 2.27× slower than `lapack-mkl` |  | 1.97295 ± 0.00883857 (W 0.00343613) | 1.307 ± 0.0120693 (W 0.0180544) | 0.652155 ± 0.00566943 (W 0.00331597) | 🔴 faer-fork 1.51× slower than `faer-upstream` | 🔴 faer-fork 3.03× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 13.8086 ± 0.0532208 (W 0.0363245) | 13.8142 ± 0.0171357 (W 0.0246706) | 17.5316 ± 0.289225 (W 0.0413171) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 7.21712 ± 0.0114758 (W 0.0194547) | 6.39936 ± 0.0501895 (W 0.0281393) | 5.34999 ± 0.0347216 (W 0.00963064) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 6.20499 ± 0.0207578 (W 0.0269093) | 5.31437 ± 0.0232992 (W 0.0347614) | 3.33907 ± 0.0290468 (W 0.00791073) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.033843 ± 8.06866e-05 (W 0.000153167) | 0.034684 ± 0.000260571 (W 0.000219774) | 0.026079 ± 0.000122202 (W 4.56541e-05) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.033793 ± 0.000280268 (W 0.000191848) | 0.094697 ± 0.00281649 (W 0.00314831) | 0.025998 ± 0.000101589 (W 6.50945e-05) | 🔵 faer-fork 2.80× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` | `!` between-start range over 5% | 0.033953 ± 7.37111e-05 (W 0.00135616) | 0.125373 ± 0.00174315 (W 0.00863608) | 0.026158 ± 7.10422e-05 (W 6.22913e-05) | 🔵 faer-fork 3.69× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.161899 ± 0.000363262 (W 0.00142007) | 0.164807 ± 0.00013522 (W 0.00139918) | 0.756096 ± 0.000256422 (W 0.00144543) | · | 🔵 faer-fork 4.67× faster than `lapack-mkl` |  | 0.162912 ± 0.008124 (W 0.00445043) | 0.49651 ± 0.00402773 (W 0.010773) | 0.755479 ± 0.000640971 (W 0.00153011) | 🔵 faer-fork 3.05× faster than `faer-upstream` | 🔵 faer-fork 4.64× faster than `lapack-mkl` | `!` between-start range over 5% | 0.169457 ± 0.00378175 (W 0.00510092) | 0.662325 ± 0.0210767 (W 0.0171027) | 0.755941 ± 0.000298176 (W 0.00183771) | 🔵 faer-fork 3.91× faster than `faer-upstream` | 🔵 faer-fork 4.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.391384 ± 0.00065193 (W 0.0013778) | 0.397725 ± 0.000140272 (W 0.00304107) | 2.44098 ± 0.000267808 (W 0.00328403) | · | 🔵 faer-fork 6.24× faster than `lapack-mkl` |  | 0.336851 ± 0.00368543 (W 0.00910505) | 0.998949 ± 0.00945429 (W 0.0119593) | 2.44377 ± 0.00336417 (W 0.00404086) | 🔵 faer-fork 2.97× faster than `faer-upstream` | 🔵 faer-fork 7.25× faster than `lapack-mkl` |  | 0.352694 ± 0.004139 (W 0.00387705) | 1.30912 ± 0.012288 (W 0.0280067) | 2.4394 ± 0.00165136 (W 0.00212632) | 🔵 faer-fork 3.71× faster than `faer-upstream` | 🔵 faer-fork 6.92× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.741407 ± 0.00211636 (W 0.00192474) | 0.751921 ± 0.00055479 (W 0.00240136) | 0.910362 ± 0.00299773 (W 0.0045104) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.549427 ± 0.00929518 (W 0.00879208) | 1.40672 ± 0.016869 (W 0.00985412) | 0.438007 ± 0.00169186 (W 0.00231735) | 🔵 faer-fork 2.56× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 0.554013 ± 0.00301538 (W 0.00358943) | 1.90964 ± 0.0310915 (W 0.0258108) | 0.307344 ± 0.00138875 (W 0.00110369) | 🔵 faer-fork 3.45× faster than `faer-upstream` | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.51755 ± 0.0429151 (W 0.00473518) | 4.55908 ± 0.0419018 (W 0.00619431) | 5.52154 ± 0.0162287 (W 0.0073247) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 2.73982 ± 0.0138547 (W 0.0363579) | 4.29895 ± 0.0155282 (W 0.0200319) | 1.57923 ± 0.00205493 (W 0.0035964) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  | 2.27606 ± 0.00984648 (W 0.0151611) | 5.34467 ± 0.0315255 (W 0.0655667) | 1.58622 ± 0.0026685 (W 0.00304332) | 🔵 faer-fork 2.35× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 28.4767 ± 0.279638 (W 0.021489) | 28.6513 ± 0.232513 (W 0.0307761) | 37.784 ± 0.107961 (W 0.0398525) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 11.2451 ± 0.0146213 (W 0.0756094) | 14.6217 ± 0.00813841 (W 0.0575282) | 11.0286 ± 0.0123592 (W 0.0132483) | 🔵 faer-fork 1.30× faster than `faer-upstream` | · |  | 8.7113 ± 0.00815562 (W 0.017881) | 14.9381 ± 0.149252 (W 0.206222) | 5.63198 ± 0.0213263 (W 0.00692954) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.19293 ± 0.0599796 (W 0.00421412) | 2.25394 ± 0.035357 (W 0.00316221) | 2.24105 ± 0.00896651 (W 0.00440932) | · | · |  | 1.73187 ± 0.0115483 (W 0.0136341) | 2.13202 ± 0.0291476 (W 0.0198833) | 1.35299 ± 0.0165162 (W 0.00399625) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 1.7085 ± 0.00170031 (W 0.0095329) | 2.44991 ± 0.0157039 (W 0.0180201) | 0.852708 ± 0.00336747 (W 0.00233127) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 89.0394 ± 0.113566 (W 0.218092) | 89.4865 ± 0.103337 (W 0.0517843) | 103.482 ± 0.614426 (W 0.513233) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 35.7786 ± 0.150516 (W 0.156595) | 44.421 ± 0.0646978 (W 0.117086) | 31.4212 ± 0.0718502 (W 0.224825) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 27.4639 ± 0.0762617 (W 0.0989244) | 41.8288 ± 0.109343 (W 0.330788) | 17.6639 ± 0.108065 (W 0.0469736) | 🔵 faer-fork 1.52× faster than `faer-upstream` | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.2352 ± 0.357191 (W 0.156118) | 96.1339 ± 0.300506 (W 0.194955) | 157.519 ± 4.3708 (W 0.548949) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` | `!` between-start range over 5% | 26.0858 ± 0.155233 (W 0.0839299) | 27.5448 ± 0.0885178 (W 0.105436) | 36.3751 ± 0.00514573 (W 0.0340216) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 14.2483 ± 0.109987 (W 0.062157) | 18.8513 ± 0.835485 (W 0.753025) | 18.7103 ± 0.0100146 (W 0.0183127) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 2.2264 ± 0.0102047 (W 0.00346445) | 2.2296 ± 0.00718025 (W 0.00229772) | 16.8966 ± 0.0315208 (W 0.00924314) | · | 🔵 faer-fork 7.59× faster than `lapack-mkl` |  | 0.733978 ± 0.00896453 (W 0.0224634) | 0.968959 ± 0.00533202 (W 0.00951635) | 1.28755 ± 0.00390077 (W 0.00359859) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.75× faster than `lapack-mkl` |  | 0.463881 ± 0.000273131 (W 0.00219969) | 1.0118 ± 0.00260266 (W 0.0301014) | 0.707739 ± 0.00153384 (W 0.0018307) | 🔵 faer-fork 2.18× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.068718 ± 5.50757e-05 (W 0.00125925) | 0.06907 ± 0.000358695 (W 0.000336669) | 0.04838 ± 0.000155854 (W 0.000119555) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 0.068487 ± 0.000381598 (W 0.000257298) | 0.153778 ± 0.0124625 (W 0.0136022) | 0.048039 ± 5.52298e-05 (W 9.83016e-05) | 🔵 faer-fork 2.25× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.068266 ± 0.000113359 (W 0.000425783) | 0.18669 ± 0.00207756 (W 0.0105663) | 0.04833 ± 0.000132742 (W 0.000101618) | 🔵 faer-fork 2.73× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.312984 ± 0.000750716 (W 0.00166903) | 0.315172 ± 0.000339535 (W 0.0018129) | 0.318937 ± 0.00311605 (W 0.0019187) | · | · |  | 0.29507 ± 0.000544678 (W 0.0047408) | 0.648499 ± 0.00361426 (W 0.00999973) | 0.286003 ± 0.00125469 (W 0.00145658) | 🔵 faer-fork 2.20× faster than `faer-upstream` | · |  | 0.308184 ± 0.00535919 (W 0.00670027) | 0.864498 ± 0.0308583 (W 0.023258) | 0.263681 ± 0.000553065 (W 0.00176633) | 🔵 faer-fork 2.81× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n96/b1` | 0.763262 ± 0.000767237 (W 0.00169711) | 0.770336 ± 0.000944205 (W 0.00195349) | 0.932814 ± 0.00121958 (W 0.00253611) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.600151 ± 0.0419777 (W 0.00614112) | 1.29163 ± 0.0386197 (W 0.0170387) | 0.732395 ± 0.000499481 (W 0.0017708) | 🔵 faer-fork 2.15× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5% | 0.617125 ± 0.042729 (W 0.0140274) | 1.70493 ± 0.069245 (W 0.0279777) | 0.671797 ± 0.00393296 (W 0.0034405) | 🔵 faer-fork 2.76× faster than `faer-upstream` | · | `!` between-start range over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.54277 ± 0.00516143 (W 0.00268346) | 1.55845 ± 0.00319974 (W 0.0038205) | 1.98688 ± 0.00697743 (W 0.00147828) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.994153 ± 0.00188278 (W 0.0050184) | 1.86817 ± 0.0115537 (W 0.0146985) | 1.05412 ± 0.00239828 (W 0.00306322) | 🔵 faer-fork 1.88× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.949805 ± 0.0103264 (W 0.0264221) | 2.41496 ± 0.00763217 (W 0.0239113) | 0.794946 ± 0.00213243 (W 0.00587539) | 🔵 faer-fork 2.54× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 10.0635 ± 0.0343398 (W 0.0169435) | 10.1251 ± 0.0314331 (W 0.00506144) | 12.3396 ± 0.0203634 (W 0.0215857) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 4.44511 ± 0.0198307 (W 0.0192451) | 5.96439 ± 0.0606819 (W 0.0322665) | 5.00133 ± 0.00931206 (W 0.0123077) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.32293 ± 0.00400103 (W 0.0280921) | 6.71605 ± 0.0408886 (W 0.0540241) | 4.07848 ± 0.0142558 (W 0.010542) | 🔵 faer-fork 2.02× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 68.8653 ± 0.117797 (W 0.359726) | 69.058 ± 0.0684354 (W 0.237002) | 79.9395 ± 0.0640881 (W 0.0365524) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 22.4491 ± 0.0206623 (W 0.0740504) | 25.8778 ± 0.0686251 (W 0.0973178) | 29.4186 ± 0.138124 (W 0.0625818) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 15.1106 ± 0.0304643 (W 0.0362235) | 22.3197 ± 0.127199 (W 0.159695) | 17.4524 ± 0.302531 (W 0.360054) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.59988 ± 0.0203008 (W 0.00526523) | 4.61521 ± 0.00714852 (W 0.00249455) | 4.83713 ± 0.0324548 (W 0.0135845) | · | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 2.5291 ± 0.0128677 (W 0.0219054) | 2.91817 ± 0.0242344 (W 0.0247953) | 3.04717 ± 0.00289449 (W 0.0210562) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 2.3158 ± 0.0181259 (W 0.0116585) | 3.13797 ± 0.0236759 (W 0.0393347) | 2.27587 ± 0.00415538 (W 0.00447714) | 🔵 faer-fork 1.36× faster than `faer-upstream` | · |  |
| `qr/4096x256/b1` | 243.429 ± 0.437549 (W 0.371245) | 244.292 ± 0.243243 (W 0.188323) | 215.418 ± 0.385227 (W 0.618725) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 78.3737 ± 0.198071 (W 0.213518) | 86.68 ± 0.243105 (W 0.17152) | 74.7992 ± 0.135309 (W 0.354554) | 🔵 faer-fork 1.11× faster than `faer-upstream` | · |  | 52.3306 ± 0.171953 (W 0.131004) | 69.9285 ± 0.288531 (W 0.276035) | 41.8082 ± 0.377993 (W 0.187695) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 103.139 ± 0.686621 (W 0.092992) | 104.002 ± 0.620645 (W 0.359586) | 188.115 ± 9.42324 (W 0.732423) | · | 🔵 faer-fork 1.82× faster than `lapack-mkl` | `!` between-start range over 5% | 29.1312 ± 0.0272646 (W 0.20399) | 30.5793 ± 0.139236 (W 0.113297) | 60.8255 ± 0.262073 (W 0.042044) | · | 🔵 faer-fork 2.09× faster than `lapack-mkl` |  | 16.4925 ± 0.0329613 (W 0.0383933) | 20.6747 ± 0.249956 (W 0.687803) | 37.1376 ± 0.175324 (W 0.286117) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 2.25× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 2.42565 ± 0.0201562 (W 0.00727663) | 2.41734 ± 0.0114652 (W 0.00316548) | 3.99194 ± 0.0237918 (W 0.0169789) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.873017 ± 0.0201173 (W 0.00580658) | 1.14826 ± 0.00787156 (W 0.00934783) | 1.65476 ± 0.10548 (W 0.0132548) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.90× faster than `lapack-mkl` | `!` between-start range over 5% | 0.637795 ± 0.00504384 (W 0.00284886) | 1.2299 ± 0.0181052 (W 0.0258043) | 1.0702 ± 0.0928617 (W 0.0181903) | 🔵 faer-fork 1.93× faster than `faer-upstream` | 🔵 faer-fork 1.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.158637 ± 0.00019586 (W 0.00141291) | 0.158567 ± 0.000122871 (W 0.00154426) | 0.100287 ± 0.00101861 (W 0.000216197) | · | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  | 0.158756 ± 0.00019226 (W 0.00122495) | 0.158896 ± 0.000286018 (W 0.00105327) | 0.100327 ± 3.10054e-05 (W 0.000269318) | · | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  | 0.159077 ± 0.00065048 (W 0.00149207) | 0.159215 ± 0.000752568 (W 0.00160147) | 0.100456 ± 0.000136398 (W 0.00167261) | · | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.627781 ± 0.00192129 (W 0.00237743) | 0.628471 ± 0.000308108 (W 0.00151209) | 0.481001 ± 0.0022587 (W 0.00220681) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 0.626864 ± 0.00192894 (W 0.00243644) | 0.626648 ± 0.000713335 (W 0.00143053) | 0.481271 ± 0.00191474 (W 0.00177378) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.627179 ± 0.000968356 (W 0.00215088) | 0.627122 ± 0.000504489 (W 0.00152336) | 0.479166 ± 0.00238021 (W 0.00194383) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.48262 ± 0.00262102 (W 0.00164242) | 1.48369 ± 0.002789 (W 0.00339786) | 1.33693 ± 0.00691238 (W 0.00353749) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.48303 ± 0.000562907 (W 0.00177184) | 1.48715 ± 0.00141853 (W 0.00269305) | 1.33804 ± 0.00341824 (W 0.00133388) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.48351 ± 0.000851162 (W 0.00255672) | 1.48561 ± 0.00251695 (W 0.00288462) | 1.33928 ± 0.00121978 (W 0.00224515) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.45189 ± 0.00448554 (W 0.0077151) | 3.44897 ± 0.00250871 (W 0.00396181) | 2.71233 ± 0.00301192 (W 0.00513223) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 3.00423 ± 0.0131223 (W 0.00589071) | 3.00545 ± 0.0113008 (W 0.0043927) | 2.01378 ± 0.00572368 (W 0.00350005) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 3.05154 ± 0.0186153 (W 0.0131926) | 3.05174 ± 0.0311267 (W 0.00941615) | 1.90752 ± 0.003441 (W 0.00320877) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 18.9689 ± 0.0323094 (W 0.0347902) | 18.9874 ± 0.0463466 (W 0.0466651) | 20.7742 ± 1.61339 (W 0.101714) | · | · | `!` between-start range over 5% | 16.8082 ± 0.0309321 (W 0.0460701) | 16.7273 ± 0.0692057 (W 0.066398) | 10.987 ± 0.0200111 (W 0.013104) | · | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 16.9878 ± 0.0423921 (W 0.043672) | 17.0238 ± 0.0509903 (W 0.093828) | 9.61507 ± 0.00269047 (W 0.0180975) | · | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 109.436 ± 0.130324 (W 0.49365) | 109.656 ± 0.342932 (W 0.158701) | 121.932 ± 16.4832 (W 0.43625) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 65.6109 ± 0.729188 (W 0.423707) | 65.7826 ± 0.81752 (W 0.310385) | 56.557 ± 0.244076 (W 0.0717349) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 62.2549 ± 0.734057 (W 0.27959) | 62.2599 ± 0.941305 (W 0.245708) | 44.1872 ± 0.460459 (W 0.050781) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.95129 ± 0.0161321 (W 0.00310958) | 2.96894 ± 0.00914601 (W 0.00297582) | 3.63914 ± 0.0142545 (W 0.00796895) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.54217 ± 0.0150139 (W 0.0688083) | 2.96178 ± 0.0267553 (W 0.0352723) | 2.79323 ± 0.00867257 (W 0.00464447) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 2.51974 ± 0.0304453 (W 0.0189261) | 3.2501 ± 0.0275249 (W 0.0281893) | 2.29812 ± 0.0051659 (W 0.00685605) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 109.913 ± 0.120268 (W 0.10823) | 110.349 ± 0.043296 (W 0.0816438) | 138.884 ± 0.397453 (W 0.353626) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 54.7428 ± 0.156833 (W 0.125958) | 63.3398 ± 0.163819 (W 0.0529731) | 48.7518 ± 0.22905 (W 0.224798) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  | 46.9223 ± 0.113466 (W 0.119029) | 61.2482 ± 0.102094 (W 0.317018) | 32.4938 ± 0.174644 (W 0.129305) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 122.316 ± 0.412693 (W 0.431732) | 122.799 ± 0.959307 (W 0.295991) | 198.169 ± 2.04434 (W 0.425829) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 66.6463 ± 0.0907302 (W 0.114766) | 75.3255 ± 0.078728 (W 0.130049) | 88.5548 ± 4.10595 (W 0.601578) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` | `!` between-start range over 5% | 60.6201 ± 1.33352 (W 0.935802) | 73.081 ± 0.694603 (W 1.10839) | 53.4558 ± 0.457684 (W 0.0704963) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 3.06959 ± 0.00286254 (W 0.00299456) | 3.0898 ± 0.00730206 (W 0.0025234) | 5.35924 ± 0.0825502 (W 0.0138388) | · | 🔵 faer-fork 1.75× faster than `lapack-mkl` |  | 2.62703 ± 0.0145846 (W 0.0630665) | 3.02949 ± 0.0346788 (W 0.0214793) | 3.60169 ± 0.0997535 (W 0.015177) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` | `!` between-start range over 5% | 2.61265 ± 0.00757048 (W 0.020047) | 3.32998 ± 0.00602885 (W 0.0262754) | 3.17663 ± 0.0515168 (W 0.0156563) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.231928 ± 0.000556698 (W 0.00153716) | 0.231754 ± 0.000142029 (W 0.00210912) | 0.249447 ± 0.000343501 (W 0.00142131) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.231563 ± 0.00346396 (W 0.00154253) | 0.232054 ± 0.00323486 (W 0.00139505) | 0.256915 ± 0.000154432 (W 0.00119698) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.231814 ± 0.00176398 (W 0.00163405) | 0.232736 ± 0.00113536 (W 0.00195716) | 0.258429 ± 0.00011733 (W 0.00154864) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.25297 ± 0.00491916 (W 0.00193263) | 1.25411 ± 0.00145205 (W 0.00159261) | 1.31626 ± 0.00433448 (W 0.00326301) | · | · |  | 1.23151 ± 0.00197454 (W 0.00322227) | 1.22983 ± 0.00209004 (W 0.00251079) | 1.00768 ± 0.00101817 (W 0.00181038) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 1.23421 ± 0.00227543 (W 0.00450962) | 1.24809 ± 0.00316702 (W 0.00553523) | 0.970479 ± 0.00198345 (W 0.00272875) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.08797 ± 0.00175181 (W 0.00229228) | 3.09355 ± 0.0019222 (W 0.0101065) | 3.41498 ± 0.00753998 (W 0.00725418) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 2.935 ± 0.0092468 (W 0.032612) | 2.94189 ± 0.0164515 (W 0.0196356) | 2.50447 ± 0.00193558 (W 0.00171782) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 2.9209 ± 0.00319072 (W 0.0189639) | 3.02444 ± 0.0117773 (W 0.0154816) | 2.32661 ± 0.00320354 (W 0.00425051) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.71766 ± 0.013825 (W 0.00760706) | 5.71285 ± 0.0170045 (W 0.00965789) | 6.97024 ± 0.00713427 (W 0.00952639) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 4.32346 ± 0.0135912 (W 0.0169571) | 4.31451 ± 0.00936837 (W 0.0157452) | 4.10809 ± 0.00541766 (W 0.0057381) | · | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  | 4.21903 ± 0.0166901 (W 0.0104425) | 4.45504 ± 0.0206032 (W 0.0185327) | 3.60601 ± 0.00656597 (W 0.00852732) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 33.8747 ± 0.0472989 (W 0.0683238) | 33.8182 ± 0.0527891 (W 0.0342955) | 46.1218 ± 1.93582 (W 0.0966205) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` | `!` between-start range over 5% | 22.2902 ± 0.0146047 (W 0.0378161) | 22.366 ± 0.0269367 (W 0.0956265) | 21.1326 ± 0.0442235 (W 0.107417) | · | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  | 21.1949 ± 0.14657 (W 0.051882) | 21.8079 ± 0.0407914 (W 0.110858) | 17.1593 ± 0.0722108 (W 0.0297027) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 208.538 ± 0.23594 (W 0.441794) | 209.269 ± 0.153558 (W 0.483225) | 272.1 ± 19.5653 (W 0.512482) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 95.1948 ± 0.749664 (W 0.236684) | 94.1735 ± 1.09788 (W 0.319592) | 117.575 ± 3.21085 (W 0.235734) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` | `!` between-start range over 5% | 79.3276 ± 1.08506 (W 0.271633) | 81.2062 ± 0.464348 (W 0.442159) | 85.4515 ± 2.07008 (W 0.196574) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` (marginal: spread 0.66 of the difference) |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.88976 ± 0.0152316 (W 0.00405745) | 5.90255 ± 0.00913011 (W 0.00600254) | 8.4244 ± 0.0825524 (W 0.00822576) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 3.90254 ± 0.0123389 (W 0.107284) | 4.2557 ± 0.0270575 (W 0.0243577) | 5.46187 ± 0.0441274 (W 0.00939819) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 3.70426 ± 0.00414376 (W 0.01701) | 4.51325 ± 0.0227266 (W 0.0272651) | 4.41633 ± 0.019923 (W 0.00816988) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 268.523 ± 0.181219 (W 0.399949) | 268.814 ± 0.345779 (W 0.344438) | 369.202 ± 1.26137 (W 1.02631) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 102.631 ± 0.230826 (W 0.282553) | 110.819 ± 0.117217 (W 0.242054) | 129.005 ± 0.894352 (W 0.657656) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 75.8417 ± 0.263846 (W 0.161967) | 93.341 ± 0.287219 (W 0.55947) | 74.1089 ± 0.479426 (W 0.0948075) | 🔵 faer-fork 1.23× faster than `faer-upstream` | · |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 281.269 ± 0.470299 (W 0.541665) | 282.106 ± 0.641009 (W 0.359977) | 541.659 ± 7.06549 (W 1.61148) | · | 🔵 faer-fork 1.93× faster than `lapack-mkl` |  | 115.368 ± 0.391838 (W 0.565175) | 123.552 ± 0.159816 (W 0.458641) | 189.856 ± 5.73775 (W 1.86866) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` | `!` between-start range over 5% | 88.9291 ± 0.13639 (W 0.166816) | 106.502 ± 0.485375 (W 0.547169) | 109.628 ± 0.291106 (W 0.185131) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 6.02507 ± 0.0213599 (W 0.00918854) | 6.05065 ± 0.0188946 (W 0.00419893) | 11.8129 ± 0.12957 (W 0.0280418) | · | 🔵 faer-fork 1.96× faster than `lapack-mkl` |  | 4.17666 ± 0.0890403 (W 0.11711) | 4.39643 ± 0.015804 (W 0.031087) | 7.16479 ± 0.0403527 (W 0.0195454) | 🔵 faer-fork 1.05× faster than `faer-upstream` (marginal: spread 0.80 of the difference) | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 3.87694 ± 0.00982848 (W 0.0177686) | 4.70339 ± 0.008531 (W 0.027784) | 6.14944 ± 0.0901765 (W 0.0255494) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.142746 ± 0.000464695 (W 0.0013047) | 0.142133 ± 0.000230266 (W 0.00218444) | 0.148669 ± 0.000230743 (W 0.00131796) | · | · |  | 0.143055 ± 0.000252373 (W 0.00128009) | 0.141412 ± 0.000467425 (W 0.00137584) | 0.153837 ± 0.000237521 (W 0.00142455) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.142406 ± 0.000170297 (W 0.00146735) | 0.141866 ± 0.000204404 (W 0.00143673) | 0.15465 ± 0.000367751 (W 0.00174035) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.653227 ± 0.000378762 (W 0.00194759) | 0.647908 ± 0.000694753 (W 0.00157425) | 0.802644 ± 0.00158018 (W 0.00356995) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.643454 ± 0.00232697 (W 0.00300207) | 0.635089 ± 0.00659587 (W 0.00261174) | 0.55566 ± 0.000763728 (W 0.00146868) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 0.646268 ± 0.00209265 (W 0.00380558) | 0.64416 ± 0.0034586 (W 0.00740897) | 0.527528 ± 0.00110979 (W 0.00171796) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.62017 ± 0.00286991 (W 0.00256003) | 1.61278 ± 0.0023711 (W 0.00421133) | 2.00719 ± 0.00245421 (W 0.0031412) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 1.54556 ± 0.00257403 (W 0.0050508) | 1.54574 ± 0.00580781 (W 0.0101059) | 1.13819 ± 0.00119024 (W 0.00368213) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 1.54169 ± 0.00330674 (W 0.00810305) | 1.58223 ± 0.00182583 (W 0.0139775) | 1.02391 ± 0.00431062 (W 0.001234) | · | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.28088 ± 0.0071915 (W 0.00351338) | 3.26475 ± 0.00573429 (W 0.00742455) | 4.36567 ± 0.000668869 (W 0.0089348) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 2.98576 ± 0.0172772 (W 0.0161209) | 2.95071 ± 0.024146 (W 0.0368396) | 2.00816 ± 0.00448277 (W 0.00525141) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 2.94812 ± 0.0265658 (W 0.0377497) | 2.99511 ± 0.018927 (W 0.0157885) | 1.66227 ± 0.00632189 (W 0.00466202) | · | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 17.3655 ± 0.0171799 (W 0.0182034) | 17.3107 ± 0.00992907 (W 0.0149032) | 26.2085 ± 0.0136146 (W 0.0418972) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 11.4112 ± 0.0253522 (W 0.0415578) | 11.3305 ± 0.0739761 (W 0.345997) | 10.0003 ± 0.00513812 (W 0.0132293) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 10.7643 ± 0.0159749 (W 0.0261652) | 11.0958 ± 0.0509767 (W 0.0477289) | 7.888 ± 0.0106994 (W 0.0138046) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 105.364 ± 0.024386 (W 0.121669) | 105.261 ± 0.158236 (W 0.0758378) | 170.078 ± 0.304412 (W 0.240991) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 46.353 ± 0.162267 (W 0.170366) | 46.131 ± 0.206383 (W 0.0977447) | 52.5318 ± 0.0352376 (W 0.0364787) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 39.0921 ± 0.156295 (W 0.223648) | 39.6586 ± 0.274777 (W 0.118464) | 36.6493 ± 0.0698803 (W 0.0442417) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028012 ± 0.000120554 (W 0.000132187) | 0.027953 ± 0.000109531 (W 0.000110346) | - | · | - | `*` one row has no measurement here | 0.027952 ± 2.51661e-05 (W 0.00122452) | 0.028073 ± 6.9282e-05 (W 0.000107922) | - | · | - | `*` one row has no measurement here | 0.027933 ± 0.000120503 (W 0.000107849) | 0.028093 ± 7.47685e-05 (W 0.000173535) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028043 ± 6.97878e-05 (W 4.02281e-05) | 0.028082 ± 0.000107193 (W 0.000107471) | - | · | - | `*` one row has no measurement here | 0.027942 ± 4.16333e-05 (W 8.67179e-05) | 0.028142 ± 4.57202e-05 (W 0.000167661) | - | · | - | `*` one row has no measurement here | 0.027902 ± 0.000135525 (W 0.000568108) | 0.028233 ± 0.000191808 (W 0.000300692) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.157784 ± 0.000520368 (W 0.00128296) | 0.157534 ± 0.000573992 (W 0.00196619) | - | · | - | `*` one row has no measurement here | 0.069119 ± 0.00124653 (W 0.00201469) | 0.065252 ± 0.000375256 (W 0.00169472) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here | 0.051145 ± 0.000541532 (W 0.0018208) | 0.070841 ± 0.000860181 (W 0.00244307) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.158163 ± 0.000450169 (W 0.00154085) | 0.157904 ± 0.000221207 (W 0.00156812) | - | · | - | `*` one row has no measurement here | 0.071293 ± 0.000505206 (W 0.00474191) | 0.065501 ± 0.000616173 (W 0.00141967) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here | 0.050474 ± 0.000922184 (W 0.00244855) | 0.071153 ± 0.000245278 (W 0.00167005) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.461824 ± 0.00073885 (W 0.00119526) | 0.462832 ± 0.00287201 (W 0.000928106) | - | · | - | `*` one row has no measurement here | 0.164134 ± 0.000577908 (W 0.0036222) | 0.152592 ± 0.00243633 (W 0.00234349) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.100908 ± 0.00371825 (W 0.00358496) | 0.159166 ± 0.00177871 (W 0.00155162) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.465891 ± 0.000710151 (W 0.000960466) | 0.462134 ± 0.00276427 (W 0.000529068) | - | · | - | `*` one row has no measurement here | 0.164116 ± 0.00077939 (W 0.00241334) | 0.152233 ± 0.000793637 (W 0.00179338) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.102602 ± 0.000628816 (W 0.00557145) | 0.160558 ± 0.000679905 (W 0.00213896) | - | 🔵 faer-fork 1.56× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.0383 ± 0.00524321 (W 0.0020054) | 1.04055 ± 0.00203813 (W 0.00115021) | - | · | - | `*` one row has no measurement here | 0.294498 ± 0.00304479 (W 0.00317348) | 0.288228 ± 0.00166221 (W 0.00209705) | - | · | - | `*` one row has no measurement here | 0.196537 ± 0.00241119 (W 0.00259595) | 0.277908 ± 0.000273716 (W 0.00168031) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.03945 ± 0.000996308 (W 0.00169404) | 1.03586 ± 0.0049216 (W 0.00119482) | - | · | - | `*` one row has no measurement here | 0.29943 ± 0.00348612 (W 0.00307305) | 0.288206 ± 0.00163594 (W 0.00101698) | - | · | - | `*` one row has no measurement here | 0.196276 ± 0.00207923 (W 0.000945708) | 0.27973 ± 0.00134957 (W 0.00222873) | - | 🔵 faer-fork 1.43× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.40004 ± 0.0103424 (W 0.00956766) | 7.40722 ± 0.0222437 (W 0.0195049) | - | · | - | `*` one row has no measurement here | 1.92946 ± 0.00695308 (W 0.00809779) | 1.92998 ± 0.00991504 (W 0.00518922) | - | · | - | `*` one row has no measurement here | 1.02055 ± 0.00286218 (W 0.00294113) | 1.29146 ± 0.0118375 (W 0.00814839) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.43928 ± 0.0120172 (W 0.0101985) | 7.44137 ± 0.0273986 (W 0.0125913) | - | · | - | `*` one row has no measurement here | 1.92726 ± 0.0187021 (W 0.00795162) | 1.922 ± 0.0154701 (W 0.00380721) | - | · | - | `*` one row has no measurement here | 1.01986 ± 0.00188341 (W 0.00470792) | 1.2837 ± 0.00691548 (W 0.0631035) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.8177 ± 0.103799 (W 0.111878) | 56.9748 ± 0.0752537 (W 0.122562) | - | · | - | `*` one row has no measurement here | 14.7887 ± 0.0309714 (W 0.0297357) | 14.7602 ± 0.00621332 (W 0.0215039) | - | · | - | `*` one row has no measurement here | 8.22904 ± 0.0900066 (W 0.0335154) | 8.85627 ± 0.0973967 (W 0.179552) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.8297 ± 0.0914875 (W 0.0684305) | 56.8112 ± 0.155322 (W 0.0325997) | - | · | - | `*` one row has no measurement here | 14.7875 ± 0.0321025 (W 0.0296173) | 14.7797 ± 0.028985 (W 0.0313802) | - | · | - | `*` one row has no measurement here | 8.25999 ± 0.0626517 (W 0.0206199) | 8.86775 ± 0.0580078 (W 0.621828) | - | `?` not evidence vs `faer-upstream`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.23847 ± 0.0199667 (W 0.00314024) | 2.24019 ± 0.0149703 (W 0.00217442) | - | · | - | `*` one row has no measurement here | 0.639652 ± 0.0209127 (W 0.00310904) | 0.625105 ± 0.0260065 (W 0.00188356) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.415464 ± 0.0015857 (W 0.00749943) | 0.442094 ± 0.00308062 (W 0.00398743) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.26772 ± 0.000738361 (W 0.00317774) | 2.26993 ± 0.00483481 (W 0.00251553) | - | · | - | `*` one row has no measurement here | 0.658988 ± 0.00466038 (W 0.0116887) | 0.649771 ± 0.0178445 (W 0.00230342) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.4134 ± 0.00218777 (W 0.00440957) | 0.445641 ± 0.00751445 (W 0.00424156) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.883 ± 0.24124 (W 0.371562) | 138.817 ± 0.154135 (W 0.376961) | - | · | - | `*` one row has no measurement here | 39.4758 ± 0.128346 (W 0.044096) | 39.6019 ± 0.275382 (W 0.102712) | - | · | - | `*` one row has no measurement here | 22.2869 ± 0.274435 (W 0.284267) | 21.2507 ± 0.0316428 (W 0.249431) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 138.861 ± 0.0960408 (W 0.400955) | 138.866 ± 0.0960716 (W 0.419948) | - | · | - | `*` one row has no measurement here | 39.3218 ± 0.0905386 (W 0.0676592) | 39.7372 ± 0.167599 (W 0.0644396) | - | · | - | `*` one row has no measurement here | 22.513 ± 0.204839 (W 0.37905) | 21.6335 ± 0.0820817 (W 4.06849) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-small: Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`, `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

linalg-mid: Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`, `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `60a1c92ed4d81d21822b19a00c9b2e2e860c372f`
- toolkit commit: `c04ea318cf7f002a751d58212fe31fc79d915665`
- measured binary SHA-256: `9d14689ab8ea005412a100a46a6bd7b0301062ca0d4bd04b7880f38eb8b79ec6`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --threads 1,4,8 --dtypes f64,c64 --reps 5 --aa 3 --prime-ms 250 --label final-full-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels/20261018T022054Z-final-full-mkl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 1T -> `4`, 4T -> `4-7`, 8T -> `4-11`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
