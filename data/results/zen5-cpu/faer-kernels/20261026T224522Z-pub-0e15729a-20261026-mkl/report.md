# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-27T00:52:10.246619Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.79%, worst 1650.44% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 310 of 3684 engine cells exceed 5% and carry `!`; median within-process relative SD 0.37%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002364 ± 1.09697e-05 (W 1.76437e-05) | 0.002315 ± 1.18462e-05 (W 3.52037e-05) | 0.004508 ± 4e-05 (W 2.98714e-05) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002355 ± 5.7735e-06 (W 2.80589e-05) | 0.003867 ± 2.08167e-05 (W 0.000174359) | 0.004999 ± 0.00027521 (W 0.000100252) | 🔵 faer-fork 1.64× faster than `faer-upstream` | 🔵 faer-fork 2.12× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002394 ± 2.28108e-05 (W 1.60717e-05) | 0.004138 ± 3.78594e-05 (W 0.00017759) | 0.004649 ± 0.000105357 (W 0.000168221) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔵 faer-fork 1.94× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017153 ± 0.000153844 (W 2.55793e-05) | 0.017082 ± 3.10966e-05 (W 2.3881e-05) | 0.024466 ± 9.92321e-05 (W 2.12132e-05) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012293 ± 0.000351188 (W 0.000300683) | 0.019436 ± 0.000969277 (W 0.00144243) | 0.014317 ± 0.000302144 (W 0.00104348) | 🔵 faer-fork 1.58× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011091 ± 0.000157513 (W 0.000279876) | 0.01071 ± 0.000235867 (W 0.000163544) | 0.009778 ± 0.000461325 (W 0.000197118) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056694 ± 4.81906e-05 (W 0.000211041) | 0.056714 ± 3.92726e-05 (W 7.09739e-05) | 0.062737 ± 6.01027e-05 (W 7.00093e-05) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.024155 ± 0.00054063 (W 0.000624681) | 0.063619 ± 0.001447 (W 0.0114029) | 0.022331 ± 0.000120625 (W 0.000168786) | 🔵 faer-fork 2.63× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 0.02149 ± 0.000210713 (W 0.000117903) | 0.021601 ± 0.00022814 (W 0.00028972) | 0.014597 ± 0.000300222 (W 0.000279983) | · | 🔴 faer-fork 1.47× slower than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.13404 ± 0.000452083 (W 0.00124222) | 0.133607 ± 0.000126645 (W 0.00103922) | 0.166783 ± 0.000944242 (W 0.00097156) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.046185 ± 0.000264527 (W 0.000322787) | 0.076203 ± 0.00712681 (W 0.0151168) | 0.056314 ± 0.000626846 (W 0.00023599) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.034425 ± 0.000271504 (W 0.00111064) | 0.113873 ± 0.0027389 (W 0.020005) | 0.031889 ± 0.000404166 (W 0.00011887) | 🔵 faer-fork 3.31× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.450871 ± 0.00183043 (W 0.0014647) | 0.453 ± 0.00192129 (W 0.00194949) | 0.480852 ± 0.00386782 (W 0.00166025) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.121969 ± 0.00101606 (W 0.00160533) | 0.163206 ± 0.00175136 (W 0.00227427) | 0.134512 ± 0.00139206 (W 0.000296272) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.087793 ± 0.000430558 (W 0.00106262) | 0.192639 ± 0.0349469 (W 0.0251792) | 0.074949 ± 0.00100874 (W 0.00123451) | 🔵 faer-fork 2.19× faster than `faer-upstream` (marginal: spread 0.64 of the difference) | 🔴 faer-fork 1.17× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07003 ± 0.00187095 (W 0.00183323) | 1.06893 ± 0.00388902 (W 0.000802447) | 1.19547 ± 0.00534186 (W 0.0017426) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.290926 ± 0.00121405 (W 0.00164018) | 0.310103 ± 0.00210996 (W 0.0101288) | 0.342423 ± 0.0025671 (W 0.00182225) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.166722 ± 0.000718165 (W 0.00168704) | 0.236227 ± 0.0223741 (W 0.0170258) | 0.178955 ± 0.000179008 (W 0.00169342) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 3.61292 ± 0.00566532 (W 0.00345292) | 3.60564 ± 0.00343182 (W 0.00321217) | 3.71701 ± 0.00859851 (W 0.00232436) | · | · |  | 0.91407 ± 0.00223464 (W 0.00221909) | 0.915095 ± 0.000669365 (W 0.00249976) | 1.00267 ± 0.00367258 (W 0.00155575) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.479033 ± 0.000929405 (W 0.002795) | 0.562551 ± 0.000723004 (W 0.00497948) | 0.514524 ± 0.000834897 (W 0.00231228) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.57803 ± 0.0238907 (W 0.00970245) | 8.59933 ± 0.00642557 (W 0.0179956) | 9.85388 ± 0.102347 (W 0.00599694) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 2.20854 ± 0.00617653 (W 0.00449336) | 2.20765 ± 0.00677874 (W 0.00322373) | 2.91014 ± 0.114088 (W 0.00717856) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` | `!` between-start range over 5% | 1.13857 ± 0.00355074 (W 0.00338207) | 1.17933 ± 0.00208487 (W 0.00726989) | 1.52143 ± 0.0189123 (W 0.00411116) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.319 ± 0.0527639 (W 0.00825102) | 29.2913 ± 0.0202199 (W 0.033094) | 30.133 ± 0.333147 (W 0.0252973) | · | · |  | 7.52209 ± 0.0133099 (W 0.00809543) | 7.52519 ± 0.0156098 (W 0.00701094) | 8.49114 ± 0.0218318 (W 0.0133843) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.90891 ± 0.00754474 (W 0.00479412) | 3.89214 ± 0.016771 (W 0.0178945) | 4.64872 ± 0.0122008 (W 0.0186997) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.26565 ± 0.0172217 (W 0.00431874) | 1.26744 ± 0.0129546 (W 0.00293123) | 1.6437 ± 0.0949347 (W 0.00548865) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 0.42889 ± 0.00139114 (W 0.00411587) | 0.42681 ± 0.000824677 (W 0.0050124) | 0.406598 ± 0.0143923 (W 0.00418138) | · | · | `!` between-start range over 5% | 0.429832 ± 0.00311753 (W 0.00384697) | 0.430022 ± 0.00493464 (W 0.00405453) | 0.268547 ± 0.0128938 (W 0.00215334) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 1.07942 ± 0.0217122 (W 0.00708078) | 1.07666 ± 0.00666019 (W 0.00219734) | 1.51575 ± 0.0334864 (W 0.00958128) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.312964 ± 0.00321677 (W 0.00232299) | 0.312984 ± 0.00393568 (W 0.00232684) | 0.429364 ± 0.00285043 (W 0.00226089) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 0.18784 ± 0.0347648 (W 0.00228363) | 0.174978 ± 0.00901323 (W 0.00429255) | 0.288955 ± 0.00125432 (W 0.00177264) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 1.08793 ± 0.00489638 (W 0.000915998) | 1.08671 ± 0.00648646 (W 0.000911724) | 1.54948 ± 0.0195556 (W 0.00355461) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 0.279905 ± 0.969917 (W 0.00215946) | 0.302079 ± 0.000333695 (W 0.00337498) | 0.390553 ± 0.00210066 (W 0.00206479) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.143318 ± 0.000501382 (W 0.00122378) | 0.200554 ± 0.00127466 (W 0.00986459) | 0.198187 ± 0.000733559 (W 0.0017414) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.13369 ± 0.00666273 (W 0.0028515) | 1.12346 ± 0.00880204 (W 0.00254608) | 1.23675 ± 0.00742029 (W 0.00280016) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.297972 ± 0.00102656 (W 0.00202305) | 0.297131 ± 0.00146309 (W 0.00236674) | 0.330517 ± 0.00159037 (W 0.00111031) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.157045 ± 0.000485225 (W 0.00123244) | 0.157363 ± 0.000592842 (W 0.00153473) | 0.170949 ± 0.00215882 (W 0.00187527) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002344 ± 4.3589e-05 (W 1.68315e-05) | 0.002315 ± 1.70392e-05 (W 8.56154e-06) | 0.004518 ± 1.52753e-05 (W 1.35388e-05) | · | 🔵 faer-fork 1.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002384 ± 5.7735e-06 (W 2.29412e-05) | 0.003947 ± 0.000204476 (W 0.000198167) | 0.005209 ± 0.000246133 (W 0.00012786) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 2.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002384 ± 1.1547e-05 (W 1.37186e-05) | 0.004118 ± 7.10422e-05 (W 0.000192302) | 0.004839 ± 0.000160388 (W 0.000193988) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔵 faer-fork 2.03× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017172 ± 0.000144212 (W 2.97372e-05) | 0.017102 ± 8.05005e-05 (W 1.81659e-05) | 0.024436 ± 5.55608e-05 (W 2.73185e-05) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012083 ± 0.000198973 (W 0.00028371) | 0.019446 ± 0.000565863 (W 0.00177009) | 0.014167 ± 0.00020652 (W 0.000119627) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.01085 ± 9.29534e-05 (W 0.000251479) | 0.01077 ± 0.000349463 (W 0.00025635) | 0.009507 ± 0.000640093 (W 0.000252997) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056705 ± 2.04206e-05 (W 9.17785e-05) | 0.056695 ± 4.69184e-05 (W 8.57041e-05) | 0.062716 ± 6.13297e-05 (W 7.74803e-05) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.023815 ± 7.35323e-05 (W 0.000244961) | 0.064429 ± 0.00106562 (W 0.0010642) | 0.022232 ± 0.000136847 (W 0.000133125) | 🔵 faer-fork 2.71× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.02155 ± 4.46132e-05 (W 0.000214022) | 0.02128 ± 5e-05 (W 0.000247702) | 0.015018 ± 0.00010504 (W 0.000347733) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133591 ± 0.000898282 (W 0.00123265) | 0.1336 ± 0.000122361 (W 0.00123294) | 0.167743 ± 0.000765896 (W 0.00247318) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.045986 ± 7.97517e-05 (W 0.000360195) | 0.070551 ± 0.00629369 (W 0.0122904) | 0.055944 ± 0.000442473 (W 0.000851271) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.034384 ± 0.000950482 (W 0.00118963) | 0.111847 ± 0.00209808 (W 0.0234357) | 0.031869 ± 0.000183849 (W 0.000221568) | 🔵 faer-fork 3.25× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` (marginal: spread 0.68 of the difference) |  |
| `gemm/192x192x192/b1` | 0.451157 ± 0.00201459 (W 0.00164497) | 0.452279 ± 0.000840967 (W 0.00164958) | 0.482165 ± 0.00275087 (W 0.00357877) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.122129 ± 0.00111026 (W 0.00214542) | 0.161829 ± 0.0013265 (W 0.00466465) | 0.134531 ± 0.000497922 (W 0.000334453) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.087994 ± 0.000792101 (W 0.00226077) | 0.199133 ± 0.00483973 (W 0.0132652) | 0.074467 ± 0.000185712 (W 0.000179182) | 🔵 faer-fork 2.26× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.07314 ± 0.00452379 (W 0.00117921) | 1.07414 ± 0.00220064 (W 0.000560218) | 1.20181 ± 0.00461823 (W 0.0014386) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.29176 ± 0.000612234 (W 0.001737) | 0.308766 ± 0.00884637 (W 0.00879652) | 0.342729 ± 0.00242994 (W 0.00161588) | 🔵 faer-fork 1.06× faster than `faer-upstream` (marginal: spread 0.93 of the difference) | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5% | 0.166711 ± 0.000475974 (W 0.00201464) | 0.2485 ± 0.0263047 (W 0.0325472) | 0.182147 ± 0.00253771 (W 0.00156127) | 🔵 faer-fork 1.49× faster than `faer-upstream` (marginal: spread 0.61 of the difference) | 🔵 faer-fork 1.09× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 3.61187 ± 0.0103689 (W 0.00196744) | 3.61027 ± 0.00221322 (W 0.00207243) | 3.72324 ± 0.00546823 (W 0.00197913) | · | · |  | 0.913993 ± 0.000213687 (W 0.00354756) | 0.913869 ± 0.00199544 (W 0.00232848) | 1.0012 ± 0.00602828 (W 0.00378243) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.478475 ± 0.00164469 (W 0.00223914) | 0.56221 ± 0.00270096 (W 0.00500842) | 0.516896 ± 0.00264332 (W 0.00208563) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.60597 ± 0.0332853 (W 0.00800457) | 8.58666 ± 0.0141278 (W 0.00950276) | 9.75502 ± 0.147844 (W 0.00872644) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 2.21353 ± 0.00496493 (W 0.00398598) | 2.20727 ± 0.00513427 (W 0.00286196) | 2.84206 ± 0.098393 (W 0.00752791) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% | 1.13998 ± 0.00285673 (W 0.00310859) | 1.18144 ± 0.0084497 (W 0.0111699) | 1.52607 ± 0.0198774 (W 0.00382271) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.4114 ± 0.091725 (W 0.0316669) | 29.4002 ± 0.0589253 (W 0.0209009) | 30.0731 ± 0.367792 (W 0.0142513) | · | · |  | 7.51524 ± 0.0274729 (W 0.00970621) | 7.50175 ± 0.026733 (W 0.00580299) | 8.46288 ± 0.05163 (W 0.0203068) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.90952 ± 0.00739984 (W 0.00943153) | 3.90097 ± 0.0122703 (W 0.00816203) | 4.66718 ± 0.012576 (W 0.00809801) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.01442 ± 0.0217758 (W 0.00235081) | 1.01466 ± 0.0214075 (W 0.00144233) | 2.6712 ± 0.0239621 (W 0.00778571) | · | 🔵 faer-fork 2.63× faster than `lapack-mkl` |  | 0.33251 ± 0.00278733 (W 0.00362016) | 0.704334 ± 0.00845519 (W 0.00510305) | 0.641592 ± 0.00541014 (W 0.00348585) | 🔵 faer-fork 2.12× faster than `faer-upstream` | 🔵 faer-fork 1.93× faster than `lapack-mkl` |  | 0.209137 ± 0.00242705 (W 0.00448468) | 1.13167 ± 0.0223257 (W 0.0179693) | 0.351221 ± 0.00295818 (W 0.00270354) | 🔵 faer-fork 5.41× faster than `faer-upstream` | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.1131 ± 0.0160801 (W 0.00279468) | 1.10418 ± 0.000447689 (W 0.00111397) | 1.43277 ± 0.0535733 (W 0.0210869) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` | `!` between-start range over 5% | 0.300312 ± 0.000619949 (W 0.00227297) | 0.296643 ± 0.00379201 (W 0.00195252) | 0.433213 ± 0.00421217 (W 0.002607) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.179947 ± 0.00362571 (W 0.00188556) | 0.178625 ± 0.00277668 (W 0.00434285) | 0.29357 ± 0.00179363 (W 0.00163166) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.1235 ± 0.0161871 (W 0.00276085) | 1.12287 ± 0.0079407 (W 0.00222971) | 1.23222 ± 0.00727636 (W 0.00332721) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.298833 ± 0.00115441 (W 0.00213419) | 0.29712 ± 0.00126039 (W 0.00195313) | 0.328886 ± 0.00129384 (W 0.00205367) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.156874 ± 0.000125176 (W 0.00165272) | 0.157051 ± 0.00119307 (W 0.0010795) | 0.173714 ± 0.00177331 (W 0.00226596) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.09103 ± 0.00270708 (W 0.00111572) | 1.08866 ± 0.00261262 (W 0.000789795) | 1.56398 ± 0.00960836 (W 0.00364022) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.279613 ± 0.00074425 (W 0.00186075) | 0.303322 ± 0.00240485 (W 0.00279393) | 0.388831 ± 0.00284692 (W 0.00143833) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 0.143138 ± 0.000790262 (W 0.000489093) | 0.200702 ± 0.00675095 (W 0.00750068) | 0.199229 ± 0.000854441 (W 0.00169933) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008867 ± 6.245e-05 (W 2.04939e-05) | 0.008787 ± 4.0129e-05 (W 1.59781e-05) | 0.011031 ± 3.66106e-05 (W 0.000139765) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008927 ± 5.7735e-05 (W 2.30716e-05) | 0.008846 ± 2.6839e-05 (W 2.07364e-05) | 0.013906 ± 7.68136e-05 (W 0.000152909) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008847 ± 5.7735e-07 (W 2.5501e-05) | 0.008786 ± 2.09841e-05 (W 1.81989e-05) | 0.016009 ± 0.000186515 (W 0.000794374) | · | 🔵 faer-fork 1.81× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067706 ± 0.000249092 (W 0.000127161) | 0.067624 ± 0.000169606 (W 0.00130339) | 0.081873 ± 0.000322768 (W 0.0015168) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.029725 ± 0.000195679 (W 0.000212801) | 0.039454 ± 0.00104819 (W 0.00126512) | 0.035456 ± 0.000409538 (W 0.00119393) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` | `!` between-start range over 5% | 0.027862 ± 0.000111132 (W 9.52066e-05) | 0.027832 ± 6.28517e-05 (W 0.000314956) | 0.015689 ± 6.37207e-05 (W 9.22567e-05) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.226585 ± 0.000916188 (W 0.00134188) | 0.226616 ± 0.000388811 (W 0.00131984) | 0.270498 ± 0.00196313 (W 0.00415366) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.078946 ± 0.000447786 (W 0.000318698) | 0.095937 ± 0.00150527 (W 0.00220298) | 0.098704 ± 0.000105652 (W 0.00136193) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.040625 ± 0.000182933 (W 0.00158035) | 0.040887 ± 7.34938e-05 (W 0.000320243) | 0.04244 ± 0.000206495 (W 0.000841154) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.537643 ± 0.00141563 (W 0.001982) | 0.537852 ± 0.00152799 (W 0.00160301) | 0.650612 ± 0.00103666 (W 0.00586228) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.154937 ± 0.000520012 (W 0.0015829) | 0.170145 ± 0.000284364 (W 0.00169522) | 0.234707 ± 0.00242093 (W 0.00305691) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.103573 ± 0.000149547 (W 0.000701711) | 0.137436 ± 0.00976086 (W 0.0108315) | 0.095149 ± 0.000489028 (W 0.00101832) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 1.81376 ± 0.00355901 (W 0.00160235) | 1.8126 ± 0.00254156 (W 0.00178455) | 2.15639 ± 0.00398792 (W 0.00976462) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.45942 ± 0.00195133 (W 0.00232666) | 0.457222 ± 0.000732664 (W 0.00197094) | 0.744916 ± 0.00475005 (W 0.00259588) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.23744 ± 0.00189217 (W 0.00219743) | 0.278379 ± 0.00129382 (W 0.0023288) | 0.299053 ± 0.00221324 (W 0.00202205) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 4.28437 ± 0.00244313 (W 0.00255863) | 4.27967 ± 0.00505768 (W 0.00194625) | 5.07505 ± 0.0418781 (W 0.0152822) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 1.11074 ± 0.000570983 (W 0.00178571) | 1.10732 ± 0.000996816 (W 0.00124845) | 1.78263 ± 0.0170928 (W 0.00676187) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 0.582246 ± 0.00144689 (W 0.00230364) | 0.608875 ± 0.000777146 (W 0.00182761) | 0.705486 ± 0.0154384 (W 0.00284113) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.4434 ± 0.010877 (W 0.00717468) | 14.4352 ± 0.00757171 (W 0.00657968) | 17.1633 ± 0.0295583 (W 0.046079) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.63065 ± 0.0070261 (W 0.00594632) | 3.62329 ± 0.00258005 (W 0.00172555) | 5.7746 ± 0.00748979 (W 0.008847) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 1.8372 ± 0.00275605 (W 0.00396272) | 1.83061 ± 0.00226858 (W 0.00488626) | 2.28895 ± 0.00109094 (W 0.0073174) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.3134 ± 0.0444008 (W 0.0239919) | 34.3087 ± 0.0273541 (W 0.0211377) | 40.7712 ± 0.0132964 (W 0.047145) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.65848 ± 0.00937024 (W 0.00832146) | 8.6389 ± 0.00676517 (W 0.00441305) | 13.7633 ± 0.0225651 (W 0.0281482) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 4.45306 ± 0.00549459 (W 0.0118947) | 4.44215 ± 0.0030151 (W 0.00337244) | 5.5615 ± 0.0148498 (W 0.0237046) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.208 ± 0.242181 (W 0.0418103) | 116.412 ± 0.198844 (W 0.0620062) | 137.105 ± 0.78823 (W 0.0803287) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 29.4186 ± 0.0567262 (W 0.0200153) | 29.3735 ± 0.0337714 (W 0.0126985) | 46.5538 ± 0.197241 (W 0.052066) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 14.9683 ± 0.0260293 (W 0.0128175) | 14.9665 ± 0.00576274 (W 0.0252634) | 18.8822 ± 0.249341 (W 0.18863) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.1399 ± 0.00200915 (W 0.00254469) | 4.14961 ± 0.00660548 (W 0.00707914) | 5.67371 ± 0.0114929 (W 0.00943798) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 1.66726 ± 0.0082967 (W 0.00446706) | 1.65778 ± 0.00342018 (W 0.00212023) | 1.95426 ± 0.0256068 (W 0.0060593) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 0.896912 ± 0.0131643 (W 0.0147533) | 0.90184 ± 0.0103207 (W 0.00599391) | 0.927387 ± 0.0172858 (W 0.00390309) | · | · |  |
| `gemm/4096x16x240/b1` | 4.39547 ± 0.058777 (W 0.00697453) | 4.40142 ± 0.0109758 (W 0.0113497) | 5.63801 ± 0.371118 (W 0.0173119) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% | 1.15911 ± 0.00306479 (W 0.00355872) | 1.15424 ± 0.0068525 (W 0.00621469) | 1.99628 ± 0.0912852 (W 0.0103465) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` | `!` between-start range over 5% | 0.595345 ± 0.00691002 (W 0.00263761) | 0.591337 ± 0.00804113 (W 0.00414724) | 1.33066 ± 0.199484 (W 0.00493745) | · | 🔵 faer-fork 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 4.40274 ± 0.0256708 (W 0.00581572) | 4.40034 ± 0.0284019 (W 0.00486886) | 5.23575 ± 0.0204291 (W 0.00782318) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.12787 ± 0.00657881 (W 0.00250909) | 1.13113 ± 0.00347822 (W 0.00346339) | 2.05991 ± 0.0147015 (W 0.0045811) | · | 🔵 faer-fork 1.83× faster than `lapack-mkl` |  | 0.573199 ± 0.00322946 (W 0.0029148) | 0.602809 ± 0.0123431 (W 0.0183848) | 0.758235 ± 0.00312741 (W 0.00122517) | 🔵 faer-fork 1.05× faster than `faer-upstream` (marginal: spread 0.83 of the difference) | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.43432 ± 0.0103665 (W 0.00435405) | 4.43164 ± 0.00920786 (W 0.00624538) | 5.77442 ± 0.0165362 (W 0.0101159) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 1.17219 ± 0.0185946 (W 0.00618664) | 1.15267 ± 0.0207238 (W 0.00266619) | 2.05049 ± 0.0329055 (W 0.014227) | · | 🔵 faer-fork 1.75× faster than `lapack-mkl` |  | 0.578421 ± 0.00221725 (W 0.00348714) | 0.578151 ± 0.00247607 (W 0.00298562) | 1.14256 ± 0.0587792 (W 0.0677166) | · | 🔵 faer-fork 1.98× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008887 ± 0.000101129 (W 1.34164e-05) | 0.008777 ± 3.4356e-05 (W 1.98796e-05) | 0.01116 ± 1.12694e-05 (W 0.000124729) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008897 ± 5.03322e-05 (W 2.30933e-05) | 0.008856 ± 2.85832e-05 (W 4.27785e-05) | 0.013776 ± 0.00020459 (W 0.000144081) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008827 ± 2.25167e-05 (W 1.92354e-05) | 0.008776 ± 2.46374e-05 (W 2.80393e-05) | 0.01625 ± 0.00040309 (W 0.00139222) | · | 🔵 faer-fork 1.84× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067717 ± 7.70865e-05 (W 4.6886e-05) | 0.067645 ± 0.000205875 (W 4.89306e-05) | 0.082744 ± 0.000578302 (W 0.00128077) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.029825 ± 9.06661e-05 (W 0.000152706) | 0.039403 ± 0.00157437 (W 0.00149735) | 0.035766 ± 0.000331733 (W 0.000329146) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` | `!` between-start range over 5% | 0.027992 ± 0.000119304 (W 0.000188823) | 0.027962 ± 4.45758e-05 (W 0.000179974) | 0.01581 ± 0.000218518 (W 0.000174534) | · | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.226766 ± 0.000339303 (W 0.00152543) | 0.226786 ± 0.000447129 (W 0.00124723) | 0.270237 ± 0.00371002 (W 0.00174821) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.078807 ± 0.000598386 (W 0.000354723) | 0.096501 ± 0.00110534 (W 0.00382149) | 0.098716 ± 0.00103021 (W 0.00142682) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.040755 ± 4.03361e-05 (W 0.000180456) | 0.040945 ± 0.000152808 (W 0.000151143) | 0.042529 ± 5.9e-05 (W 0.000238399) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.539847 ± 0.000765445 (W 0.00186394) | 0.539552 ± 0.00153643 (W 0.0020662) | 0.650763 ± 0.00314108 (W 0.00405259) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.154776 ± 0.000214517 (W 0.00106544) | 0.170147 ± 0.000420111 (W 0.00743587) | 0.232957 ± 0.000975427 (W 0.00282617) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.104096 ± 0.000401664 (W 0.000965756) | 0.120826 ± 0.000757138 (W 0.0117617) | 0.094135 ± 0.000700796 (W 0.00114189) | 🔵 faer-fork 1.16× faster than `faer-upstream` (marginal: spread 0.70 of the difference) | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 1.80875 ± 0.00247901 (W 0.00128448) | 1.8089 ± 0.000332315 (W 0.00114026) | 2.15595 ± 0.00672853 (W 0.0110537) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.457676 ± 0.00183485 (W 0.00220085) | 0.458117 ± 0.000738824 (W 0.00110293) | 0.74124 ± 0.000220214 (W 0.00438913) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.236994 ± 0.000570852 (W 0.00201133) | 0.276926 ± 0.000799206 (W 0.00170263) | 0.296353 ± 0.00133436 (W 0.00208716) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 4.28051 ± 0.00559744 (W 0.00428667) | 4.28046 ± 0.00585754 (W 0.00335435) | 5.13998 ± 0.0441349 (W 0.0158337) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 1.11246 ± 0.00208486 (W 0.00217995) | 1.10926 ± 0.000657473 (W 0.00130732) | 1.81666 ± 0.0234324 (W 0.00305728) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  | 0.581851 ± 0.000710678 (W 0.00227169) | 0.6081 ± 0.00176142 (W 0.00175522) | 0.692952 ± 0.00261353 (W 0.00434339) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.4412 ± 0.00921534 (W 0.0115235) | 14.4281 ± 0.00550676 (W 0.00405745) | 17.1632 ± 0.0539923 (W 0.0276634) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.62437 ± 0.00371055 (W 0.00236604) | 3.62397 ± 0.00552218 (W 0.00544855) | 5.77623 ± 0.0143358 (W 0.01128) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 1.83515 ± 0.00496272 (W 0.00493177) | 1.83067 ± 0.00543265 (W 0.00490481) | 2.28866 ± 0.0145414 (W 0.00514349) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.2736 ± 0.0724417 (W 0.0223103) | 34.2786 ± 0.0184636 (W 0.0139966) | 41.0007 ± 0.243842 (W 0.0560247) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 8.64358 ± 0.00998092 (W 0.00740073) | 8.64568 ± 0.00975445 (W 0.00833854) | 13.8535 ± 0.0593923 (W 0.0120166) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 4.45414 ± 0.011036 (W 0.0105055) | 4.44583 ± 0.00669903 (W 0.00759848) | 5.52727 ± 0.0161135 (W 0.0191641) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.091 ± 0.268411 (W 0.035965) | 116.523 ± 0.144978 (W 0.049691) | 137.407 ± 0.562295 (W 0.431253) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 29.4349 ± 0.0598019 (W 0.0177834) | 29.3514 ± 0.00897393 (W 0.0145924) | 46.194 ± 0.261533 (W 0.0451352) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 14.9603 ± 0.0132331 (W 0.00954609) | 14.9592 ± 0.0210103 (W 0.0193649) | 18.8947 ± 0.166472 (W 0.134498) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.07558 ± 0.00973398 (W 0.00595243) | 4.06888 ± 0.00913024 (W 0.00895324) | 5.72088 ± 0.0638545 (W 0.0108509) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 1.18342 ± 0.00613884 (W 0.00181996) | 1.95052 ± 0.0109606 (W 0.00763928) | 13.3819 ± 5.09991 (W 0.148594) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 11.31× faster than `lapack-mkl` (marginal: spread 0.78 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.663533 ± 0.00179272 (W 0.00711577) | 2.57562 ± 0.012408 (W 0.016917) | 10.1364 ± 3.22824 (W 0.0141666) | 🔵 faer-fork 3.88× faster than `faer-upstream` | 🔵 faer-fork 15.28× faster than `lapack-mkl` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 4.41188 ± 0.0225105 (W 0.0132812) | 4.42063 ± 0.0265344 (W 0.00415534) | 5.39952 ± 0.514167 (W 0.0245237) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 1.16921 ± 0.00832344 (W 0.00555345) | 1.15516 ± 0.00542609 (W 0.00264309) | 2.34201 ± 0.152896 (W 0.119526) | · | 🔵 faer-fork 2.00× faster than `lapack-mkl` | `!` between-start range over 5% | 0.605023 ± 0.00725251 (W 0.00360529) | 0.601186 ± 0.00591156 (W 0.00158043) | 1.74852 ± 0.0746426 (W 0.0167934) | · | 🔵 faer-fork 2.89× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 4.42888 ± 0.0128494 (W 0.00392047) | 4.43045 ± 0.0106811 (W 0.00545992) | 5.60339 ± 0.0692905 (W 0.00942641) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 1.16952 ± 0.0179445 (W 0.00622553) | 1.16524 ± 0.0132732 (W 0.00463402) | 2.0473 ± 0.0264024 (W 0.0116) | · | 🔵 faer-fork 1.75× faster than `lapack-mkl` |  | 0.578419 ± 0.00285072 (W 0.00383945) | 0.577006 ± 0.00320506 (W 0.00422275) | 1.18733 ± 0.0336842 (W 0.0931318) | · | 🔵 faer-fork 2.05× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.3924 ± 0.00675577 (W 0.00753515) | 4.39341 ± 0.0108829 (W 0.00446751) | 5.23907 ± 0.00159363 (W 0.0111136) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.12411 ± 0.000352236 (W 0.00172959) | 1.12941 ± 0.00429305 (W 0.00292655) | 2.06732 ± 0.0114206 (W 0.00408737) | · | 🔵 faer-fork 1.84× faster than `lapack-mkl` |  | 0.572347 ± 0.00294329 (W 0.00308004) | 0.616639 ± 0.00901633 (W 0.0114379) | 0.761325 ± 0.0066184 (W 0.00333858) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008677 ± 5.97523e-05 (W 0.000210742) | 0.007284 ± 9.29157e-05 (W 5.50382e-05) | 0.012143 ± 0.000106397 (W 9.53688e-05) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008596 ± 0.000138023 (W 7.96869e-05) | 0.007233 ± 7.60723e-05 (W 6.65605e-05) | 0.012103 ± 3.00056e-05 (W 8.62862e-05) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008726 ± 4.00042e-05 (W 7.18491e-05) | 0.007133 ± 7.6922e-05 (W 6.03929e-05) | 0.012143 ± 4.04145e-05 (W 8.3056e-05) | 🔴 faer-fork 1.22× slower than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031179 ± 0.0001321 (W 0.000237942) | 0.026759 ± 0.000579972 (W 0.000187111) | 0.04265 ± 0.000217026 (W 0.000182893) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 0.031349 ± 0.000166694 (W 0.000173557) | 0.030948 ± 0.000315843 (W 0.0012463) | 0.042939 ± 0.000128376 (W 0.000128885) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 0.031229 ± 0.000405468 (W 0.000155956) | 0.031208 ± 0.000110259 (W 0.000365975) | 0.042589 ± 0.000136297 (W 0.000113434) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.076261 ± 0.00152724 (W 0.0022239) | 0.066253 ± 0.00228015 (W 0.000434485) | 0.109615 ± 0.000269307 (W 0.00213003) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` | `!` between-start range over 5% | 0.075811 ± 0.000218198 (W 0.00232426) | 0.072254 ± 0.000342774 (W 0.00309763) | 0.093314 ± 0.000570397 (W 0.00230913) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.075721 ± 0.000626776 (W 0.0028076) | 0.073646 ± 9.6286e-05 (W 0.00131602) | 0.090279 ± 0.000177993 (W 0.00163078) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.134432 ± 0.0189926 (W 0.000447699) | 0.138198 ± 0.017937 (W 0.00161071) | 0.169736 ± 0.0168786 (W 0.000901475) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.134541 ± 0.00106682 (W 0.0014979) | 0.152555 ± 0.00171702 (W 0.00499014) | 0.15028 ± 0.000454979 (W 0.00112635) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.134181 ± 0.000568014 (W 0.00149761) | 0.147165 ± 0.000456662 (W 0.00113976) | 0.148437 ± 0.000555829 (W 0.00118583) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 0.979377 ± 0.11897 (W 0.00448074) | 1.03695 ± 0.00437881 (W 0.00391138) | 0.966337 ± 0.134568 (W 0.00191474) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.615931 ± 0.0055952 (W 0.00276433) | 0.775029 ± 0.00674905 (W 0.0150692) | 0.37416 ± 0.115034 (W 0.00360922) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.65× slower than `lapack-mkl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.601772 ± 0.0013509 (W 0.00281599) | 0.798901 ± 0.0252477 (W 0.0222329) | 0.344924 ± 0.1611 (W 0.00280743) | 🔵 faer-fork 1.33× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 6.62202 ± 0.0183919 (W 0.0148004) | 7.19188 ± 0.0692372 (W 0.0129584) | 6.94027 ± 0.0213845 (W 0.0210413) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 3.17362 ± 0.0152488 (W 0.00941671) | 4.10769 ± 0.0194717 (W 0.111848) | 2.60132 ± 0.0238762 (W 0.00970373) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 2.94454 ± 0.0311708 (W 0.00616067) | 3.82253 ± 0.0377038 (W 0.0319441) | 2.35765 ± 0.0468931 (W 0.00642251) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.469806 ± 0.00250179 (W 0.00408686) | 0.471249 ± 0.00243581 (W 0.00525884) | 0.659119 ± 0.135838 (W 0.00310612) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.444717 ± 0.000969765 (W 0.00205719) | 0.433517 ± 0.00686866 (W 0.00638784) | 0.324394 ± 0.00198482 (W 0.00198119) | · | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 0.441103 ± 0.00385184 (W 0.00177855) | 0.42804 ± 0.00185845 (W 0.00356653) | 0.310099 ± 0.00123013 (W 0.00212584) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  |
| `lu/4096x256/b1` | 15.185 ± 0.249238 (W 0.0450419) | 18.9745 ± 0.0484215 (W 0.0392503) | 17.908 ± 2.56905 (W 0.055129) | 🔵 faer-fork 1.25× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 9.26995 ± 0.121059 (W 0.0774) | 12.6427 ± 0.0369417 (W 0.0184287) | 13.284 ± 2.07383 (W 0.0355684) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.26643 ± 0.116391 (W 0.0550044) | 11.7464 ± 0.0372945 (W 0.0165826) | 4.06667 ± 1.84861 (W 0.0223668) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔴 faer-fork 2.03× slower than `lapack-mkl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 15.8672 ± 0.165707 (W 0.0412475) | 17.9912 ± 0.142928 (W 0.0148221) | 75.7738 ± 1.24779 (W 1.59111) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 4.78× faster than `lapack-mkl` |  | 6.76761 ± 0.111063 (W 0.0531007) | 9.67292 ± 0.487478 (W 0.451919) | 9.90794 ± 0.0795246 (W 0.0497406) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5% | 5.25205 ± 0.0909459 (W 0.0205772) | 7.81664 ± 0.0680568 (W 0.133056) | 6.83725 ± 0.0920575 (W 0.0440675) | 🔵 faer-fork 1.49× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.400106 ± 0.00358469 (W 0.00278023) | 0.514429 ± 0.0155911 (W 0.00381666) | 0.919545 ± 0.133817 (W 0.00284775) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.207677 ± 0.00135067 (W 0.00156694) | 0.361108 ± 0.00478268 (W 0.0169989) | 0.300261 ± 0.365183 (W 0.0029508) | 🔵 faer-fork 1.74× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.180798 ± 0.00081938 (W 0.00173308) | 0.335388 ± 0.00176032 (W 0.00448527) | 0.17057 ± 0.00182795 (W 0.00162843) | 🔵 faer-fork 1.86× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.011691 ± 0.00018221 (W 4.42967e-05) | 0.0108 ± 0.000750588 (W 6.83023e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011822 ± 0.000185599 (W 4.58607e-05) | 0.010149 ± 0.000321669 (W 8.14199e-05) | - | 🔴 faer-fork 1.16× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011662 ± 0.00010504 (W 8.41558e-05) | 0.010359 ± 0.00020352 (W 9.58348e-05) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.052408 ± 0.000811599 (W 0.00162505) | 0.047078 ± 0.000321299 (W 0.000363676) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051266 ± 0.00040469 (W 0.00025364) | 0.046507 ± 0.00015019 (W 0.000192765) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051236 ± 0.000970699 (W 7.93933e-05) | 0.046838 ± 0.000481778 (W 0.000149265) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.146501 ± 0.0015915 (W 0.00236844) | 0.13527 ± 0.00091594 (W 0.00213366) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.143295 ± 0.00257754 (W 0.00137981) | 0.133279 ± 0.000519281 (W 0.00222967) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.143206 ± 0.00258433 (W 0.000290445) | 0.133318 ± 0.0005474 (W 0.00226611) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.311512 ± 0.00249945 (W 0.00212727) | 0.312795 ± 0.0010052 (W 0.00304466) | - | · | - | `*` one row has no measurement here | 0.308407 ± 0.000337233 (W 0.00146112) | 0.310319 ± 0.000954201 (W 0.0016791) | - | · | - | `*` one row has no measurement here | 0.308235 ± 0.00059808 (W 0.0025789) | 0.312932 ± 0.00133629 (W 0.00262655) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.71754 ± 0.0136274 (W 0.010668) | 2.78499 ± 0.00538342 (W 0.00823257) | - | · | - | `*` one row has no measurement here | 2.11996 ± 0.0100738 (W 0.00853496) | 2.76152 ± 0.014918 (W 0.0100687) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here | 2.07378 ± 0.0195599 (W 0.00964495) | 2.75455 ± 0.00449005 (W 0.00489006) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.888 ± 0.250913 (W 0.0386485) | 22.4117 ± 0.337756 (W 0.0575158) | - | · | - | `*` one row has no measurement here | 11.9548 ± 0.0299534 (W 0.0191666) | 15.3119 ± 0.0445419 (W 0.0282896) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here | 10.8414 ± 0.0367584 (W 0.020491) | 14.55 ± 0.0870443 (W 0.271093) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.817965 ± 0.00434193 (W 0.0071884) | 0.81488 ± 0.00559842 (W 0.00346269) | - | · | - | `*` one row has no measurement here | 0.616457 ± 0.00922286 (W 0.0100667) | 0.81681 ± 0.00192049 (W 0.00579425) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.598083 ± 0.00626012 (W 0.00528453) | 0.810814 ± 0.0144259 (W 0.00551585) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 49.1039 ± 0.538797 (W 0.125901) | 52.9007 ± 0.800042 (W 1.22732) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 16.9756 ± 0.278176 (W 0.0387133) | 22.0271 ± 1.30683 (W 0.668278) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 12.1619 ± 0.086467 (W 0.0603687) | 15.9555 ± 0.0509162 (W 0.0268348) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 75.4833 ± 1.53665 (W 0.240537) | 79.2934 ± 1.53632 (W 0.197166) | - | · | - | `*` one row has no measurement here | 32.9364 ± 0.219181 (W 0.0712581) | 36.2291 ± 0.0912391 (W 0.313742) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here | 27.6148 ± 0.122577 (W 0.0720853) | 30.8974 ± 0.0851658 (W 0.0384167) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.13091 ± 0.00859771 (W 0.00638362) | 1.24836 ± 0.0161698 (W 0.00408365) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.820489 ± 0.0115839 (W 0.00167724) | 1.25452 ± 0.0144022 (W 0.00567448) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.796693 ± 0.0124108 (W 0.00202584) | 1.24606 ± 0.0116958 (W 0.00630816) | - | 🔵 faer-fork 1.56× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003467 ± 3.60555e-05 (W 1.97813e-05) | 0.003507 ± 0.000194243 (W 4.62839e-05) | 0.004228 ± 6.4291e-05 (W 1.92354e-05) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003476 ± 5.54106e-05 (W 2.9754e-05) | 0.003316 ± 0.00019126 (W 3.94614e-05) | 0.004178 ± 5.2915e-05 (W 3.28634e-05) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003416 ± 3.00056e-05 (W 2.82365e-05) | 0.003196 ± 0.000179258 (W 5.37429e-05) | 0.004178 ± 4.58258e-05 (W 8.01873e-05) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014988 ± 0.00177918 (W 5.37978e-05) | 0.016982 ± 0.00104693 (W 2.92455e-05) | 0.016882 ± 6.09945e-05 (W 5.91549e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.016742 ± 0.000231128 (W 4.2782e-05) | 0.014998 ± 0.00122056 (W 3.91152e-05) | 0.017011 ± 7.17658e-05 (W 6.18409e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016791 ± 0.000126295 (W 4.69042e-05) | 0.015109 ± 0.00115438 (W 5.48935e-05) | 0.016911 ± 6.40859e-05 (W 4.70245e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.028934 ± 0.00247071 (W 6.34823e-05) | 0.033322 ± 0.00146597 (W 6.58027e-05) | 0.04838 ± 0.000428254 (W 0.000107867) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` | `!` between-start range over 5% | 0.036187 ± 0.00035119 (W 0.000478635) | 0.03698 ± 0.00129075 (W 0.000258902) | 0.04827 ± 0.000365509 (W 9.9299e-05) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` | `!` between-start range over 5% | 0.036888 ± 0.000510269 (W 0.000270212) | 0.038091 ± 0.00128662 (W 0.00120408) | 0.04826 ± 0.000213776 (W 0.00010045) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.070682 ± 0.000234458 (W 0.0012661) | 0.067125 ± 0.000285623 (W 0.000514386) | 0.114423 ± 0.00157448 (W 0.000334638) | 🔴 faer-fork 1.05× slower than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.071793 ± 0.000109986 (W 0.00138422) | 0.077574 ± 0.000851574 (W 0.0021454) | 0.113902 ± 0.000356829 (W 0.00105256) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 0.070982 ± 4.45758e-05 (W 0.00184436) | 0.070772 ± 0.00223532 (W 0.000684991) | 0.114523 ± 0.000119654 (W 0.00140112) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.388876 ± 0.00547579 (W 0.00167688) | 0.381568 ± 0.0035781 (W 0.00263707) | 0.639015 ± 0.00256295 (W 0.00277008) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  | 0.304879 ± 0.0030822 (W 0.00313691) | 0.368317 ± 0.00376902 (W 0.00788746) | 0.406499 ± 0.00221185 (W 0.00233301) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 0.305548 ± 0.000751403 (W 0.00175718) | 0.374339 ± 0.0159224 (W 0.0199558) | 0.363385 ± 0.0038832 (W 0.00377256) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.52142 ± 0.00917557 (W 0.00273271) | 2.50582 ± 0.0173288 (W 0.0036184) | 4.02762 ± 0.00550735 (W 0.0171863) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 1.4092 ± 0.024523 (W 0.00951492) | 1.57839 ± 0.0114537 (W 0.0291539) | 1.95259 ± 0.0279525 (W 0.0122432) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.29409 ± 0.012804 (W 0.00370651) | 1.48853 ± 0.0258906 (W 0.037214) | 1.46516 ± 0.0136162 (W 0.0124275) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000672 ± 1e-05 (W 1.35757e-05) | 0.000671 ± 2.04206e-05 (W 2.32013e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000751 ± 5.7735e-06 (W 2.05985e-05) | 0.000662 ± 5.50757e-06 (W 1.99299e-05) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000751 ± 1.73205e-05 (W 2.91925e-05) | 0.000691 ± 5.7735e-07 (W 2.12908e-05) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001503 ± 6.55744e-05 (W 1.41421e-05) | 0.001463 ± 4.30155e-05 (W 1.18025e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001653 ± 1e-05 (W 2.59461e-05) | 0.001543 ± 1.21244e-05 (W 2.70185e-05) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001673 ± 2.3094e-05 (W 2.65556e-05) | 0.001533 ± 2.51661e-05 (W 2.94958e-05) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002675 ± 8.94446e-05 (W 2.30217e-05) | 0.002585 ± 7e-05 (W 3.39116e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002985 ± 0.000157068 (W 4.19559e-05) | 0.002685 ± 0.000125831 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002925 ± 0.00012454 (W 2.66139e-05) | 0.002735 ± 0.000156205 (W 2.69481e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004067 ± 0.000286654 (W 3.78457e-05) | 0.004018 ± 5.62168e-05 (W 5.76038e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004138 ± 0.00024327 (W 6.14003e-05) | 0.003877 ± 0.000217601 (W 5.80517e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003888 ± 0.000376125 (W 4.03274e-05) | 0.003656 ± 0.000367942 (W 5.09137e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.012403 ± 0.000805623 (W 5.38442e-05) | 0.012213 ± 0.000828091 (W 4.54015e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011591 ± 0.000846469 (W 0.000100301) | 0.011111 ± 0.000677025 (W 5.84808e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011461 ± 0.000872738 (W 4.65532e-05) | 0.011011 ± 0.000767125 (W 3.15167e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.04318 ± 0.00335843 (W 0.000179082) | 0.04243 ± 0.00341359 (W 0.000281602) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.028894 ± 0.00179479 (W 0.000273327) | 0.028123 ± 0.00134139 (W 0.000197821) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.029094 ± 0.00196542 (W 0.00026456) | 0.027922 ± 0.00169513 (W 0.000207674) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009949 ± 0.000105987 (W 8.0835e-05) | 0.008707 ± 0.000130155 (W 0.000157773) | 0.012653 ± 5.47449e-05 (W 3.66374e-05) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.009879 ± 0.000228868 (W 0.000188289) | 0.008606 ± 6.08276e-05 (W 0.000128702) | 0.012574 ± 4.62637e-05 (W 5.52476e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.010138 ± 6.32218e-05 (W 0.000101341) | 0.008606 ± 0.000120554 (W 0.000199194) | 0.012644 ± 4.32474e-05 (W 3.65281e-05) | 🔴 faer-fork 1.18× slower than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032671 ± 0.000555465 (W 0.00014014) | 0.027911 ± 0.00050452 (W 0.000126792) | 0.04313 ± 0.000110151 (W 6.2075e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 0.032161 ± 0.000403718 (W 0.000146919) | 0.030687 ± 0.000445243 (W 0.000808101) | 0.04317 ± 0.0001395 (W 8.27647e-05) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  | 0.032861 ± 0.00069721 (W 8.70632e-05) | 0.031799 ± 0.000341425 (W 0.000891575) | 0.043151 ± 5.54106e-05 (W 7.81025e-05) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.079928 ± 0.00181047 (W 0.00256402) | 0.068688 ± 0.00155554 (W 0.000229409) | 0.103283 ± 0.000210716 (W 0.00123646) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.077074 ± 0.000209834 (W 0.00246398) | 0.066353 ± 0.00424953 (W 0.00261939) | 0.087382 ± 0.00011097 (W 0.000289544) | 🔴 faer-fork 1.16× slower than `faer-upstream` (marginal: spread 0.73 of the difference) | 🔵 faer-fork 1.13× faster than `lapack-mkl` | `!` between-start range over 5% | 0.077194 ± 0.000557019 (W 0.00158115) | 0.074258 ± 0.00431171 (W 0.00243835) | 0.084798 ± 0.00119124 (W 0.000178901) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` | `!` between-start range over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.133407 ± 0.00215531 (W 0.00203989) | 0.137537 ± 0.000651844 (W 0.0018833) | 0.169537 ± 0.000438111 (W 0.000768909) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 0.134051 ± 0.00170687 (W 0.0015157) | 0.15053 ± 0.00340163 (W 0.0035692) | 0.149239 ± 0.000323936 (W 0.00118173) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.135102 ± 0.00105897 (W 0.00120708) | 0.145171 ± 0.000583298 (W 0.00126872) | 0.146392 ± 0.000152808 (W 0.00103404) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.751175 ± 0.00617248 (W 0.00197341) | 0.81297 ± 0.00295142 (W 0.00252177) | 0.965463 ± 0.000775678 (W 0.00105769) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.582146 ± 0.00207341 (W 0.00321284) | 0.707843 ± 0.0121649 (W 0.00954969) | 0.365914 ± 0.00203813 (W 0.00255587) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.567225 ± 0.00334124 (W 0.00202115) | 0.71002 ± 0.0184065 (W 0.0214608) | 0.337169 ± 0.00469906 (W 0.00264444) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.68× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1` | 6.52449 ± 0.037346 (W 0.0201847) | 7.20104 ± 0.0874892 (W 0.0123994) | 5.97949 ± 0.00839875 (W 0.0137572) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 2.84747 ± 0.0332749 (W 0.00656249) | 3.67202 ± 0.0693972 (W 0.0675952) | 1.79137 ± 0.00357568 (W 0.00344375) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 2.58422 ± 0.0082731 (W 0.00559032) | 3.5247 ± 0.0268398 (W 0.0449342) | 1.29206 ± 0.0172726 (W 0.0068042) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024455 ± 5.67186e-05 (W 4.13799e-05) | 0.028413 ± 0.000150688 (W 6.76705e-05) | 0.014096 ± 0.000112694 (W 2.59287e-05) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  | 0.024936 ± 0.000408255 (W 0.000111122) | 0.043421 ± 0.000598013 (W 0.000977894) | 0.014127 ± 0.000192095 (W 9.13794e-05) | 🔵 faer-fork 1.74× faster than `faer-upstream` | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  | 0.024796 ± 0.000294734 (W 8.52655e-05) | 0.050003 ± 0.000603957 (W 0.000381282) | 0.014106 ± 0.000119304 (W 6.87772e-05) | 🔵 faer-fork 2.02× faster than `faer-upstream` | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.088946 ± 0.000338428 (W 0.00121991) | 0.131104 ± 0.000336795 (W 0.00128236) | 0.298226 ± 0.133546 (W 0.00127451) | 🔵 faer-fork 1.47× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.092241 ± 7.2808e-05 (W 0.000268239) | 0.207899 ± 0.00135287 (W 0.00156225) | 0.067196 ± 0.000132666 (W 0.000121833) | 🔵 faer-fork 2.25× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 0.095368 ± 0.000246881 (W 0.000201403) | 0.243634 ± 0.00118189 (W 0.00221419) | 0.066334 ± 0.000560929 (W 0.00130558) | 🔵 faer-fork 2.55× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.19451 ± 0.000472256 (W 0.000982452) | 0.286987 ± 0.000733328 (W 0.00169096) | 0.20492 ± 0.000685219 (W 0.00133641) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 0.192268 ± 0.000606224 (W 0.00110263) | 0.427989 ± 0.00524195 (W 0.00239784) | 0.18844 ± 0.00177321 (W 0.00134678) | 🔵 faer-fork 2.23× faster than `faer-upstream` | · |  | 0.192019 ± 0.000591305 (W 0.000791522) | 0.496281 ± 0.00261781 (W 0.00387133) | 0.184695 ± 0.000923279 (W 0.00131394) | 🔵 faer-fork 2.58× faster than `faer-upstream` | · |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.334645 ± 0.000158904 (W 0.00199709) | 0.535775 ± 0.00127934 (W 0.00229214) | 0.370268 ± 0.000334987 (W 0.00301248) | 🔵 faer-fork 1.60× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.294991 ± 0.000538381 (W 0.00177827) | 0.704199 ± 0.00777152 (W 0.00286855) | 0.198019 ± 0.00149429 (W 0.00181658) | 🔵 faer-fork 2.39× faster than `faer-upstream` | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 0.291304 ± 0.00211982 (W 0.000723617) | 0.827674 ± 0.013377 (W 0.00622238) | 0.155951 ± 0.000488464 (W 0.00100481) | 🔵 faer-fork 2.84× faster than `faer-upstream` | 🔴 faer-fork 1.87× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 1.61099 ± 0.00652008 (W 0.00330817) | 2.85309 ± 0.0320227 (W 0.00307121) | 2.0452 ± 0.00870428 (W 0.00933914) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 1.08609 ± 0.00326009 (W 0.00151634) | 3.0609 ± 0.0325034 (W 0.0149774) | 0.671803 ± 0.00250226 (W 0.00323601) | 🔵 faer-fork 2.82× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  | 1.02585 ± 0.0124427 (W 0.00291755) | 3.3462 ± 0.0316332 (W 0.00836292) | 0.57807 ± 0.00137227 (W 0.00225454) | 🔵 faer-fork 3.26× faster than `faer-upstream` | 🔴 faer-fork 1.77× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 8.89018 ± 0.0481107 (W 0.00794829) | 17.54 ± 0.0144854 (W 0.0224329) | 14.1959 ± 0.0920166 (W 0.026023) | 🔵 faer-fork 1.97× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 4.33309 ± 0.007609 (W 0.030741) | 16.6367 ± 0.123331 (W 0.0471876) | 3.86259 ± 0.00565861 (W 0.00597525) | 🔵 faer-fork 3.84× faster than `faer-upstream` | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  | 3.69701 ± 0.0284072 (W 0.00623622) | 16.9673 ± 0.0544144 (W 0.0575464) | 2.31419 ± 0.00210984 (W 0.00545335) | 🔵 faer-fork 4.59× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.0432 ± 0.00200636 (W 0.00244675) | 1.8579 ± 0.0132983 (W 0.0041285) | 0.90591 ± 0.00259876 (W 0.00196244) | 🔵 faer-fork 1.78× faster than `faer-upstream` | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 1.01993 ± 0.0105515 (W 0.00373465) | 3.27099 ± 0.164337 (W 0.1834) | 0.453857 ± 0.00912551 (W 0.00149786) | 🔵 faer-fork 3.21× faster than `faer-upstream` | 🔴 faer-fork 2.25× slower than `lapack-mkl` | `!` between-start range over 5% | 1.03778 ± 0.0054162 (W 0.00473414) | 3.1536 ± 0.179106 (W 0.110279) | 0.321508 ± 0.000973342 (W 0.00248561) | 🔵 faer-fork 3.04× faster than `faer-upstream` | 🔴 faer-fork 3.23× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 31.6192 ± 0.527144 (W 0.091016) | 77.9615 ± 0.125198 (W 0.407009) | 34.9672 ± 0.163746 (W 0.121305) | 🔵 faer-fork 2.47× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 26.1085 ± 0.0951074 (W 0.134948) | 74.1275 ± 0.390726 (W 0.347574) | 12.7725 ± 0.0311512 (W 0.0738655) | 🔵 faer-fork 2.84× faster than `faer-upstream` | 🔴 faer-fork 2.04× slower than `lapack-mkl` |  | 26.2111 ± 0.524652 (W 0.185334) | 71.7404 ± 0.300396 (W 0.282173) | 7.26806 ± 0.0309388 (W 0.055378) | 🔵 faer-fork 2.74× faster than `faer-upstream` | 🔴 faer-fork 3.61× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 26.9534 ± 0.335939 (W 0.0371164) | 27.2482 ± 0.465407 (W 0.0358415) | 58.5728 ± 1.50414 (W 0.175067) | · | 🔵 faer-fork 2.17× faster than `lapack-mkl` | `!` between-start range over 5% | 9.423 ± 0.0570983 (W 0.0257934) | 10.4879 ± 0.125936 (W 0.0170879) | 13.1047 ± 0.0445839 (W 0.0154059) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 6.61955 ± 0.202538 (W 0.0248001) | 8.7607 ± 0.17416 (W 0.215606) | 6.84475 ± 0.03986 (W 0.00973072) | 🔵 faer-fork 1.32× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.988215 ± 0.00549797 (W 0.00468358) | 1.01146 ± 0.00136301 (W 0.00607692) | 1.34292 ± 0.00254623 (W 0.0036467) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 0.615525 ± 0.00448183 (W 0.00598236) | 0.692391 ± 0.00277734 (W 0.0062587) | 0.426443 ± 0.000264646 (W 0.00126946) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  | 0.54884 ± 0.00570304 (W 0.00571471) | 0.741184 ± 0.0064923 (W 0.00863358) | 0.256801 ± 0.00170554 (W 0.00233162) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔴 faer-fork 2.14× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033663 ± 7.2111e-05 (W 0.000156618) | 0.032491 ± 0.000276279 (W 0.000190253) | 0.0265 ± 0.0336924 (W 0.000101406) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.034385 ± 0.000194372 (W 0.00144523) | 0.046527 ± 0.000460371 (W 0.000371298) | 0.02668 ± 0.000196978 (W 9.15221e-05) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 0.034294 ± 9.34719e-05 (W 9.42189e-05) | 0.05353 ± 0.00116959 (W 0.000652829) | 0.026259 ± 8.02081e-05 (W 0.000112694) | 🔵 faer-fork 1.56× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.123451 ± 0.00043282 (W 0.000246293) | 0.11872 ± 0.000205413 (W 0.00146889) | 0.133858 ± 0.000466159 (W 0.00159868) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.125042 ± 0.000295591 (W 0.000322746) | 0.186089 ± 0.00176726 (W 0.00148233) | 0.145019 ± 0.00081986 (W 0.00202762) | 🔵 faer-fork 1.49× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 0.125183 ± 0.00039838 (W 0.00146787) | 0.231239 ± 0.00395873 (W 0.000934521) | 0.157402 ± 0.00014093 (W 0.00138183) | 🔵 faer-fork 1.85× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |
| `qr/n96/b1` | 0.306668 ± 0.000848493 (W 0.00316816) | 0.298229 ± 0.00240957 (W 0.00241429) | 0.404959 ± 0.00204298 (W 0.00279136) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 0.28432 ± 0.000925524 (W 0.00343731) | 0.391814 ± 0.00139702 (W 0.00359901) | 0.34303 ± 0.00656875 (W 0.00431815) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.275694 ± 0.00154096 (W 0.00317063) | 0.477844 ± 0.00158881 (W 0.00368636) | 0.346684 ± 0.00203319 (W 0.00614427) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.521753 ± 0.000845734 (W 0.00207893) | 0.513624 ± 0.00107821 (W 0.00232148) | 0.748105 ± 0.00217227 (W 0.0024786) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.401326 ± 0.00173013 (W 0.00318177) | 0.569374 ± 0.0027277 (W 0.00270706) | 0.480188 ± 0.00121466 (W 0.00392458) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.384418 ± 0.00310641 (W 0.00196213) | 0.690348 ± 0.0166673 (W 0.00195109) | 0.433469 ± 0.00184499 (W 0.00209058) | 🔵 faer-fork 1.80× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |
| `qr/n256/b1` | 2.89985 ± 0.00336585 (W 0.00115247) | 2.92765 ± 0.00113125 (W 0.00201759) | 4.31122 ± 0.013321 (W 0.00680394) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 1.45358 ± 0.00292044 (W 0.00226764) | 1.92852 ± 0.00419074 (W 0.00277752) | 2.00808 ± 0.00362747 (W 0.00760647) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 1.21576 ± 0.00188458 (W 0.00178671) | 2.24517 ± 0.0346344 (W 0.00946411) | 1.80221 ± 0.00268222 (W 0.00378424) | 🔵 faer-fork 1.85× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 20.1788 ± 0.038425 (W 0.0158063) | 20.7152 ± 0.0312399 (W 0.0232101) | 30.623 ± 0.228725 (W 0.0722102) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 8.56601 ± 0.0285858 (W 0.0111775) | 9.99683 ± 0.950694 (W 0.0110607) | 12.1855 ± 0.070106 (W 0.0227412) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 6.73543 ± 0.998412 (W 0.0221792) | 8.5023 ± 0.105994 (W 0.0606759) | 10.0538 ± 0.117357 (W 0.0253314) | 🔵 faer-fork 1.26× faster than `faer-upstream` (marginal: spread 0.98 of the difference) | 🔵 faer-fork 1.49× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.57696 ± 0.00297673 (W 0.00174392) | 1.54604 ± 0.0205529 (W 0.00191389) | 1.86419 ± 0.00477575 (W 0.00294181) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 1.38576 ± 0.00187779 (W 0.00435667) | 1.20066 ± 0.0071549 (W 0.0319204) | 1.05227 ± 0.00148902 (W 0.00552875) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 1.43161 ± 0.00459413 (W 0.00534768) | 1.24058 ± 0.0105071 (W 0.0254327) | 0.884711 ± 0.00218278 (W 0.00422658) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 70.5486 ± 2.64225 (W 0.0818223) | 73.8055 ± 2.66103 (W 0.0778999) | 81.3593 ± 0.276568 (W 0.262673) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 49.3375 ± 0.0875635 (W 0.130169) | 34.3447 ± 2.62714 (W 0.101454) | 30.0121 ± 0.12104 (W 0.0414133) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` | `!` between-start range over 5% | 47.282 ± 2.91072 (W 0.155198) | 33.3643 ± 0.786691 (W 1.00334) | 20.7124 ± 0.0442624 (W 0.0595585) | 🔴 faer-fork 1.42× slower than `faer-upstream` | 🔴 faer-fork 2.28× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 31.0118 ± 0.336219 (W 0.111977) | 32.0674 ± 0.231052 (W 0.0531489) | 64.6661 ± 1.32967 (W 0.512012) | · | 🔵 faer-fork 2.09× faster than `lapack-mkl` |  | 10.6162 ± 0.165986 (W 0.0488014) | 12.6966 ± 0.0950735 (W 0.023039) | 16.7766 ± 0.0644114 (W 0.148799) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 7.67934 ± 0.155864 (W 0.126481) | 10.9716 ± 0.145803 (W 0.210992) | 10.149 ± 0.00825654 (W 0.0866096) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 0.744189 ± 0.0036186 (W 0.0019744) | 0.838634 ± 0.0170621 (W 0.00194164) | 1.51705 ± 0.0335195 (W 0.012614) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 2.04× faster than `lapack-mkl` |  | 0.374419 ± 0.00149481 (W 0.00186038) | 0.549178 ± 0.0139822 (W 0.00472533) | 0.63807 ± 0.0113439 (W 0.0123398) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔵 faer-fork 1.70× faster than `lapack-mkl` | `!` between-start range over 5% | 0.328097 ± 0.00392703 (W 0.00192059) | 0.58217 ± 0.00164586 (W 0.00529129) | 0.46464 ± 0.00388343 (W 0.0117612) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.140754 ± 0.000203271 (W 0.00111051) | 0.141003 ± 0.000349033 (W 0.00102037) | 0.065011 ± 0.04272 (W 0.00138662) | · | 🔴 faer-fork 2.17× slower than `lapack-mkl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.140261 ± 0.000203643 (W 0.00130712) | 0.14045 ± 0.000431827 (W 0.001388) | 0.06431 ± 0.000125831 (W 7.60539e-05) | · | 🔴 faer-fork 2.18× slower than `lapack-mkl` |  | 0.140513 ± 0.000178126 (W 0.00145082) | 0.140582 ± 0.000338349 (W 0.000196585) | 0.06444 ± 0.000100664 (W 0.00143412) | · | 🔴 faer-fork 2.18× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.51764 ± 0.00122485 (W 0.00140934) | 0.515916 ± 0.000428351 (W 0.00133969) | 0.265307 ± 0.000306627 (W 0.00138589) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  | 0.5176 ± 0.000763911 (W 0.00178998) | 0.515782 ± 0.00143897 (W 0.00182501) | 0.269583 ± 0.000673862 (W 0.00193444) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  | 0.519038 ± 0.00493093 (W 0.00150342) | 0.516809 ± 0.000818398 (W 0.00201099) | 0.270696 ± 0.000809929 (W 0.00176842) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.1835 ± 0.0019599 (W 0.00111073) | 1.17889 ± 0.00326504 (W 0.00114346) | 0.637714 ± 0.00564898 (W 0.00166894) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  | 1.18421 ± 0.00186814 (W 0.00166785) | 1.18005 ± 0.00269542 (W 0.00203641) | 0.606365 ± 0.00516376 (W 0.00178934) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  | 1.18328 ± 0.00173152 (W 0.00173392) | 1.18031 ± 0.00639481 (W 0.00172676) | 0.608275 ± 0.00499275 (W 0.00168668) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.68498 ± 0.00402293 (W 0.00438289) | 2.68661 ± 0.00751471 (W 0.00439216) | 1.19762 ± 0.00184538 (W 0.00251194) | · | 🔴 faer-fork 2.24× slower than `lapack-mkl` |  | 2.18367 ± 0.00961904 (W 0.00689263) | 2.17939 ± 0.00955828 (W 0.00139875) | 1.14004 ± 0.00184476 (W 0.00281473) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  | 2.17759 ± 0.00599522 (W 0.00216108) | 2.18114 ± 0.0139148 (W 0.00340856) | 1.12886 ± 0.0016986 (W 0.00241482) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.4778 ± 0.00171769 (W 0.00822608) | 12.4171 ± 0.0165673 (W 0.00945205) | 6.95574 ± 0.0135184 (W 0.0130981) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 10.6086 ± 0.0176755 (W 0.0140763) | 10.4168 ± 0.019257 (W 0.0164675) | 6.13237 ± 0.0117251 (W 0.009388) | · | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  | 10.6727 ± 0.0337681 (W 0.0255003) | 10.5442 ± 0.0501489 (W 0.00639818) | 5.99376 ± 0.00296729 (W 0.0107556) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 66.2327 ± 0.164135 (W 0.0271425) | 66.118 ± 0.224358 (W 0.0563652) | 47.9107 ± 0.215781 (W 0.0493395) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 41.9349 ± 0.117339 (W 0.0420901) | 41.8222 ± 0.104574 (W 0.0333878) | 25.6899 ± 0.0545733 (W 0.015812) | · | 🔴 faer-fork 1.63× slower than `lapack-mkl` |  | 40.4111 ± 0.136229 (W 0.0332767) | 40.1982 ± 0.118273 (W 0.0199583) | 22.5051 ± 0.0991381 (W 0.0206261) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.48893 ± 0.00101391 (W 0.00387755) | 1.48337 ± 0.00531388 (W 0.00437749) | 1.38999 ± 0.0048657 (W 0.00297202) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 1.45538 ± 0.0031045 (W 0.00572432) | 1.53074 ± 0.00115031 (W 0.00405212) | 0.950643 ± 0.00543914 (W 0.00639592) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 1.47795 ± 0.00202884 (W 0.00416423) | 1.63192 ± 0.00646784 (W 0.00442267) | 0.812422 ± 0.0032906 (W 0.00260418) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.82× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 44.9155 ± 0.0717266 (W 0.0604645) | 44.7547 ± 0.0713989 (W 0.0489517) | 46.4974 ± 0.439569 (W 0.174664) | · | · |  | 37.6813 ± 0.0464485 (W 0.095672) | 32.6655 ± 0.0356673 (W 0.0412894) | 22.5448 ± 0.113692 (W 0.103682) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔴 faer-fork 1.67× slower than `lapack-mkl` |  | 37.1417 ± 0.0824021 (W 0.0531828) | 33.6035 ± 0.0331994 (W 0.0601727) | 16.7163 ± 0.169305 (W 0.0702656) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔴 faer-fork 2.22× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 39.1742 ± 0.0275378 (W 0.0508764) | 38.9637 ± 0.0642076 (W 0.0484193) | 173.218 ± 0.902634 (W 0.588299) | · | 🔵 faer-fork 4.42× faster than `lapack-mkl` |  | 31.8974 ± 0.0579321 (W 0.0541831) | 26.8839 ± 0.0607487 (W 0.0139064) | 91.9639 ± 1.39518 (W 0.559999) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 2.88× faster than `lapack-mkl` |  | 31.5389 ± 0.0982224 (W 0.0754735) | 27.8331 ± 0.0286587 (W 0.107889) | 77.0028 ± 0.0503651 (W 0.0978424) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 2.44× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.42171 ± 0.00488156 (W 0.00193518) | 1.41504 ± 0.00552584 (W 0.00333575) | 2.61729 ± 0.0753128 (W 0.00739433) | · | 🔵 faer-fork 1.84× faster than `lapack-mkl` | `!` between-start range over 5% | 1.38987 ± 0.00180429 (W 0.00239663) | 1.46876 ± 0.00257536 (W 0.00422748) | 2.09515 ± 0.0124687 (W 0.00343673) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 1.40383 ± 0.00501293 (W 0.00115257) | 1.55172 ± 0.00218502 (W 0.00612894) | 2.07762 ± 0.0171233 (W 0.00826988) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.184454 ± 0.00219667 (W 0.00133102) | 0.183963 ± 0.0033314 (W 0.00114482) | 0.177702 ± 0.000518137 (W 0.00115113) | · | · |  | 0.184165 ± 0.000611605 (W 0.00149654) | 0.183343 ± 0.00209275 (W 0.00136731) | 0.185514 ± 0.000270245 (W 0.00139793) | · | · |  | 0.184485 ± 0.000330211 (W 0.00131414) | 0.184252 ± 0.00387065 (W 0.0017974) | 0.187107 ± 0.000595454 (W 0.00133309) | · | · |  |
| `svd_thin/n64/b1` | 0.915667 ± 0.000664771 (W 0.000851801) | 0.913974 ± 0.00142688 (W 0.00131385) | 0.735387 ± 0.0031964 (W 0.00393524) | · | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 0.925697 ± 0.00563091 (W 0.00306878) | 0.909856 ± 0.00809601 (W 0.00147929) | 0.686039 ± 0.0217816 (W 0.00539024) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` | `!` between-start range over 5% | 0.915507 ± 0.00211227 (W 0.000894824) | 0.907755 ± 0.00329155 (W 0.00121358) | 0.681355 ± 0.00723029 (W 0.00447265) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.21847 ± 0.0393407 (W 0.00476913) | 2.2147 ± 0.00253308 (W 0.00201023) | 1.68619 ± 0.0567478 (W 0.00285397) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` | `!` between-start range over 5% | 2.12362 ± 0.000570747 (W 0.00186518) | 2.08989 ± 0.00239812 (W 0.00167335) | 1.51066 ± 0.0128478 (W 0.00468709) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 2.10608 ± 0.00173438 (W 0.0018391) | 2.10586 ± 0.00182114 (W 0.0020645) | 1.4584 ± 0.0154729 (W 0.00608892) | · | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.69022 ± 0.00922913 (W 0.00250809) | 3.68483 ± 0.0135356 (W 0.00399245) | 3.38918 ± 0.0199297 (W 0.012539) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 2.82391 ± 0.00647488 (W 0.0125999) | 2.81244 ± 0.0128031 (W 0.0123755) | 2.63789 ± 0.00588171 (W 0.00390479) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 2.771 ± 0.00556664 (W 0.00495886) | 2.80944 ± 0.0100994 (W 0.00402589) | 2.50775 ± 0.0103288 (W 0.00561309) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.574 ± 0.0457091 (W 0.014423) | 18.4677 ± 0.0274576 (W 0.0143421) | 18.0719 ± 0.0598536 (W 0.0247321) | · | · |  | 13.5573 ± 0.14944 (W 0.108561) | 13.2328 ± 0.0849781 (W 0.0142598) | 12.4822 ± 0.01319 (W 0.0421947) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 13.3034 ± 0.0843342 (W 0.0729642) | 13.2679 ± 0.0196204 (W 0.019339) | 11.4386 ± 0.0266962 (W 0.0141387) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.779 ± 0.341072 (W 0.0810827) | 105.701 ± 0.473489 (W 0.216699) | 117.358 ± 0.712352 (W 0.248328) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 55.6914 ± 0.0788797 (W 0.0356273) | 55.5422 ± 0.0915567 (W 0.343031) | 57.6179 ± 2.31609 (W 0.0595754) | · | · | `!` between-start range over 5% | 50.9667 ± 0.153598 (W 0.166451) | 52.4876 ± 0.240997 (W 0.155025) | 48.2273 ± 0.0427717 (W 0.0440934) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.51143 ± 0.00551563 (W 0.00472292) | 2.50233 ± 0.00683424 (W 0.00332122) | 3.04632 ± 0.00538751 (W 0.00339117) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 2.30876 ± 0.00569192 (W 0.00224456) | 2.15281 ± 0.00738974 (W 0.00612466) | 1.88505 ± 0.00279302 (W 0.00387956) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 2.35074 ± 0.00637997 (W 0.00414125) | 2.26553 ± 0.00584603 (W 0.00749944) | 1.67323 ± 0.00143397 (W 0.00542683) | · | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 88.3592 ± 0.172761 (W 0.448002) | 88.1853 ± 0.219354 (W 0.111657) | 120.203 ± 0.418962 (W 0.201733) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 66.0186 ± 0.122981 (W 0.122793) | 47.577 ± 0.0225049 (W 0.073548) | 51.5597 ± 0.504349 (W 0.276557) | 🔴 faer-fork 1.39× slower than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 63.6751 ± 0.203538 (W 0.100802) | 46.8138 ± 0.124924 (W 0.199377) | 36.5606 ± 1.87682 (W 0.0557107) | 🔴 faer-fork 1.36× slower than `faer-upstream` | 🔴 faer-fork 1.74× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 82.7206 ± 0.0244815 (W 0.409221) | 82.8063 ± 0.0780094 (W 0.0644366) | 239.542 ± 3.89221 (W 1.4541) | · | 🔵 faer-fork 2.90× faster than `lapack-mkl` |  | 60.7615 ± 1.44896 (W 1.05849) | 42.1831 ± 0.0755858 (W 0.065778) | 118.416 ± 3.85915 (W 0.796537) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔵 faer-fork 1.95× faster than `lapack-mkl` | `!` between-start range over 5% | 58.1189 ± 0.0883445 (W 0.0893162) | 41.0705 ± 0.201717 (W 0.134905) | 100.653 ± 0.75354 (W 0.557295) | 🔴 faer-fork 1.42× slower than `faer-upstream` | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 2.45339 ± 0.00317962 (W 0.00305393) | 2.44724 ± 0.00498683 (W 0.00291562) | 4.11897 ± 0.018222 (W 0.0053076) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 2.25123 ± 0.00341987 (W 0.00358306) | 2.10094 ± 0.0101885 (W 0.0104065) | 3.0457 ± 0.0379965 (W 0.0180739) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 2.29281 ± 0.0118274 (W 0.00709555) | 2.17949 ± 0.00397167 (W 0.00811531) | 2.92784 ± 0.0139143 (W 0.00702155) | 🔴 faer-fork 1.05× slower than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.11321 ± 0.000443006 (W 0.000971606) | 0.11315 ± 0.000155888 (W 0.000188508) | 0.100336 ± 0.000165036 (W 0.00158085) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 0.113182 ± 0.000466518 (W 0.000212333) | 0.11303 ± 0.000221798 (W 0.000216658) | 0.105567 ± 0.000505309 (W 0.000907112) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.113452 ± 0.000762726 (W 0.00148612) | 0.112881 ± 0.00029007 (W 0.000254951) | 0.105976 ± 0.0002365 (W 0.00102672) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.487222 ± 0.00279895 (W 0.00200769) | 0.484618 ± 0.00124187 (W 0.00158795) | 0.39395 ± 0.00201616 (W 0.00258081) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 0.486861 ± 0.00235125 (W 0.00246738) | 0.480245 ± 0.00106017 (W 0.00177345) | 0.271553 ± 1.73877e-05 (W 0.00149516) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 0.486477 ± 0.00143024 (W 0.00189192) | 0.481902 ± 0.000474155 (W 0.00209453) | 0.263129 ± 0.00140261 (W 0.00148899) | · | 🔴 faer-fork 1.85× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.15962 ± 0.00237312 (W 0.00194879) | 1.15502 ± 0.00110023 (W 0.00156318) | 0.908243 ± 0.00276803 (W 0.00552107) | · | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 1.14259 ± 0.00154682 (W 0.00131868) | 1.12859 ± 0.00142709 (W 0.00194165) | 0.591247 ± 0.00167899 (W 0.00182669) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  | 1.13404 ± 0.00304974 (W 0.00189797) | 1.13559 ± 0.00146525 (W 0.00174366) | 0.572733 ± 0.00120513 (W 0.00165102) | · | 🔴 faer-fork 1.98× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.25616 ± 0.00822745 (W 0.00304987) | 2.25383 ± 0.00599033 (W 0.00140303) | 1.85396 ± 0.00239402 (W 0.00796656) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 2.16066 ± 0.00678013 (W 0.00220305) | 2.16639 ± 0.00700375 (W 0.00261718) | 1.06917 ± 0.00206479 (W 0.00214396) | · | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  | 2.15325 ± 0.00390317 (W 0.00297283) | 2.17006 ± 0.00314114 (W 0.00275521) | 1.00715 ± 0.00189412 (W 0.0019895) | · | 🔴 faer-fork 2.14× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.94562 ± 0.0361369 (W 0.00825213) | 9.75184 ± 0.0487331 (W 0.00799815) | 10.0294 ± 0.00689093 (W 0.0178206) | · | · |  | 6.54379 ± 0.00999038 (W 0.0134203) | 6.81498 ± 0.0422102 (W 0.0100862) | 4.76444 ± 0.00164734 (W 0.00777882) | · | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 6.26238 ± 0.0344285 (W 0.00591174) | 6.81878 ± 0.068287 (W 0.0168315) | 3.99533 ± 0.0153661 (W 0.00994879) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 49.7164 ± 0.143244 (W 0.381777) | 48.6131 ± 0.314925 (W 0.0191375) | 60.9704 ± 0.0810955 (W 0.0959386) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 26.043 ± 0.81899 (W 0.0250927) | 25.0648 ± 0.145524 (W 0.0145734) | 21.6998 ± 0.125097 (W 0.041371) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` | `!` between-start range over 5% | 22.2169 ± 0.0420246 (W 0.0260019) | 23.7514 ± 0.153706 (W 0.0762121) | 15.2205 ± 0.135004 (W 0.0312541) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008426 ± 3.51188e-05 (W 7.42967e-05) | 0.008105 ± 5.03322e-05 (W 1.87083e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008476 ± 4.6188e-05 (W 6.30738e-05) | 0.008396 ± 2.12211e-05 (W 7.98749e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008385 ± 2.0502e-05 (W 5.68331e-05) | 0.008396 ± 1e-05 (W 5.94668e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008376 ± 5.22526e-05 (W 0.00109517) | 0.008135 ± 4.50925e-05 (W 5.11859e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008436 ± 5.56776e-05 (W 3.56833e-05) | 0.008336 ± 3.84318e-05 (W 4.84386e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008456 ± 6.55515e-05 (W 6.10737e-05) | 0.008355 ± 5.2915e-05 (W 6.84931e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040896 ± 6.55515e-05 (W 7.53538e-05) | 0.040275 ± 3.17857e-05 (W 7.29328e-05) | - | · | - | `*` one row has no measurement here | 0.019215 ± 0.00100735 (W 0.000527684) | 0.018835 ± 0.00109782 (W 0.000317588) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016721 ± 4.50925e-05 (W 0.000447716) | 0.020378 ± 0.000806863 (W 0.000232336) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.041287 ± 0.000367723 (W 0.000136309) | 0.040676 ± 0.000103923 (W 0.000124235) | - | · | - | `*` one row has no measurement here | 0.020809 ± 0.00033226 (W 0.000551699) | 0.020208 ± 7.13933e-05 (W 0.000264347) | - | · | - | `*` one row has no measurement here | 0.01634 ± 0.000310725 (W 0.000423839) | 0.019987 ± 0.000560537 (W 0.00131974) | - | 🔵 faer-fork 1.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.121978 ± 0.000214919 (W 0.000200759) | 0.120353 ± 0.00056894 (W 9.44786e-05) | - | · | - | `*` one row has no measurement here | 0.045305 ± 0.000911439 (W 0.00116429) | 0.044062 ± 0.000502625 (W 0.000572006) | - | · | - | `*` one row has no measurement here | 0.033312 ± 0.000928897 (W 0.00116587) | 0.055243 ± 0.000925131 (W 0.000873103) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.12277 ± 0.000182541 (W 0.00150545) | 0.120443 ± 0.00040109 (W 0.000121907) | - | · | - | `*` one row has no measurement here | 0.046025 ± 0.0001968 (W 0.00143823) | 0.045465 ± 0.000696895 (W 0.000783376) | - | · | - | `*` one row has no measurement here | 0.032831 ± 0.000185023 (W 0.000261087) | 0.057707 ± 0.00031477 (W 0.000993569) | - | 🔵 faer-fork 1.76× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.261518 ± 0.00141094 (W 0.00199756) | 0.258303 ± 0.000789562 (W 0.000394197) | - | · | - | `*` one row has no measurement here | 0.081903 ± 0.00140177 (W 0.00120879) | 0.080851 ± 0.00088623 (W 0.000626176) | - | · | - | `*` one row has no measurement here | 0.056295 ± 0.00129674 (W 0.000751732) | 0.098785 ± 0.000480525 (W 0.00189544) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.259753 ± 0.000749715 (W 0.00194961) | 0.258141 ± 0.000685293 (W 0.00142879) | - | · | - | `*` one row has no measurement here | 0.084117 ± 0.000996816 (W 0.00048693) | 0.081913 ± 0.00135376 (W 0.000668499) | - | · | - | `*` one row has no measurement here | 0.0589 ± 0.00129658 (W 0.000995447) | 0.098824 ± 0.000799776 (W 0.00141635) | - | 🔵 faer-fork 1.68× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.91674 ± 0.0165799 (W 0.00547566) | 1.90647 ± 0.0230641 (W 0.00347141) | - | · | - | `*` one row has no measurement here | 0.523252 ± 0.00156439 (W 0.00200421) | 0.521265 ± 0.00518189 (W 0.00280783) | - | · | - | `*` one row has no measurement here | 0.284088 ± 0.00245106 (W 0.00185365) | 0.399506 ± 0.0128409 (W 0.018279) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.91969 ± 0.0258505 (W 0.00536806) | 1.91286 ± 0.0212181 (W 0.0019645) | - | · | - | `*` one row has no measurement here | 0.521403 ± 0.00568216 (W 0.00210089) | 0.519756 ± 0.00541585 (W 0.00180583) | - | · | - | `*` one row has no measurement here | 0.289541 ± 0.000736577 (W 0.00217615) | 0.405935 ± 0.0152037 (W 0.0194353) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.9135 ± 0.0136018 (W 0.0245217) | 15.8427 ± 0.0124774 (W 0.0204675) | - | · | - | `*` one row has no measurement here | 4.16527 ± 0.0141495 (W 0.00894275) | 4.05143 ± 0.0184878 (W 0.00530135) | - | · | - | `*` one row has no measurement here | 2.28856 ± 0.00840858 (W 0.0109333) | 2.27103 ± 0.0162262 (W 0.352807) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.9226 ± 0.0203183 (W 0.0338548) | 15.8242 ± 0.0156884 (W 0.0298813) | - | · | - | `*` one row has no measurement here | 4.16275 ± 0.0090853 (W 0.00602042) | 4.05978 ± 0.0118054 (W 0.00394266) | - | · | - | `*` one row has no measurement here | 2.29303 ± 0.0121967 (W 0.0108824) | 2.81379 ± 0.362388 (W 0.382003) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.55234 ± 0.00356868 (W 0.0020335) | 0.565145 ± 0.00709807 (W 0.00193335) | - | · | - | `*` one row has no measurement here | 0.384829 ± 0.00379605 (W 0.00202623) | 0.158556 ± 0.00258314 (W 0.00180174) | - | 🔴 faer-fork 2.43× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.401308 ± 0.00163354 (W 0.00590784) | 0.13435 ± 0.00960731 (W 0.00786933) | - | 🔴 faer-fork 2.99× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.555678 ± 0.00210812 (W 0.00195637) | 0.554345 ± 0.00595127 (W 0.00163597) | - | · | - | `*` one row has no measurement here | 0.386301 ± 0.0015358 (W 0.00202317) | 0.158626 ± 0.000948271 (W 0.000978352) | - | 🔴 faer-fork 2.44× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.403964 ± 0.00579229 (W 0.00494161) | 0.145892 ± 0.0024709 (W 0.00675841) | - | 🔴 faer-fork 2.77× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 34.9656 ± 0.139817 (W 0.0322095) | 35.0011 ± 0.0607435 (W 0.0272727) | - | · | - | `*` one row has no measurement here | 22.2608 ± 0.110278 (W 0.0153706) | 9.34788 ± 0.0463508 (W 0.0321637) | - | 🔴 faer-fork 2.38× slower than `faer-upstream` | - | `*` one row has no measurement here | 20.691 ± 1.04062 (W 0.0174949) | 6.65515 ± 0.0415904 (W 0.73489) | - | 🔴 faer-fork 3.11× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.1826 ± 0.145636 (W 0.0313462) | 35.3421 ± 0.892824 (W 0.129988) | - | · | - | `*` one row has no measurement here | 22.3733 ± 0.0250044 (W 0.0243908) | 9.38307 ± 0.0401757 (W 0.0220821) | - | 🔴 faer-fork 2.38× slower than `faer-upstream` | - | `*` one row has no measurement here | 20.767 ± 0.975886 (W 0.0303086) | 6.60586 ± 0.95296 (W 0.915123) | - | 🔴 faer-fork 3.14× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007123 ± 0.000103923 (W 4.95712e-05) | 0.007163 ± 0.000109697 (W 8.02079e-05) | 0.009618 ± 5.50757e-05 (W 5.60999e-05) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007123 ± 8e-05 (W 4.06362e-05) | 0.007053 ± 4.58258e-05 (W 6.48089e-05) | 0.009648 ± 9.02053e-05 (W 9.27858e-05) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007244 ± 0.000110259 (W 8.6569e-05) | 0.007114 ± 8.41249e-05 (W 0.00014431) | 0.009598 ± 8.73689e-05 (W 5.92132e-05) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026129 ± 5.13842e-05 (W 0.000195134) | 0.026359 ± 0.00059935 (W 0.000141263) | 0.033482 ± 0.000134859 (W 9.0555e-05) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.026199 ± 0.00010504 (W 0.000190762) | 0.030076 ± 0.000205183 (W 0.00101769) | 0.033593 ± 0.0002257 (W 9.06433e-05) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.025979 ± 0.000408934 (W 0.000122079) | 0.030307 ± 0.000273332 (W 0.00038492) | 0.033342 ± 0.000211842 (W 0.0015112) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.063868 ± 0.00164607 (W 0.0020839) | 0.063799 ± 0.00169649 (W 0.00038693) | 0.074038 ± 0.000285459 (W 0.000129624) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` | `!` between-start range over 5% | 0.063458 ± 0.000256922 (W 0.002292) | 0.071444 ± 0.000846467 (W 0.00250869) | 0.073667 ± 0.000159879 (W 0.00131691) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 0.063619 ± 0.000551126 (W 0.00221795) | 0.071423 ± 0.000775657 (W 0.00224415) | 0.073928 ± 0.000284501 (W 0.00122962) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.147406 ± 0.00176198 (W 0.00211763) | 0.14476 ± 0.00141893 (W 0.00150683) | 0.132267 ± 0.00025644 (W 0.00116904) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 0.115835 ± 0.00135212 (W 0.00153106) | 0.130985 ± 0.00329308 (W 0.00336608) | 0.132858 ± 0.000587056 (W 0.000199785) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 0.116106 ± 0.000789742 (W 0.00125098) | 0.1288 ± 0.000472187 (W 0.000788051) | 0.132447 ± 0.000561697 (W 0.000117983) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 0.697941 ± 0.114862 (W 0.00332139) | 0.699465 ± 0.115813 (W 0.00228795) | 0.816497 ± 0.00175923 (W 0.00171905) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.533281 ± 0.00545321 (W 0.00388361) | 0.636342 ± 0.0110351 (W 0.0153134) | 0.334654 ± 0.00334268 (W 0.00117341) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.516355 ± 0.00233239 (W 0.00225427) | 0.63156 ± 0.0187343 (W 0.0221152) | 0.31626 ± 0.0040212 (W 0.0021453) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔴 faer-fork 1.63× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n512/b1` | 6.12469 ± 0.00794162 (W 0.00333333) | 6.13302 ± 0.0165099 (W 0.0122835) | 5.19451 ± 0.00539681 (W 0.00681622) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 2.77831 ± 0.0059255 (W 0.00869474) | 3.2099 ± 0.0886724 (W 0.0790922) | 1.66719 ± 0.00953291 (W 0.003868) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.67× slower than `lapack-mkl` |  | 2.53854 ± 0.0128576 (W 0.00815427) | 2.9171 ± 0.0343583 (W 0.0552211) | 1.25512 ± 0.00659707 (W 0.00725649) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.383734 ± 0.000857768 (W 0.00148032) | 0.382842 ± 0.00181453 (W 0.00217399) | 0.286152 ± 0.000263665 (W 0.00186332) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 0.361563 ± 0.00168763 (W 0.00113974) | 0.357487 ± 0.00278626 (W 0.00163279) | 0.287337 ± 0.00141934 (W 0.002359) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.355934 ± 1.24121 (W 0.00328655) | 0.35494 ± 0.00159963 (W 0.00275685) | 0.287807 ± 0.0015731 (W 0.0015777) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1` | 13.2346 ± 0.0387609 (W 0.024861) | 13.225 ± 0.0269948 (W 0.0188907) | 11.7341 ± 0.00421866 (W 0.0148179) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 7.00266 ± 0.00550122 (W 0.0165842) | 7.00481 ± 0.0103252 (W 0.0183081) | 11.7318 ± 0.0126584 (W 0.012842) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 6.19259 ± 0.0059885 (W 0.0175845) | 6.14823 ± 0.00994792 (W 0.0245383) | 3.18957 ± 0.0173798 (W 0.00704989) | · | 🔴 faer-fork 1.94× slower than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 13.2892 ± 0.0561817 (W 0.019256) | 13.2655 ± 0.0248346 (W 0.0364409) | 210.04 ± 0.224497 (W 0.119246) | · | 🔵 faer-fork 15.81× faster than `lapack-mkl` |  | 4.08177 ± 0.0222743 (W 0.00846012) | 5.36721 ± 0.232216 (W 0.388039) | 5.48938 ± 0.0250634 (W 0.00815382) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 2.57732 ± 0.00661283 (W 0.0082702) | 3.30165 ± 0.025522 (W 0.0805828) | 3.20456 ± 0.00347776 (W 0.00862237) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.314541 ± 0.000126176 (W 0.0019333) | 0.312253 ± 0.000875002 (W 0.00172667) | 3.12941 ± 0.0012552 (W 0.00341237) | · | 🔵 faer-fork 9.95× faster than `lapack-mkl` |  | 0.117941 ± 0.000318002 (W 0.0014269) | 0.166411 ± 0.00502891 (W 0.0193842) | 0.244478 ± 0.00951726 (W 0.00266831) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔵 faer-fork 2.07× faster than `lapack-mkl` | `!` between-start range over 5% | 0.09022 ± 0.000312606 (W 0.000618188) | 0.13845 ± 0.000524747 (W 0.003589) | 0.135389 ± 0.00153718 (W 0.00123957) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01039 ± 0.00042336 (W 3.83562e-05) | 0.01074 ± 0.000115902 (W 3.08221e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.010269 ± 0.000363943 (W 9.18651e-05) | 0.010199 ± 0.000210587 (W 5.92056e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.010059 ± 0.000145258 (W 3.70135e-05) | 0.01033 ± 0.000248308 (W 6.18061e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.046497 ± 0.000164986 (W 0.000214961) | 0.045916 ± 0.000100732 (W 0.000106617) | - | · | - | `*` one row has no measurement here | 0.046257 ± 0.000200001 (W 0.000312066) | 0.045354 ± 0.000392616 (W 0.000230431) | - | · | - | `*` one row has no measurement here | 0.045876 ± 0.000509124 (W 0.00014886) | 0.045184 ± 0.00037705 (W 0.000154542) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.132328 ± 0.00137146 (W 0.00201369) | 0.132666 ± 0.00147912 (W 0.00221568) | - | · | - | `*` one row has no measurement here | 0.127797 ± 0.00201786 (W 0.00138601) | 0.127877 ± 0.0026398 (W 0.00216381) | - | · | - | `*` one row has no measurement here | 0.131604 ± 0.00252929 (W 0.00223113) | 0.132317 ± 0.00333525 (W 0.00151161) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.287774 ± 0.00305787 (W 0.00174892) | 0.289948 ± 0.00115162 (W 0.00205525) | - | · | - | `*` one row has no measurement here | 0.287848 ± 0.000821901 (W 0.00209843) | 0.288739 ± 0.000726909 (W 0.0018916) | - | · | - | `*` one row has no measurement here | 0.289331 ± 0.000620436 (W 0.0026538) | 0.288647 ± 0.000822716 (W 0.00224355) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.6246 ± 0.0143749 (W 0.00972075) | 2.62764 ± 0.0128333 (W 0.00478893) | - | · | - | `*` one row has no measurement here | 2.03975 ± 0.00692274 (W 0.0109024) | 2.61733 ± 0.0115959 (W 0.00719895) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.97756 ± 0.00507136 (W 0.00782408) | 2.61346 ± 0.00445331 (W 0.00526072) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.4765 ± 0.248331 (W 0.0553734) | 21.4774 ± 0.260913 (W 0.0486604) | - | · | - | `*` one row has no measurement here | 11.6076 ± 0.624977 (W 0.0173297) | 14.332 ± 0.103166 (W 0.0224416) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 10.4628 ± 0.000606054 (W 0.0218937) | 13.451 ± 0.140453 (W 0.0122064) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.730649 ± 0.000978528 (W 0.00245239) | 0.728185 ± 0.00200295 (W 0.00251642) | - | · | - | `*` one row has no measurement here | 0.532002 ± 0.00445456 (W 0.00949658) | 0.730856 ± 0.00180203 (W 0.00258685) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.517877 ± 0.00030178 (W 0.00375284) | 0.726988 ± 0.00419737 (W 0.00294133) | - | 🔵 faer-fork 1.40× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 46.8215 ± 0.530062 (W 0.102628) | 46.6063 ± 0.438148 (W 0.0792017) | - | · | - | `*` one row has no measurement here | 14.5347 ± 0.131255 (W 0.0391955) | 14.8263 ± 0.0348717 (W 0.0281943) | - | · | - | `*` one row has no measurement here | 9.83754 ± 0.112678 (W 0.0670179) | 10.1633 ± 0.0940006 (W 0.0235652) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 73.0942 ± 1.58681 (W 0.114165) | 74.3107 ± 1.645 (W 0.225786) | - | · | - | `*` one row has no measurement here | 30.4134 ± 0.0777515 (W 0.0622253) | 31.324 ± 0.00854737 (W 0.0799481) | - | · | - | `*` one row has no measurement here | 24.942 ± 0.0221791 (W 0.0958434) | 25.9732 ± 0.0242009 (W 0.0369381) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.0555 ± 0.00620545 (W 0.00626046) | 1.05581 ± 0.0105262 (W 0.00642317) | - | · | - | `*` one row has no measurement here | 0.760225 ± 0.00318202 (W 0.0021147) | 1.04757 ± 0.0108578 (W 0.00291415) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.727643 ± 0.000594028 (W 0.00484498) | 1.05183 ± 0.00232487 (W 0.00343067) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003376 ± 6.28517e-05 (W 3.01032e-05) | 0.003396 ± 0.000170978 (W 3.08221e-05) | 0.003376 ± 2.51661e-05 (W 3.18795e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003356 ± 4.04145e-05 (W 2.8464e-05) | 0.003086 ± 0.000176163 (W 1.94936e-05) | 0.003396 ± 1.76163e-05 (W 2.87785e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003306 ± 1.18462e-05 (W 3.11641e-05) | 0.003095 ± 0.000148224 (W 2.54951e-05) | 0.003396 ± 4.0501e-05 (W 2.14079e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014617 ± 0.0017489 (W 5.50454e-05) | 0.016691 ± 0.00108437 (W 3.50714e-05) | 0.014126 ± 4.93288e-05 (W 3.88497e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.01643 ± 0.000205986 (W 4.93984e-05) | 0.014648 ± 0.00131538 (W 2.70185e-05) | 0.014126 ± 0.000141811 (W 2.90052e-05) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.016471 ± 0.000139237 (W 6.001e-05) | 0.014757 ± 0.00102441 (W 6.71439e-05) | 0.014187 ± 7.55667e-05 (W 3.25008e-05) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.028002 ± 0.00125304 (W 4.81788e-05) | 0.03248 ± 0.00141166 (W 9.07193e-05) | 0.038291 ± 0.000385462 (W 0.00146734) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` | `!` between-start range over 5% | 0.032942 ± 0.00226377 (W 0.000659246) | 0.036138 ± 0.00163272 (W 0.000529554) | 0.038122 ± 0.000407784 (W 9.93086e-05) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.034905 ± 0.000798331 (W 0.000298085) | 0.036969 ± 0.00113829 (W 0.000504339) | 0.038031 ± 0.000161658 (W 4.4891e-05) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.063819 ± 0.00214112 (W 6.80441e-05) | 0.060353 ± 0.000152753 (W 0.000111249) | 0.093124 ± 0.00109268 (W 0.000931503) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5% | 0.06439 ± 0.00227819 (W 0.00048945) | 0.07017 ± 0.00334761 (W 0.00209577) | 0.091881 ± 0.000770445 (W 0.00185908) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` | `!` between-start range over 5% | 0.064019 ± 0.000613472 (W 0.000619577) | 0.063118 ± 0.00238466 (W 0.00123449) | 0.093484 ± 0.000719529 (W 0.00148754) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.318155 ± 0.00491618 (W 0.00174365) | 0.317593 ± 0.000781871 (W 0.00216361) | 0.458405 ± 0.011464 (W 0.00416513) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.235911 ± 0.00738864 (W 0.00405388) | 0.300698 ± 0.00276453 (W 0.0150195) | 0.276607 ± 0.00664571 (W 0.0112479) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5% | 0.239926 ± 0.00155085 (W 0.0023052) | 0.285924 ± 0.0312392 (W 0.0203099) | 0.26913 ± 0.00154379 (W 0.00403574) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n512/b1` | 2.06462 ± 0.00268733 (W 0.00208708) | 2.05888 ± 0.0153748 (W 0.00321504) | 3.39244 ± 0.0465317 (W 0.00868629) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  | 0.958101 ± 0.00310245 (W 0.00503333) | 1.11929 ± 0.0302929 (W 0.0232951) | 1.60201 ± 0.0262964 (W 0.0151557) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.67× faster than `lapack-mkl` | `!` between-start range over 5% | 0.840208 ± 0.00574913 (W 0.00307641) | 1.01382 ± 0.00913958 (W 0.0319212) | 1.08375 ± 0.0262486 (W 0.0149134) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000742 ± 3.76431e-05 (W 1.62542e-05) | 0.000791 ± 0.000172357 (W 2.12132e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000802 ± 1.51767e-05 (W 2.90052e-05) | 0.000791 ± 5.7735e-06 (W 2.12203e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000811 ± 2.3388e-05 (W 2.89689e-05) | 0.000772 ± 1.95021e-05 (W 2.15244e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001713 ± 6.1403e-05 (W 2.9399e-05) | 0.001743 ± 9.71253e-05 (W 1.62265e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001863 ± 5.19615e-05 (W 4.17888e-05) | 0.001763 ± 0.000249039 (W 3.48167e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001904 ± 0.000309559 (W 3.56539e-05) | 0.001773 ± 3.27159e-05 (W 2.71348e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002885 ± 0.000139644 (W 3.90551e-05) | 0.002855 ± 0.000205598 (W 2.60768e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003256 ± 0.000165227 (W 4.74046e-05) | 0.003036 ± 0.000292354 (W 3.6813e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003166 ± 0.000115902 (W 4.76445e-05) | 0.002976 ± 6.7159e-05 (W 4.29209e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004739 ± 0.000232152 (W 4.88191e-05) | 0.00506 ± 0.000366042 (W 3.86044e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004959 ± 0.000110259 (W 4.80229e-05) | 0.004889 ± 0.000339112 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004439 ± 0.000720696 (W 5.70903e-05) | 0.004188 ± 0.000433705 (W 4.82701e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.013005 ± 0.000786156 (W 0.000102982) | 0.013265 ± 0.000547352 (W 0.000165892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013074 ± 0.0009772 (W 5.5958e-05) | 0.012684 ± 0.000607247 (W 0.000145349) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013094 ± 0.00106293 (W 7.52549e-05) | 0.011642 ± 0.000901916 (W 7.1624e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.04817 ± 0.00451367 (W 0.000294855) | 0.047519 ± 0.0033198 (W 0.000201668) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.036528 ± 0.00250748 (W 0.000443087) | 0.035846 ± 0.00247013 (W 0.000418383) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.034214 ± 0.00191884 (W 0.000254514) | 0.033823 ± 0.00157439 (W 0.000314469) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008215 ± 0.000147309 (W 5.43434e-05) | 0.008295 ± 0.000140358 (W 0.000115758) | 0.009698 ± 5.56776e-05 (W 4.09878e-05) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008025 ± 4.50925e-05 (W 4.81477e-05) | 0.007894 ± 0.000190132 (W 0.000142531) | 0.009658 ± 0.000165227 (W 5.48288e-05) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008275 ± 0.00026142 (W 4.48018e-05) | 0.007995 ± 0.000308594 (W 0.000132903) | 0.009738 ± 4.55741e-05 (W 2.17761e-05) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02674 ± 0.000446723 (W 0.000131367) | 0.02656 ± 0.000246002 (W 0.000145111) | 0.033182 ± 9.26661e-05 (W 6.6025e-05) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.02665 ± 0.000244909 (W 0.000122801) | 0.029224 ± 0.000492065 (W 0.000690372) | 0.033272 ± 7e-05 (W 5.14782e-05) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.02715 ± 0.00032078 (W 0.000137225) | 0.030146 ± 0.00032773 (W 0.000207966) | 0.033533 ± 0.00017493 (W 8.54354e-05) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.067836 ± 0.00150715 (W 0.00249996) | 0.066524 ± 0.00193355 (W 0.0026688) | 0.072996 ± 7.53459e-05 (W 0.000124997) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` | `!` between-start range over 5% | 0.065041 ± 0.000377361 (W 0.000267769) | 0.063858 ± 0.000444457 (W 0.000437526) | 0.073197 ± 0.000374257 (W 0.000116817) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 0.065121 ± 0.000364016 (W 0.00245831) | 0.073077 ± 0.00072263 (W 0.00240351) | 0.073096 ± 0.000112073 (W 0.00177043) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111527 ± 0.000454894 (W 0.000238399) | 0.112941 ± 0.000718234 (W 0.00120908) | 0.131465 ± 0.000410537 (W 0.00148253) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.11287 ± 0.000643709 (W 0.00145152) | 0.124512 ± 0.00377546 (W 0.00323098) | 0.131315 ± 0.000802166 (W 0.00111527) | 🔵 faer-fork 1.10× faster than `faer-upstream` (marginal: spread 0.63 of the difference) | 🔵 faer-fork 1.16× faster than `lapack-mkl` | `!` between-start range over 5% | 0.113382 ± 0.000532482 (W 0.000897718) | 0.122408 ± 0.00145373 (W 0.0014783) | 0.131365 ± 0.00051341 (W 0.000232375) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.663822 ± 0.00523418 (W 0.00330564) | 0.669779 ± 0.00282577 (W 0.00205137) | 0.81285 ± 0.00182391 (W 0.00239581) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.501115 ± 0.00320527 (W 0.00139586) | 0.573209 ± 0.00225423 (W 0.0113965) | 0.315208 ± 0.000746277 (W 0.00152092) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.477652 ± 0.00199052 (W 0.00207186) | 0.579182 ± 0.0230033 (W 0.0210726) | 0.302043 ± 0.00586649 (W 0.00219709) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1` | 6.05015 ± 0.0212162 (W 0.00688129) | 6.04292 ± 0.0295892 (W 0.00598672) | 5.2084 ± 0.0164995 (W 0.0082708) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 2.45516 ± 0.0058545 (W 0.00538264) | 2.74254 ± 0.0475382 (W 0.0956914) | 1.61697 ± 0.0316078 (W 0.00412041) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  | 2.20683 ± 0.00975762 (W 0.00452164) | 2.57628 ± 0.0210881 (W 0.0463613) | 1.26007 ± 0.00911008 (W 0.00643089) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.018294 ± 5.7735e-06 (W 8.91527e-05) | 0.018164 ± 4.63717e-05 (W 5.97018e-05) | 0.011542 ± 0.000118773 (W 8.90691e-05) | · | 🔴 faer-fork 1.58× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.018635 ± 0.000101489 (W 8.72938e-05) | 0.031659 ± 0.000464165 (W 0.00149692) | 0.011581 ± 0.000101933 (W 3.38571e-05) | 🔵 faer-fork 1.70× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.018484 ± 2.46374e-05 (W 7.06201e-05) | 0.038752 ± 0.00033839 (W 0.000425871) | 0.011531 ± 8.6122e-05 (W 4.74342e-05) | 🔵 faer-fork 2.10× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.07478 ± 0.000309246 (W 0.000921952) | 0.074909 ± 0.000340515 (W 0.00023998) | 0.289542 ± 5.46168e-05 (W 0.00129741) | · | 🔵 faer-fork 3.87× faster than `lapack-mkl` |  | 0.077194 ± 0.000264258 (W 0.00157298) | 0.145653 ± 0.00149486 (W 0.00167112) | 0.05862 ± 0.000396108 (W 0.000131588) | 🔵 faer-fork 1.89× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 0.076363 ± 0.000289719 (W 0.000244252) | 0.185866 ± 0.000357506 (W 0.00230498) | 0.057668 ± 0.000396369 (W 0.000100896) | 🔵 faer-fork 2.43× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.165679 ± 0.000833992 (W 0.000904005) | 0.165008 ± 0.000615183 (W 0.00122233) | 0.92938 ± 0.000361389 (W 0.000978396) | · | 🔵 faer-fork 5.61× faster than `lapack-mkl` |  | 0.158624 ± 0.000165264 (W 0.00115002) | 0.290422 ± 0.00297668 (W 0.00227927) | 0.176186 ± 0.00104008 (W 0.00161759) | 🔵 faer-fork 1.83× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.156683 ± 0.000987676 (W 0.000276307) | 0.368397 ± 0.00310723 (W 0.00292096) | 0.17665 ± 0.000223893 (W 0.00154803) | 🔵 faer-fork 2.35× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.279543 ± 0.0012286 (W 0.00102314) | 0.280251 ± 0.000272566 (W 0.00148133) | 0.332642 ± 0.000873002 (W 0.00240083) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.239307 ± 0.00131735 (W 0.00140243) | 0.42294 ± 0.00356658 (W 0.00224253) | 0.182509 ± 0.00207534 (W 0.00117731) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 0.233905 ± 0.00075172 (W 0.00196979) | 0.531933 ± 0.0185581 (W 0.00325616) | 0.145562 ± 0.00154626 (W 0.00168664) | 🔵 faer-fork 2.27× faster than `faer-upstream` | 🔴 faer-fork 1.61× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.38062 ± 0.00446254 (W 0.00233874) | 1.37535 ± 0.000690731 (W 0.00216885) | 1.90304 ± 0.00778584 (W 0.00461317) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.862051 ± 0.00701803 (W 0.00216759) | 1.32204 ± 0.0108098 (W 0.00411598) | 0.625817 ± 0.00238804 (W 0.00227733) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 0.770828 ± 0.00696282 (W 0.00202154) | 1.56947 ± 0.0399566 (W 0.00525656) | 0.546721 ± 0.0018163 (W 0.00186079) | 🔵 faer-fork 2.04× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 7.94318 ± 0.0200198 (W 0.00487358) | 8.00038 ± 0.0433735 (W 0.00586014) | 13.4602 ± 0.123457 (W 0.0246802) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 3.48655 ± 0.0150833 (W 0.0037356) | 4.43348 ± 0.00495153 (W 0.00828218) | 3.70275 ± 0.00439129 (W 0.0061524) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 2.75773 ± 0.00620747 (W 0.00311847) | 4.7847 ± 0.0547917 (W 0.0278401) | 2.24514 ± 0.0135235 (W 0.00243905) | 🔵 faer-fork 1.74× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.795345 ± 0.00818906 (W 0.00213192) | 0.788898 ± 0.0125739 (W 0.00204915) | 0.761931 ± 0.00105978 (W 0.0037778) | · | · |  | 0.760354 ± 0.00818814 (W 0.00274715) | 0.837303 ± 0.0109247 (W 0.00279478) | 0.416307 ± 0.00601783 (W 0.0092242) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 0.774296 ± 0.00997632 (W 0.00346908) | 0.933764 ± 0.00715082 (W 0.00625065) | 0.304509 ± 0.0026539 (W 0.00334982) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 2.54× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 25.9691 ± 0.0248952 (W 0.0272297) | 25.9695 ± 0.0355371 (W 0.0258085) | 28.9718 ± 0.0243186 (W 0.0260468) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 20.4455 ± 0.245056 (W 0.0236664) | 15.6143 ± 0.264696 (W 0.0358972) | 11.1532 ± 0.167643 (W 0.0921967) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 19.8395 ± 0.0419434 (W 0.0371891) | 16.429 ± 0.139616 (W 0.0664827) | 6.5563 ± 0.0315175 (W 0.0598618) | 🔴 faer-fork 1.21× slower than `faer-upstream` | 🔴 faer-fork 3.03× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 25.577 ± 0.530391 (W 0.110619) | 25.3743 ± 0.132378 (W 0.0423276) | 52.0977 ± 0.659239 (W 0.238429) | · | 🔵 faer-fork 2.04× faster than `lapack-mkl` |  | 6.62762 ± 0.00878428 (W 0.0106506) | 6.98533 ± 0.0362311 (W 0.022434) | 11.4073 ± 0.00879935 (W 0.0153366) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 3.63554 ± 0.00775723 (W 0.00694309) | 5.31921 ± 0.0322571 (W 0.0841266) | 5.95368 ± 0.0171302 (W 0.00682203) | 🔵 faer-fork 1.46× faster than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.566136 ± 0.00349873 (W 0.00163681) | 0.564271 ± 0.00351208 (W 0.00190684) | 6.29206 ± 0.00486506 (W 0.00315571) | · | 🔵 faer-fork 11.11× faster than `lapack-mkl` |  | 0.203243 ± 0.000385031 (W 0.00122868) | 0.259825 ± 0.00284166 (W 0.00161499) | 0.370565 ± 0.00183201 (W 0.00189511) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.82× faster than `lapack-mkl` |  | 0.156358 ± 0.00252158 (W 0.00110937) | 0.313798 ± 0.00551132 (W 0.00414387) | 0.216176 ± 0.000260081 (W 0.00189417) | 🔵 faer-fork 2.01× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.03198 ± 3.15753e-05 (W 8.20811e-05) | 0.03226 ± 0.000217945 (W 0.000152362) | 0.02156 ± 8e-05 (W 8.70069e-05) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 0.032722 ± 8.54225e-05 (W 0.000172593) | 0.045415 ± 0.000300307 (W 0.00048708) | 0.021359 ± 0.000248336 (W 5.5779e-05) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 0.032771 ± 8.94446e-05 (W 0.000115794) | 0.053159 ± 0.000285932 (W 0.000905522) | 0.021521 ± 0.000203299 (W 6.14003e-05) | 🔵 faer-fork 1.62× faster than `faer-upstream` | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.116527 ± 0.000220749 (W 0.000259153) | 0.115816 ± 0.000291433 (W 0.000470629) | 0.115254 ± 0.000741946 (W 0.000197044) | · | · |  | 0.118331 ± 0.000320169 (W 0.00131573) | 0.182461 ± 0.00104521 (W 0.00173992) | 0.128309 ± 0.00108082 (W 0.0014826) | 🔵 faer-fork 1.54× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.11759 ± 0.000317884 (W 0.00031269) | 0.226274 ± 0.000941145 (W 0.00195834) | 0.138488 ± 0.000440774 (W 0.00144947) | 🔵 faer-fork 1.92× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |
| `qr/n96/b1` | 0.291911 ± 0.00150104 (W 0.00189214) | 0.288605 ± 0.00135532 (W 0.00268725) | 0.341443 ± 0.00108129 (W 0.0010281) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 0.270524 ± 0.000931406 (W 0.00306254) | 0.385298 ± 0.0137555 (W 0.00229041) | 0.304249 ± 0.00636147 (W 0.00306596) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5% | 0.261169 ± 0.00190248 (W 0.00236605) | 0.473974 ± 0.00698461 (W 0.0056684) | 0.314659 ± 0.00183482 (W 0.0042337) | 🔵 faer-fork 1.81× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.493871 ± 0.000682991 (W 0.00210422) | 0.493451 ± 0.00180143 (W 0.00278363) | 0.676096 ± 0.0250973 (W 0.00278522) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` | `!` between-start range over 5% | 0.375648 ± 0.000499297 (W 0.00142531) | 0.544347 ± 0.00582369 (W 0.00284464) | 0.458235 ± 0.0220808 (W 0.00250615) | 🔵 faer-fork 1.45× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5% | 0.355563 ± 0.00122056 (W 0.00189348) | 0.680943 ± 0.00968393 (W 0.00399139) | 0.413431 ± 0.000899855 (W 0.0037783) | 🔵 faer-fork 1.92× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |
| `qr/n256/b1` | 2.78664 ± 0.00255229 (W 0.00308196) | 2.78453 ± 0.00232105 (W 0.00277151) | 4.30614 ± 0.0271876 (W 0.0135417) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 1.34511 ± 0.00322455 (W 0.0032372) | 1.81022 ± 0.00600194 (W 0.00485737) | 2.21881 ± 0.0214207 (W 0.00567254) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 1.10986 ± 0.00317857 (W 0.0019782) | 2.1112 ± 0.0302464 (W 0.0115654) | 2.0471 ± 0.0115858 (W 0.00829967) | 🔵 faer-fork 1.90× faster than `faer-upstream` | 🔵 faer-fork 1.84× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 19.6143 ± 0.0197124 (W 0.0266244) | 19.6546 ± 0.054259 (W 0.0220659) | 30.4987 ± 0.270431 (W 0.0423648) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 7.96535 ± 0.0200668 (W 0.00368737) | 8.92031 ± 0.923667 (W 0.0123956) | 13.2394 ± 0.0329707 (W 0.0171822) | · | 🔵 faer-fork 1.66× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 6.12684 ± 0.907919 (W 0.00857733) | 7.50467 ± 0.34696 (W 0.470201) | 10.4866 ± 0.0735108 (W 0.0190364) | · | 🔵 faer-fork 1.71× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.47047 ± 0.00508947 (W 0.00181143) | 1.4613 ± 0.0159759 (W 0.003647) | 1.573 ± 0.00151648 (W 0.00297507) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 1.28214 ± 0.00394564 (W 0.00295356) | 1.07342 ± 0.0287796 (W 0.0362857) | 0.991251 ± 0.00205738 (W 0.00675986) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 1.324 ± 0.00438917 (W 0.00366827) | 1.16798 ± 0.00437502 (W 0.0279107) | 0.848098 ± 0.00200452 (W 0.00289683) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 68.122 ± 2.54977 (W 0.0751964) | 68.3115 ± 2.81384 (W 0.290728) | 69.6582 ± 0.211311 (W 0.075899) | · | · | `!` between-start range over 5% | 47.0498 ± 0.0422776 (W 0.029576) | 28.2705 ± 0.0258025 (W 0.0431349) | 27.0004 ± 0.210794 (W 0.0345832) | 🔴 faer-fork 1.66× slower than `faer-upstream` | 🔴 faer-fork 1.74× slower than `lapack-mkl` |  | 44.6463 ± 0.0351501 (W 0.150776) | 26.9722 ± 0.34087 (W 0.383182) | 19.3032 ± 0.197748 (W 0.0436404) | 🔴 faer-fork 1.66× slower than `faer-upstream` | 🔴 faer-fork 2.31× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 27.9544 ± 0.208478 (W 0.100143) | 27.5975 ± 0.0882238 (W 0.0582663) | 67.1342 ± 1.09122 (W 0.18685) | · | 🔵 faer-fork 2.40× faster than `lapack-mkl` |  | 7.59495 ± 0.0380758 (W 0.0190138) | 8.00089 ± 0.0254555 (W 0.0190599) | 25.3128 ± 1.12762 (W 0.0505533) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 3.33× faster than `lapack-mkl` | `!` between-start range over 5% | 4.41089 ± 0.00961835 (W 0.00901986) | 6.40258 ± 0.194315 (W 0.282875) | 19.7246 ± 0.0428666 (W 0.0492843) | 🔵 faer-fork 1.45× faster than `faer-upstream` | 🔵 faer-fork 4.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.629716 ± 0.00280593 (W 0.00238729) | 0.628644 ± 0.00280069 (W 0.00201903) | 1.4031 ± 0.0139022 (W 0.00230061) | · | 🔵 faer-fork 2.23× faster than `lapack-mkl` |  | 0.26132 ± 0.000783273 (W 0.00206935) | 0.321079 ± 0.00113509 (W 0.00180703) | 0.689946 ± 0.00468891 (W 0.0254472) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 2.64× faster than `lapack-mkl` |  | 0.214053 ± 0.00121909 (W 0.00134038) | 0.383396 ± 0.0042628 (W 0.00630357) | 0.497532 ± 0.0514751 (W 0.00536191) | 🔵 faer-fork 1.79× faster than `faer-upstream` | 🔵 faer-fork 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.142607 ± 0.000189331 (W 0.00119789) | 0.142273 ± 0.000360883 (W 0.000975843) | 0.059371 ± 4.98698e-05 (W 0.000102324) | · | 🔴 faer-fork 2.40× slower than `lapack-mkl` |  | 0.142245 ± 0.000228226 (W 0.00125802) | 0.142375 ± 0.000540678 (W 0.0011477) | 0.059341 ± 7.77839e-05 (W 4.94085e-05) | · | 🔴 faer-fork 2.40× slower than `lapack-mkl` |  | 0.142254 ± 0.000110609 (W 0.00134611) | 0.142255 ± 0.000694231 (W 0.000135942) | 0.059321 ± 0.000110123 (W 0.000147072) | · | 🔴 faer-fork 2.40× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.538818 ± 0.000843245 (W 0.00129311) | 0.535303 ± 0.00325537 (W 0.00172345) | 0.254602 ± 0.000601187 (W 0.00116712) | · | 🔴 faer-fork 2.12× slower than `lapack-mkl` |  | 0.535683 ± 0.000784799 (W 0.0018017) | 0.535303 ± 0.000223272 (W 0.00178887) | 0.259922 ± 0.00157994 (W 0.001786) | · | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  | 0.537532 ± 0.00371477 (W 0.00216015) | 0.535883 ± 0.00113538 (W 0.00201358) | 0.257983 ± 0.000817134 (W 0.00151548) | · | 🔴 faer-fork 2.08× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.19108 ± 0.000816059 (W 0.00103803) | 1.18637 ± 0.00277673 (W 0.00163938) | 0.608565 ± 0.00152275 (W 0.00140967) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 1.19114 ± 0.00202185 (W 0.00158455) | 1.18976 ± 0.000683194 (W 0.00161777) | 0.606151 ± 0.00477897 (W 0.00155242) | · | 🔴 faer-fork 1.97× slower than `lapack-mkl` |  | 1.18992 ± 0.000892092 (W 0.00145331) | 1.19008 ± 0.00381277 (W 0.00114121) | 0.597915 ± 0.00396559 (W 0.0016752) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.61156 ± 0.0038631 (W 0.00242274) | 2.61224 ± 0.00553218 (W 0.0026588) | 1.15819 ± 0.00373425 (W 0.00249463) | · | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 2.11652 ± 0.0059558 (W 0.00557217) | 2.11415 ± 0.00198573 (W 0.00192943) | 1.12857 ± 0.0083485 (W 0.002861) | · | 🔴 faer-fork 1.88× slower than `lapack-mkl` |  | 2.1166 ± 0.010519 (W 0.00152225) | 2.11846 ± 0.00179991 (W 0.00276531) | 1.13073 ± 0.00920742 (W 0.00306655) | · | 🔴 faer-fork 1.87× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.2941 ± 0.0182908 (W 0.0131918) | 12.2667 ± 0.0176455 (W 0.0196539) | 6.84358 ± 0.053482 (W 0.00860615) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  | 10.4256 ± 0.0312945 (W 0.0142286) | 10.2673 ± 0.0249378 (W 0.0247877) | 6.15353 ± 0.0324489 (W 0.00915676) | · | 🔴 faer-fork 1.69× slower than `lapack-mkl` |  | 10.5675 ± 0.0231489 (W 0.0109238) | 10.355 ± 0.0134839 (W 0.00982605) | 5.99329 ± 0.0362429 (W 0.0080974) | · | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 65.2622 ± 0.213827 (W 0.0377688) | 65.204 ± 0.211925 (W 0.0340703) | 47.3117 ± 0.556883 (W 0.0327436) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 40.9378 ± 0.0838123 (W 0.0267091) | 40.894 ± 0.0566816 (W 0.0304859) | 25.6685 ± 0.0296623 (W 0.0326441) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 39.3874 ± 0.168506 (W 0.0519245) | 39.3096 ± 0.107524 (W 0.0520695) | 22.411 ± 0.0415241 (W 0.029945) | · | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.41251 ± 0.00160512 (W 0.00289563) | 1.40642 ± 0.0030277 (W 0.00324995) | 1.23652 ± 0.00121144 (W 0.00446153) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 1.37529 ± 0.0018334 (W 0.00227069) | 1.44842 ± 0.00281915 (W 0.00348898) | 0.905575 ± 0.00678109 (W 0.00301466) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  | 1.39639 ± 0.00154366 (W 0.00341939) | 1.55102 ± 0.00610714 (W 0.00376118) | 0.791553 ± 0.00234584 (W 0.00296077) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 39.3398 ± 0.0515472 (W 0.42491) | 39.0373 ± 0.00847893 (W 0.0332764) | 40.3491 ± 0.0938391 (W 0.0374373) | · | · |  | 32.035 ± 0.0407185 (W 0.043174) | 26.8662 ± 0.0318113 (W 0.0247041) | 20.8404 ± 0.108343 (W 0.0707513) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` |  | 31.6596 ± 0.0286473 (W 0.0500752) | 27.9348 ± 0.0235711 (W 0.0780394) | 15.8511 ± 0.0809789 (W 0.0320277) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 44.889 ± 0.0302697 (W 0.0496168) | 44.8463 ± 0.068901 (W 0.0324446) | 167.629 ± 5.70174 (W 1.64718) | · | 🔵 faer-fork 3.73× faster than `lapack-mkl` | `!` between-start range over 5% | 37.6962 ± 0.0286652 (W 0.064948) | 32.7685 ± 0.0756156 (W 0.0428521) | 89.2762 ± 0.265984 (W 0.208212) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 2.37× faster than `lapack-mkl` |  | 37.2373 ± 0.063022 (W 0.0658088) | 33.6363 ± 0.102867 (W 0.0952261) | 76.414 ± 1.25981 (W 0.133923) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔵 faer-fork 2.05× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.4803 ± 0.00615186 (W 0.0067483) | 1.47404 ± 0.00516694 (W 0.00476463) | 2.51057 ± 0.0361558 (W 0.00494445) | · | 🔵 faer-fork 1.70× faster than `lapack-mkl` |  | 1.44198 ± 0.00370338 (W 0.00535333) | 1.51834 ± 0.00895549 (W 0.00646199) | 2.07946 ± 0.0441793 (W 0.00405185) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 1.45383 ± 0.00841851 (W 0.00712722) | 1.59311 ± 0.00209149 (W 0.00647605) | 2.07143 ± 0.0320029 (W 0.00530526) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.185887 ± 0.00184879 (W 0.00144476) | 0.186288 ± 0.00333343 (W 0.00143049) | 0.167701 ± 0.000358359 (W 0.00143498) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 0.186367 ± 0.000998254 (W 0.00139801) | 0.185237 ± 0.000756409 (W 0.00116116) | 0.176379 ± 0.000393581 (W 0.00138312) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 0.185916 ± 9.74389e-05 (W 0.00141934) | 0.185326 ± 0.000582797 (W 0.00159796) | 0.178233 ± 0.00030677 (W 0.0013153) | · | · |  |
| `svd_thin/n64/b1` | 0.958885 ± 0.00127367 (W 0.000894939) | 0.957153 ± 0.00240315 (W 0.000833155) | 0.694125 ± 0.00291038 (W 0.00286188) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 0.971903 ± 0.00662508 (W 0.00244089) | 0.953007 ± 0.00928087 (W 0.0019067) | 0.6487 ± 0.0135076 (W 0.00269472) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  | 0.957455 ± 0.00165493 (W 0.000659229) | 0.953724 ± 0.0109872 (W 0.00224512) | 0.639607 ± 0.00201472 (W 0.00310186) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.1533 ± 0.00167341 (W 0.00273722) | 2.14603 ± 0.00292272 (W 0.00459212) | 1.61771 ± 0.00446928 (W 0.00567146) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 2.12108 ± 0.00311432 (W 0.00219775) | 2.09001 ± 0.00224087 (W 0.00154172) | 1.38778 ± 0.0462596 (W 0.00214361) | · | 🔴 faer-fork 1.53× slower than `lapack-mkl` | `!` between-start range over 5% | 2.10501 ± 0.000554924 (W 0.00131981) | 2.10469 ± 0.00379338 (W 0.00160168) | 1.40647 ± 0.0480077 (W 0.00325567) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.69107 ± 0.00642204 (W 0.00578314) | 3.67558 ± 0.0140705 (W 0.00408685) | 3.31976 ± 0.0145696 (W 0.0176162) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 2.79936 ± 0.00710533 (W 0.0143422) | 2.78377 ± 0.00615992 (W 0.0122458) | 2.60257 ± 0.004217 (W 0.0048683) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 2.75714 ± 0.00130137 (W 0.00465694) | 2.78515 ± 0.0127017 (W 0.00428115) | 2.49243 ± 0.0105853 (W 0.0042752) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.4787 ± 0.0477589 (W 0.0106728) | 18.3507 ± 0.0182094 (W 0.0102186) | 17.7396 ± 0.0397773 (W 0.0303518) | · | · |  | 13.3915 ± 0.12527 (W 0.0670938) | 13.0867 ± 0.0259274 (W 0.0152195) | 12.438 ± 0.0499348 (W 0.016916) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 13.1736 ± 0.0984336 (W 0.0121713) | 13.175 ± 0.0335434 (W 0.015293) | 11.4829 ± 0.014676 (W 0.0138281) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 104.919 ± 0.161666 (W 0.0923963) | 105.206 ± 0.332805 (W 0.0623043) | 116.107 ± 0.432772 (W 0.270508) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 54.7676 ± 0.106024 (W 0.37865) | 54.5986 ± 0.119819 (W 0.0228361) | 58.3897 ± 0.12901 (W 0.0541817) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 49.8822 ± 0.0717195 (W 0.0453547) | 51.4784 ± 0.0422593 (W 0.0699949) | 49.6205 ± 0.631242 (W 0.0540123) | · | · |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.45403 ± 0.00292945 (W 0.00249138) | 2.44191 ± 0.0119608 (W 0.00470622) | 2.80915 ± 0.00610199 (W 0.00487367) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 2.26067 ± 0.00298237 (W 0.00250247) | 2.10484 ± 0.0055258 (W 0.00492256) | 1.81631 ± 0.00501257 (W 0.00868007) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 2.30375 ± 0.00503962 (W 0.00423415) | 2.19769 ± 0.000838443 (W 0.0073657) | 1.63446 ± 0.00587727 (W 0.00399726) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 82.7347 ± 0.172212 (W 0.0832935) | 82.862 ± 0.219652 (W 0.0876987) | 109.792 ± 0.40724 (W 0.402193) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 60.6812 ± 0.0449875 (W 0.186175) | 42.1993 ± 0.00753441 (W 0.0621691) | 45.697 ± 0.285002 (W 0.111683) | 🔴 faer-fork 1.44× slower than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 58.4518 ± 0.240183 (W 0.128415) | 41.0916 ± 1.73058 (W 0.160633) | 34.4882 ± 0.0999954 (W 0.0519228) | 🔴 faer-fork 1.42× slower than `faer-upstream` | 🔴 faer-fork 1.69× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 87.9819 ± 0.120957 (W 0.120608) | 88.1069 ± 0.0596651 (W 0.136982) | 228.587 ± 3.16372 (W 0.863144) | · | 🔵 faer-fork 2.60× faster than `lapack-mkl` |  | 65.8615 ± 0.247789 (W 0.108719) | 47.4977 ± 0.0626458 (W 0.0247693) | 116.448 ± 2.84195 (W 0.653633) | 🔴 faer-fork 1.39× slower than `faer-upstream` | 🔵 faer-fork 1.77× faster than `lapack-mkl` |  | 63.3628 ± 0.0669695 (W 0.0771527) | 46.3595 ± 1.33851 (W 0.260942) | 98.158 ± 0.25799 (W 0.228131) | 🔴 faer-fork 1.37× slower than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 2.52496 ± 0.0104673 (W 0.00491354) | 2.51908 ± 0.0063301 (W 0.00581061) | 3.95676 ± 0.0612347 (W 0.0055852) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 2.31812 ± 0.00215495 (W 0.00523435) | 2.15939 ± 0.00549545 (W 0.00831803) | 2.99413 ± 0.0583029 (W 0.00734822) | 🔴 faer-fork 1.07× slower than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 2.36168 ± 0.00391187 (W 0.00765677) | 2.24621 ± 0.00771706 (W 0.00476054) | 2.85577 ± 0.0421433 (W 0.00755724) | 🔴 faer-fork 1.05× slower than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.113351 ± 0.000241937 (W 0.00121866) | 0.113723 ± 0.000334579 (W 0.000291325) | 0.098743 ± 0.000383915 (W 0.00112301) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 0.11309 ± 0.000337082 (W 0.00142481) | 0.11316 ± 0.000343804 (W 0.000868536) | 0.103614 ± 0.000140148 (W 0.00124111) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 0.113361 ± 0.00063461 (W 0.00150534) | 0.113462 ± 0.000489524 (W 0.00127879) | 0.104704 ± 0.000470664 (W 0.000223178) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.485419 ± 0.000939086 (W 0.00134124) | 0.485045 ± 0.00249254 (W 0.00146213) | 0.387077 ± 0.00115824 (W 0.00213283) | · | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 0.486921 ± 0.0023007 (W 0.00199758) | 0.479985 ± 0.000392857 (W 0.00176725) | 0.266198 ± 0.000485284 (W 0.00113766) | · | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  | 0.487552 ± 0.00232601 (W 0.00234521) | 0.48238 ± 0.00121478 (W 0.00156162) | 0.25666 ± 0.000694188 (W 0.00154734) | · | 🔴 faer-fork 1.90× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.15736 ± 0.00185022 (W 0.00131018) | 1.15571 ± 0.00199015 (W 0.00152661) | 0.886389 ± 0.00714715 (W 0.00660979) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 1.14268 ± 0.00364711 (W 0.00193637) | 1.12861 ± 0.00186577 (W 0.00146111) | 0.579985 ± 0.0017402 (W 0.00193461) | · | 🔴 faer-fork 1.97× slower than `lapack-mkl` |  | 1.13414 ± 0.0025008 (W 0.0021493) | 1.13729 ± 0.00135609 (W 0.00199949) | 0.562379 ± 0.00144909 (W 0.00215347) | · | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.2461 ± 0.00978355 (W 0.00229107) | 2.24994 ± 0.0067612 (W 0.00228226) | 1.82574 ± 0.00680185 (W 0.010681) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 2.15767 ± 0.00591307 (W 0.00140523) | 2.16533 ± 0.00655892 (W 0.00136133) | 1.05042 ± 0.00273252 (W 0.00341395) | · | 🔴 faer-fork 2.05× slower than `lapack-mkl` |  | 2.14918 ± 0.00523414 (W 0.00201743) | 2.1726 ± 0.00411236 (W 0.00211877) | 0.981574 ± 0.00401482 (W 0.0028824) | · | 🔴 faer-fork 2.19× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.89276 ± 0.0492041 (W 0.00797301) | 9.70695 ± 0.0451724 (W 0.00702349) | 9.8455 ± 0.029049 (W 0.0237566) | · | · |  | 6.4983 ± 0.0166992 (W 0.0118163) | 6.74587 ± 0.0302532 (W 0.00810574) | 4.66826 ± 0.0169042 (W 0.00462186) | · | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  | 6.18916 ± 0.0233215 (W 0.00631966) | 6.78331 ± 0.0591303 (W 0.0227053) | 3.90134 ± 0.00840108 (W 0.0137159) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 49.2042 ± 0.223026 (W 0.0272351) | 48.2075 ± 0.296319 (W 0.0275603) | 59.8972 ± 0.189951 (W 0.0826212) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 25.6748 ± 0.0841478 (W 0.0435587) | 24.6131 ± 0.0365553 (W 0.0156268) | 21.1436 ± 0.0655699 (W 0.0461898) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 21.8519 ± 0.0697153 (W 0.0206162) | 23.2664 ± 0.0884582 (W 0.0335108) | 14.8368 ± 0.0978775 (W 0.0143611) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.47× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008486 ± 3.27159e-05 (W 6.03515e-05) | 0.008266 ± 1.00167e-05 (W 5.89169e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008546 ± 6.40859e-05 (W 4.60435e-05) | 0.008465 ± 5.11892e-05 (W 6.99657e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008416 ± 6.65833e-05 (W 6.42651e-05) | 0.008376 ± 8.11193e-05 (W 9.41807e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008506 ± 0.000104083 (W 5.17687e-05) | 0.008325 ± 0.000100664 (W 8.25003e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008546 ± 5.50757e-05 (W 5.27257e-05) | 0.008425 ± 3.04467e-05 (W 7.02011e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008466 ± 8.02081e-05 (W 4.68434e-05) | 0.008426 ± 4.58258e-05 (W 7.41991e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040636 ± 0.000151318 (W 8.86803e-05) | 0.039975 ± 9.02792e-05 (W 0.00138917) | - | · | - | `*` one row has no measurement here | 0.019867 ± 0.000300888 (W 0.000236847) | 0.019266 ± 0.000245425 (W 0.000298176) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014767 ± 0.000301001 (W 0.000231996) | 0.019597 ± 0.000688231 (W 0.000285943) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.041026 ± 0.000550255 (W 0.0012978) | 0.040395 ± 0.000228546 (W 4.64564e-05) | - | · | - | `*` one row has no measurement here | 0.019486 ± 0.000195526 (W 0.000465977) | 0.018926 ± 0.000101933 (W 0.000174477) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014938 ± 0.000311214 (W 0.000252661) | 0.019186 ± 7.37111e-05 (W 0.000661004) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.124162 ± 6.54828e-05 (W 0.00123933) | 0.12279 ± 0.000299407 (W 0.000142539) | - | · | - | `*` one row has no measurement here | 0.044223 ± 6.95725e-05 (W 0.000324872) | 0.043942 ± 0.000181302 (W 0.000333453) | - | · | - | `*` one row has no measurement here | 0.030136 ± 0.000129616 (W 0.000215686) | 0.055684 ± 0.000541628 (W 0.00102082) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.124813 ± 0.000351986 (W 9.44987e-05) | 0.122557 ± 0.00032651 (W 0.00128409) | - | · | - | `*` one row has no measurement here | 0.044192 ± 0.00039975 (W 0.000278003) | 0.044073 ± 0.000252726 (W 0.000287909) | - | · | - | `*` one row has no measurement here | 0.030116 ± 0.000196299 (W 0.000531006) | 0.055714 ± 0.000459356 (W 0.00075898) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.255447 ± 0.000638843 (W 0.00178573) | 0.253482 ± 0.000619489 (W 0.00169048) | - | · | - | `*` one row has no measurement here | 0.081823 ± 0.000613572 (W 0.000308005) | 0.079899 ± 0.000493275 (W 0.000268508) | - | · | - | `*` one row has no measurement here | 0.05363 ± 0.000195679 (W 0.000460364) | 0.098503 ± 0.000868311 (W 0.00100071) | - | 🔵 faer-fork 1.84× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.25693 ± 0.000436695 (W 0.00140931) | 0.254453 ± 0.000268157 (W 0.00158423) | - | · | - | `*` one row has no measurement here | 0.083757 ± 0.000670613 (W 0.000984419) | 0.081242 ± 0.000657474 (W 0.00074707) | - | · | - | `*` one row has no measurement here | 0.055774 ± 0.000936424 (W 0.00139603) | 0.100106 ± 0.00141361 (W 0.000991353) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.87958 ± 0.0203754 (W 0.00311901) | 1.86804 ± 0.0180679 (W 0.00285569) | - | · | - | `*` one row has no measurement here | 0.513831 ± 0.00189795 (W 0.00161746) | 0.510544 ± 0.00158902 (W 0.00275402) | - | · | - | `*` one row has no measurement here | 0.284701 ± 0.00392174 (W 0.00306949) | 0.40132 ± 0.0133586 (W 0.0170156) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.88184 ± 0.00352819 (W 0.00181492) | 1.87651 ± 0.00613059 (W 0.00329334) | - | · | - | `*` one row has no measurement here | 0.531133 ± 0.00179301 (W 0.00297536) | 0.526053 ± 0.00419804 (W 0.00243731) | - | · | - | `*` one row has no measurement here | 0.290681 ± 0.000466515 (W 0.00173364) | 0.394075 ± 0.00992914 (W 0.0144148) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.7594 ± 0.0206142 (W 0.0239667) | 15.6957 ± 0.0193561 (W 0.0162969) | - | · | - | `*` one row has no measurement here | 4.1159 ± 0.00683406 (W 0.00558759) | 4.10765 ± 0.0236468 (W 0.00504216) | - | · | - | `*` one row has no measurement here | 2.2769 ± 0.0322082 (W 0.00905622) | 2.92254 ± 0.369676 (W 0.338533) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.7398 ± 0.0283084 (W 0.0237624) | 15.708 ± 0.025184 (W 0.0194458) | - | · | - | `*` one row has no measurement here | 4.13982 ± 0.00982482 (W 0.00461374) | 4.12098 ± 0.0105989 (W 0.00766184) | - | · | - | `*` one row has no measurement here | 2.2428 ± 0.00607936 (W 0.00696698) | 2.94601 ± 0.0144793 (W 0.28863) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.576275 ± 0.0125188 (W 0.00194905) | 0.571647 ± 0.0131603 (W 0.00187086) | - | · | - | `*` one row has no measurement here | 0.400956 ± 0.0148717 (W 0.00165147) | 0.173442 ± 0.01332 (W 0.00140875) | - | 🔴 faer-fork 2.31× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.441505 ± 0.00422949 (W 0.00682701) | 0.186188 ± 0.00379486 (W 0.00688286) | - | 🔴 faer-fork 2.37× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.5738 ± 0.0128585 (W 0.00214759) | 0.571066 ± 0.0227402 (W 0.00200371) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.402038 ± 0.0146458 (W 0.0019246) | 0.175898 ± 0.0136819 (W 0.00170379) | - | 🔴 faer-fork 2.29× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.438729 ± 0.00416614 (W 0.0036503) | 0.188291 ± 0.00297569 (W 0.00609857) | - | 🔴 faer-fork 2.33× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.8156 ± 0.150768 (W 0.0372529) | 35.6503 ± 0.0844464 (W 0.0257806) | - | · | - | `*` one row has no measurement here | 24.0714 ± 0.183195 (W 0.0312848) | 10.9266 ± 0.18295 (W 0.0092059) | - | 🔴 faer-fork 2.20× slower than `faer-upstream` | - | `*` one row has no measurement here | 22.7607 ± 0.318131 (W 0.195999) | 7.92354 ± 0.664178 (W 0.604498) | - | 🔴 faer-fork 2.87× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.9255 ± 0.233248 (W 0.0595979) | 35.7313 ± 0.393839 (W 0.0472592) | - | · | - | `*` one row has no measurement here | 24.3104 ± 0.0626321 (W 0.0304445) | 11.1453 ± 0.0899179 (W 0.00613536) | - | 🔴 faer-fork 2.18× slower than `faer-upstream` | - | `*` one row has no measurement here | 22.7523 ± 0.24165 (W 0.166157) | 8.14651 ± 0.0520257 (W 0.596528) | - | 🔴 faer-fork 2.79× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.013776 ± 5.80259e-05 (W 0.000145486) | 0.011371 ± 9.45533e-05 (W 4.72038e-05) | 0.019807 ± 0.000101489 (W 7.85634e-05) | 🔴 faer-fork 1.21× slower than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013856 ± 6.4291e-05 (W 6.66048e-05) | 0.011521 ± 5.56776e-05 (W 0.000169748) | 0.019887 ± 5.50757e-05 (W 8.61986e-05) | 🔴 faer-fork 1.20× slower than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013966 ± 0.000132035 (W 0.000159906) | 0.011291 ± 0.000180103 (W 6.42441e-05) | 0.019816 ± 5.70117e-05 (W 4.08656e-05) | 🔴 faer-fork 1.24× slower than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.059992 ± 0.000357885 (W 7.84238e-05) | 0.053068 ± 0.000139965 (W 0.000151272) | 0.096741 ± 0.000182541 (W 0.000891464) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.060303 ± 0.000101838 (W 0.000189962) | 0.05329 ± 0.00015179 (W 0.00208081) | 0.095979 ± 0.000242261 (W 0.00107967) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 0.060033 ± 0.000193745 (W 0.000143685) | 0.053028 ± 0.000100201 (W 0.00150234) | 0.096279 ± 0.000297507 (W 0.000930125) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.155912 ± 0.000684003 (W 0.00111232) | 0.139158 ± 0.000481305 (W 0.00156964) | 0.258324 ± 0.000634348 (W 0.00156267) | 🔴 faer-fork 1.12× slower than `faer-upstream` | 🔵 faer-fork 1.66× faster than `lapack-mkl` |  | 0.153838 ± 0.00195426 (W 0.00253439) | 0.137357 ± 0.00192973 (W 0.0023613) | 0.245187 ± 0.000692846 (W 0.00154855) | 🔴 faer-fork 1.12× slower than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 0.155711 ± 0.00192153 (W 0.00135994) | 0.139759 ± 0.000351128 (W 0.00182162) | 0.244456 ± 0.000295761 (W 0.00124617) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.331931 ± 0.000389319 (W 0.00212285) | 0.333863 ± 0.00430022 (W 0.00255664) | 0.500536 ± 0.000540029 (W 0.00126297) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.29469 ± 0.00074285 (W 0.00260856) | 0.308053 ± 0.00327315 (W 0.00303624) | 0.479975 ± 0.00169321 (W 0.00196689) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  | 0.295431 ± 0.00276959 (W 0.00336978) | 0.292965 ± 0.000691189 (W 0.00348839) | 0.484375 ± 0.00238792 (W 0.00218526) | · | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 2.12902 ± 0.0022658 (W 0.00472447) | 2.20634 ± 0.00329151 (W 0.00475802) | 3.30979 ± 0.00166883 (W 0.00691481) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 1.38728 ± 0.00772849 (W 0.0125409) | 1.55915 ± 0.00333271 (W 0.0122216) | 1.01331 ± 0.00652147 (W 0.00434784) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 1.28346 ± 0.00685003 (W 0.0370637) | 1.46453 ± 0.00636806 (W 0.012861) | 0.695437 ± 0.00279141 (W 0.00437024) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.85× slower than `lapack-mkl` |  |
| `lu/n512/b1` | 14.7324 ± 0.0355919 (W 0.0400983) | 14.8614 ± 0.0225256 (W 0.0104548) | 21.1241 ± 0.00449394 (W 0.0555448) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 6.85586 ± 0.0166246 (W 0.0314292) | 7.36806 ± 0.00936562 (W 0.109279) | 6.08631 ± 0.0227607 (W 0.0128905) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 5.53139 ± 0.00222079 (W 0.0256649) | 5.89792 ± 0.0159657 (W 0.0236595) | 3.59764 ± 0.00935079 (W 0.00611357) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 1.01338 ± 0.00576383 (W 0.00323614) | 1.00274 ± 0.00450877 (W 0.00155851) | 1.22363 ± 0.00399859 (W 0.00380533) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.766462 ± 0.00351267 (W 0.00400769) | 0.748358 ± 0.0042709 (W 0.00140972) | 1.09553 ± 0.00475784 (W 0.00143106) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.719312 ± 0.00131534 (W 0.00317067) | 0.703113 ± 0.0031876 (W 0.00217363) | 1.08127 ± 0.0029195 (W 0.0021491) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 46.866 ± 0.125657 (W 0.201565) | 53.5989 ± 0.16911 (W 0.0310306) | 65.5356 ± 5.90266 (W 0.486996) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 22.6049 ± 0.252364 (W 0.0681011) | 29.3472 ± 0.0366698 (W 0.0272137) | 58.2457 ± 3.14941 (W 0.0600401) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 2.58× faster than `lapack-mkl` | `!` between-start range over 5% | 18.62 ± 0.226685 (W 0.038711) | 25.1981 ± 0.0412708 (W 0.061239) | 51.725 ± 3.54085 (W 0.203866) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 2.78× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 46.2106 ± 0.00859988 (W 0.0264371) | 46.4366 ± 0.396776 (W 0.0793157) | 88.0482 ± 0.712822 (W 0.190819) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 17.7675 ± 0.135126 (W 0.0659995) | 22.2974 ± 0.270224 (W 0.26592) | 23.7759 ± 3.12196 (W 0.063385) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 12.2337 ± 0.0132187 (W 0.0425189) | 13.885 ± 0.279706 (W 0.380135) | 13.607 ± 0.0756672 (W 0.0179705) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 1.00305 ± 0.00929742 (W 0.00273547) | 1.05181 ± 0.00145203 (W 0.00370126) | 2.32292 ± 0.010457 (W 0.00312684) | · | 🔵 faer-fork 2.32× faster than `lapack-mkl` |  | 0.418278 ± 0.00170276 (W 0.00244066) | 0.497849 ± 0.0528199 (W 0.0480075) | 0.647969 ± 0.00193805 (W 0.0037129) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.327976 ± 0.00127624 (W 0.0051741) | 0.44217 ± 0.0028686 (W 0.00303031) | 0.453014 ± 0.00134804 (W 0.0012963) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.018134 ± 0.000170295 (W 0.000103784) | 0.0159 ± 0.00020652 (W 8.95785e-05) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017813 ± 0.000134859 (W 8.87694e-05) | 0.0159 ± 0.000137041 (W 0.00139378) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.018164 ± 0.00024964 (W 7.57179e-05) | 0.015659 ± 7.25282e-05 (W 8.38451e-05) | - | 🔴 faer-fork 1.16× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.098823 ± 0.000305662 (W 0.000337891) | 0.091961 ± 0.000306647 (W 0.000571451) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.098895 ± 0.00056298 (W 0.00202224) | 0.091962 ± 0.000698041 (W 0.00175148) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.098824 ± 0.000330807 (W 0.00123755) | 0.092282 ± 0.00033946 (W 0.000225606) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.283396 ± 0.000382317 (W 0.00160827) | 0.267088 ± 0.0010743 (W 0.00155788) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.282466 ± 0.000223666 (W 0.00172017) | 0.266788 ± 0.000680152 (W 0.00262484) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.282276 ± 0.000332711 (W 0.00138814) | 0.265525 ± 0.000313822 (W 0.00151417) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.785028 ± 0.0054307 (W 0.00551228) | 0.778936 ± 0.00283879 (W 0.00674772) | - | · | - | `*` one row has no measurement here | 0.715718 ± 0.00594565 (W 0.00340877) | 0.769736 ± 0.000780389 (W 0.00626165) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.706459 ± 0.00430252 (W 0.00561754) | 0.771499 ± 0.000860929 (W 0.00436794) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.91562 ± 0.0351184 (W 0.00635666) | 6.02222 ± 0.00210502 (W 0.00666328) | - | · | - | `*` one row has no measurement here | 3.60461 ± 0.00512725 (W 0.0083268) | 6.01515 ± 0.0310001 (W 0.00897352) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.29246 ± 0.0110819 (W 0.00802059) | 6.01762 ± 0.0372737 (W 0.0064022) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 40.5658 ± 0.215302 (W 0.0283583) | 40.8107 ± 0.285804 (W 0.0511692) | - | · | - | `*` one row has no measurement here | 17.7953 ± 0.0283447 (W 0.054808) | 25.5647 ± 0.015011 (W 0.0161051) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here | 14.3247 ± 0.0552791 (W 0.0343578) | 23.1534 ± 0.113941 (W 0.0353745) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.7926 ± 0.0064376 (W 0.00313043) | 1.80402 ± 0.0298698 (W 0.00212956) | - | · | - | `*` one row has no measurement here | 0.974994 ± 0.0104589 (W 0.0034807) | 1.79103 ± 0.020254 (W 0.00240513) | - | 🔵 faer-fork 1.84× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.863016 ± 0.0133598 (W 0.00517708) | 1.77268 ± 0.0226732 (W 0.00420047) | - | 🔵 faer-fork 2.05× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 148.103 ± 0.923293 (W 0.482627) | 153.836 ± 0.577154 (W 0.690026) | - | · | - | `*` one row has no measurement here | 52.6965 ± 0.0916682 (W 0.15352) | 63.5935 ± 0.205549 (W 0.776007) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here | 30.1837 ± 0.331799 (W 0.184701) | 39.2633 ± 1.45434 (W 0.997678) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 226.411 ± 6.28827 (W 0.973433) | 229.674 ± 6.41471 (W 0.508685) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 89.7647 ± 1.10493 (W 0.554388) | 90.4304 ± 1.59458 (W 0.282259) | - | · | - | `*` one row has no measurement here | 56.9256 ± 0.0630309 (W 0.353255) | 59.4154 ± 0.534104 (W 0.230085) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.41229 ± 0.0655119 (W 0.0142306) | 2.43236 ± 0.0567649 (W 0.0161828) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.41198 ± 0.0151209 (W 0.0069845) | 2.45477 ± 0.0555568 (W 0.0154221) | - | 🔵 faer-fork 1.74× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.27409 ± 0.0050047 (W 0.0111463) | 2.52699 ± 0.0559111 (W 0.00940352) | - | 🔵 faer-fork 1.98× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004959 ± 3.60555e-05 (W 2.10523e-05) | 0.00514 ± 5.22526e-05 (W 3.25469e-05) | 0.008796 ± 0.000149534 (W 3.71914e-05) | · | 🔵 faer-fork 1.77× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00507 ± 3.9879e-05 (W 4.32701e-05) | 0.00526 ± 6.245e-05 (W 3.80789e-05) | 0.008787 ± 0.000141139 (W 6.36396e-05) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.004939 ± 9.59705e-05 (W 3.07945e-05) | 0.005189 ± 3.50761e-05 (W 2.04939e-05) | 0.008847 ± 6.06658e-05 (W 4.55884e-05) | · | 🔵 faer-fork 1.79× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.029995 ± 0.000240084 (W 0.000183326) | 0.030147 ± 9.05373e-05 (W 0.000101976) | 0.051535 ± 0.000392098 (W 0.000212401) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 0.029846 ± 7.60285e-05 (W 0.000116723) | 0.030336 ± 0.000201222 (W 6.85565e-05) | 0.051857 ± 0.000537117 (W 0.000349083) | · | 🔵 faer-fork 1.74× faster than `lapack-mkl` |  | 0.029896 ± 7.51465e-05 (W 0.000110871) | 0.030076 ± 0.000392064 (W 0.000123407) | 0.051616 ± 0.000710971 (W 0.0013997) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.084477 ± 0.000189985 (W 0.000942639) | 0.083906 ± 0.000452317 (W 0.000165412) | 0.13922 ± 0.000658152 (W 0.00147582) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.088004 ± 0.83856 (W 0.00126229) | 0.088065 ± 0.000549484 (W 0.00108722) | 0.137768 ± 0.000140051 (W 0.00118384) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.088285 ± 9.70069e-05 (W 0.00111409) | 0.088324 ± 0.000229378 (W 0.000463574) | 0.141112 ± 0.000895993 (W 0.00070117) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.189023 ± 0.000590874 (W 0.00138823) | 0.186899 ± 0.00071583 (W 0.00140945) | 0.476118 ± 0.00366161 (W 0.00335142) | · | 🔵 faer-fork 2.52× faster than `lapack-mkl` |  | 0.167562 ± 0.000701051 (W 0.00176334) | 0.179704 ± 0.000610607 (W 0.00196698) | 0.473674 ± 0.00314301 (W 0.00182893) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 2.83× faster than `lapack-mkl` |  | 0.167822 ± 0.000498247 (W 0.00135938) | 0.168202 ± 0.000546906 (W 0.00104918) | 0.475879 ± 0.0032884 (W 0.00286115) | · | 🔵 faer-fork 2.84× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 1.23037 ± 0.0252576 (W 0.00151132) | 1.2229 ± 0.011729 (W 0.00228523) | 1.87667 ± 0.00768892 (W 0.00484378) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.785275 ± 0.018726 (W 0.016673) | 0.80415 ± 0.0215095 (W 0.00621437) | 0.800864 ± 0.00892882 (W 0.00345097) | · | · | `!` between-start range over 5% | 0.720089 ± 0.00128695 (W 0.00216255) | 0.784195 ± 0.0111893 (W 0.0135416) | 0.657897 ± 0.00352801 (W 0.00521427) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.91526 ± 0.005478 (W 0.00507239) | 7.88808 ± 0.0141422 (W 0.00580803) | 11.3674 ± 0.0319281 (W 0.0136461) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 3.18529 ± 0.0121426 (W 0.0134386) | 3.39726 ± 0.142119 (W 0.0887568) | 3.63847 ± 0.0401871 (W 0.00526709) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` | `!` between-start range over 5% | 2.56113 ± 0.00605068 (W 0.0126247) | 2.72569 ± 0.0248685 (W 0.0453293) | 2.24755 ± 0.0166415 (W 0.00820295) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001092 ± 2.64575e-05 (W 1.67332e-05) | 0.001072 ± 1.52753e-05 (W 2.40832e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001193 ± 5.50757e-06 (W 3.28207e-05) | 0.001072 ± 2e-05 (W 5.47723e-06) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001192 ± 5.7735e-06 (W 3.84708e-05) | 0.001072 ± 1.52753e-05 (W 2.60768e-05) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002685 ± 4.6188e-05 (W 2.50998e-05) | 0.002695 ± 0.00013 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002945 ± 3.00056e-05 (W 2.71901e-05) | 0.002695 ± 1.52753e-05 (W 2.86356e-05) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002926 ± 3.23574e-05 (W 2.28539e-05) | 0.002706 ± 1.00167e-05 (W 2.68328e-05) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.005 ± 5.02693e-05 (W 4.0759e-05) | 0.005029 ± 5.45619e-05 (W 4.11254e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0054 ± 2.64575e-05 (W 2.16795e-05) | 0.004959 ± 2.70247e-05 (W 2.68328e-05) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00536 ± 4.50925e-05 (W 4.86826e-05) | 0.004999 ± 2.12211e-05 (W 4.94995e-05) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007624 ± 3.60555e-05 (W 4.36715e-05) | 0.007605 ± 6.05007e-05 (W 5.95819e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008025 ± 6.15386e-05 (W 3.56371e-05) | 0.007474 ± 5.19615e-05 (W 3.96232e-05) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008015 ± 6.245e-05 (W 5.07937e-05) | 0.007534 ± 8.66622e-05 (W 2.88097e-05) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.024025 ± 0.000217601 (W 0.00011197) | 0.024155 ± 0.000219317 (W 5.66419e-05) | - | · | - | `*` one row has no measurement here | 0.024917 ± 0.000514821 (W 0.000122352) | 0.023664 ± 0.000276528 (W 5.20692e-05) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here | 0.024856 ± 0.000240278 (W 0.000178808) | 0.023614 ± 0.000196044 (W 5.65615e-05) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.086201 ± 0.000615916 (W 0.000390689) | 0.08562 ± 0.00112983 (W 0.000285423) | - | · | - | `*` one row has no measurement here | 0.064751 ± 0.00163886 (W 0.000280764) | 0.060313 ± 0.00124331 (W 0.000432288) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here | 0.060943 ± 0.00095017 (W 0.000429803) | 0.056756 ± 0.00057988 (W 0.000282497) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.015108 ± 3.4641e-05 (W 5.81378e-05) | 0.012824 ± 0.000195952 (W 7.34847e-05) | 0.020237 ± 6.82422e-05 (W 7.12896e-05) | 🔴 faer-fork 1.18× slower than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.015308 ± 8.92767e-05 (W 6.06407e-05) | 0.012824 ± 3.78594e-05 (W 8.61986e-05) | 0.020257 ± 7.75263e-05 (W 7.98887e-05) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.015278 ± 0.000155757 (W 5.98105e-05) | 0.012864 ± 0.000176353 (W 5.91456e-05) | 0.020227 ± 4.56107e-05 (W 4.12577e-05) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.062166 ± 0.000252963 (W 0.000165935) | 0.055222 ± 0.000339323 (W 0.000503787) | 0.094455 ± 0.000273354 (W 0.000224388) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.062726 ± 0.000326988 (W 0.000140564) | 0.055845 ± 0.000838775 (W 0.00146166) | 0.093634 ± 0.000208888 (W 0.000120483) | 🔴 faer-fork 1.12× slower than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.062827 ± 0.000438124 (W 0.000233814) | 0.055634 ± 0.00066356 (W 0.000253131) | 0.092893 ± 0.000759257 (W 0.00115048) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.160708 ± 0.000808784 (W 0.000526602) | 0.143749 ± 0.000281429 (W 0.00151681) | 0.252873 ± 0.000382002 (W 0.00157902) | 🔴 faer-fork 1.12× slower than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.156722 ± 0.00126305 (W 0.00203939) | 0.143027 ± 0.00164303 (W 0.00199965) | 0.236809 ± 0.00065871 (W 0.00159448) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.158405 ± 0.00100706 (W 0.00220868) | 0.142968 ± 0.00109741 (W 0.00207487) | 0.23607 ± 0.000487436 (W 0.00117816) | 🔴 faer-fork 1.11× slower than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.32644 ± 0.00301459 (W 0.00250761) | 0.327628 ± 0.001888 (W 0.00163394) | 0.487886 ± 0.000991399 (W 0.0029507) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.290142 ± 0.000889199 (W 0.00263778) | 0.301433 ± 0.000860441 (W 0.00275169) | 0.468942 ± 0.00117356 (W 0.00328039) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.288268 ± 0.000687834 (W 0.00244766) | 0.290422 ± 0.00295314 (W 0.00137976) | 0.470399 ± 0.00275507 (W 0.00238825) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 2.07544 ± 0.00396225 (W 0.00354185) | 2.14233 ± 0.00359535 (W 0.00375282) | 2.82687 ± 0.00762496 (W 0.0113898) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 1.30262 ± 0.0159962 (W 0.0124402) | 1.44664 ± 0.00687479 (W 0.0114822) | 0.89309 ± 0.00173553 (W 0.00370737) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  | 1.18184 ± 0.00768394 (W 0.00492796) | 1.324 ± 0.00388984 (W 0.00870367) | 0.663093 ± 0.000767871 (W 0.00339494) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 14.7722 ± 0.018202 (W 0.0197297) | 14.8321 ± 0.0215661 (W 0.0234888) | 18.7617 ± 0.0215224 (W 0.0306365) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 6.63017 ± 0.0259501 (W 0.0231368) | 7.1133 ± 0.0979524 (W 0.0988439) | 5.63234 ± 0.00157014 (W 0.0180944) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 5.30822 ± 0.0152913 (W 0.0157797) | 5.6713 ± 0.0103631 (W 0.0334758) | 3.43728 ± 0.0121982 (W 0.00457795) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.040435 ± 0.000143075 (W 0.000191053) | 0.045965 ± 0.000230319 (W 0.000241156) | 0.028713 ± 3.27159e-05 (W 7.10634e-05) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 0.040906 ± 7.5368e-05 (W 0.000290368) | 0.059862 ± 0.000165772 (W 0.000862086) | 0.028704 ± 0.000167482 (W 4.06103e-05) | 🔵 faer-fork 1.46× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.040536 ± 0.000121655 (W 0.000158692) | 0.067425 ± 0.0013517 (W 0.000507549) | 0.028663 ± 3.25115e-05 (W 5.2366e-05) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.178501 ± 0.000156167 (W 0.00132068) | 0.2356 ± 0.000879667 (W 0.00106422) | 0.166071 ± 5.20481e-05 (W 0.00100007) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.157924 ± 7.17565e-05 (W 0.00131452) | 0.286917 ± 0.00098569 (W 0.0014456) | 0.163065 ± 0.000592709 (W 0.00115074) | 🔵 faer-fork 1.82× faster than `faer-upstream` | · |  | 0.158346 ± 0.000840794 (W 0.00131451) | 0.318432 ± 0.00347699 (W 0.00620218) | 0.163946 ± 0.000258588 (W 0.00116537) | 🔵 faer-fork 2.01× faster than `faer-upstream` | · |  |
| `qr_factor/n96/b1` | 0.426861 ± 0.00394933 (W 0.00190276) | 0.529442 ± 0.00155347 (W 0.00174151) | 0.51464 ± 0.000897374 (W 0.0015571) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.323425 ± 0.00388322 (W 0.00173305) | 0.570388 ± 0.00241219 (W 0.00221815) | 0.496526 ± 0.00165285 (W 0.00158448) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 0.314674 ± 0.00254759 (W 0.00229127) | 0.618198 ± 0.00480145 (W 0.00829336) | 0.496135 ± 0.000235873 (W 0.00151714) | 🔵 faer-fork 1.96× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.810632 ± 0.00582375 (W 0.0019153) | 1.06116 ± 0.000479954 (W 0.00154706) | 0.951949 ± 0.00159623 (W 0.00129194) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 0.538717 ± 0.00158705 (W 0.00227072) | 0.993594 ± 0.00557276 (W 0.00302629) | 0.454189 ± 0.00159235 (W 0.0014974) | 🔵 faer-fork 1.84× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  | 0.500641 ± 0.00345027 (W 0.00465983) | 1.08438 ± 0.0132872 (W 0.00893488) | 0.321329 ± 0.000701411 (W 0.00161648) | 🔵 faer-fork 2.17× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.81811 ± 0.0185191 (W 0.0098996) | 6.47453 ± 0.0461875 (W 0.0103568) | 5.67421 ± 0.00602222 (W 0.00901269) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 2.47532 ± 0.00239856 (W 0.00600689) | 4.65864 ± 0.0281482 (W 0.0108769) | 1.6291 ± 0.00317946 (W 0.0025104) | 🔵 faer-fork 1.88× faster than `faer-upstream` | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  | 2.14806 ± 0.0051773 (W 0.00468075) | 4.7852 ± 0.10268 (W 0.0222125) | 1.63115 ± 0.00305518 (W 0.00420893) | 🔵 faer-fork 2.23× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 30.6594 ± 0.0910158 (W 0.0386805) | 37.4268 ± 0.261581 (W 0.017369) | 39.0265 ± 0.0751827 (W 0.0335041) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 12.0684 ± 0.025712 (W 0.0312451) | 21.678 ± 0.16418 (W 0.0229484) | 11.4046 ± 0.000292057 (W 0.00981474) | 🔵 faer-fork 1.80× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 9.1839 ± 0.124997 (W 0.0235039) | 20.3237 ± 0.225965 (W 0.139856) | 5.81083 ± 0.00628699 (W 0.00906596) | 🔵 faer-fork 2.21× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.5637 ± 0.0545814 (W 0.00638391) | 4.0389 ± 0.0788375 (W 0.0149358) | 2.38459 ± 0.0151764 (W 0.00421499) | 🔵 faer-fork 1.58× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 2.27461 ± 0.00374558 (W 0.00417801) | 3.995 ± 0.118927 (W 0.0430679) | 1.3864 ± 0.00108143 (W 0.00196885) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` | `!` between-start range over 5% | 2.31046 ± 0.0154365 (W 0.00977506) | 3.83077 ± 0.0661441 (W 0.0495961) | 0.872528 ± 0.00347664 (W 0.00191286) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔴 faer-fork 2.65× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 100.793 ± 0.85743 (W 0.308532) | 176.202 ± 0.755217 (W 0.161098) | 110.22 ± 0.496153 (W 0.272932) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 76.1831 ± 0.193264 (W 0.179025) | 127.815 ± 0.351893 (W 0.466247) | 33.904 ± 0.308781 (W 0.254747) | 🔵 faer-fork 1.68× faster than `faer-upstream` | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 73.7167 ± 0.248842 (W 0.23809) | 121.432 ± 1.75172 (W 0.814848) | 19.597 ± 0.0878115 (W 0.0961037) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔴 faer-fork 3.76× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.7414 ± 0.444255 (W 0.0722823) | 97.3694 ± 0.237065 (W 0.245169) | 157.105 ± 2.86077 (W 0.30959) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 27.5733 ± 0.178874 (W 0.114308) | 28.4812 ± 0.0607582 (W 0.115256) | 39.1026 ± 0.0274177 (W 0.0576376) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 15.9661 ± 0.0364229 (W 0.0373388) | 20.8312 ± 1.1945 (W 0.740607) | 21.1114 ± 0.0120876 (W 0.0473692) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 2.56871 ± 0.0100671 (W 0.00391424) | 2.59509 ± 0.0224507 (W 0.00607229) | 3.52545 ± 0.0163728 (W 0.00507766) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 0.979076 ± 0.0221293 (W 0.00602546) | 1.06987 ± 0.0174696 (W 0.00277965) | 1.35702 ± 0.00198008 (W 0.00360909) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 0.715229 ± 0.00159476 (W 0.00347715) | 1.02863 ± 0.00548555 (W 0.0153092) | 0.763654 ± 0.00423902 (W 0.00110753) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.06959 ± 8.68351e-05 (W 0.000364646) | 0.068127 ± 0.000460533 (W 0.000254415) | 0.053781 ± 0.0896959 (W 0.00101312) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.070853 ± 0.000254364 (W 0.00151897) | 0.082112 ± 0.000419643 (W 0.000465435) | 0.053329 ± 0.00011537 (W 0.000120083) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.070421 ± 0.000385011 (W 0.00032274) | 0.089746 ± 0.000192957 (W 0.000785009) | 0.053309 ± 0.000100351 (W 6.91375e-05) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.317845 ± 0.00109626 (W 0.00139813) | 0.31258 ± 0.000149286 (W 0.00172427) | 0.339145 ± 0.00028678 (W 0.00151603) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.235607 ± 0.000443719 (W 0.00163312) | 0.319102 ± 0.0021144 (W 0.000981063) | 0.304909 ± 0.000200909 (W 0.00194886) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.228998 ± 0.000734365 (W 0.00136257) | 0.357977 ± 0.00152079 (W 0.0019216) | 0.2841 ± 0.000606863 (W 0.00167632) | 🔵 faer-fork 1.56× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `qr/n96/b1` | 0.778592 ± 0.00190596 (W 0.00226787) | 0.76619 ± 0.00244735 (W 0.00179255) | 0.99781 ± 0.00131035 (W 0.00150686) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.472464 ± 0.00132122 (W 0.0023733) | 0.613378 ± 0.00149213 (W 0.00245589) | 0.77001 ± 0.00192523 (W 0.00200894) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  | 0.425125 ± 0.00119876 (W 0.00152272) | 0.685342 ± 0.00241371 (W 0.00418904) | 0.703485 ± 0.000434929 (W 0.00126308) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.57531 ± 0.00520856 (W 0.00219572) | 1.5742 ± 0.00188547 (W 0.00323629) | 1.99078 ± 0.00160714 (W 0.00358165) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.813382 ± 0.00469843 (W 0.00141861) | 1.03008 ± 0.00893258 (W 0.00238955) | 1.04174 ± 0.00248239 (W 0.00179608) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.688675 ± 0.00114575 (W 0.0015323) | 1.13616 ± 0.00874686 (W 0.00349533) | 0.783177 ± 0.00166018 (W 0.00298904) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  |
| `qr/n256/b1` | 10.1929 ± 0.036257 (W 0.00993968) | 10.2636 ± 0.0593069 (W 0.00784052) | 12.3612 ± 0.0187571 (W 0.0233196) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 3.90787 ± 0.0163789 (W 0.00469682) | 4.3521 ± 0.017963 (W 0.00393985) | 4.80583 ± 0.0126852 (W 0.00994404) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.91491 ± 0.0111243 (W 0.00504058) | 4.34189 ± 0.0275082 (W 0.0197134) | 3.8521 ± 0.0277238 (W 0.0069441) | 🔵 faer-fork 1.49× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 69.7568 ± 0.108566 (W 0.0450233) | 69.7905 ± 0.0501604 (W 0.0221362) | 80.6786 ± 0.0619718 (W 0.0863495) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 22.2056 ± 0.0319067 (W 0.0140872) | 22.5694 ± 0.0295156 (W 0.0159172) | 28.5086 ± 0.227225 (W 0.0359443) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 14.4619 ± 0.0308933 (W 0.0274062) | 19.0224 ± 0.440791 (W 0.229497) | 16.077 ± 0.0456664 (W 0.0174595) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.74146 ± 0.0015393 (W 0.00797977) | 4.76026 ± 0.0245147 (W 0.0099724) | 5.11458 ± 0.0338505 (W 0.00571783) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 3.68914 ± 0.00334761 (W 0.00771122) | 2.39249 ± 0.0471143 (W 0.0416281) | 3.11643 ± 0.0483369 (W 0.00547957) | 🔴 faer-fork 1.54× slower than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 3.67398 ± 0.024531 (W 0.0349612) | 2.48838 ± 0.0480054 (W 0.0421833) | 2.30769 ± 0.00741681 (W 0.00351436) | 🔴 faer-fork 1.48× slower than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 249.588 ± 0.703547 (W 0.473424) | 254.35 ± 0.916442 (W 0.172308) | 236.447 ± 5.37577 (W 0.67864) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` (marginal: spread 0.75 of the difference) |  | 164.892 ± 0.291548 (W 0.303966) | 96.5461 ± 2.65459 (W 0.234536) | 85.5354 ± 3.15635 (W 0.275837) | 🔴 faer-fork 1.71× slower than `faer-upstream` | 🔴 faer-fork 1.93× slower than `lapack-mkl` | `!` between-start range over 5% | 157.907 ± 0.189328 (W 0.233197) | 88.2746 ± 0.868524 (W 1.04972) | 45.5825 ± 3.10608 (W 0.304721) | 🔴 faer-fork 1.79× slower than `faer-upstream` | 🔴 faer-fork 3.46× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 106.639 ± 0.444681 (W 0.198221) | 107.553 ± 0.798476 (W 0.230611) | 178.313 ± 1.92586 (W 1.13841) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 32.7876 ± 0.128953 (W 0.0487855) | 33.2637 ± 0.352446 (W 0.085924) | 50.7172 ± 3.12345 (W 0.122827) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | `!` between-start range over 5% | 20.2305 ± 0.0703325 (W 0.104489) | 24.7068 ± 0.543352 (W 1.23415) | 26.3323 ± 3 (W 0.0620782) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1` | 2.53522 ± 0.0115315 (W 0.00629782) | 2.62836 ± 0.0444673 (W 0.00453646) | 3.8439 ± 0.0385612 (W 0.00341545) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.903682 ± 0.0027649 (W 0.00796348) | 1.04254 ± 0.00217977 (W 0.00187944) | 1.66355 ± 0.0015167 (W 0.00362332) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.84× faster than `lapack-mkl` |  | 0.63491 ± 0.00260909 (W 0.00376342) | 1.01179 ± 0.00569009 (W 0.0126999) | 1.04418 ± 0.00313201 (W 0.0020825) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.161002 ± 0.000165446 (W 0.00122949) | 0.160459 ± 0.000180935 (W 0.00116658) | 0.10181 ± 0.122394 (W 0.000236445) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.162002 ± 0.000900176 (W 0.00140371) | 0.160107 ± 7.50267e-05 (W 0.001066) | 0.101819 ± 0.00064823 (W 0.00106898) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.1608 ± 0.000870075 (W 0.00145961) | 0.161089 ± 0.000736099 (W 0.00163451) | 0.102169 ± 0.000198908 (W 0.001238) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.650548 ± 0.00174921 (W 0.00148911) | 0.649121 ± 0.00170981 (W 0.0017794) | 0.491927 ± 0.000978793 (W 0.00185881) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 0.648934 ± 0.00092691 (W 0.00192394) | 0.647141 ± 0.00112804 (W 0.00220933) | 0.488656 ± 0.00237688 (W 0.00131232) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.648453 ± 0.000984246 (W 0.00175148) | 0.648683 ± 0.00148217 (W 0.00173471) | 0.489636 ± 0.00104388 (W 0.0013651) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.50598 ± 0.00162485 (W 0.00165104) | 1.506 ± 0.00102696 (W 0.00235286) | 1.37175 ± 0.00134914 (W 0.00207573) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 1.50367 ± 0.000609395 (W 0.00218495) | 1.50254 ± 0.00322942 (W 0.00290097) | 1.35497 ± 0.00375553 (W 0.00170274) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.50353 ± 0.00274608 (W 0.00212496) | 1.50354 ± 0.00380787 (W 0.00173278) | 1.35118 ± 0.00263528 (W 0.00199761) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.46591 ± 0.00611226 (W 0.00685907) | 3.45716 ± 0.00389962 (W 0.00557549) | 2.75135 ± 0.0058122 (W 0.0041672) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 2.8857 ± 0.0108725 (W 0.00895113) | 2.97196 ± 0.0061928 (W 0.00478054) | 2.04757 ± 0.014235 (W 0.00330167) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 2.93294 ± 0.00768434 (W 0.00946814) | 2.97613 ± 0.00914452 (W 0.00378554) | 1.9146 ± 0.00481462 (W 0.0040194) | · | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 19.2861 ± 0.026232 (W 0.0180658) | 19.2843 ± 0.0756158 (W 0.0214622) | 18.1545 ± 0.0187144 (W 0.0166616) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 13.1514 ± 0.0149196 (W 0.014538) | 16.3689 ± 0.133938 (W 0.0302181) | 11.0042 ± 0.0194089 (W 0.0115071) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 12.8596 ± 0.0210594 (W 0.0196754) | 16.0985 ± 0.277835 (W 0.0320109) | 9.60999 ± 0.0118476 (W 0.0167258) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 110.672 ± 0.833966 (W 0.425088) | 110.27 ± 0.804284 (W 0.101324) | 122.662 ± 0.267591 (W 0.114201) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 54.4187 ± 0.0335493 (W 0.0699621) | 57.5311 ± 0.219526 (W 0.056368) | 55.8367 ± 0.265445 (W 0.0563475) | 🔵 faer-fork 1.06× faster than `faer-upstream` | · |  | 47.5414 ± 0.0364092 (W 0.03496) | 51.3112 ± 0.140853 (W 0.0796282) | 42.8784 ± 0.0904778 (W 0.0204442) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 3.06586 ± 0.00716105 (W 0.00541602) | 3.06451 ± 0.0107102 (W 0.00152442) | 3.80643 ± 0.0340148 (W 0.00560167) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 2.77394 ± 0.0118532 (W 0.00468921) | 2.42454 ± 0.0034016 (W 0.00187218) | 2.81624 ± 0.0403894 (W 0.0098309) | 🔴 faer-fork 1.14× slower than `faer-upstream` | · |  | 2.81688 ± 0.00220828 (W 0.00829744) | 2.49272 ± 0.00966936 (W 0.00876849) | 2.30395 ± 0.00881242 (W 0.00335291) | 🔴 faer-fork 1.13× slower than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 123.049 ± 0.447668 (W 0.428841) | 122.263 ± 0.160104 (W 0.398787) | 144.056 ± 0.536026 (W 0.349372) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  | 91.7659 ± 0.198809 (W 0.101925) | 71.6674 ± 0.142232 (W 0.0802249) | 51.3721 ± 5.05509 (W 0.210798) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔴 faer-fork 1.79× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 88.2607 ± 0.0859603 (W 0.0565581) | 69.4844 ± 0.391286 (W 0.447273) | 34.3413 ± 4.49266 (W 0.218938) | 🔴 faer-fork 1.27× slower than `faer-upstream` | 🔴 faer-fork 2.57× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 109.675 ± 0.120559 (W 0.157073) | 109.686 ± 0.183459 (W 0.134327) | 204.274 ± 6.97508 (W 0.770863) | · | 🔵 faer-fork 1.86× faster than `lapack-mkl` | `!` between-start range over 5% | 79.9399 ± 0.102466 (W 0.0892557) | 59.4365 ± 0.0495736 (W 0.0482156) | 84.4374 ± 4.03319 (W 0.341422) | 🔴 faer-fork 1.34× slower than `faer-upstream` | · | `!` between-start range over 5% | 76.3305 ± 0.122007 (W 0.083317) | 56.9473 ± 0.155642 (W 0.502027) | 55.261 ± 4.5013 (W 0.41442) | 🔴 faer-fork 1.34× slower than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 2.93192 ± 0.0102332 (W 0.00283308) | 2.94539 ± 0.0154429 (W 0.00492819) | 5.55062 ± 0.0690114 (W 0.00745185) | · | 🔵 faer-fork 1.89× faster than `lapack-mkl` |  | 2.68694 ± 0.0062619 (W 0.00495614) | 2.33653 ± 0.00214962 (W 0.00485708) | 3.77193 ± 0.138959 (W 0.0141366) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | `!` between-start range over 5% | 2.72562 ± 0.00861078 (W 0.00994941) | 2.3702 ± 0.00423894 (W 0.00857524) | 3.28168 ± 0.0274198 (W 0.00782606) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.234514 ± 0.000669067 (W 0.00147992) | 0.234459 ± 0.00048461 (W 0.00132318) | 0.253179 ± 0.000204793 (W 0.00123627) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.235437 ± 0.00128166 (W 0.00172834) | 0.233203 ± 0.0012922 (W 0.00202794) | 0.260959 ± 0.000339068 (W 0.00117332) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.236008 ± 0.00270995 (W 0.00193189) | 0.234308 ± 3.67741e-05 (W 0.00177361) | 0.263339 ± 0.00106993 (W 0.00132337) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.22408 ± 0.00177465 (W 0.00164601) | 1.21708 ± 0.00109382 (W 0.00233763) | 1.34086 ± 0.000456588 (W 0.00241506) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 1.11171 ± 0.000837312 (W 0.00070597) | 1.14573 ± 0.00104573 (W 0.00161992) | 1.02882 ± 0.00237562 (W 0.00189566) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 1.08411 ± 0.00702424 (W 0.00189768) | 1.15013 ± 0.00172074 (W 0.00178139) | 0.988157 ± 0.00193145 (W 0.0022906) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.14834 ± 0.0103333 (W 0.00263655) | 3.12285 ± 0.0035366 (W 0.00263297) | 3.48058 ± 0.0579471 (W 0.00837673) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 2.76858 ± 0.00669314 (W 0.00367019) | 2.79168 ± 0.00116705 (W 0.00345945) | 2.52365 ± 0.00661626 (W 0.00359591) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 2.70486 ± 0.00496296 (W 0.00390584) | 2.80928 ± 0.00601319 (W 0.00897808) | 2.33811 ± 0.0013945 (W 0.00195812) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.75646 ± 0.00803338 (W 0.00640516) | 5.73805 ± 0.0268937 (W 0.00904866) | 7.04799 ± 0.00444534 (W 0.00669259) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 3.92284 ± 0.0206652 (W 0.0115299) | 4.05264 ± 0.00101834 (W 0.0141249) | 4.14993 ± 0.00765833 (W 0.00702104) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 3.78009 ± 0.00285375 (W 0.00763212) | 4.05602 ± 0.00111517 (W 0.0047904) | 3.64852 ± 0.00544278 (W 0.00891197) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  |
| `svd_thin/n256/b1` | 34.0302 ± 0.129613 (W 0.0449018) | 34.1085 ± 0.107422 (W 0.0212609) | 43.9197 ± 0.436218 (W 0.0269014) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 18.5475 ± 0.0511991 (W 0.0291734) | 21.6498 ± 0.0311528 (W 0.0348832) | 21.18 ± 0.0474797 (W 0.0268421) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 17.0489 ± 0.054452 (W 0.027077) | 21.3398 ± 0.264521 (W 0.0536414) | 17.2756 ± 0.0693544 (W 0.0128021) | 🔵 faer-fork 1.25× faster than `faer-upstream` | · |  |
| `svd_thin/n512/b1` | 210.361 ± 0.905653 (W 0.270195) | 209.97 ± 0.786806 (W 0.248086) | 277.994 ± 1.43604 (W 0.699442) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 84.1024 ± 0.200418 (W 0.0802191) | 87.0436 ± 0.137032 (W 0.345538) | 113.992 ± 1.61385 (W 0.0922597) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 66.5966 ± 0.204806 (W 0.0788839) | 75.0009 ± 0.195644 (W 0.345733) | 84.0757 ± 0.55759 (W 0.0684565) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.99524 ± 0.0714924 (W 0.00630111) | 6.01521 ± 0.0318336 (W 0.0103329) | 8.75145 ± 0.00759979 (W 0.0124369) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 4.81806 ± 0.0152092 (W 0.00742625) | 3.66856 ± 0.00901868 (W 0.00837415) | 5.49148 ± 0.0312091 (W 0.0209692) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 4.81474 ± 0.0176631 (W 0.020363) | 3.69555 ± 0.00717784 (W 0.0217969) | 4.4592 ± 0.0289939 (W 0.00895565) | 🔴 faer-fork 1.30× slower than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 280.415 ± 0.514365 (W 1.03037) | 281.054 ± 0.6789 (W 0.401057) | 378.398 ± 0.553117 (W 0.577309) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 189.776 ± 0.356068 (W 0.269961) | 118.434 ± 0.125421 (W 0.368365) | 138.871 ± 4.12558 (W 0.467199) | 🔴 faer-fork 1.60× slower than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` | `!` between-start range over 5% | 183.269 ± 4.23582 (W 0.290544) | 105.456 ± 5.19786 (W 1.59374) | 82.6659 ± 0.278046 (W 0.353609) | 🔴 faer-fork 1.74× slower than `faer-upstream` | 🔴 faer-fork 2.22× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 268.185 ± 0.263461 (W 3.25575) | 268.585 ± 0.308746 (W 0.423323) | 538.733 ± 3.11709 (W 1.84205) | · | 🔵 faer-fork 2.01× faster than `lapack-mkl` |  | 178.06 ± 0.460717 (W 0.126284) | 106.738 ± 0.111513 (W 0.115759) | 190.146 ± 0.267517 (W 0.420194) | 🔴 faer-fork 1.67× slower than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 165.891 ± 4.35881 (W 0.319101) | 95.4293 ± 4.63565 (W 1.62002) | 116.715 ± 0.647767 (W 0.277258) | 🔴 faer-fork 1.74× slower than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 5.91273 ± 0.0125897 (W 0.0107494) | 5.92511 ± 0.018068 (W 0.00347323) | 12.2085 ± 0.229043 (W 0.0369048) | · | 🔵 faer-fork 2.06× faster than `lapack-mkl` |  | 4.74268 ± 0.0106592 (W 0.00809567) | 3.59258 ± 0.00472896 (W 0.00584292) | 7.36905 ± 0.153752 (W 0.0295399) | 🔴 faer-fork 1.32× slower than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 4.74595 ± 0.00731134 (W 0.0177759) | 3.60957 ± 0.00717569 (W 0.0214546) | 6.13667 ± 0.0709403 (W 0.0160881) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141044 ± 0.00024908 (W 0.00111006) | 0.141064 ± 0.000184448 (W 0.00146313) | 0.150732 ± 0.000103317 (W 0.00103504) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.141033 ± 0.000241808 (W 0.0017524) | 0.141284 ± 0.000463557 (W 0.00165032) | 0.155529 ± 0.000305097 (W 0.00161266) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.141021 ± 0.000819965 (W 0.00177622) | 0.140903 ± 0.00030402 (W 0.00129907) | 0.15618 ± 0.00035822 (W 0.00158825) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.648593 ± 0.00177984 (W 0.00284089) | 0.646415 ± 0.000278095 (W 0.0018558) | 0.809975 ± 0.00148048 (W 0.00201842) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.592605 ± 0.00108048 (W 0.00158252) | 0.615421 ± 0.000755164 (W 0.00199155) | 0.566702 ± 0.00293365 (W 0.00173915) | · | · |  | 0.576921 ± 0.00143733 (W 0.00269211) | 0.61662 ± 0.000476154 (W 0.00189671) | 0.537766 ± 0.00108785 (W 0.0025874) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.61229 ± 0.00202506 (W 0.00303394) | 1.60965 ± 0.000993242 (W 0.00205208) | 2.02571 ± 0.00357258 (W 0.00137615) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 1.40182 ± 0.00406526 (W 0.00184746) | 1.43724 ± 0.001488 (W 0.00240377) | 1.15304 ± 0.00496362 (W 0.00198037) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 1.36916 ± 0.00267659 (W 0.00219717) | 1.44081 ± 0.00162183 (W 0.00265082) | 1.03185 ± 0.00238405 (W 0.00226242) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.2618 ± 0.00166272 (W 0.00397555) | 3.25785 ± 0.00601639 (W 0.00226996) | 4.4059 ± 0.00726589 (W 0.00429979) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 2.6814 ± 0.00874385 (W 0.00376697) | 2.81907 ± 0.0045376 (W 0.00390435) | 2.041 ± 0.00692783 (W 0.00378919) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 2.56562 ± 0.00948259 (W 0.00537369) | 2.84888 ± 0.0064207 (W 0.00308374) | 1.6939 ± 0.00980075 (W 0.00351813) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 17.6115 ± 0.0585982 (W 0.0143779) | 17.3754 ± 0.0262758 (W 0.0119166) | 26.3565 ± 0.109891 (W 0.0233545) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 8.85 ± 0.00671794 (W 0.00666242) | 11.3491 ± 0.00357336 (W 0.00991555) | 10.125 ± 0.00857567 (W 0.0192993) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 7.82029 ± 0.0121678 (W 0.0150538) | 11.1922 ± 0.0383645 (W 0.0486335) | 8.00169 ± 0.0130742 (W 0.0122455) | 🔵 faer-fork 1.43× faster than `faer-upstream` | · |  |
| `eigh/n512/b1` | 105.959 ± 0.0181314 (W 0.053634) | 105.222 ± 0.0387747 (W 0.123457) | 170.865 ± 0.163351 (W 0.213707) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 41.6015 ± 0.160475 (W 0.582424) | 44.9939 ± 0.0665674 (W 0.0386567) | 53.0428 ± 0.116472 (W 0.0373995) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 31.3586 ± 0.0194498 (W 0.0247442) | 39.1793 ± 0.066848 (W 0.284211) | 36.8758 ± 0.0551348 (W 0.0347304) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028153 ± 7.81025e-05 (W 6.93419e-05) | 0.027881 ± 5.55908e-05 (W 5.46196e-05) | - | · | - | `*` one row has no measurement here | 0.014777 ± 0.000198789 (W 0.000218276) | 0.028012 ± 0.000203126 (W 8.01573e-05) | - | 🔵 faer-fork 1.90× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011401 ± 0.000226033 (W 0.000228077) | 0.028092 ± 5.7735e-06 (W 0.000103389) | - | 🔵 faer-fork 2.46× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028182 ± 9.56574e-05 (W 5.87222e-05) | 0.027972 ± 1e-05 (W 6.63325e-05) | - | · | - | `*` one row has no measurement here | 0.014918 ± 0.000248041 (W 0.000187157) | 0.028152 ± 0.000153646 (W 9.07193e-05) | - | 🔵 faer-fork 1.89× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011642 ± 0.000120652 (W 0.000333833) | 0.028283 ± 0.000165802 (W 9.71813e-05) | - | 🔵 faer-fork 2.43× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.159416 ± 0.000360067 (W 0.00165347) | 0.158815 ± 0.000464746 (W 0.00152446) | - | · | - | `*` one row has no measurement here | 0.060883 ± 0.000191068 (W 0.000448322) | 0.061054 ± 0.000217304 (W 0.000534651) | - | · | - | `*` one row has no measurement here | 0.036609 ± 4.87545e-05 (W 0.000353185) | 0.060262 ± 0.000145191 (W 0.000325409) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.160448 ± 0.000239237 (W 0.00170373) | 0.160127 ± 0.000260208 (W 0.00123619) | - | · | - | `*` one row has no measurement here | 0.061254 ± 0.000282419 (W 0.000401636) | 0.061275 ± 0.000202724 (W 0.000379276) | - | · | - | `*` one row has no measurement here | 0.037931 ± 0.000593344 (W 0.000225707) | 0.060623 ± 0.00117437 (W 0.000924777) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.467377 ± 0.00212442 (W 0.000446728) | 0.467933 ± 0.00264353 (W 0.00146196) | - | · | - | `*` one row has no measurement here | 0.150381 ± 0.00118532 (W 0.00125062) | 0.149869 ± 0.000874826 (W 0.00144209) | - | · | - | `*` one row has no measurement here | 0.0857 ± 0.000683599 (W 0.000904242) | 0.149829 ± 0.000810731 (W 0.00115418) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.470091 ± 0.0016337 (W 0.000576082) | 0.470567 ± 0.00155846 (W 0.00215885) | - | · | - | `*` one row has no measurement here | 0.151523 ± 0.000267825 (W 0.00120404) | 0.150049 ± 0.000688579 (W 0.00114796) | - | · | - | `*` one row has no measurement here | 0.08574 ± 0.000595272 (W 0.000504301) | 0.15004 ± 0.000358929 (W 0.00104651) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.05145 ± 0.00838351 (W 0.000937537) | 1.04941 ± 0.00281486 (W 0.00088756) | - | · | - | `*` one row has no measurement here | 0.28408 ± 0.00177294 (W 0.00063307) | 0.283138 ± 0.00174487 (W 0.00120319) | - | · | - | `*` one row has no measurement here | 0.177612 ± 0.000663584 (W 0.00179806) | 0.272428 ± 0.00286238 (W 0.00399351) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.05395 ± 0.00340642 (W 0.00153275) | 1.05573 ± 0.00183685 (W 0.00169047) | - | · | - | `*` one row has no measurement here | 0.284541 ± 0.00292447 (W 0.000662521) | 0.282805 ± 0.00141666 (W 0.0016288) | - | · | - | `*` one row has no measurement here | 0.178652 ± 0.00146359 (W 0.000955497) | 0.275785 ± 0.00352554 (W 0.00452937) | - | 🔵 faer-fork 1.54× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.47794 ± 0.00738189 (W 0.00835109) | 7.47396 ± 0.00791209 (W 0.00412295) | - | · | - | `*` one row has no measurement here | 1.92178 ± 0.0089519 (W 0.00134672) | 1.9137 ± 0.00668262 (W 0.000950626) | - | · | - | `*` one row has no measurement here | 1.00827 ± 0.00598173 (W 0.00204885) | 1.13454 ± 0.00147586 (W 0.0852187) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.50875 ± 0.022594 (W 0.0122916) | 7.47996 ± 0.0203303 (W 0.00577706) | - | · | - | `*` one row has no measurement here | 1.93443 ± 0.000308571 (W 0.00248108) | 1.92664 ± 0.000695487 (W 0.00327686) | - | · | - | `*` one row has no measurement here | 1.01705 ± 0.00416349 (W 0.00258881) | 1.29619 ± 0.0111307 (W 0.0922466) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.6453 ± 0.0393199 (W 0.0555915) | 56.7452 ± 0.0639782 (W 0.0336024) | - | · | - | `*` one row has no measurement here | 14.6122 ± 0.0436128 (W 0.0131573) | 14.6929 ± 0.0695683 (W 0.00896038) | - | · | - | `*` one row has no measurement here | 7.95442 ± 0.0287734 (W 0.0717727) | 9.88128 ± 1.32999 (W 1.21782) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.7549 ± 0.0769117 (W 0.0371288) | 56.9339 ± 0.132351 (W 0.0659553) | - | · | - | `*` one row has no measurement here | 14.6082 ± 0.0195685 (W 0.0140715) | 14.5975 ± 0.00624224 (W 0.0158996) | - | · | - | `*` one row has no measurement here | 8.01835 ± 0.0342359 (W 0.0283654) | 10.0815 ± 0.228509 (W 1.32582) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.20102 ± 0.00382748 (W 0.0023805) | 2.20706 ± 0.0212811 (W 0.00331012) | - | · | - | `*` one row has no measurement here | 1.39142 ± 0.0015471 (W 0.000918823) | 0.58984 ± 0.00899904 (W 0.00191713) | - | 🔴 faer-fork 2.36× slower than `faer-upstream` | - | `*` one row has no measurement here | 1.35198 ± 0.0441511 (W 0.0327145) | 0.478279 ± 0.00304769 (W 0.0345748) | - | 🔴 faer-fork 2.83× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.20019 ± 0.00349761 (W 0.00079351) | 2.20658 ± 0.0205962 (W 0.00268444) | - | · | - | `*` one row has no measurement here | 1.39522 ± 0.00193965 (W 0.00167152) | 0.595863 ± 0.0116235 (W 0.00241653) | - | 🔴 faer-fork 2.34× slower than `faer-upstream` | - | `*` one row has no measurement here | 1.37624 ± 0.0396521 (W 0.0291135) | 0.477221 ± 0.00678041 (W 0.0365885) | - | 🔴 faer-fork 2.88× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 137.772 ± 0.132208 (W 0.0531271) | 138.083 ± 0.14275 (W 0.118294) | - | · | - | `*` one row has no measurement here | 85.6155 ± 0.0924798 (W 0.0285512) | 36.9379 ± 0.0565394 (W 0.0228831) | - | 🔴 faer-fork 2.32× slower than `faer-upstream` | - | `*` one row has no measurement here | 77.3946 ± 0.0845405 (W 0.0443988) | 25.1236 ± 0.0805944 (W 2.9658) | - | 🔴 faer-fork 3.08× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 137.859 ± 0.0938393 (W 0.080642) | 138.093 ± 0.0711263 (W 0.0491046) | - | · | - | `*` one row has no measurement here | 85.7636 ± 0.19152 (W 0.0571848) | 36.9436 ± 0.100899 (W 0.0202416) | - | 🔴 faer-fork 2.32× slower than `faer-upstream` | - | `*` one row has no measurement here | 77.4583 ± 0.102661 (W 0.0441864) | 25.0571 ± 3.57405 (W 0.169744) | - | 🔴 faer-fork 3.09× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.011882 ± 0.000130512 (W 5.06952e-05) | 0.011491 ± 0.00017512 (W 5.62965e-05) | 0.017513 ± 5.55608e-05 (W 5.70088e-05) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.011992 ± 0.000196088 (W 7.31437e-05) | 0.011572 ± 0.000208567 (W 7.52815e-05) | 0.017442 ± 7.23418e-05 (W 5.85662e-05) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012022 ± 6.96443e-05 (W 5.33788e-05) | 0.011441 ± 0.000107858 (W 7.86651e-05) | 0.017392 ± 4.62637e-05 (W 6.23883e-05) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.053069 ± 0.000185599 (W 0.000733251) | 0.051726 ± 0.000845735 (W 0.00103822) | 0.085859 ± 0.000183306 (W 0.00141238) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 0.053049 ± 0.000231733 (W 0.00114446) | 0.051515 ± 0.000203161 (W 0.000307678) | 0.08564 ± 0.000126824 (W 0.000218979) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.052969 ± 0.000194706 (W 0.000107374) | 0.051136 ± 0.000113873 (W 7.9153e-05) | 0.085389 ± 0.00022926 (W 0.000169413) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.139841 ± 0.000491962 (W 0.0010295) | 0.136886 ± 0.00276754 (W 0.00141167) | 0.225558 ± 0.000606079 (W 0.00140674) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.136163 ± 0.000582438 (W 0.00198093) | 0.136104 ± 0.000485001 (W 0.00190258) | 0.224727 ± 5.49303e-05 (W 0.00172863) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.13902 ± 0.00034714 (W 0.0016109) | 0.136275 ± 0.000109911 (W 0.00166015) | 0.2247 ± 0.000204448 (W 0.00184973) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.300522 ± 0.00111915 (W 0.00197431) | 0.29628 ± 0.00130754 (W 0.00208122) | 0.456829 ± 0.000261884 (W 0.00201334) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.264935 ± 0.00145485 (W 0.00199667) | 0.275474 ± 0.00249424 (W 0.00414969) | 0.457363 ± 0.00187961 (W 0.00249505) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  | 0.266176 ± 0.00127781 (W 0.00250668) | 0.26244 ± 0.000684883 (W 0.00193805) | 0.457454 ± 0.00436765 (W 0.0015039) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 2.02603 ± 0.00319828 (W 0.00472496) | 2.01304 ± 0.00908394 (W 0.00248291) | 3.14955 ± 0.0020087 (W 0.0128626) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 1.27218 ± 0.0105874 (W 0.00933182) | 1.3576 ± 0.00599885 (W 0.0119647) | 0.966513 ± 0.00312122 (W 0.00314586) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 1.16308 ± 0.00331479 (W 0.00320317) | 1.26166 ± 0.00878601 (W 0.0125636) | 0.673412 ± 0.00333502 (W 0.00283735) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  |
| `lu/n512/b1` | 13.8708 ± 0.00816876 (W 0.0225474) | 13.8307 ± 0.00278419 (W 0.0146666) | 19.7351 ± 0.0239437 (W 0.0348328) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 5.98948 ± 0.0123984 (W 0.0147841) | 6.42767 ± 0.0146409 (W 0.116756) | 6.17144 ± 0.00691075 (W 0.00925292) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · |  | 4.6878 ± 0.0159782 (W 0.0249583) | 5.00262 ± 0.0486362 (W 0.0175261) | 3.68933 ± 0.142135 (W 0.00717567) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.883127 ± 0.00114797 (W 0.00567982) | 0.879751 ± 0.0021651 (W 0.0140245) | 1.06199 ± 0.0287552 (W 0.00273776) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` | `!` between-start range over 5% | 0.647254 ± 0.00143534 (W 0.00337445) | 0.645635 ± 0.00267729 (W 0.00202043) | 1.10601 ± 0.027152 (W 0.00267965) | · | 🔵 faer-fork 1.71× faster than `lapack-mkl` |  | 0.603804 ± 0.000901123 (W 0.00328294) | 0.603357 ± 0.00208789 (W 0.00210443) | 1.11982 ± 0.0230054 (W 0.00177093) | · | 🔵 faer-fork 1.85× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 41.621 ± 0.067053 (W 0.0514357) | 41.6147 ± 0.0823208 (W 0.0515834) | 49.884 ± 0.72541 (W 0.0779736) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 17.2329 ± 0.0250248 (W 0.041629) | 17.2806 ± 0.0595042 (W 0.0397202) | 50.2738 ± 0.260946 (W 0.0715256) | · | 🔵 faer-fork 2.92× faster than `lapack-mkl` |  | 13.218 ± 0.0200599 (W 0.025981) | 13.1277 ± 0.0672655 (W 0.0342292) | 49.4587 ± 0.57485 (W 0.038557) | · | 🔵 faer-fork 3.74× faster than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 41.9842 ± 0.0844339 (W 0.0296912) | 41.9812 ± 0.099686 (W 0.104802) | 72.7597 ± 0.391765 (W 0.171519) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  | 13.3882 ± 0.0243531 (W 0.01653) | 17.9564 ± 0.0517349 (W 0.376875) | 21.1356 ± 0.267355 (W 0.0276825) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 7.7625 ± 0.0501553 (W 0.0229693) | 9.55582 ± 0.0590333 (W 0.233545) | 11.5597 ± 0.107051 (W 0.0175962) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.894048 ± 0.00231051 (W 0.00430783) | 0.893257 ± 0.00214165 (W 0.00242447) | 2.11134 ± 0.00621759 (W 0.00186792) | · | 🔵 faer-fork 2.36× faster than `lapack-mkl` |  | 0.299609 ± 0.000835532 (W 0.00197548) | 0.334034 ± 0.0489545 (W 0.0489298) | 0.592638 ± 0.00761692 (W 0.00359627) | · | 🔵 faer-fork 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.206718 ± 0.000996479 (W 0.00195216) | 0.277441 ± 0.00131234 (W 0.00480115) | 0.409767 ± 0.00249444 (W 0.0021434) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.98× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01609 ± 0.000115902 (W 5.21852e-05) | 0.015789 ± 0.000177455 (W 0.000110091) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01599 ± 7.66442e-05 (W 7.18978e-05) | 0.015679 ± 7.50555e-05 (W 6.67623e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01603 ± 0.00018037 (W 0.000115556) | 0.015729 ± 0.000215019 (W 9.98859e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.092172 ± 8.10987e-05 (W 0.00119366) | 0.090258 ± 0.000215126 (W 0.00131156) | - | · | - | `*` one row has no measurement here | 0.09099 ± 0.000301 (W 0.00123219) | 0.089767 ± 0.000196526 (W 0.00143024) | - | · | - | `*` one row has no measurement here | 0.091271 ± 0.000260615 (W 0.00126429) | 0.089827 ± 0.000115902 (W 0.00147203) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.267771 ± 0.000769418 (W 0.00139418) | 0.264771 ± 0.000549518 (W 0.0014141) | - | · | - | `*` one row has no measurement here | 0.266559 ± 0.000446696 (W 0.00158877) | 0.263408 ± 0.000204793 (W 0.00141418) | - | · | - | `*` one row has no measurement here | 0.266104 ± 0.000571021 (W 0.00160043) | 0.26376 ± 0.000100957 (W 0.00142432) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.758294 ± 0.00541056 (W 0.00413783) | 0.74848 ± 0.00163405 (W 0.00647137) | - | · | - | `*` one row has no measurement here | 0.685835 ± 0.000992336 (W 0.00360453) | 0.741784 ± 0.00408011 (W 0.00720275) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.682243 ± 0.00806439 (W 0.00431065) | 0.74396 ± 0.00155862 (W 0.00722536) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.76881 ± 0.0264392 (W 0.00912939) | 5.75107 ± 0.000669574 (W 0.0116418) | - | · | - | `*` one row has no measurement here | 3.44836 ± 0.00971592 (W 0.00498876) | 5.72161 ± 0.0189133 (W 0.00316113) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here | 3.13627 ± 0.00451166 (W 0.00656744) | 5.73128 ± 0.0316057 (W 0.0105825) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 39.8263 ± 0.280748 (W 0.0323325) | 39.7253 ± 0.282146 (W 0.397941) | - | · | - | `*` one row has no measurement here | 16.9667 ± 0.0337229 (W 0.0225079) | 24.4988 ± 0.191044 (W 0.0307806) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here | 13.5288 ± 0.0283543 (W 0.0267523) | 22.1313 ± 0.0349922 (W 0.0461259) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.6678 ± 0.00367332 (W 0.00256589) | 1.66769 ± 0.00625692 (W 0.00187658) | - | · | - | `*` one row has no measurement here | 0.846074 ± 0.00135816 (W 0.00374634) | 1.65171 ± 0.00585042 (W 0.00311997) | - | 🔵 faer-fork 1.95× faster than `faer-upstream` | - | `*` one row has no measurement here | 0.749649 ± 0.0111937 (W 0.00341763) | 1.64561 ± 0.0018522 (W 0.00315345) | - | 🔵 faer-fork 2.20× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 143.003 ± 1.03563 (W 0.41113) | 142.251 ± 0.834814 (W 0.845402) | - | · | - | `*` one row has no measurement here | 46.6155 ± 0.123781 (W 0.174246) | 49.0169 ± 0.417943 (W 0.377222) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here | 23.8461 ± 0.1123 (W 0.076465) | 26.4636 ± 0.159524 (W 0.123992) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 226.224 ± 7.12232 (W 0.557319) | 226.097 ± 7.39964 (W 0.596365) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 80.9569 ± 0.827401 (W 0.316103) | 86.9754 ± 2.08325 (W 0.212421) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here | 53.2635 ± 1.57302 (W 0.279018) | 54.7094 ± 0.0822924 (W 0.205092) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 2.31889 ± 0.0524829 (W 0.00832751) | 2.2966 ± 0.0397937 (W 0.0106451) | - | · | - | `*` one row has no measurement here | 1.27383 ± 0.00813243 (W 0.00361749) | 2.28444 ± 0.0284912 (W 0.0115626) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.13498 ± 0.0117631 (W 0.00252305) | 2.29396 ± 0.0161548 (W 0.00857031) | - | 🔵 faer-fork 2.02× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004939 ± 1.0504e-05 (W 4.74679e-05) | 0.005169 ± 2.60832e-05 (W 2.33923e-05) | 0.007905 ± 4.58258e-05 (W 4.86344e-05) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00495 ± 5.45924e-05 (W 4.77106e-05) | 0.00531 ± 6.08276e-05 (W 4.10634e-05) | 0.008035 ± 6.4291e-05 (W 4.3359e-05) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.005029 ± 3.25115e-05 (W 4.25594e-05) | 0.005189 ± 0.000110666 (W 4.95399e-05) | 0.008015 ± 9.64365e-05 (W 3.97492e-05) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.029535 ± 0.000176163 (W 7.17168e-05) | 0.029836 ± 0.000179536 (W 7.68115e-05) | 0.043892 ± 0.000411873 (W 0.000117771) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.029505 ± 0.000110151 (W 0.000122678) | 0.030025 ± 0.000151163 (W 0.000107174) | 0.043922 ± 0.000481666 (W 9.41446e-05) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.029415 ± 0.000104083 (W 8.82043e-05) | 0.029936 ± 0.000377467 (W 7.22233e-05) | 0.044053 ± 0.00050664 (W 0.000157061) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.083836 ± 0.000232337 (W 0.000173391) | 0.083074 ± 0.00340647 (W 0.00147118) | 0.125043 ± 0.000353849 (W 0.000202012) | · | 🔵 faer-fork 1.49× faster than `lapack-mkl` | `!` between-start range over 5% | 0.087152 ± 0.0001138 (W 0.000925355) | 0.086452 ± 0.000139216 (W 0.000835842) | 0.124622 ± 0.00130175 (W 0.00105724) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.087053 ± 0.000362288 (W 0.00104275) | 0.086892 ± 0.000489277 (W 0.000223285) | 0.125223 ± 0.000348038 (W 0.000161927) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.175957 ± 0.000414714 (W 0.00145206) | 0.174325 ± 0.000693373 (W 0.00154852) | 0.409361 ± 0.000404909 (W 0.00312108) | · | 🔵 faer-fork 2.33× faster than `lapack-mkl` |  | 0.15586 ± 0.00150853 (W 0.00123338) | 0.164537 ± 0.000554744 (W 0.00352313) | 0.40755 ± 0.00133026 (W 0.00218063) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 2.61× faster than `lapack-mkl` |  | 0.154788 ± 0.000482546 (W 0.00137638) | 0.15596 ± 0.000802009 (W 0.00114251) | 0.410315 ± 0.00104201 (W 0.00147194) | · | 🔵 faer-fork 2.65× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 1.13931 ± 0.00372153 (W 0.00163719) | 1.12936 ± 0.00164984 (W 0.0015834) | 1.59945 ± 0.00886924 (W 0.00428455) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.668427 ± 0.012278 (W 0.0111752) | 0.710235 ± 0.00578691 (W 0.00704717) | 0.587187 ± 0.0103111 (W 0.00848645) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 0.626098 ± 0.00310049 (W 0.0023345) | 0.694231 ± 0.00277944 (W 0.0123878) | 0.463301 ± 0.00222448 (W 0.0023092) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.53438 ± 0.0125784 (W 0.00487852) | 7.52976 ± 0.0115875 (W 0.00609858) | 12.0777 ± 0.0334784 (W 0.0134992) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 2.81256 ± 0.00688205 (W 0.0148789) | 3.03541 ± 0.087146 (W 0.0908478) | 3.50589 ± 0.0294979 (W 0.0151033) | 🔵 faer-fork 1.08× faster than `faer-upstream` (marginal: spread 0.68 of the difference) | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5% | 2.19734 ± 0.00991603 (W 0.0115731) | 2.37737 ± 0.00805269 (W 0.0536876) | 1.83433 ± 0.0207356 (W 0.00970285) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001202 ± 1e-05 (W 2.09356e-05) | 0.001192 ± 2.08167e-05 (W 1.49399e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001222 ± 1.73205e-05 (W 2.56164e-05) | 0.001203 ± 2.13776e-05 (W 1.51658e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001232 ± 1.52753e-05 (W 2.28035e-05) | 0.001232 ± 2.12211e-05 (W 1.48054e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002825 ± 2.64575e-05 (W 2.58844e-05) | 0.002795 ± 0 (W 1.51394e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002895 ± 6.06658e-05 (W 3.3709e-05) | 0.003266 ± 0.000225227 (W 2.49459e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002916 ± 7.55447e-05 (W 3.39455e-05) | 0.003005 ± 0.000112073 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.004999 ± 0.000376919 (W 2.23607e-05) | 0.004979 ± 0.00012454 (W 3.82792e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00512 ± 1.0504e-05 (W 4.0377e-05) | 0.005019 ± 3.25115e-05 (W 1.82291e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00548 ± 0.000331201 (W 4.01161e-05) | 0.00536 ± 0.000345515 (W 3.16907e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007995 ± 0.00062346 (W 1.92354e-05) | 0.008015 ± 0.000631627 (W 1.51063e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007364 ± 0.000360237 (W 4.57624e-05) | 0.007174 ± 0.000439778 (W 3.11448e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007935 ± 0.000312459 (W 5.94138e-05) | 0.007804 ± 0.000280726 (W 4.88191e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.022982 ± 0.00191268 (W 0.000126112) | 0.022762 ± 0.00163549 (W 0.000137004) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.024876 ± 0.00142833 (W 0.000344984) | 0.024355 ± 0.00103176 (W 0.000147754) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.024506 ± 0.00132742 (W 0.00019306) | 0.024295 ± 0.000978272 (W 0.000225956) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n512/b1` | 0.086602 ± 0.00343431 (W 0.000820441) | 0.086472 ± 0.00357492 (W 0.00162992) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.064039 ± 0.00162108 (W 0.000522267) | 0.062547 ± 0.00155212 (W 0.000732696) | - | · | - | `*` one row has no measurement here | 0.062907 ± 0.0005715 (W 0.00108458) | 0.061505 ± 0.000575719 (W 0.000710107) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.012994 ± 7.37111e-05 (W 4.62731e-05) | 0.012553 ± 6.48614e-05 (W 4.76162e-05) | 0.017242 ± 0.000100732 (W 5.64199e-05) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013094 ± 2.88675e-05 (W 3.35753e-05) | 0.012654 ± 3.21455e-05 (W 4.72366e-05) | 0.017312 ± 2.6839e-05 (W 9.6464e-05) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013134 ± 5.07642e-05 (W 7.18491e-05) | 0.012934 ± 0.000240576 (W 5.65093e-05) | 0.017262 ± 3.10966e-05 (W 6.18159e-05) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.054552 ± 0.000107643 (W 0.000361068) | 0.053449 ± 0.000226018 (W 0.000114168) | 0.083286 ± 0.000227377 (W 0.00153251) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.054732 ± 0.00047901 (W 0.000221261) | 0.053249 ± 0.00119914 (W 0.000229214) | 0.082975 ± 6.60404e-05 (W 0.000859105) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.055003 ± 8.00021e-05 (W 0.000137358) | 0.053709 ± 0.000284419 (W 0.00140462) | 0.082754 ± 5.28299e-05 (W 0.000174557) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.143979 ± 0.00118809 (W 0.00145989) | 0.14036 ± 0.000250604 (W 0.000161384) | 0.219141 ± 0.000365811 (W 0.00170293) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 0.140671 ± 0.000664825 (W 0.00170324) | 0.140042 ± 0.00209734 (W 0.00212986) | 0.218208 ± 0.000138524 (W 0.00148205) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.142064 ± 0.000108002 (W 0.00153732) | 0.139769 ± 0.000306739 (W 0.00138155) | 0.218017 ± 0.000194171 (W 0.00115708) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.296795 ± 0.00260965 (W 0.00119773) | 0.293588 ± 0.00518407 (W 0.0025758) | 0.44423 ± 0.000699361 (W 0.00283288) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 0.25844 ± 0.00139939 (W 0.00296844) | 0.267798 ± 0.00333543 (W 0.00347918) | 0.445402 ± 0.0021928 (W 0.0026237) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 0.258403 ± 0.00117693 (W 0.00122497) | 0.254966 ± 0.00212242 (W 0.00156447) | 0.446813 ± 0.00190078 (W 0.0018621) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 1.9443 ± 0.0124338 (W 0.00400622) | 1.93139 ± 0.00626908 (W 0.00220789) | 2.6585 ± 0.00486768 (W 0.00944177) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 1.1829 ± 0.0172378 (W 0.0123582) | 1.23859 ± 0.00554319 (W 0.0117119) | 0.85777 ± 0.00267979 (W 0.00349547) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 1.0568 ± 0.00510953 (W 0.00443678) | 1.12376 ± 0.00574529 (W 0.0127662) | 0.651171 ± 0.00515855 (W 0.00443323) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.62× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 13.8935 ± 0.0270381 (W 0.0191945) | 13.8408 ± 0.0316426 (W 0.0197476) | 18.0167 ± 0.0120702 (W 0.0457811) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 5.79969 ± 0.0150262 (W 0.0190765) | 6.29754 ± 0.0257101 (W 0.130012) | 5.35636 ± 0.0250167 (W 0.0143739) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 4.44427 ± 0.0160798 (W 0.0104872) | 4.77656 ± 0.0265423 (W 0.0302839) | 3.30234 ± 0.00921 (W 0.00427686) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.033613 ± 0.000184481 (W 0.000279541) | 0.033723 ± 0.000368553 (W 0.000250755) | 0.026048 ± 5.48361e-05 (W 7.48211e-05) | · | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 0.034193 ± 8.56757e-05 (W 0.000144773) | 0.047679 ± 0.000111805 (W 0.000933171) | 0.026229 ± 0.000135769 (W 6.20427e-05) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.033773 ± 9.53939e-05 (W 0.000241396) | 0.054571 ± 0.000215933 (W 0.000706677) | 0.026029 ± 0.000225456 (W 4.77493e-05) | 🔵 faer-fork 1.62× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.160099 ± 0.000444882 (W 0.000391087) | 0.160839 ± 0.000754029 (W 0.000310541) | 0.755611 ± 0.000482669 (W 0.00138169) | · | 🔵 faer-fork 4.72× faster than `lapack-mkl` |  | 0.138989 ± 0.00110317 (W 0.00136026) | 0.208356 ± 0.00108041 (W 0.00179137) | 0.1553 ± 0.000269089 (W 0.00142815) | 🔵 faer-fork 1.50× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.138046 ± 0.000310922 (W 0.0013397) | 0.242394 ± 0.00292657 (W 0.00237537) | 0.155351 ± 7.50267e-05 (W 0.00148439) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.389036 ± 0.00112188 (W 0.00116365) | 0.390741 ± 0.000690745 (W 0.00144557) | 2.43964 ± 0.00153812 (W 0.00419481) | · | 🔵 faer-fork 6.27× faster than `lapack-mkl` |  | 0.280314 ± 0.000241123 (W 0.00131277) | 0.423602 ± 0.00174945 (W 0.0026688) | 0.479935 ± 0.0022288 (W 0.00169291) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔵 faer-fork 1.71× faster than `lapack-mkl` |  | 0.267897 ± 0.00144792 (W 0.00144172) | 0.483888 ± 0.00193389 (W 0.00244615) | 0.480378 ± 0.00160852 (W 0.00211424) | 🔵 faer-fork 1.81× faster than `faer-upstream` | 🔵 faer-fork 1.79× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.73972 ± 0.000933132 (W 0.00178019) | 0.739493 ± 0.000770696 (W 0.00200398) | 0.907837 ± 0.00327433 (W 0.00319903) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.459527 ± 0.00198261 (W 0.00143685) | 0.654833 ± 0.00213087 (W 0.00285518) | 0.435574 ± 0.00140721 (W 0.00174891) | 🔵 faer-fork 1.43× faster than `faer-upstream` | 🔴 faer-fork 1.05× slower than `lapack-mkl` |  | 0.418822 ± 0.00320111 (W 0.00166348) | 0.753077 ± 0.0100626 (W 0.00248178) | 0.304808 ± 0.00125413 (W 0.00199481) | 🔵 faer-fork 1.80× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.45524 ± 0.00897289 (W 0.00370581) | 4.46774 ± 0.00366848 (W 0.00425291) | 5.53596 ± 0.029228 (W 0.0107389) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 2.15895 ± 0.00555182 (W 0.00570956) | 2.54593 ± 0.00681695 (W 0.00287054) | 1.57334 ± 0.00224468 (W 0.00408577) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 1.82178 ± 0.00694073 (W 0.00273629) | 2.6851 ± 0.0302941 (W 0.0160973) | 1.5882 ± 0.0010437 (W 0.00202822) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 28.8593 ± 0.0449343 (W 0.00767415) | 28.9313 ± 0.0109233 (W 0.0157302) | 37.9614 ± 0.054283 (W 0.0375558) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 10.3913 ± 0.00681332 (W 0.0107091) | 10.8121 ± 0.0171858 (W 0.0164006) | 11.42 ± 0.0324898 (W 0.0201646) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 7.43454 ± 0.0993185 (W 0.0049155) | 9.96136 ± 0.147068 (W 0.0842907) | 5.81413 ± 0.101008 (W 0.00755721) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.26079 ± 0.0524592 (W 0.00275282) | 2.26373 ± 0.0351821 (W 0.00183886) | 2.23441 ± 0.020437 (W 0.00411103) | · | · |  | 1.94749 ± 0.00211007 (W 0.00273948) | 1.59144 ± 0.0041481 (W 0.00274118) | 1.36498 ± 0.00854271 (W 0.00279191) | 🔴 faer-fork 1.22× slower than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 1.98007 ± 0.0128835 (W 0.00889953) | 1.63929 ± 0.0166995 (W 0.00895876) | 0.850769 ± 0.00631023 (W 0.00211269) | 🔴 faer-fork 1.21× slower than `faer-upstream` | 🔴 faer-fork 2.33× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 89.8053 ± 0.0833368 (W 0.0261452) | 90.0041 ± 0.171288 (W 0.405995) | 103.635 ± 1.08424 (W 0.158456) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 64.9845 ± 0.677674 (W 0.0929502) | 41.1829 ± 0.507717 (W 0.0454808) | 31.2214 ± 0.486769 (W 0.0766295) | 🔴 faer-fork 1.58× slower than `faer-upstream` | 🔴 faer-fork 2.08× slower than `lapack-mkl` |  | 61.7695 ± 0.141751 (W 0.0730843) | 38.9537 ± 0.413954 (W 0.361644) | 17.5837 ± 0.122081 (W 0.101812) | 🔴 faer-fork 1.59× slower than `faer-upstream` | 🔴 faer-fork 3.51× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.022 ± 0.490524 (W 0.289005) | 95.7012 ± 0.305978 (W 0.321569) | 150.271 ± 0.540723 (W 0.617427) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 24.9425 ± 0.0590804 (W 0.0170075) | 25.1537 ± 0.0918194 (W 0.0304292) | 37.3612 ± 0.0966918 (W 0.0173869) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 13.2993 ± 0.10954 (W 0.0211977) | 17.8556 ± 0.62415 (W 0.768128) | 19.2278 ± 0.00872785 (W 0.0217469) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 2.2245 ± 0.0130912 (W 0.00282894) | 2.22311 ± 0.00360602 (W 0.00288503) | 16.8436 ± 0.0293994 (W 0.0105427) | · | 🔵 faer-fork 7.57× faster than `lapack-mkl` |  | 0.662388 ± 0.00148529 (W 0.00180369) | 0.7183 ± 0.00357729 (W 0.00207485) | 1.28894 ± 0.0059269 (W 0.00343451) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.95× faster than `lapack-mkl` |  | 0.406864 ± 0.00169907 (W 0.00167862) | 0.668873 ± 0.013173 (W 0.0177818) | 0.707305 ± 0.000323062 (W 0.00112558) | 🔵 faer-fork 1.64× faster than `faer-upstream` | 🔵 faer-fork 1.74× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.067817 ± 0.000174872 (W 0.000208503) | 0.068047 ± 0.00010504 (W 0.00133287) | 0.048441 ± 0.00012752 (W 6.22896e-05) | · | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  | 0.068798 ± 0.000483923 (W 0.000314069) | 0.081802 ± 0.000185961 (W 0.000285236) | 0.048271 ± 0.000117772 (W 6.72778e-05) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.068798 ± 0.000358277 (W 0.000359585) | 0.088765 ± 0.000510465 (W 0.000816153) | 0.048359 ± 5.1449e-05 (W 7.51612e-05) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.310962 ± 0.000661218 (W 0.00174173) | 0.310135 ± 0.000830598 (W 0.00188976) | 0.31841 ± 0.000427156 (W 0.00190112) | · | · |  | 0.227943 ± 0.000808743 (W 0.00216628) | 0.317283 ± 0.000846231 (W 0.00209354) | 0.287884 ± 0.00225195 (W 0.00110628) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.221461 ± 0.00065804 (W 0.00164836) | 0.357293 ± 0.00141191 (W 0.00281206) | 0.263654 ± 0.00475908 (W 0.00150454) | 🔵 faer-fork 1.61× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |
| `qr/n96/b1` | 0.763098 ± 0.00131032 (W 0.0013754) | 0.759747 ± 0.00241603 (W 0.00192779) | 0.931898 ± 0.000677349 (W 0.0010563) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.456544 ± 0.00194929 (W 0.0016523) | 0.611464 ± 0.0045629 (W 0.00408032) | 0.736256 ± 0.000910517 (W 0.00142451) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.409574 ± 0.00165312 (W 0.00163152) | 0.686956 ± 0.0102385 (W 0.00497601) | 0.671535 ± 0.000915732 (W 0.00159175) | 🔵 faer-fork 1.68× faster than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.54603 ± 0.00690721 (W 0.00254656) | 1.5396 ± 0.00113703 (W 0.00197509) | 1.96951 ± 0.003353 (W 0.00454265) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 0.778668 ± 0.00591526 (W 0.00194004) | 1.00275 ± 0.00803856 (W 0.00352794) | 1.05504 ± 0.0031929 (W 0.00472205) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.663249 ± 0.000999032 (W 0.00264029) | 1.1003 ± 0.00527895 (W 0.00415013) | 0.799722 ± 0.00898088 (W 0.00325971) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |
| `qr/n256/b1` | 10.0909 ± 0.0142843 (W 0.00414141) | 10.0836 ± 0.00121769 (W 0.00681737) | 12.3336 ± 0.00968629 (W 0.0141534) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 3.7807 ± 0.0226994 (W 0.00370049) | 4.14665 ± 0.0189379 (W 0.00554834) | 5.12484 ± 0.027881 (W 0.0108153) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 2.80185 ± 0.0134328 (W 0.00257445) | 4.1411 ± 0.00695293 (W 0.0335505) | 4.13823 ± 0.0374609 (W 0.0106568) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 68.7703 ± 0.0995127 (W 0.0370765) | 68.725 ± 0.0684628 (W 0.0268334) | 79.8393 ± 0.0911019 (W 0.0660042) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 21.229 ± 0.0314708 (W 0.0136078) | 21.6661 ± 0.0223582 (W 0.0133456) | 29.5011 ± 0.195134 (W 0.0303317) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 13.4893 ± 0.00906704 (W 0.0123134) | 18.1111 ± 0.144221 (W 0.24065) | 17.3184 ± 0.0378284 (W 0.0135077) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.60872 ± 0.00656408 (W 0.00398896) | 4.62315 ± 0.0267107 (W 0.00407404) | 4.8423 ± 0.0244557 (W 0.00685272) | · | · |  | 3.55353 ± 0.00656894 (W 0.006169) | 2.37331 ± 0.0533744 (W 0.0523703) | 3.05206 ± 0.0109664 (W 0.00509439) | 🔴 faer-fork 1.50× slower than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 3.55087 ± 0.0351851 (W 0.0244858) | 2.31526 ± 0.0186872 (W 0.0623461) | 2.28075 ± 0.00756137 (W 0.00406949) | 🔴 faer-fork 1.53× slower than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 243.502 ± 0.297712 (W 0.251006) | 243.456 ± 0.706135 (W 0.357984) | 214.314 ± 1.5955 (W 0.460378) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 159.302 ± 2.59825 (W 0.209358) | 84.307 ± 2.74268 (W 0.414936) | 74.1961 ± 0.515928 (W 0.355486) | 🔴 faer-fork 1.89× slower than `faer-upstream` | 🔴 faer-fork 2.15× slower than `lapack-mkl` | `!` between-start range over 5% | 151.976 ± 2.47864 (W 0.433069) | 73.3109 ± 1.56078 (W 2.72277) | 41.9598 ± 0.112541 (W 0.123102) | 🔴 faer-fork 2.07× slower than `faer-upstream` | 🔴 faer-fork 3.62× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 102.048 ± 0.42579 (W 0.195839) | 102.554 ± 0.753399 (W 0.15409) | 187.514 ± 0.941313 (W 0.699131) | · | 🔵 faer-fork 1.84× faster than `lapack-mkl` |  | 28.0563 ± 0.0867714 (W 0.0298114) | 28.3175 ± 0.172514 (W 0.0365615) | 71.4977 ± 8.76306 (W 0.36835) | · | 🔵 faer-fork 2.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 15.6513 ± 0.0637419 (W 0.0324716) | 19.7753 ± 0.656663 (W 0.704793) | 44.763 ± 4.58579 (W 0.45203) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 2.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1` | 2.39865 ± 0.00832665 (W 0.0040463) | 2.41054 ± 0.0145914 (W 0.0037472) | 3.90063 ± 0.207697 (W 0.0143463) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` | `!` between-start range over 5% | 0.78262 ± 0.00275991 (W 0.00168351) | 0.869201 ± 0.00184085 (W 0.00145118) | 2.10706 ± 0.0540676 (W 0.0126279) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 2.69× faster than `lapack-mkl` |  | 0.518441 ± 0.00110598 (W 0.00174918) | 0.846199 ± 0.0111472 (W 0.0147193) | 1.20307 ± 0.094727 (W 0.0231499) | 🔵 faer-fork 1.63× faster than `faer-upstream` | 🔵 faer-fork 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.158867 ± 0.000329673 (W 0.00113065) | 0.158254 ± 0.000180003 (W 0.00127434) | 0.100167 ± 3.15753e-05 (W 0.000131774) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  | 0.15994 ± 0.000789924 (W 0.000206967) | 0.157876 ± 0.000774897 (W 0.00138509) | 0.100136 ± 0.000456521 (W 0.000132401) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  | 0.158727 ± 0.000897965 (W 0.00015183) | 0.157975 ± 0.000299502 (W 0.00129513) | 0.100107 ± 3.64737e-05 (W 0.000115629) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.626037 ± 0.00161982 (W 0.00160182) | 0.62502 ± 0.000433021 (W 0.00145398) | 0.479414 ± 0.000526261 (W 0.00155921) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  | 0.624615 ± 0.000528149 (W 0.00156049) | 0.623844 ± 0.00199009 (W 0.00197216) | 0.479808 ± 0.00124369 (W 0.00165733) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.624768 ± 0.000960813 (W 0.00125139) | 0.623927 ± 0.00208113 (W 0.001447) | 0.477814 ± 0.000494516 (W 0.00181595) | · | 🔴 faer-fork 1.31× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.48025 ± 0.000925489 (W 0.00214189) | 1.48134 ± 0.00363333 (W 0.00238325) | 1.3392 ± 0.0013643 (W 0.00161819) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.47696 ± 0.00132918 (W 0.00172351) | 1.47588 ± 0.00200951 (W 0.00265271) | 1.33541 ± 0.00412435 (W 0.00168138) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.47845 ± 0.00186688 (W 0.00298706) | 1.47572 ± 0.00580108 (W 0.00158783) | 1.33312 ± 0.00224379 (W 0.00155568) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.44892 ± 0.00236604 (W 0.00554703) | 3.4383 ± 0.00713797 (W 0.00594728) | 2.7074 ± 0.00204971 (W 0.00576926) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 2.85142 ± 0.0104786 (W 0.00727408) | 2.93132 ± 0.00503144 (W 0.00479421) | 2.01213 ± 0.00612404 (W 0.00474817) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 2.89964 ± 0.0134146 (W 0.00694397) | 2.9478 ± 0.00570931 (W 0.00536999) | 1.90559 ± 0.00489202 (W 0.00541994) | · | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 18.9823 ± 0.0217307 (W 0.0191203) | 18.9433 ± 0.0792629 (W 0.018036) | 17.9706 ± 0.0439293 (W 0.0186414) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 12.926 ± 0.0201054 (W 0.0122623) | 15.9752 ± 0.0630187 (W 0.0401475) | 10.9954 ± 0.0253218 (W 0.0126296) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 12.6585 ± 0.0358716 (W 0.0235944) | 15.9009 ± 0.00742508 (W 0.0283926) | 9.62559 ± 0.0157047 (W 0.0193661) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 109.333 ± 0.790615 (W 0.513121) | 109.574 ± 0.743884 (W 0.415349) | 150.547 ± 0.881213 (W 0.132296) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 53.5253 ± 0.237755 (W 0.128591) | 56.4539 ± 0.198266 (W 0.170305) | 64.2635 ± 0.262884 (W 0.0675052) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 46.5541 ± 0.0667715 (W 0.0449591) | 50.3619 ± 0.169629 (W 0.0353942) | 45.2176 ± 1.49189 (W 0.0449647) | 🔵 faer-fork 1.08× faster than `faer-upstream` | · | `!` between-start range over 5% |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.96419 ± 0.00798497 (W 0.0173915) | 2.95617 ± 0.0133857 (W 0.00327228) | 3.64758 ± 0.00250353 (W 0.00431254) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.69224 ± 0.00506801 (W 0.00701476) | 2.34545 ± 0.00285137 (W 0.0111476) | 2.7868 ± 0.00801195 (W 0.00392838) | 🔴 faer-fork 1.15× slower than `faer-upstream` | · |  | 2.74518 ± 0.00386367 (W 0.00982362) | 2.40109 ± 0.00499821 (W 0.00616297) | 2.29556 ± 0.0178251 (W 0.00183202) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 109.973 ± 0.0893612 (W 0.336506) | 110.043 ± 0.106219 (W 0.0731389) | 142.199 ± 1.89579 (W 0.188954) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 79.9238 ± 0.0184046 (W 0.090995) | 59.5114 ± 0.0715808 (W 0.120631) | 48.7387 ± 0.95578 (W 0.105081) | 🔴 faer-fork 1.34× slower than `faer-upstream` | 🔴 faer-fork 1.64× slower than `lapack-mkl` |  | 76.3989 ± 0.145901 (W 0.0668778) | 57.2853 ± 0.0945866 (W 0.45053) | 32.1383 ± 0.259917 (W 0.140687) | 🔴 faer-fork 1.33× slower than `faer-upstream` | 🔴 faer-fork 2.38× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 121.943 ± 0.0853162 (W 0.35091) | 121.836 ± 0.278096 (W 0.0630256) | 192.122 ± 1.45509 (W 0.832845) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 91.8273 ± 0.0200839 (W 0.105491) | 71.6435 ± 0.0918636 (W 0.133431) | 85.1425 ± 0.82751 (W 0.310804) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 88.2391 ± 0.176107 (W 0.153275) | 68.8603 ± 0.365538 (W 0.339345) | 55.6675 ± 0.322158 (W 0.176309) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 3.06191 ± 0.019492 (W 0.004213) | 3.09634 ± 0.0455195 (W 0.0037733) | 5.30419 ± 0.0657483 (W 0.010887) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  | 2.76366 ± 0.00696754 (W 0.00758644) | 2.42948 ± 0.00591729 (W 0.00362482) | 3.71928 ± 0.101053 (W 0.0103388) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` | `!` between-start range over 5% | 2.8097 ± 0.00811258 (W 0.00804794) | 2.46419 ± 0.00719629 (W 0.00789025) | 3.22927 ± 0.0367771 (W 0.012921) | 🔴 faer-fork 1.14× slower than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.23208 ± 0.00108145 (W 0.00101661) | 0.231081 ± 0.000870059 (W 0.00129511) | 0.249337 ± 0.000445858 (W 0.0012332) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.233433 ± 0.00137254 (W 0.00140888) | 0.231329 ± 0.000514326 (W 0.00194919) | 0.257801 ± 0.000704753 (W 0.00148089) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.232293 ± 0.00272914 (W 0.0015913) | 0.231242 ± 0.00067337 (W 0.00197216) | 0.25843 ± 0.00074394 (W 0.00131218) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.2537 ± 0.00277435 (W 0.00171069) | 1.25089 ± 0.00086525 (W 0.0016716) | 1.31153 ± 0.000274607 (W 0.00197202) | · | · |  | 1.14376 ± 0.00103624 (W 0.00148082) | 1.17411 ± 0.00161356 (W 0.00197637) | 1.00812 ± 0.00319772 (W 0.00112303) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 1.11765 ± 0.00316701 (W 0.0012418) | 1.17469 ± 0.00417783 (W 0.00232294) | 0.970996 ± 0.00107004 (W 0.00255509) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.10396 ± 0.00945724 (W 0.00252586) | 3.07975 ± 0.00330798 (W 0.000772093) | 3.41199 ± 0.00155536 (W 0.00255883) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 2.72304 ± 0.00632329 (W 0.00405399) | 2.74792 ± 0.00353354 (W 0.00586577) | 2.5012 ± 0.00655024 (W 0.00310822) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 2.65733 ± 0.00331743 (W 0.00388192) | 2.7723 ± 0.00724127 (W 0.00299974) | 2.32212 ± 0.00477999 (W 0.00233221) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.72677 ± 0.0187451 (W 0.00820934) | 5.69822 ± 0.0206785 (W 0.00936823) | 6.95948 ± 0.0186328 (W 0.00723614) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 3.93036 ± 0.0177169 (W 0.0193738) | 4.04667 ± 0.0160782 (W 0.0165656) | 4.10304 ± 0.00775219 (W 0.00568248) | · | · |  | 3.76128 ± 0.0146217 (W 0.00724568) | 4.04937 ± 0.00303602 (W 0.00580904) | 3.6114 ± 0.002515 (W 0.00833023) | 🔵 faer-fork 1.08× faster than `faer-upstream` | · |  |
| `svd_thin/n256/b1` | 33.7293 ± 0.141242 (W 0.0665762) | 33.8377 ± 0.084608 (W 0.0170296) | 43.1284 ± 0.179171 (W 0.0167573) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 18.3038 ± 0.0624954 (W 0.025761) | 21.356 ± 0.0507294 (W 0.023937) | 20.9988 ± 0.0295133 (W 0.0432776) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 16.7728 ± 0.0563292 (W 0.0176231) | 20.8356 ± 0.163155 (W 0.139714) | 17.1145 ± 0.0599599 (W 0.0193416) | 🔵 faer-fork 1.24× faster than `faer-upstream` | · |  |
| `svd_thin/n512/b1` | 208.767 ± 0.230206 (W 0.43848) | 209.175 ± 0.839681 (W 0.378116) | 305.706 ± 1.03692 (W 0.339454) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 82.8296 ± 0.14222 (W 0.0758617) | 86.0518 ± 0.215433 (W 0.138005) | 122.141 ± 1.2039 (W 0.112418) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 65.4563 ± 0.083673 (W 0.0734562) | 73.5859 ± 0.211638 (W 0.319393) | 85.0034 ± 2.50665 (W 0.245817) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.88664 ± 0.0131052 (W 0.00409629) | 5.90229 ± 0.0590327 (W 0.00712174) | 8.54022 ± 0.099851 (W 0.0100766) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 4.70421 ± 0.00458368 (W 0.00360106) | 3.55854 ± 0.00208524 (W 0.00448513) | 5.39076 ± 0.0414117 (W 0.0086175) | 🔴 faer-fork 1.32× slower than `faer-upstream` | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 4.70514 ± 0.0117498 (W 0.0281982) | 3.59443 ± 0.00311114 (W 0.0201526) | 4.4411 ± 0.0355674 (W 0.00627592) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 268.098 ± 0.274 (W 0.448127) | 268.341 ± 0.303574 (W 0.0942947) | 368.22 ± 7.95155 (W 0.902939) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 177.853 ± 0.174655 (W 0.293273) | 106.338 ± 4.61458 (W 0.192037) | 129.983 ± 6.57046 (W 0.725822) | 🔴 faer-fork 1.67× slower than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` | `!` between-start range over 5% | 171.739 ± 4.69703 (W 0.277905) | 94.9135 ± 4.73081 (W 0.675306) | 74.7761 ± 6.71966 (W 0.386755) | 🔴 faer-fork 1.81× slower than `faer-upstream` | 🔴 faer-fork 2.30× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 280.822 ± 0.597763 (W 0.418038) | 280.683 ± 0.22179 (W 0.187528) | 536.068 ± 3.72068 (W 2.65647) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 190.643 ± 0.485463 (W 0.236684) | 119.064 ± 6.04577 (W 0.511513) | 191.713 ± 7.07284 (W 0.316968) | 🔴 faer-fork 1.60× slower than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 177.232 ± 4.02546 (W 0.41845) | 108.277 ± 0.397505 (W 0.943978) | 111.786 ± 6.30195 (W 0.208566) | 🔴 faer-fork 1.64× slower than `faer-upstream` | 🔴 faer-fork 1.59× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 6.03582 ± 0.00796769 (W 0.0034394) | 6.03998 ± 0.0223183 (W 0.00331382) | 11.7325 ± 0.205353 (W 0.0136342) | · | 🔵 faer-fork 1.94× faster than `lapack-mkl` |  | 4.84933 ± 0.0146911 (W 0.0106962) | 3.72179 ± 0.022578 (W 0.00536182) | 7.46694 ± 0.184067 (W 0.0185023) | 🔴 faer-fork 1.30× slower than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 4.85611 ± 0.0128364 (W 0.0175937) | 3.71549 ± 0.0148561 (W 0.0341879) | 6.23434 ± 0.0261189 (W 0.00988262) | 🔴 faer-fork 1.31× slower than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141134 ± 0.000234952 (W 0.00030183) | 0.141333 ± 0.000654965 (W 0.000564669) | 0.148377 ± 0.000148769 (W 0.000205047) | · | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  | 0.140954 ± 0.00030287 (W 0.0012286) | 0.140662 ± 0.000279414 (W 0.00165675) | 0.153765 ± 0.000491022 (W 0.00109807) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.141232 ± 0.000467161 (W 0.00144961) | 0.141042 ± 0.000195425 (W 0.00123973) | 0.154469 ± 0.000306027 (W 0.00150968) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.647351 ± 0.000394264 (W 0.00164663) | 0.647487 ± 0.000445606 (W 0.00173163) | 0.799533 ± 0.00100447 (W 0.00277529) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.591433 ± 0.00244033 (W 0.00178015) | 0.615793 ± 0.00137786 (W 0.00129278) | 0.555621 ± 0.00164954 (W 0.00134661) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 0.575086 ± 0.000822018 (W 0.00162968) | 0.615858 ± 0.000742264 (W 0.00158276) | 0.524594 ± 0.00118328 (W 0.00182851) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.61127 ± 0.000184258 (W 0.00182059) | 1.6095 ± 0.00113356 (W 0.0022388) | 2.00185 ± 0.00768412 (W 0.00154066) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 1.40339 ± 0.000568108 (W 0.00189647) | 1.43407 ± 0.00216205 (W 0.00216163) | 1.14039 ± 0.00421346 (W 0.00344596) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 1.36742 ± 0.000796242 (W 0.00170898) | 1.43799 ± 0.00314607 (W 0.00172621) | 1.01729 ± 0.00321052 (W 0.00155203) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.25274 ± 0.00395832 (W 0.00266715) | 3.24763 ± 0.00871554 (W 0.00242739) | 4.34668 ± 0.00464917 (W 0.00403394) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  | 2.67739 ± 0.00128553 (W 0.00560606) | 2.80742 ± 0.00406487 (W 0.00313086) | 1.99807 ± 0.00169814 (W 0.00284333) | · | 🔴 faer-fork 1.34× slower than `lapack-mkl` |  | 2.56284 ± 0.00241855 (W 0.0071894) | 2.833 ± 0.00284416 (W 0.00428096) | 1.65337 ± 0.00237426 (W 0.00463678) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 17.5076 ± 0.0226924 (W 0.0141009) | 17.2929 ± 0.0194176 (W 0.00947421) | 26.2254 ± 0.0327796 (W 0.0137704) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 8.75393 ± 0.0100291 (W 0.00693965) | 11.2793 ± 0.0219452 (W 0.0134818) | 9.96251 ± 0.00646615 (W 0.0111695) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 7.72043 ± 0.00478575 (W 0.00636058) | 11.0693 ± 0.0161687 (W 0.0189464) | 7.85958 ± 0.00956725 (W 0.00882169) | 🔵 faer-fork 1.43× faster than `faer-upstream` | · |  |
| `eigh/n512/b1` | 105.624 ± 0.0229034 (W 0.102128) | 104.803 ± 0.0463842 (W 0.45906) | 169.854 ± 0.0662923 (W 0.0791351) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 41.4092 ± 0.0513452 (W 0.0854789) | 44.6053 ± 0.022777 (W 0.0227365) | 52.4726 ± 0.0164219 (W 0.0625225) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 31.0497 ± 0.00616796 (W 0.0220825) | 38.8034 ± 0.0587364 (W 0.17781) | 36.3875 ± 0.0352322 (W 0.0276744) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028213 ± 8.38272e-05 (W 5.2529e-05) | 0.027912 ± 0.000112385 (W 6.33743e-05) | - | · | - | `*` one row has no measurement here | 0.015188 ± 0.000177858 (W 0.000174563) | 0.028052 ± 6.32218e-05 (W 8.54652e-05) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011561 ± 9.20887e-05 (W 0.000227495) | 0.027953 ± 4.50592e-05 (W 0.00122518) | - | 🔵 faer-fork 2.42× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028203 ± 7.17658e-05 (W 6.30095e-05) | 0.027912 ± 3.4641e-05 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here | 0.015349 ± 0.000138684 (W 0.000326681) | 0.028113 ± 6.12127e-05 (W 8.98888e-05) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011692 ± 0.000144684 (W 0.000248981) | 0.027942 ± 2.88675e-05 (W 0.000104011) | - | 🔵 faer-fork 2.39× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.157806 ± 9.76166e-05 (W 0.000169794) | 0.157464 ± 0.00041399 (W 0.00167608) | - | · | - | `*` one row has no measurement here | 0.060654 ± 0.000480525 (W 0.000206229) | 0.060372 ± 0.000239931 (W 0.00141223) | - | · | - | `*` one row has no measurement here | 0.0377 ± 0.000349285 (W 0.000310944) | 0.060152 ± 0.000243379 (W 0.000314235) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.158685 ± 0.00204641 (W 0.00119545) | 0.157984 ± 0.000399167 (W 0.00161582) | - | · | - | `*` one row has no measurement here | 0.060542 ± 0.000743904 (W 0.00029439) | 0.060582 ± 0.000165774 (W 0.000398186) | - | · | - | `*` one row has no measurement here | 0.03804 ± 0.000484584 (W 0.000407256) | 0.060602 ± 0.000484259 (W 0.000221716) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.460999 ± 0.00277706 (W 0.001208) | 0.462413 ± 0.0011048 (W 0.00174315) | - | · | - | `*` one row has no measurement here | 0.149109 ± 0.000375442 (W 0.00140114) | 0.148106 ± 0.00061544 (W 0.00124507) | - | · | - | `*` one row has no measurement here | 0.085779 ± 0.000468211 (W 0.00144355) | 0.148067 ± 0.000229915 (W 0.000671203) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.46663 ± 0.00281522 (W 0.000424449) | 0.464436 ± 0.00176517 (W 0.00048527) | - | · | - | `*` one row has no measurement here | 0.149529 ± 0.000687612 (W 0.00152376) | 0.148608 ± 5.27352e-05 (W 0.000410139) | - | · | - | `*` one row has no measurement here | 0.08569 ± 0.000336601 (W 0.00104867) | 0.148045 ± 0.000358 (W 0.000357856) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.03586 ± 0.000895961 (W 0.000615854) | 1.03484 ± 0.0022735 (W 0.00165441) | - | · | - | `*` one row has no measurement here | 0.283399 ± 0.00178207 (W 0.000828493) | 0.281363 ± 0.000547369 (W 0.00155028) | - | · | - | `*` one row has no measurement here | 0.176008 ± 0.000272746 (W 0.0018095) | 0.269443 ± 0.000434473 (W 0.00254193) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.04027 ± 0.00220614 (W 0.000826616) | 1.03771 ± 0.00127492 (W 0.000795236) | - | · | - | `*` one row has no measurement here | 0.284639 ± 0.00267729 (W 0.000572259) | 0.283609 ± 0.00141438 (W 0.00191401) | - | · | - | `*` one row has no measurement here | 0.177532 ± 0.000489281 (W 0.00162157) | 0.271337 ± 0.000444995 (W 0.00151118) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.38989 ± 0.0102887 (W 0.00315695) | 7.38102 ± 0.00610519 (W 0.00378718) | - | · | - | `*` one row has no measurement here | 1.91219 ± 0.00140447 (W 0.00171206) | 1.90576 ± 0.00540113 (W 0.00075773) | - | · | - | `*` one row has no measurement here | 1.00881 ± 0.00106511 (W 0.00178009) | 1.30637 ± 0.103146 (W 0.0971536) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.39415 ± 0.00807106 (W 0.00441395) | 7.40188 ± 0.00893871 (W 0.0121064) | - | · | - | `*` one row has no measurement here | 1.92409 ± 0.00764952 (W 0.00270067) | 1.925 ± 0.00535847 (W 0.0023055) | - | · | - | `*` one row has no measurement here | 1.02129 ± 0.00866167 (W 0.00346272) | 1.31783 ± 0.00636935 (W 0.099975) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.5969 ± 0.187679 (W 0.0555182) | 56.5974 ± 0.101807 (W 0.0465599) | - | · | - | `*` one row has no measurement here | 14.6689 ± 0.0242555 (W 0.0320317) | 14.6818 ± 0.0480245 (W 0.0224558) | - | · | - | `*` one row has no measurement here | 8.18794 ± 0.0648846 (W 0.0258106) | 10.2862 ± 1.43816 (W 1.11148) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.5511 ± 0.0835795 (W 0.407639) | 56.5879 ± 0.0286015 (W 0.0509926) | - | · | - | `*` one row has no measurement here | 14.672 ± 0.0368338 (W 0.0118478) | 14.6568 ± 0.0453422 (W 0.0130391) | - | · | - | `*` one row has no measurement here | 8.16211 ± 0.0184144 (W 0.0186047) | 10.1027 ± 1.36708 (W 1.34876) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.24727 ± 0.0196034 (W 0.00251485) | 2.24938 ± 0.0132546 (W 0.00438023) | - | · | - | `*` one row has no measurement here | 1.45287 ± 0.00264482 (W 0.00302548) | 0.638909 ± 0.000793666 (W 0.00235537) | - | 🔴 faer-fork 2.27× slower than `faer-upstream` | - | `*` one row has no measurement here | 1.43651 ± 0.00451126 (W 0.0395763) | 0.531701 ± 0.00178392 (W 0.0448639) | - | 🔴 faer-fork 2.70× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.25422 ± 0.0113745 (W 0.00235383) | 2.25621 ± 0.00967291 (W 0.0021892) | - | · | - | `*` one row has no measurement here | 1.45039 ± 0.0106436 (W 0.00299034) | 0.638488 ± 0.0113186 (W 0.00234617) | - | 🔴 faer-fork 2.27× slower than `faer-upstream` | - | `*` one row has no measurement here | 1.43712 ± 0.0419212 (W 0.040677) | 0.531122 ± 0.0465596 (W 0.0381383) | - | 🔴 faer-fork 2.71× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.769 ± 0.0901766 (W 0.066629) | 138.836 ± 0.147482 (W 0.0985391) | - | · | - | `*` one row has no measurement here | 88.9937 ± 0.305601 (W 0.387102) | 39.6255 ± 0.0812797 (W 0.0982335) | - | 🔴 faer-fork 2.25× slower than `faer-upstream` | - | `*` one row has no measurement here | 80.985 ± 0.0676426 (W 0.315902) | 26.4178 ± 0.0794586 (W 0.459885) | - | 🔴 faer-fork 3.07× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 138.602 ± 0.191102 (W 0.384036) | 138.805 ± 0.110797 (W 0.368835) | - | · | - | `*` one row has no measurement here | 89.1901 ± 0.0374157 (W 0.0557479) | 39.7104 ± 0.0242018 (W 0.0719098) | - | 🔴 faer-fork 2.25× slower than `faer-upstream` | - | `*` one row has no measurement here | 80.9454 ± 0.175871 (W 0.240119) | 26.489 ± 0.0712827 (W 0.0831747) | - | 🔴 faer-fork 3.06× slower than `faer-upstream` | - | `*` one row has no measurement here |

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
- harness commit: `1fd29fcee0cce65df038a72c1558a6e5a9a826d9`
- toolkit commit: `2ba52301e304969d75d4fc4183abcb3b580a89c4`
- measured binary SHA-256: `2337d291cd37227a0b9c58e6f479bb1048e57f256106df60c73395dbcec3fe37`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --threads 1,4,8 --dtypes f64,c64 --reps 5 --aa 3 --prime-ms 250 --label pub-0e15729a-20261026-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels/20261026T224522Z-pub-0e15729a-20261026-mkl/`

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
