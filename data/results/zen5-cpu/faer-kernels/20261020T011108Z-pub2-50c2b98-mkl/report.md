# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-20T03:27:39.611355Z`
- colmat (fork, measured) commit: `50c2b989484f063f4e1b132adc333715391d8b73`, colmat version `0.24.4`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.97%, worst 1296.42% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 405 of 3684 engine cells exceed 5% and carry `!`; median within-process relative SD 0.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002324 ± 2.04206e-05 (W 1.2054e-05) | 0.002344 ± 1.21244e-05 (W 1.70382e-05) | 0.004508 ± 4.59384e-05 (W 6.04913e-05) | · | 🔵 faer-fork 1.94× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002354 ± 1e-05 (W 2.2634e-05) | 0.010119 ± 0.000572784 (W 0.00159907) | 0.00508 ± 3.01164e-05 (W 9.327e-05) | 🔵 faer-fork 4.30× faster than `faer-upstream` | 🔵 faer-fork 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002325 ± 1.12694e-05 (W 2.74809e-05) | 0.014637 ± 0.00158911 (W 0.00154522) | 0.004839 ± 0.000246354 (W 0.000189751) | 🔵 faer-fork 6.30× faster than `faer-upstream` | 🔵 faer-fork 2.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017021 ± 8.77515e-05 (W 3.77531e-05) | 0.017072 ± 7.50555e-05 (W 2.50998e-05) | 0.024355 ± 0.000241084 (W 4.63163e-05) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017172 ± 3.05505e-05 (W 2.86356e-05) | 0.025318 ± 0.00152256 (W 0.00363361) | 0.013956 ± 0.000168622 (W 0.00011415) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017212 ± 0.000126623 (W 3.50714e-05) | 0.019195 ± 0.000329881 (W 0.00118116) | 0.009969 ± 7.57188e-05 (W 0.000111863) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056818 ± 0.00142693 (W 8.03443e-05) | 0.056858 ± 0.0004077 (W 0.00137694) | 0.062537 ± 0.000118697 (W 5.02991e-05) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.053019 ± 0.0120095 (W 0.0123809) | 0.067576 ± 0.0135964 (W 0.0121497) | 0.022442 ± 0.000325781 (W 0.000118448) | · | 🔴 faer-fork 2.36× slower than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% | 0.030527 ± 0.000824082 (W 0.000970185) | 0.029726 ± 0.000266659 (W 0.00166185) | 0.014908 ± 0.00019 (W 0.00021185) | · | 🔴 faer-fork 2.05× slower than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133729 ± 8.42931e-05 (W 0.00164221) | 0.134114 ± 0.000646093 (W 0.00161545) | 0.167513 ± 0.0001846 (W 0.00112757) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.073787 ± 0.0133637 (W 0.0230381) | 0.064881 ± 0.0186699 (W 0.0225805) | 0.056445 ± 7.64875e-05 (W 0.000387427) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 0.09669 ± 0.0181159 (W 0.0277613) | 0.078528 ± 0.0188149 (W 0.0299884) | 0.032631 ± 9.41293e-05 (W 0.00022676) | · | 🔴 faer-fork 2.96× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.45087 ± 0.000407591 (W 0.00178905) | 0.45113 ± 0.00210498 (W 0.00201743) | 0.485285 ± 0.00276546 (W 0.00228413) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.142606 ± 0.0172363 (W 0.0150714) | 0.135553 ± 0.00309224 (W 0.0127487) | 0.136224 ± 0.000792349 (W 0.001383) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.136879 ± 0.0268186 (W 0.035099) | 0.181859 ± 0.0243991 (W 0.0316006) | 0.073818 ± 0.000598401 (W 0.00132315) | · | 🔴 faer-fork 1.85× slower than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07367 ± 0.00268008 (W 0.000767589) | 1.07257 ± 0.00324269 (W 0.00194999) | 1.19536 ± 0.00385601 (W 0.00209169) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.301824 ± 0.00540476 (W 0.0024289) | 0.299189 ± 0.000459269 (W 0.00909353) | 0.343331 ± 0.000291624 (W 0.00190004) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 0.20419 ± 0.00639473 (W 0.0225011) | 0.194778 ± 0.0121325 (W 0.0328654) | 0.178767 ± 0.00130818 (W 0.00175653) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` (marginal: spread 0.89 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 3.61258 ± 0.0110591 (W 0.00990757) | 3.61039 ± 0.0111375 (W 0.00373947) | 3.71645 ± 0.0141296 (W 0.00875858) | · | · |  | 0.933675 ± 0.00219885 (W 0.00484973) | 0.934948 ± 0.00362582 (W 0.00183734) | 1.00389 ± 0.00209119 (W 0.00139866) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.563863 ± 0.00940704 (W 0.0118953) | 0.55619 ± 0.00222444 (W 0.00903576) | 0.514419 ± 0.00108514 (W 0.00256197) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.618 ± 0.0123572 (W 0.0272598) | 8.60776 ± 0.0173004 (W 0.0154818) | 9.89998 ± 0.0401558 (W 0.0215604) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 2.24193 ± 0.00473523 (W 0.00641264) | 2.23851 ± 0.00787385 (W 0.00365912) | 2.92235 ± 0.0826242 (W 0.00620867) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 1.18818 ± 0.00720625 (W 0.0159887) | 1.19836 ± 0.0144241 (W 0.0135693) | 1.52438 ± 0.0099397 (W 0.00574775) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.3782 ± 0.0607737 (W 0.0499868) | 29.4323 ± 0.0511599 (W 0.0290973) | 30.6066 ± 0.111606 (W 0.0276355) | · | · |  | 7.54741 ± 0.0201309 (W 0.0482876) | 7.53453 ± 0.00853244 (W 0.0140979) | 8.50072 ± 0.00657986 (W 0.013706) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.9319 ± 0.00462507 (W 0.0169766) | 3.92847 ± 0.00485369 (W 0.0125669) | 4.66113 ± 0.0373229 (W 0.0207288) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.26609 ± 0.0151437 (W 0.0155526) | 1.26142 ± 0.0561163 (W 0.00429097) | 1.53547 ± 0.0600281 (W 0.0033365) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` | `!` between-start range over 5% | 0.440581 ± 0.00363823 (W 0.00308523) | 0.438426 ± 0.00410035 (W 0.00401282) | 0.424498 ± 0.0109207 (W 0.00340725) | · | · | `!` between-start range over 5% | 0.440772 ± 0.000213661 (W 0.00404704) | 0.440059 ± 0.00407217 (W 0.00290238) | 0.255164 ± 0.0129264 (W 0.00300436) | · | 🔴 faer-fork 1.73× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 1.07174 ± 0.00201021 (W 0.00231857) | 1.07001 ± 0.00105949 (W 0.00709483) | 1.52667 ± 0.0250323 (W 0.00969227) | · | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 0.331227 ± 0.00370565 (W 0.00374649) | 0.330634 ± 0.00165737 (W 0.00258102) | 0.42917 ± 0.00249042 (W 0.0165103) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 0.213312 ± 0.00175915 (W 0.00466462) | 0.214718 ± 0.00268357 (W 0.00348156) | 0.288137 ± 0.000640842 (W 0.0188968) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.08533 ± 0.00622967 (W 0.00230996) | 1.08135 ± 0.00372999 (W 0.00110451) | 1.56146 ± 0.00374994 (W 0.00310005) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.307854 ± 0.00220032 (W 0.00663282) | 0.313313 ± 0.00519237 (W 0.00974159) | 0.391195 ± 0.000250993 (W 0.00261765) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 0.201289 ± 0.00433785 (W 0.0219757) | 0.200492 ± 0.00633774 (W 0.018842) | 0.198374 ± 0.000816711 (W 0.000536939) | · | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.12345 ± 0.00616949 (W 0.00332953) | 1.12314 ± 0.0065685 (W 0.00273746) | 1.23656 ± 0.0046707 (W 0.00230213) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.311467 ± 0.00172186 (W 0.00342669) | 0.312021 ± 0.00123822 (W 0.00452554) | 0.332149 ± 0.00432478 (W 0.00202007) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.180144 ± 0.00106121 (W 0.00385379) | 0.181166 ± 0.000702336 (W 0.0026255) | 0.175366 ± 0.000997945 (W 0.00207834) | · | · |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002345 ± 3.64737e-05 (W 1.77257e-05) | 0.002335 ± 3.49333e-05 (W 1.50433e-05) | 0.004528 ± 1.12694e-05 (W 2.22081e-05) | · | 🔵 faer-fork 1.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.002345 ± 1.48436e-05 (W 2.43988e-05) | 0.01079 ± 0.000322909 (W 0.00070827) | 0.00527 ± 6.08276e-05 (W 0.000146356) | 🔵 faer-fork 4.60× faster than `faer-upstream` | 🔵 faer-fork 2.25× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002325 ± 1.57162e-05 (W 2.03298e-05) | 0.012754 ± 0.000485708 (W 0.00111187) | 0.005069 ± 0.000201793 (W 0.000167004) | 🔵 faer-fork 5.49× faster than `faer-upstream` | 🔵 faer-fork 2.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017092 ± 5.55608e-05 (W 1.15412e-05) | 0.017072 ± 5.08626e-05 (W 2.99717e-05) | 0.024417 ± 0.000166055 (W 4.88283e-05) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017102 ± 6.98594e-05 (W 3.70162e-05) | 0.023734 ± 0.00175935 (W 0.00329295) | 0.014007 ± 0.000160894 (W 0.000123622) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017212 ± 0.00010843 (W 2.92096e-05) | 0.019617 ± 0.000454995 (W 0.00148085) | 0.009938 ± 9.61787e-05 (W 0.000253761) | 🔵 faer-fork 1.14× faster than `faer-upstream` (marginal: spread 0.62 of the difference) | 🔴 faer-fork 1.73× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056766 ± 0.000141543 (W 5.99275e-05) | 0.056666 ± 0.00017941 (W 4.41735e-05) | 0.062629 ± 2.65016e-05 (W 1.95525e-05) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.069221 ± 0.0136069 (W 0.00579911) | 0.049823 ± 0.00952957 (W 0.0142045) | 0.022261 ± 0.000220273 (W 0.000196764) | · | 🔴 faer-fork 3.11× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.030266 ± 0.000829261 (W 0.00176415) | 0.030466 ± 0.00103099 (W 0.00122911) | 0.015028 ± 0.000261401 (W 0.000198384) | · | 🔴 faer-fork 2.01× slower than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.13385 ± 0.000140096 (W 0.00138503) | 0.133669 ± 0.000343669 (W 0.000883081) | 0.169045 ± 0.00021251 (W 0.00172576) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 0.054352 ± 0.00709113 (W 0.0192197) | 0.065432 ± 0.00915982 (W 0.0206636) | 0.055814 ± 0.000148553 (W 0.00100103) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.07421 ± 0.014955 (W 0.0320752) | 0.084928 ± 0.0222616 (W 0.0242472) | 0.03186 ± 0.00041184 (W 0.000147207) | · | 🔴 faer-fork 2.33× slower than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.454637 ± 0.00189247 (W 0.0022483) | 0.451511 ± 0.001982 (W 0.00355557) | 0.485946 ± 0.00116774 (W 0.00288554) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.146467 ± 0.00384265 (W 0.0176696) | 0.142956 ± 0.00214994 (W 0.0188947) | 0.135644 ± 0.000517709 (W 0.00127633) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 0.187734 ± 0.0164248 (W 0.0378629) | 0.183536 ± 0.031003 (W 0.0212342) | 0.073718 ± 0.00127408 (W 0.000125751) | · | 🔴 faer-fork 2.55× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07096 ± 0.00405486 (W 0.00185203) | 1.07604 ± 0.00156588 (W 0.00142676) | 1.20198 ± 0.000154329 (W 0.00192607) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.305838 ± 0.00764883 (W 0.00629817) | 0.302173 ± 0.00262717 (W 0.00577747) | 0.344362 ± 0.00150786 (W 0.00197793) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 0.208825 ± 0.0347545 (W 0.0271633) | 0.218386 ± 0.0199725 (W 0.0260801) | 0.178101 ± 0.00127693 (W 0.00195163) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 3.61375 ± 0.0101088 (W 0.003248) | 3.61312 ± 0.00753696 (W 0.00891982) | 3.72856 ± 0.0123805 (W 0.00517947) | · | · |  | 0.933869 ± 0.0105839 (W 0.00402027) | 0.933153 ± 0.00252602 (W 0.00674359) | 1.00761 ± 0.0361073 (W 0.00260718) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` (marginal: spread 0.89 of the difference) | `!` between-start range over 5% | 0.564185 ± 0.00104312 (W 0.0163603) | 0.553483 ± 0.00163585 (W 0.0092556) | 0.516001 ± 0.00205071 (W 0.00250836) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 8.61305 ± 0.0159395 (W 0.0268365) | 8.61844 ± 0.0102225 (W 0.0158224) | 9.91009 ± 0.0323607 (W 0.0222822) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 2.24339 ± 0.0106846 (W 0.00762827) | 2.24752 ± 0.0112429 (W 0.00622931) | 2.84427 ± 0.125096 (W 0.00788104) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` | `!` between-start range over 5% | 1.17701 ± 0.0112892 (W 0.00706402) | 1.20171 ± 0.0269138 (W 0.0145483) | 1.52252 ± 0.0111597 (W 0.00392209) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 29.4882 ± 0.0153551 (W 0.048932) | 29.4823 ± 0.0243258 (W 0.0508136) | 30.6234 ± 0.222684 (W 0.0502514) | · | · |  | 7.53232 ± 0.00659899 (W 0.00869908) | 7.53148 ± 0.0137136 (W 0.00912567) | 8.46238 ± 0.0256366 (W 0.0172271) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 3.9374 ± 0.0259715 (W 0.0131069) | 3.94235 ± 0.0144203 (W 0.0110703) | 4.64986 ± 0.0122049 (W 0.0147223) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.03784 ± 0.0143629 (W 0.00186376) | 1.03812 ± 0.0145498 (W 0.00169802) | 2.64395 ± 0.00800518 (W 0.0161176) | · | 🔵 faer-fork 2.55× faster than `lapack-mkl` |  | 0.704528 ± 0.00766523 (W 0.0260609) | 0.699418 ± 0.0064442 (W 0.0211809) | 0.644084 ± 0.000626138 (W 0.00368143) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 1.13226 ± 0.00730126 (W 0.0165409) | 1.14176 ± 0.026654 (W 0.0265113) | 0.346943 ± 0.0043459 (W 0.00335699) | · | 🔴 faer-fork 3.26× slower than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.08766 ± 0.00378958 (W 0.0082713) | 1.08451 ± 0.0014799 (W 0.00415167) | 1.42102 ± 0.0155885 (W 0.00543291) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 0.319853 ± 0.00278106 (W 0.00369533) | 0.321497 ± 0.00381786 (W 0.00289907) | 0.431603 ± 0.00221926 (W 0.00302901) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.203549 ± 0.00276735 (W 0.00331668) | 0.201265 ± 0.00147597 (W 0.00385635) | 0.295979 ± 0.00190329 (W 0.0135327) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.13258 ± 0.00700317 (W 0.00343837) | 1.13103 ± 0.0014565 (W 0.00167774) | 1.24805 ± 0.014784 (W 0.00254597) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 0.311139 ± 0.00370247 (W 0.00564203) | 0.314774 ± 0.00423628 (W 0.00462433) | 0.332898 ± 0.00301935 (W 0.00260992) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.18073 ± 0.0034713 (W 0.00452226) | 0.180099 ± 0.00170558 (W 0.00400055) | 0.174343 ± 0.00239537 (W 0.00199546) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.09018 ± 0.00331601 (W 0.00128248) | 1.0904 ± 0.000752994 (W 0.000877342) | 1.54131 ± 0.0133225 (W 0.00661156) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 0.310186 ± 0.00791005 (W 0.00909505) | 0.311887 ± 0.00573459 (W 0.0100643) | 0.391109 ± 0.00119532 (W 0.00233868) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5% | 0.208829 ± 0.00457268 (W 0.01566) | 0.192974 ± 0.0113773 (W 0.0200422) | 0.197903 ± 0.00119488 (W 0.00134028) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008897 ± 3.78594e-05 (W 1.87083e-05) | 0.008877 ± 3.51188e-05 (W 2.07171e-05) | 0.011081 ± 2.12211e-05 (W 0.00010492) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008787 ± 9.50438e-06 (W 2.18472e-05) | 0.008867 ± 7.0946e-05 (W 1.89526e-05) | 0.014076 ± 0.000310877 (W 0.000145812) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008847 ± 2.64575e-05 (W 1.94936e-05) | 0.008887 ± 2.64575e-05 (W 1.09545e-05) | 0.024696 ± 0.00525573 (W 0.000117351) | · | 🔵 faer-fork 2.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067767 ± 0.000491834 (W 2.47225e-05) | 0.067767 ± 0.000404587 (W 4.16197e-05) | 0.081402 ± 0.000771467 (W 0.00128697) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.045825 ± 0.00501322 (W 0.00425845) | 0.037841 ± 0.00521779 (W 0.00574229) | 0.035467 ± 0.000315769 (W 0.000275522) | · | 🔴 faer-fork 1.29× slower than `lapack-mkl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.03767 ± 0.000363456 (W 0.00147112) | 0.036599 ± 0.00107264 (W 0.00121893) | 0.01591 ± 0.000126623 (W 0.00012276) | · | 🔴 faer-fork 2.37× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/96x96x96/b1` | 0.22674 ± 0.000171165 (W 0.00112209) | 0.22685 ± 0.00093285 (W 0.00161666) | 0.267427 ± 0.00458311 (W 0.00394974) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.085459 ± 0.000622659 (W 0.00588472) | 0.087583 ± 0.00250458 (W 0.00596651) | 0.097996 ± 0.00041102 (W 0.00162692) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 0.052267 ± 0.00043557 (W 0.00135554) | 0.050125 ± 0.0013564 (W 0.00213721) | 0.042489 ± 0.000136704 (W 0.000263367) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.539798 ± 0.000927232 (W 0.00262611) | 0.538684 ± 0.00154567 (W 0.00216783) | 0.650171 ± 0.00551277 (W 0.00518899) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.161021 ± 0.00059629 (W 0.00187636) | 0.161114 ± 0.000958767 (W 0.0017191) | 0.234694 ± 0.00286821 (W 0.00275085) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 0.115298 ± 0.00538731 (W 0.0103942) | 0.128021 ± 0.013152 (W 0.0147932) | 0.094195 ± 0.000896554 (W 0.00108037) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 1.80933 ± 0.00385476 (W 0.0018892) | 1.81478 ± 0.00954617 (W 0.00373632) | 2.1733 ± 0.0133357 (W 0.013958) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.475255 ± 0.00655595 (W 0.00220335) | 0.467073 ± 0.00617598 (W 0.0025921) | 0.74617 ± 0.0012496 (W 0.00812092) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.276396 ± 0.00465591 (W 0.00975151) | 0.272859 ± 0.0140809 (W 0.0104141) | 0.29473 ± 0.00132945 (W 0.00239352) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 4.2832 ± 0.0305938 (W 0.00262747) | 4.28639 ± 0.0438323 (W 0.0150799) | 5.06759 ± 0.230795 (W 0.0327728) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% | 1.13048 ± 0.00262653 (W 0.00430914) | 1.13147 ± 0.00197586 (W 0.00378174) | 1.81697 ± 0.00560501 (W 0.00501276) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.602488 ± 0.0034876 (W 0.0133701) | 0.606843 ± 0.0138635 (W 0.0146728) | 0.71009 ± 0.00489687 (W 0.00503632) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.4552 ± 0.0223255 (W 0.0237957) | 14.4671 ± 0.0389067 (W 0.026613) | 17.1835 ± 0.0392538 (W 0.045396) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.66426 ± 0.00992513 (W 0.00943507) | 3.67532 ± 0.000843984 (W 0.00472224) | 5.80988 ± 0.0142383 (W 0.00750121) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 1.87856 ± 0.00744196 (W 0.00822343) | 1.86851 ± 0.0126863 (W 0.00845934) | 2.28523 ± 0.00643333 (W 0.00776819) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.3352 ± 0.0325884 (W 0.0396097) | 34.3585 ± 0.0137572 (W 0.0437521) | 40.8895 ± 0.353052 (W 0.156593) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.7265 ± 0.00492915 (W 0.0100318) | 8.71879 ± 0.0241027 (W 0.0127987) | 13.8424 ± 0.0343106 (W 0.0156831) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 4.51692 ± 0.00984994 (W 0.00828541) | 4.51521 ± 0.00824027 (W 0.01235) | 5.50551 ± 0.0284675 (W 0.030762) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.378 ± 0.151317 (W 0.054772) | 116.476 ± 0.170551 (W 0.0686095) | 136.971 ± 0.824471 (W 0.396169) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 29.4672 ± 0.0334384 (W 0.0290299) | 29.4694 ± 0.0191108 (W 0.0286056) | 46.6977 ± 0.0409923 (W 0.0532365) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 14.9586 ± 0.0276102 (W 0.0176242) | 14.976 ± 0.0111025 (W 0.0205182) | 18.4982 ± 0.350998 (W 0.0699069) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.14703 ± 0.0121564 (W 0.0159926) | 4.15254 ± 0.00635083 (W 0.00410462) | 5.69669 ± 0.056273 (W 0.0165293) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 1.67692 ± 0.00214766 (W 0.00407475) | 1.67279 ± 0.00790025 (W 0.00387625) | 1.92704 ± 0.0264154 (W 0.0044236) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 0.927702 ± 0.0118475 (W 0.00742516) | 0.93213 ± 0.0510426 (W 0.00573959) | 0.948197 ± 0.00703976 (W 0.00287643) | · | · | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 4.32311 ± 0.00569337 (W 0.0102504) | 4.3319 ± 0.00472035 (W 0.0047376) | 5.64793 ± 0.00898269 (W 0.0271963) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 1.20806 ± 0.00391636 (W 0.0133594) | 1.20765 ± 0.00217789 (W 0.00716038) | 2.39229 ± 0.250358 (W 0.0913805) | · | 🔵 faer-fork 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.643749 ± 0.00431969 (W 0.00242965) | 0.647933 ± 1.25243 (W 0.00515736) | 0.991651 ± 0.183125 (W 0.0119082) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` (marginal: spread 0.93 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 4.38296 ± 0.0187528 (W 0.00978955) | 4.39239 ± 0.00383627 (W 0.00559429) | 5.27673 ± 0.0068187 (W 0.0150048) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 1.1539 ± 0.00247962 (W 0.00293238) | 1.1551 ± 0.00403209 (W 0.00248361) | 2.05954 ± 0.00550772 (W 0.00380128) | · | 🔵 faer-fork 1.78× faster than `lapack-mkl` |  | 0.605391 ± 0.00273058 (W 0.00585082) | 0.603474 ± 0.00377807 (W 0.00586539) | 0.757456 ± 0.00305854 (W 0.00322404) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.44851 ± 0.00514884 (W 0.00631869) | 4.44995 ± 0.00397735 (W 0.0101193) | 5.77178 ± 0.0109499 (W 0.0229988) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 1.21794 ± 0.00303044 (W 0.00831177) | 1.21162 ± 0.0155429 (W 0.00423143) | 2.05157 ± 0.0122013 (W 0.0224765) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.616819 ± 0.00274945 (W 0.00647191) | 0.618599 ± 0.000794474 (W 0.00546354) | 1.19361 ± 0.134076 (W 0.0795325) | · | 🔵 faer-fork 1.94× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008887 ± 2.5697e-05 (W 2.64575e-05) | 0.008886 ± 2.46374e-05 (W 2.51635e-05) | 0.011271 ± 0.00016544 (W 0.000177487) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008786 ± 0 (W 1.51658e-05) | 0.008867 ± 1.52753e-05 (W 1.94936e-05) | 0.014187 ± 0.000443473 (W 0.000205174) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.008867 ± 2.91605e-05 (W 2.68328e-05) | 0.008856 ± 3.60555e-05 (W 1.92354e-05) | 0.024626 ± 6.65833e-05 (W 0.000187553) | · | 🔵 faer-fork 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.068117 ± 0.000236286 (W 4.97996e-05) | 0.068357 ± 0.000432724 (W 4.11619e-05) | 0.082965 ± 0.000771648 (W 0.00112192) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.036939 ± 0.00522844 (W 0.0061256) | 0.045164 ± 0.0059271 (W 0.0042595) | 0.035366 ± 0.00012822 (W 0.000447292) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.037049 ± 0.000549884 (W 0.00186819) | 0.038081 ± 0.00107936 (W 0.00181696) | 0.01586 ± 2.64575e-05 (W 0.000187252) | · | 🔴 faer-fork 2.34× slower than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.226743 ± 0.000254032 (W 0.00130396) | 0.226609 ± 0.0003551 (W 0.00220608) | 0.272528 ± 0.00233506 (W 0.00355171) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.087804 ± 0.0025295 (W 0.00430926) | 0.086063 ± 0.000302794 (W 0.00331277) | 0.098163 ± 0.000475006 (W 0.00100666) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5% | 0.050856 ± 0.000988925 (W 0.00139556) | 0.049272 ± 0.0014866 (W 0.00152303) | 0.0428 ± 0.000187378 (W 0.0010752) | · | 🔴 faer-fork 1.19× slower than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.540489 ± 0.00352705 (W 0.00226527) | 0.539211 ± 0.00139013 (W 0.00215975) | 0.651303 ± 0.00823383 (W 0.00463476) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.161782 ± 0.000749501 (W 0.00190549) | 0.16092 ± 0.000203643 (W 0.00383036) | 0.231612 ± 0.00288059 (W 0.00330368) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 0.117659 ± 0.0064411 (W 0.0141661) | 0.119122 ± 0.00668143 (W 0.0166146) | 0.095378 ± 0.000930524 (W 0.000797347) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 1.8156 ± 0.00422551 (W 0.00188051) | 1.82478 ± 0.0232979 (W 0.00508224) | 2.15062 ± 0.00597643 (W 0.0151512) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.467374 ± 0.00225327 (W 0.00198388) | 0.467581 ± 0.00488334 (W 0.00398209) | 0.747633 ± 0.000412409 (W 0.00407458) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 0.279958 ± 0.00366382 (W 0.00892052) | 0.283039 ± 0.0037535 (W 0.0113393) | 0.295177 ± 0.00247976 (W 0.00262271) | · | 🔵 faer-fork 1.05× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 4.28611 ± 0.00362885 (W 0.0138568) | 4.28382 ± 0.0160665 (W 0.00395915) | 5.17274 ± 0.0552276 (W 0.0100173) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 1.12608 ± 0.00197148 (W 0.00519631) | 1.12842 ± 0.00121218 (W 0.00418519) | 1.79856 ± 0.00410888 (W 0.00641295) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 0.613757 ± 0.00586002 (W 0.0111938) | 0.605438 ± 0.00102984 (W 0.0129788) | 0.715413 ± 0.0142941 (W 0.00246555) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 14.463 ± 0.00515597 (W 0.0220931) | 14.4487 ± 0.0176683 (W 0.0259513) | 17.2031 ± 0.0244572 (W 0.0368814) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 3.67381 ± 0.00535005 (W 0.00529272) | 3.67489 ± 0.00751328 (W 0.00931663) | 5.79894 ± 0.00866511 (W 0.0122801) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 1.86847 ± 0.0338103 (W 0.0114374) | 1.87038 ± 0.00900906 (W 0.00899693) | 2.28573 ± 0.00456106 (W 0.0105735) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 34.3348 ± 0.0242153 (W 0.0291718) | 34.3235 ± 0.069902 (W 0.0571415) | 41.0145 ± 0.138132 (W 0.101349) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 8.71037 ± 0.0112131 (W 0.0268571) | 8.71787 ± 0.0303727 (W 0.0223542) | 13.8087 ± 0.0210322 (W 0.0155018) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 4.51665 ± 0.0162746 (W 0.0118052) | 4.50486 ± 0.0102571 (W 0.0107771) | 5.54283 ± 0.0294456 (W 0.0180777) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 116.473 ± 0.117513 (W 0.0944459) | 116.59 ± 0.0714509 (W 0.0473094) | 137.151 ± 0.197086 (W 0.122734) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 29.4791 ± 0.0157471 (W 0.0185428) | 29.457 ± 0.0290441 (W 0.0204018) | 46.6841 ± 0.0533851 (W 0.0578032) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 14.9895 ± 2.07254 (W 0.0489817) | 14.9995 ± 0.0074371 (W 0.0404706) | 18.7687 ± 0.108664 (W 0.0969768) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` (marginal: spread 0.95 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.09416 ± 0.0294711 (W 0.00825542) | 4.06211 ± 0.0315106 (W 0.0117193) | 5.7432 ± 0.0294904 (W 0.0147232) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 1.92661 ± 0.0181266 (W 0.046163) | 1.87545 ± 0.0478226 (W 0.0479052) | 10.6994 ± 5.64862 (W 0.0101986) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 2.56421 ± 0.00943212 (W 0.0513957) | 2.5306 ± 0.0512096 (W 0.0854088) | 11.1098 ± 3.54669 (W 0.067164) | · | 🔵 faer-fork 4.33× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 4.37073 ± 0.0156521 (W 0.0111202) | 4.39831 ± 0.0130272 (W 0.00970512) | 5.42237 ± 0.0668808 (W 0.0683974) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 1.20804 ± 0.00771309 (W 0.0115646) | 1.20565 ± 0.00420534 (W 0.00824191) | 2.41678 ± 0.0422049 (W 0.0521339) | · | 🔵 faer-fork 2.00× faster than `lapack-mkl` |  | 0.643895 ± 0.00122526 (W 0.00708002) | 0.640517 ± 0.00559693 (W 0.0126677) | 1.49623 ± 0.163811 (W 0.0244029) | · | 🔵 faer-fork 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 4.43921 ± 0.00551931 (W 0.0134653) | 4.44809 ± 0.00347077 (W 0.00317578) | 5.78201 ± 0.0589197 (W 0.0188232) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 1.22212 ± 0.0160411 (W 0.00817404) | 1.21321 ± 0.0187662 (W 0.00531777) | 2.09394 ± 0.0315839 (W 0.0142386) | · | 🔵 faer-fork 1.71× faster than `lapack-mkl` |  | 0.621583 ± 0.0062227 (W 0.00458232) | 0.623362 ± 0.00270139 (W 0.00536064) | 1.28281 ± 0.114818 (W 0.0977974) | · | 🔵 faer-fork 2.06× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.40101 ± 0.0214164 (W 0.0110726) | 4.39818 ± 0.000627291 (W 0.00657029) | 5.2334 ± 0.0926742 (W 0.00765783) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 1.151 ± 0.00569841 (W 0.00407675) | 1.1622 ± 0.00741076 (W 0.00445048) | 2.07371 ± 0.00257156 (W 0.00317008) | · | 🔵 faer-fork 1.80× faster than `lapack-mkl` |  | 0.60855 ± 0.00322881 (W 0.0109678) | 0.605731 ± 1.29759 (W 0.00716895) | 0.761203 ± 0.00194689 (W 0.00283956) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008556 ± 0.000141539 (W 4.56202e-05) | 0.007383 ± 0.00022316 (W 0.000163073) | 0.012163 ± 5.80259e-05 (W 6.58027e-05) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.008666 ± 6.50641e-05 (W 3.42958e-05) | 0.007184 ± 5.50485e-05 (W 0.000100411) | 0.012173 ± 0.000101489 (W 8.49706e-05) | 🔴 faer-fork 1.21× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.008666 ± 0.000101195 (W 4.03733e-05) | 0.007234 ± 0.000238127 (W 8.29711e-05) | 0.012113 ± 3.15753e-05 (W 8.66851e-05) | 🔴 faer-fork 1.20× slower than `faer-upstream` | 🔵 faer-fork 1.40× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031119 ± 3.05123e-05 (W 0.000138842) | 0.026259 ± 0.000212211 (W 0.000172729) | 0.04307 ± 0.000150688 (W 0.00137237) | 🔴 faer-fork 1.19× slower than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.030837 ± 0.000104484 (W 0.000114303) | 0.044343 ± 0.00317967 (W 0.00292768) | 0.04261 ± 0.000130309 (W 0.000133335) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` | `!` between-start range over 5% | 0.030888 ± 8.69502e-05 (W 0.000193972) | 0.05299 ± 0.000279466 (W 0.00308885) | 0.042771 ± 6.19785e-05 (W 0.000103355) | 🔵 faer-fork 1.72× faster than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.078236 ± 0.00146328 (W 0.00252405) | 0.067966 ± 0.00156252 (W 0.00242462) | 0.110035 ± 0.000268736 (W 0.00259913) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 0.075852 ± 0.000267208 (W 0.00215283) | 0.104104 ± 0.00199272 (W 0.00500069) | 0.093696 ± 4.65224e-05 (W 0.00272352) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.075441 ± 0.000372519 (W 0.0022561) | 0.120134 ± 0.00541363 (W 0.00444181) | 0.085882 ± 0.00301687 (W 0.00220763) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.134762 ± 0.000265745 (W 0.00127806) | 0.137369 ± 0.0180984 (W 0.00108609) | 0.171199 ± 0.019009 (W 0.000901684) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.134573 ± 0.0174959 (W 0.00174343) | 0.220731 ± 0.0149279 (W 0.0111469) | 0.152534 ± 0.0148333 (W 0.0010995) | 🔵 faer-fork 1.64× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.134873 ± 0.0169591 (W 0.00191682) | 0.220381 ± 0.0204183 (W 0.00949537) | 0.149478 ± 0.022619 (W 0.00165767) | 🔵 faer-fork 1.63× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1` | 0.979977 ± 0.113801 (W 0.00325177) | 1.03998 ± 0.0036885 (W 0.00462114) | 0.970789 ± 0.134931 (W 0.00355593) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.987193 ± 0.117916 (W 0.00303748) | 1.16095 ± 0.0327786 (W 0.0252347) | 0.378405 ± 0.112607 (W 0.00394083) | · | 🔴 faer-fork 2.61× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.987838 ± 0.137521 (W 0.00562612) | 1.27737 ± 0.0163993 (W 0.0125727) | 0.348609 ± 0.156649 (W 0.00556823) | 🔵 faer-fork 1.29× faster than `faer-upstream` (marginal: spread 0.92 of the difference) | 🔴 faer-fork 2.83× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 6.65079 ± 0.0445444 (W 0.0282871) | 7.2353 ± 0.0781651 (W 0.016286) | 6.95911 ± 0.0248028 (W 0.0234549) | 🔵 faer-fork 1.09× faster than `faer-upstream` | · |  | 4.82749 ± 0.0460023 (W 0.0761078) | 5.57465 ± 0.0941811 (W 0.042664) | 2.61895 ± 0.00826729 (W 0.00908768) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.84× slower than `lapack-mkl` |  | 4.68817 ± 0.0593999 (W 0.0971263) | 5.86754 ± 0.240171 (W 0.0523701) | 2.45518 ± 0.158245 (W 0.0162011) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.91× slower than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.470229 ± 0.00206852 (W 0.0025927) | 0.470761 ± 0.00264749 (W 0.00346286) | 0.659604 ± 0.132359 (W 0.00256165) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.495287 ± 0.00200068 (W 0.0132636) | 0.505846 ± 0.00834245 (W 0.0127228) | 0.534049 ± 0.119437 (W 0.00284265) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.477362 ± 0.00333779 (W 0.00494441) | 0.527707 ± 0.0109163 (W 0.00793139) | 0.595332 ± 0.163307 (W 0.00927967) | 🔵 faer-fork 1.11× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1` | 15.4678 ± 0.129736 (W 0.0347443) | 19.049 ± 0.075801 (W 0.0691996) | 18.5649 ± 2.19641 (W 0.124526) | 🔵 faer-fork 1.23× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 9.45286 ± 0.169097 (W 0.149919) | 13.0857 ± 0.049189 (W 0.0367986) | 13.3265 ± 2.00601 (W 0.0467068) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.82542 ± 3.33386 (W 1.04841) | 12.25 ± 0.0243522 (W 0.0586742) | 4.11872 ± 1.83365 (W 0.0396853) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 15.8711 ± 0.126375 (W 0.0530524) | 18.0429 ± 0.166756 (W 0.0410954) | 77.3165 ± 1.41973 (W 0.999527) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 4.87× faster than `lapack-mkl` |  | 7.1124 ± 0.116995 (W 0.0677308) | 9.34816 ± 0.121303 (W 0.0309805) | 10.1581 ± 0.0943134 (W 0.0559128) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 5.85317 ± 0.162621 (W 0.144482) | 7.98363 ± 0.135459 (W 0.116454) | 6.95247 ± 1.5849 (W 0.0273141) | 🔵 faer-fork 1.36× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1` | 0.395229 ± 0.00247905 (W 0.00240503) | 0.50954 ± 0.00268006 (W 0.00272561) | 0.920921 ± 0.13237 (W 0.00313003) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.227925 ± 0.000166944 (W 0.00315189) | 0.398805 ± 0.0105096 (W 0.0144003) | 0.295882 ± 0.00890866 (W 0.00326457) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% | 0.210222 ± 0.00154774 (W 0.00348806) | 0.365363 ± 0.0169589 (W 0.0122269) | 0.170448 ± 0.00358087 (W 0.00177291) | 🔵 faer-fork 1.74× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.011832 ± 0.000261547 (W 4.58825e-05) | 0.010691 ± 0.000179101 (W 3.80158e-05) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011902 ± 6.08276e-05 (W 0.000130039) | 0.01068 ± 0.000223943 (W 5.75517e-05) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011672 ± 0.000333182 (W 7.0852e-05) | 0.01077 ± 0.000251078 (W 7.92465e-05) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.051687 ± 0.000452465 (W 0.00015181) | 0.047388 ± 0.000209643 (W 0.00144794) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051235 ± 8.99463e-05 (W 8.45577e-05) | 0.046978 ± 0.00017088 (W 0.000209099) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051105 ± 0.000253202 (W 0.00141264) | 0.046858 ± 7.17658e-05 (W 0.000279353) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.146243 ± 0.000912568 (W 0.000541521) | 0.136022 ± 0.000984477 (W 0.00240841) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.143918 ± 9.44528e-05 (W 0.00248924) | 0.134491 ± 0.000444744 (W 0.00153414) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.14352 ± 0.000804684 (W 0.00234638) | 0.133931 ± 0.00228375 (W 0.00171148) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.312797 ± 0.00127077 (W 0.00170462) | 0.313704 ± 0.00111545 (W 0.00185556) | - | · | - | `*` one row has no measurement here | 0.310221 ± 0.0423376 (W 0.00160133) | 0.313494 ± 0.00165154 (W 0.0034679) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.310382 ± 0.1065 (W 0.0032638) | 0.313634 ± 0.000672917 (W 0.00217793) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 2.71289 ± 0.0145773 (W 0.00714096) | 2.77877 ± 0.00746592 (W 0.0126393) | - | · | - | `*` one row has no measurement here | 2.71048 ± 0.133338 (W 0.0106491) | 2.76401 ± 0.012792 (W 0.00755799) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.70447 ± 0.00784512 (W 0.00606187) | 2.76822 ± 0.0135055 (W 0.0101868) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 22.2122 ± 4.49956 (W 0.0540335) | 22.7509 ± 0.114497 (W 0.0506062) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 17.5611 ± 0.304911 (W 0.0772418) | 18.0834 ± 0.0701344 (W 0.0877895) | - | · | - | `*` one row has no measurement here | 17.2945 ± 0.0459213 (W 0.141647) | 17.8569 ± 0.0281548 (W 0.140547) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.813762 ± 0.00207342 (W 0.00209653) | 0.820855 ± 0.00739203 (W 0.00905494) | - | · | - | `*` one row has no measurement here | 0.816147 ± 0.0035626 (W 0.00575387) | 0.81786 ± 0.0101311 (W 0.0102164) | - | · | - | `*` one row has no measurement here | 0.809794 ± 0.00390288 (W 0.0031519) | 0.821145 ± 0.003794 (W 0.00802975) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 48.7433 ± 0.26 (W 0.156603) | 55.0175 ± 0.906246 (W 0.690225) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here | 19.8977 ± 0.0884411 (W 0.218163) | 25.7345 ± 0.577559 (W 0.421046) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here | 15.6816 ± 0.0667646 (W 0.0750043) | 19.3498 ± 0.120064 (W 0.131984) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 76.2445 ± 0.436775 (W 0.611399) | 78.8899 ± 0.532384 (W 0.452698) | - | · | - | `*` one row has no measurement here | 37.8075 ± 0.0773289 (W 0.192595) | 39.4951 ± 0.620215 (W 0.201848) | - | · | - | `*` one row has no measurement here | 32.831 ± 0.144125 (W 0.0939085) | 35.1252 ± 0.213915 (W 0.0719735) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.13512 ± 0.0140533 (W 0.00291011) | 1.25639 ± 0.0169932 (W 0.00398661) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.11848 ± 0.0120864 (W 0.00902502) | 1.24849 ± 0.0173336 (W 0.00422721) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here | 1.11551 ± 0.0148983 (W 0.0030449) | 1.26199 ± 0.019512 (W 0.00327916) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003486 ± 0.000145717 (W 2.13846e-05) | 0.003457 ± 3.78594e-05 (W 3.15325e-05) | 0.004198 ± 9.84886e-05 (W 4.81664e-05) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003277 ± 0.000350929 (W 2.15453e-05) | 0.003446 ± 4.99032e-05 (W 2.61209e-05) | 0.004198 ± 3.10966e-05 (W 2.90379e-05) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.003205 ± 1.00167e-05 (W 5.49381e-05) | 0.003436 ± 1.0504e-05 (W 3.05172e-05) | 0.004108 ± 4.58258e-05 (W 4.08693e-05) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.017002 ± 0.0011 (W 4.42967e-05) | 0.016641 ± 0.000106616 (W 3.64459e-05) | 0.016872 ± 0.000136077 (W 8.04935e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.015158 ± 0.00123405 (W 4.23698e-05) | 0.016691 ± 0.000113725 (W 5.28602e-05) | 0.017001 ± 6.40859e-05 (W 5.93296e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.014999 ± 0.000612976 (W 4.19905e-05) | 0.0163 ± 0.0001545 (W 4.93781e-05) | 0.016871 ± 9.75551e-05 (W 7.88112e-05) | 🔵 faer-fork 1.09× faster than `faer-upstream` (marginal: spread 0.85 of the difference) | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.033312 ± 0.00143616 (W 5.63028e-05) | 0.032862 ± 0.000187271 (W 9.61993e-05) | 0.048641 ± 0.00021429 (W 0.000134622) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5% | 0.049773 ± 0.00159146 (W 0.00235992) | 0.060764 ± 0.00076165 (W 0.00589706) | 0.048299 ± 0.00040029 (W 0.000142704) | 🔵 faer-fork 1.22× faster than `faer-upstream` | · | `!` between-start range over 5% | 0.055574 ± 0.0014904 (W 0.00338206) | 0.073989 ± 0.00145524 (W 0.00177504) | 0.048351 ± 3.99625e-05 (W 9.59166e-05) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067537 ± 0.000310976 (W 0.00130047) | 0.070351 ± 0.000142553 (W 0.00140267) | 0.115044 ± 0.00102571 (W 0.000238914) | · | 🔵 faer-fork 1.70× faster than `lapack-mkl` |  | 0.086341 ± 0.0023356 (W 0.00138734) | 0.109936 ± 0.00302232 (W 0.00817376) | 0.115536 ± 0.00143276 (W 0.00129818) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 0.090318 ± 0.00234836 (W 0.0034068) | 0.107652 ± 0.000514938 (W 0.00207185) | 0.114525 ± 0.000772976 (W 0.000511687) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 0.385205 ± 0.00156648 (W 0.00177498) | 0.393829 ± 0.0065881 (W 0.00224651) | 0.640491 ± 0.00122295 (W 0.00254792) | · | 🔵 faer-fork 1.66× faster than `lapack-mkl` |  | 0.376285 ± 0.031708 (W 0.033108) | 0.414799 ± 0.00261665 (W 0.0277903) | 0.408767 ± 0.00137386 (W 0.00307488) | · | · | `!` between-start range over 5% | 0.401351 ± 0.0151282 (W 0.0191828) | 0.46112 ± 0.0069549 (W 0.0135693) | 0.361744 ± 0.00195789 (W 0.00311728) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.52756 ± 0.0313781 (W 0.00280158) | 2.58519 ± 0.0481528 (W 0.00703437) | 4.05202 ± 0.0240747 (W 0.0293219) | · | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 1.60078 ± 0.0362013 (W 0.019655) | 1.69482 ± 0.0513055 (W 0.0255757) | 1.95896 ± 0.00616607 (W 0.00804039) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5% | 1.54802 ± 0.0262203 (W 0.0272148) | 1.64143 ± 0.043159 (W 0.0271675) | 1.46423 ± 0.0185558 (W 0.0141839) | 🔵 faer-fork 1.06× faster than `faer-upstream` (marginal: spread 0.89 of the difference) | 🔴 faer-fork 1.06× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000662 ± 1.47309e-05 (W 5.31037e-06) | 0.000661 ± 1.73205e-05 (W 2.07196e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000671 ± 5.19615e-06 (W 1.51063e-05) | 0.000671 ± 9.50438e-06 (W 1.39714e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000661 ± 5.7735e-06 (W 1.52381e-05) | 0.000671 ± 1e-05 (W 1.49064e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001472 ± 7.02163e-05 (W 1.64317e-05) | 0.001473 ± 2.88675e-05 (W 1.89789e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001463 ± 1.0504e-05 (W 1.27789e-05) | 0.001472 ± 1.12694e-05 (W 8.90505e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001463 ± 3.78594e-05 (W 1.51096e-05) | 0.001462 ± 3.06649e-05 (W 9.1815e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002655 ± 0.000181475 (W 2.86915e-05) | 0.002675 ± 7.64918e-05 (W 3.19719e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002565 ± 9.11062e-05 (W 4.20714e-05) | 0.002595 ± 5.1316e-05 (W 2.60768e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002645 ± 5.56776e-05 (W 4.52769e-05) | 0.002534 ± 5.91636e-05 (W 2.51456e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004077 ± 3.9879e-05 (W 4.11376e-05) | 0.003998 ± 0.00022026 (W 7.82381e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003647 ± 0.000198578 (W 2.62145e-05) | 0.003657 ± 0.000171039 (W 4.05376e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003677 ± 0.000127986 (W 3.28512e-05) | 0.003687 ± 0.000130767 (W 4.50555e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011432 ± 0.000888091 (W 6.78403e-05) | 0.011361 ± 0.000819658 (W 7.28093e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011021 ± 0.000112073 (W 5.1139e-05) | 0.01089 ± 0.000178429 (W 7.53605e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009768 ± 0.000104403 (W 4.53564e-05) | 0.009738 ± 7.77839e-05 (W 0.00012827) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.039253 ± 0.00316688 (W 0.00155248) | 0.039264 ± 0.00328616 (W 0.000264125) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.043181 ± 0.00536651 (W 0.000843762) | 0.034375 ± 0.00157484 (W 0.000352991) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.03754 ± 0.00022942 (W 0.000650951) | 0.03762 ± 0.00250584 (W 0.000642982) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009708 ± 2.64575e-05 (W 5.205e-05) | 0.008246 ± 6.20511e-05 (W 6.47557e-05) | 0.012834 ± 4.93288e-05 (W 6.90652e-05) | 🔴 faer-fork 1.18× slower than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.009588 ± 9.29157e-05 (W 0.000125655) | 0.008215 ± 0.000139237 (W 0.000188749) | 0.012744 ± 6.98594e-05 (W 6.49862e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.33× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.009418 ± 0.000113931 (W 3.91152e-05) | 0.008146 ± 4.74377e-05 (W 4.17876e-05) | 0.012794 ± 2.88675e-05 (W 6.25644e-05) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031809 ± 8.2282e-05 (W 6.90652e-05) | 0.027441 ± 0.000133717 (W 9.83626e-05) | 0.043782 ± 0.000185831 (W 0.00122694) | 🔴 faer-fork 1.16× slower than `faer-upstream` | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 0.031368 ± 0.000153646 (W 0.000134195) | 0.045164 ± 0.00109879 (W 0.00253373) | 0.043701 ± 3.4356e-05 (W 8.56925e-05) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 0.03182 ± 6.1403e-05 (W 0.000121059) | 0.053511 ± 0.00307577 (W 0.00275616) | 0.043442 ± 0.000233046 (W 0.000154143) | 🔵 faer-fork 1.68× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n96/b1` | 0.08088 ± 0.00155753 (W 0.00302288) | 0.07019 ± 0.00168116 (W 0.00242385) | 0.103983 ± 0.000560415 (W 0.000165889) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.077676 ± 0.000131458 (W 0.00139885) | 0.104334 ± 0.00227408 (W 0.00248459) | 0.087663 ± 0.000218406 (W 0.00147931) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 0.077624 ± 0.00465912 (W 0.00010651) | 0.118723 ± 0.00546331 (W 0.00561816) | 0.08553 ± 0.000121327 (W 0.00122499) | 🔵 faer-fork 1.53× faster than `faer-upstream` | · | `!` between-start range over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.13347 ± 0.000282201 (W 0.000130894) | 0.135736 ± 0.000735439 (W 0.00212048) | 0.170047 ± 0.000191147 (W 0.00163911) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 0.133289 ± 0.000939696 (W 0.000270291) | 0.209813 ± 0.00465973 (W 0.00824328) | 0.15033 ± 0.000183306 (W 0.00102623) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 0.133219 ± 0.00141859 (W 0.00181071) | 0.209803 ± 0.00286678 (W 0.00905557) | 0.146795 ± 5.50485e-05 (W 0.00108101) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.753192 ± 0.00541902 (W 0.00306021) | 0.810489 ± 0.00109269 (W 0.00338063) | 0.973405 ± 0.00339564 (W 0.00144614) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.760728 ± 0.00479484 (W 0.00272804) | 0.901522 ± 0.0104152 (W 0.0201081) | 0.368276 ± 0.00281406 (W 0.00333347) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 2.07× slower than `lapack-mkl` |  | 0.778571 ± 0.0114656 (W 0.0105303) | 0.984916 ± 5.19441 (W 0.397088) | 0.332181 ± 0.00385139 (W 0.00526586) | · | 🔴 faer-fork 2.34× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n512/b1` | 6.55421 ± 0.0389233 (W 0.0205356) | 7.1293 ± 0.0675884 (W 0.0292895) | 5.97172 ± 0.0278079 (W 0.0158795) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 4.71677 ± 0.0229668 (W 0.0312404) | 5.62533 ± 0.116086 (W 0.0410853) | 1.84806 ± 0.0118031 (W 0.00629662) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 2.55× slower than `lapack-mkl` |  | 4.58857 ± 0.0312562 (W 0.0226108) | 5.54777 ± 0.0995104 (W 0.103601) | 1.32073 ± 0.0637306 (W 0.0125856) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 3.47× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.023665 ± 5.67186e-05 (W 0.000106536) | 0.028534 ± 0.000239764 (W 0.00020068) | 0.014097 ± 4.20357e-05 (W 5.16159e-05) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 1.68× slower than `lapack-mkl` |  | 0.023664 ± 0.000268753 (W 8.13634e-05) | 0.091311 ± 0.00120932 (W 0.00379238) | 0.014187 ± 9.87269e-05 (W 5.13829e-05) | 🔵 faer-fork 3.86× faster than `faer-upstream` | 🔴 faer-fork 1.67× slower than `lapack-mkl` |  | 0.023715 ± 0.0001395 (W 0.000110938) | 0.126295 ± 0.00493827 (W 0.00323855) | 0.014057 ± 3.751e-05 (W 4.34776e-05) | 🔵 faer-fork 5.33× faster than `faer-upstream` | 🔴 faer-fork 1.69× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.088254 ± 0.000551985 (W 0.000182303) | 0.131774 ± 0.000807983 (W 0.00154342) | 0.298386 ± 0.134153 (W 0.0015005) | 🔵 faer-fork 1.49× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.108141 ± 0.00110125 (W 0.00170478) | 0.48091 ± 0.00731318 (W 0.00816939) | 0.298475 ± 0.134249 (W 0.00180888) | 🔵 faer-fork 4.45× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.114215 ± 0.00413503 (W 0.00203844) | 0.64501 ± 0.00250068 (W 0.010807) | 0.298175 ± 0.133922 (W 0.00140667) | 🔵 faer-fork 5.65× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.193996 ± 0.000553369 (W 0.00125069) | 0.286309 ± 0.00205518 (W 0.00151666) | 0.205071 ± 0.00179724 (W 0.00192456) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.221809 ± 0.041215 (W 0.00311448) | 0.964843 ± 0.0105259 (W 0.0124804) | 0.942152 ± 0.00102058 (W 0.000575662) | 🔵 faer-fork 4.35× faster than `faer-upstream` | 🔵 faer-fork 4.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.211519 ± 0.00184555 (W 0.00342093) | 1.29666 ± 0.0214641 (W 0.0197807) | 0.939753 ± 0.000690296 (W 0.000790978) | 🔵 faer-fork 6.13× faster than `faer-upstream` | 🔵 faer-fork 4.44× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.335201 ± 0.00249417 (W 0.00195582) | 0.534286 ± 0.0015345 (W 0.00248349) | 0.37347 ± 0.00278609 (W 0.00276732) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.386505 ± 0.0238176 (W 0.0187299) | 1.49594 ± 0.0264382 (W 0.0151595) | 0.19751 ± 4.4411e-05 (W 0.00163853) | 🔵 faer-fork 3.87× faster than `faer-upstream` | 🔴 faer-fork 1.96× slower than `lapack-mkl` | `!` between-start range over 5% | 0.353833 ± 0.00624787 (W 0.00802143) | 1.99661 ± 0.0268058 (W 0.0190419) | 0.157565 ± 0.00237709 (W 0.00146693) | 🔵 faer-fork 5.64× faster than `faer-upstream` | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 1.61021 ± 0.00392402 (W 0.0051248) | 2.84564 ± 0.0304201 (W 0.0106823) | 2.0603 ± 0.00736772 (W 0.00507827) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 1.46268 ± 0.00926106 (W 0.0228532) | 5.63937 ± 0.0255151 (W 0.0442266) | 0.672559 ± 0.00212121 (W 0.00300676) | 🔵 faer-fork 3.86× faster than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  | 1.39684 ± 0.00875304 (W 0.00793868) | 6.76528 ± 13.7138 (W 0.0594087) | 0.578198 ± 0.000997656 (W 0.0033058) | · | 🔴 faer-fork 2.42× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 8.93901 ± 0.015627 (W 0.0386784) | 17.6096 ± 0.0732231 (W 0.0356361) | 14.1423 ± 0.0405041 (W 0.0381063) | 🔵 faer-fork 1.97× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 5.22576 ± 0.0178449 (W 0.0378627) | 22.4183 ± 0.0682386 (W 0.0839304) | 3.86933 ± 0.00855813 (W 0.00579753) | 🔵 faer-fork 4.29× faster than `faer-upstream` | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 4.8485 ± 0.0254775 (W 0.0166324) | 25.331 ± 0.169546 (W 2.11073) | 2.32154 ± 0.00681487 (W 0.00552177) | 🔵 faer-fork 5.22× faster than `faer-upstream` | 🔴 faer-fork 2.09× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.05297 ± 0.00222906 (W 0.00183394) | 1.86291 ± 0.00535714 (W 0.0059779) | 0.911926 ± 0.00232091 (W 0.00251112) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 1.06491 ± 0.00186205 (W 0.00623225) | 3.93975 ± 0.0438496 (W 0.107958) | 0.458257 ± 0.00380311 (W 0.00677924) | 🔵 faer-fork 3.70× faster than `faer-upstream` | 🔴 faer-fork 2.32× slower than `lapack-mkl` |  | 1.13238 ± 0.0027762 (W 0.014257) | 4.38949 ± 0.105495 (W 0.100798) | 0.321431 ± 0.000997427 (W 0.00272919) | 🔵 faer-fork 3.88× faster than `faer-upstream` | 🔴 faer-fork 3.52× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 31.3609 ± 0.521091 (W 0.116053) | 77.8857 ± 0.242033 (W 0.0419545) | 34.9418 ± 0.359311 (W 0.0811409) | 🔵 faer-fork 2.48× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 15.6579 ± 0.10346 (W 0.189676) | 77.0729 ± 0.540839 (W 0.453991) | 12.7758 ± 0.0309755 (W 0.0673166) | 🔵 faer-fork 4.92× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 12.8629 ± 0.0128712 (W 0.0752275) | 76.5145 ± 0.46721 (W 0.478065) | 7.3475 ± 0.0135783 (W 0.0240841) | 🔵 faer-fork 5.95× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 26.9389 ± 0.168124 (W 0.0349337) | 27.3819 ± 0.363108 (W 0.0377962) | 58.8002 ± 0.652057 (W 0.260275) | · | 🔵 faer-fork 2.18× faster than `lapack-mkl` |  | 10.5778 ± 0.0552108 (W 0.0587465) | 12.7621 ± 0.0500064 (W 0.0454138) | 13.3994 ± 0.0467816 (W 0.0584748) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 7.66035 ± 0.182836 (W 0.0762281) | 11.6869 ± 0.117785 (W 0.140956) | 6.97795 ± 0.0275228 (W 0.00997182) | 🔵 faer-fork 1.53× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.994849 ± 0.00912945 (W 0.00347962) | 1.00796 ± 0.00537472 (W 0.00676977) | 1.34377 ± 0.00114966 (W 0.00268437) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.67463 ± 0.0138602 (W 0.00812552) | 0.934737 ± 0.0210356 (W 0.0202843) | 0.432428 ± 0.000997573 (W 0.00294405) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 0.610288 ± 0.0023741 (W 0.00797766) | 1.13674 ± 0.00778984 (W 0.0329435) | 0.256299 ± 0.00166954 (W 0.00120662) | 🔵 faer-fork 1.86× faster than `faer-upstream` | 🔴 faer-fork 2.38× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.032651 ± 2.60832e-05 (W 0.00012587) | 0.03244 ± 0.00010055 (W 0.000156857) | 0.02658 ± 0.0334861 (W 8.51017e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.032912 ± 0.000165168 (W 0.00156958) | 0.111177 ± 0.00479939 (W 0.00739908) | 0.026189 ± 0.033735 (W 0.000108891) | 🔵 faer-fork 3.38× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.032952 ± 0.000278981 (W 0.000204576) | 0.144549 ± 0.00411778 (W 0.00221686) | 0.026238 ± 0.0336478 (W 4.38201e-05) | 🔵 faer-fork 4.39× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n64/b1` | 0.120885 ± 0.000823925 (W 0.00023931) | 0.120046 ± 0.00109983 (W 0.00140979) | 0.13421 ± 0.000183388 (W 0.00137899) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.169825 ± 0.00853686 (W 0.00329369) | 0.482227 ± 0.00586867 (W 0.0122902) | 0.146476 ± 0.00046097 (W 0.000963255) | 🔵 faer-fork 2.84× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% | 0.164158 ± 0.00612346 (W 0.00248979) | 0.677548 ± 0.0131657 (W 0.0199462) | 0.158394 ± 0.00129635 (W 0.00164091) | 🔵 faer-fork 4.13× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `qr/n96/b1` | 0.300027 ± 0.000663392 (W 0.00291688) | 0.297731 ± 0.00165296 (W 0.00318649) | 0.406034 ± 0.000701496 (W 0.00426082) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 0.385707 ± 0.00351587 (W 0.0141478) | 1.05138 ± 0.0434738 (W 0.0107408) | 0.332539 ± 0.000709178 (W 0.00328811) | 🔵 faer-fork 2.73× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5% | 0.405886 ± 0.00795696 (W 0.0176908) | 1.45239 ± 0.0491728 (W 0.0291754) | 0.340038 ± 0.00719747 (W 0.00531945) | 🔵 faer-fork 3.58× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.513596 ± 0.00185407 (W 0.00215035) | 0.514859 ± 0.00110955 (W 0.00337469) | 0.746359 ± 0.00513474 (W 0.00507169) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 0.604682 ± 0.00744384 (W 0.035323) | 1.48934 ± 0.0318648 (W 0.0249095) | 0.481237 ± 0.00135594 (W 0.00336044) | 🔵 faer-fork 2.46× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.590145 ± 0.00193112 (W 0.0177055) | 1.94517 ± 0.0250447 (W 0.017423) | 0.43199 ± 0.00363308 (W 0.00333548) | 🔵 faer-fork 3.30× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 2.89586 ± 0.0074182 (W 0.00380507) | 2.94248 ± 0.00478105 (W 0.00646774) | 4.33539 ± 0.0107157 (W 0.00970197) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 1.98744 ± 0.00533295 (W 0.0248685) | 3.85978 ± 0.096633 (W 0.062916) | 2.02693 ± 0.0124984 (W 0.00914715) | 🔵 faer-fork 1.94× faster than `faer-upstream` | · | `!` between-start range over 5% | 1.80945 ± 0.217861 (W 0.0146459) | 4.92026 ± 0.0188358 (W 0.0565721) | 1.81202 ± 0.826988 (W 0.0071964) | 🔵 faer-fork 2.72× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n512/b1` | 20.1804 ± 0.151585 (W 0.0521914) | 20.8183 ± 0.19184 (W 0.0448464) | 30.5849 ± 0.0341641 (W 0.0457743) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  | 10.187 ± 1.02779 (W 0.128838) | 14.619 ± 1.18712 (W 0.179851) | 12.0375 ± 0.0173013 (W 0.0170508) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` (marginal: spread 0.99 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.86385 ± 0.0183384 (W 0.0679302) | 15.8918 ± 0.0840152 (W 0.149646) | 8.97347 ± 0.055466 (W 0.0196469) | 🔵 faer-fork 1.79× faster than `faer-upstream` | · |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.57232 ± 0.00778914 (W 0.00333854) | 1.5475 ± 0.00371885 (W 0.00425717) | 1.85665 ± 0.00298973 (W 0.00447364) | · | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 1.29148 ± 0.00437407 (W 0.00867338) | 1.73589 ± 0.00249938 (W 0.0119903) | 1.06414 ± 0.00675094 (W 0.00931793) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 1.39984 ± 0.0136036 (W 0.0185518) | 2.03403 ± 0.0159074 (W 0.0240317) | 0.884439 ± 0.00355316 (W 0.00504557) | 🔵 faer-fork 1.45× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 70.7767 ± 2.28744 (W 0.0937067) | 73.7434 ± 2.27655 (W 0.0996719) | 81.461 ± 0.579197 (W 0.187078) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` | `!` between-start range over 5% | 28.4589 ± 0.0884336 (W 0.358441) | 35.5446 ± 0.0864035 (W 0.152068) | 30.0961 ± 0.0706998 (W 0.0402822) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 22.0466 ± 0.0995032 (W 0.190988) | 35.9601 ± 0.266958 (W 0.844278) | 20.4329 ± 0.218619 (W 0.0877955) | 🔵 faer-fork 1.63× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 31.1059 ± 0.529894 (W 0.158879) | 32.3562 ± 0.224395 (W 0.0915657) | 65.0513 ± 0.290633 (W 1.15731) | · | 🔵 faer-fork 2.09× faster than `lapack-mkl` |  | 11.441 ± 0.243573 (W 0.117754) | 14.3757 ± 0.234044 (W 0.0828137) | 16.9015 ± 0.0989987 (W 0.103611) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  | 8.35218 ± 0.0632426 (W 0.140487) | 13.3345 ± 0.132772 (W 0.281362) | 10.3743 ± 0.098439 (W 0.0861254) | 🔵 faer-fork 1.60× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 0.742758 ± 0.00410461 (W 0.00236878) | 0.843953 ± 0.0140461 (W 0.00251574) | 1.52363 ± 0.00947096 (W 0.0115703) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 2.05× faster than `lapack-mkl` |  | 0.44437 ± 0.00993948 (W 0.00457728) | 0.817659 ± 0.0170713 (W 0.0111512) | 0.61548 ± 0.0588446 (W 0.0130568) | 🔵 faer-fork 1.84× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.387964 ± 0.00327856 (W 0.00324641) | 0.943493 ± 0.020715 (W 0.0204969) | 0.452975 ± 0.0114903 (W 0.00983425) | 🔵 faer-fork 2.43× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.141636 ± 4.40606e-05 (W 0.00146427) | 0.140451 ± 0.000433995 (W 0.00134314) | 0.06432 ± 0.0429324 (W 0.0001068) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` (marginal: spread 0.96 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.140781 ± 0.000153307 (W 0.00105601) | 0.140611 ± 0.00071279 (W 0.00186482) | 0.06451 ± 0.0428399 (W 0.000100972) | · | 🔴 faer-fork 2.18× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.140776 ± 0.000418721 (W 0.00176156) | 0.140325 ± 0.000317617 (W 0.000284364) | 0.064301 ± 0.0429921 (W 0.00116867) | · | 🔴 faer-fork 2.19× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n64/b1` | 0.519468 ± 0.00163149 (W 0.00182386) | 0.519265 ± 5.13939e-05 (W 0.00165253) | 0.266121 ± 0.000675367 (W 0.00109304) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  | 0.519497 ± 0.00191364 (W 0.00176122) | 0.518885 ± 0.0018491 (W 0.00168005) | 0.269409 ± 0.00050943 (W 0.00221578) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  | 0.519695 ± 0.00360998 (W 0.00166637) | 0.518804 ± 0.00491388 (W 0.00179948) | 0.270514 ± 0.00019958 (W 0.00186186) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.19069 ± 0.00189122 (W 0.00236214) | 1.18501 ± 0.00356704 (W 0.00286976) | 0.639578 ± 0.00499857 (W 0.00188027) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  | 1.18592 ± 0.0033069 (W 0.00168688) | 1.18831 ± 0.00439405 (W 0.0028375) | 0.605124 ± 0.00519659 (W 0.00247661) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 1.1926 ± 0.0058924 (W 0.00230028) | 1.1913 ± 0.00827566 (W 0.00226203) | 0.599676 ± 0.00391511 (W 0.00193511) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.69254 ± 0.00308695 (W 0.0074115) | 2.69638 ± 0.00410975 (W 0.00574208) | 1.19879 ± 0.00463185 (W 0.00278016) | · | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 2.22424 ± 0.0133155 (W 0.00345229) | 2.2295 ± 0.00720968 (W 0.00702857) | 1.13907 ± 0.00146999 (W 0.00198872) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  | 2.2338 ± 0.0428054 (W 0.00412941) | 2.30649 ± 0.0470283 (W 0.00594144) | 1.13159 ± 0.00968163 (W 0.00297217) | · | 🔴 faer-fork 1.97× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.5006 ± 0.0296488 (W 0.0221283) | 12.4868 ± 0.045279 (W 0.0245442) | 7.02731 ± 0.0594181 (W 0.0166542) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  | 10.9221 ± 0.181198 (W 0.10766) | 10.8662 ± 0.0995864 (W 0.0441894) | 6.15074 ± 0.0146108 (W 0.0102972) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  | 11.0157 ± 0.0248516 (W 0.0223603) | 10.9884 ± 0.0520268 (W 0.0287547) | 6.0287 ± 0.0151178 (W 0.00915617) | · | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 66.3767 ± 0.15129 (W 0.0719029) | 66.5352 ± 0.198576 (W 0.402815) | 47.6616 ± 0.0532648 (W 0.0865148) | · | 🔴 faer-fork 1.39× slower than `lapack-mkl` |  | 48.1996 ± 0.0956759 (W 0.340833) | 48.3036 ± 0.177448 (W 0.276973) | 25.9329 ± 0.0513544 (W 0.0352648) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  | 49.3564 ± 0.0975699 (W 0.582807) | 49.737 ± 0.278654 (W 0.46931) | 22.4844 ± 0.0762924 (W 0.0227523) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.48852 ± 0.016059 (W 0.00457657) | 1.50605 ± 0.0109748 (W 0.0037368) | 1.38638 ± 0.00406593 (W 0.00437151) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 1.65883 ± 0.00874438 (W 0.0178405) | 2.11338 ± 0.0245787 (W 0.0350861) | 0.944005 ± 0.00606161 (W 0.00557782) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  | 1.7771 ± 0.0238513 (W 0.0256925) | 2.49923 ± 0.0436161 (W 0.0318828) | 0.815501 ± 0.0025067 (W 0.00324334) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔴 faer-fork 2.18× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 44.8746 ± 0.103506 (W 0.0727679) | 44.818 ± 0.129286 (W 0.0494818) | 46.553 ± 0.222075 (W 0.104632) | · | · |  | 31.4757 ± 0.123134 (W 0.227116) | 35.4698 ± 0.0563258 (W 0.150668) | 22.5471 ± 0.167534 (W 0.0895287) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  | 29.7329 ± 0.0855828 (W 0.0821414) | 37.3833 ± 0.0881448 (W 0.0999982) | 16.4971 ± 0.234531 (W 0.0357619) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 39.098 ± 0.072968 (W 0.0432877) | 39.1335 ± 0.0473796 (W 0.03749) | 172.952 ± 3.18105 (W 0.926408) | · | 🔵 faer-fork 4.42× faster than `lapack-mkl` |  | 25.6361 ± 0.193992 (W 0.285968) | 29.8089 ± 0.120924 (W 0.122885) | 89.9477 ± 0.590502 (W 0.304993) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 3.51× faster than `lapack-mkl` |  | 24.1297 ± 0.0520537 (W 0.0537388) | 31.966 ± 0.140599 (W 0.0875506) | 79.7995 ± 0.174044 (W 0.353288) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 3.31× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.40727 ± 0.0016137 (W 0.00258688) | 1.41071 ± 0.00181332 (W 0.00331261) | 2.60729 ± 0.0172911 (W 0.00584926) | · | 🔵 faer-fork 1.85× faster than `lapack-mkl` |  | 1.57104 ± 0.00962485 (W 0.0248564) | 2.07558 ± 0.0166238 (W 0.0230987) | 2.1139 ± 0.0185806 (W 0.00361685) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 1.70072 ± 0.00888538 (W 0.017401) | 2.44672 ± 0.0168084 (W 0.0230363) | 2.06599 ± 0.0180168 (W 0.00463733) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.184197 ± 0.000340357 (W 0.00150377) | 0.183041 ± 0.000319813 (W 0.00161228) | 0.17734 ± 0.000203162 (W 0.00156111) | · | · |  | 0.184277 ± 0.000278555 (W 0.00160244) | 0.183585 ± 0.000436391 (W 0.00117283) | 0.185058 ± 0.000565028 (W 0.00147625) | · | · |  | 0.183923 ± 0.000981441 (W 0.0019524) | 0.183302 ± 0.000148607 (W 0.00159329) | 0.187391 ± 0.000223 (W 0.00168575) | · | · |  |
| `svd_thin/n64/b1` | 0.91919 ± 0.00481442 (W 0.00145289) | 0.917126 ± 0.00523223 (W 0.00119165) | 0.739412 ± 0.00161417 (W 0.00343205) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 0.95197 ± 0.00188616 (W 0.00153301) | 0.950888 ± 0.00849502 (W 0.0028281) | 0.668463 ± 0.00452985 (W 0.00211394) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  | 0.962475 ± 0.00117049 (W 0.00188688) | 0.964649 ± 0.00194125 (W 0.0044706) | 0.662459 ± 0.00124188 (W 0.00378408) | · | 🔴 faer-fork 1.45× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.21453 ± 0.0311857 (W 0.00528468) | 2.23067 ± 0.00426629 (W 0.00480182) | 1.69831 ± 0.0542301 (W 0.00519837) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` | `!` between-start range over 5% | 2.32188 ± 0.0213367 (W 0.0141666) | 2.28118 ± 0.0391006 (W 0.0178051) | 1.41172 ± 0.0492647 (W 0.00269277) | · | 🔴 faer-fork 1.64× slower than `lapack-mkl` | `!` between-start range over 5% | 2.30103 ± 0.0530706 (W 0.0195883) | 2.33748 ± 0.0379738 (W 0.0304997) | 1.39685 ± 0.0438061 (W 0.00296619) | · | 🔴 faer-fork 1.65× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.69578 ± 0.0013411 (W 0.0100057) | 3.69591 ± 0.00644644 (W 0.00988397) | 3.38902 ± 0.01449 (W 0.0208423) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 3.05442 ± 0.00956074 (W 0.0273492) | 3.05409 ± 0.0351046 (W 0.0454836) | 2.63022 ± 0.00608197 (W 0.00421542) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 3.06887 ± 0.00809716 (W 0.0118474) | 3.14827 ± 0.0165189 (W 0.0152901) | 2.52792 ± 0.0581016 (W 0.00591572) | · | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.5226 ± 0.0377446 (W 0.0418249) | 18.489 ± 0.0379258 (W 0.0233365) | 18.1145 ± 0.011877 (W 0.0303799) | · | · |  | 13.7309 ± 0.0570826 (W 0.0835885) | 13.724 ± 0.118005 (W 0.0873041) | 12.5275 ± 0.0684224 (W 0.024208) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 13.4175 ± 0.0577101 (W 0.0397112) | 13.8096 ± 0.0415794 (W 0.0422503) | 11.5737 ± 0.217684 (W 0.0149298) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 106.237 ± 0.254489 (W 0.0531277) | 106.286 ± 0.195201 (W 0.124769) | 117.059 ± 0.818735 (W 0.172785) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 61.8569 ± 0.262498 (W 0.286897) | 61.9483 ± 0.1457 (W 0.445823) | 58.0785 ± 0.321981 (W 0.0500242) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 59.9359 ± 0.195728 (W 0.295962) | 61.3289 ± 0.253313 (W 0.763063) | 49.066 ± 2.17775 (W 0.0946099) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.50923 ± 0.00627391 (W 0.00486565) | 2.5115 ± 0.00683456 (W 0.00645137) | 3.04654 ± 0.00612267 (W 0.00551976) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 2.37195 ± 0.0109647 (W 0.0268091) | 2.81412 ± 0.00276153 (W 0.0245945) | 1.89344 ± 0.00161335 (W 0.00458912) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 2.53306 ± 0.0207997 (W 0.0243484) | 3.22075 ± 0.0299416 (W 0.0322725) | 1.67573 ± 0.0065601 (W 0.00274215) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 88.4254 ± 0.301071 (W 0.104937) | 88.2158 ± 0.190447 (W 0.404553) | 120.796 ± 0.12037 (W 0.520342) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 47.2325 ± 0.266072 (W 0.220145) | 50.7339 ± 0.248914 (W 0.392863) | 48.7515 ± 2.02182 (W 0.125024) | 🔵 faer-fork 1.07× faster than `faer-upstream` | · | `!` between-start range over 5% | 40.7163 ± 0.0868476 (W 0.128897) | 50.5718 ± 0.463581 (W 0.372529) | 36.3602 ± 0.285744 (W 0.354664) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 83.2019 ± 0.170091 (W 0.0891162) | 82.791 ± 0.248519 (W 0.0914171) | 244.141 ± 7.41885 (W 5.47784) | · | 🔵 faer-fork 2.93× faster than `lapack-mkl` | `!` between-start range over 5% | 41.5142 ± 0.147634 (W 0.267554) | 45.0425 ± 0.199082 (W 0.21678) | 123.625 ± 1.16603 (W 1.47212) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 2.98× faster than `lapack-mkl` |  | 35.3801 ± 0.0458052 (W 0.109577) | 45.2465 ± 0.361055 (W 1.00463) | 103.354 ± 0.511237 (W 0.242186) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔵 faer-fork 2.92× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 2.45099 ± 0.00826763 (W 0.00472295) | 2.45783 ± 0.000874252 (W 0.00636173) | 4.13542 ± 0.0454741 (W 0.00674967) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 2.34169 ± 0.0114588 (W 0.0231985) | 2.77166 ± 0.00347529 (W 0.0280353) | 3.07847 ± 0.0310483 (W 0.0142045) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 2.4608 ± 0.0134146 (W 0.0211259) | 3.11953 ± 0.0120451 (W 0.0309284) | 2.93307 ± 0.00941192 (W 0.0072787) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.113822 ± 0.000568305 (W 0.000158225) | 0.112859 ± 0.000494946 (W 0.00149152) | 0.100617 ± 0.000105292 (W 0.00112692) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 0.11262 ± 0.000440106 (W 0.000187057) | 0.113181 ± 0.000775 (W 0.0015497) | 0.105189 ± 0.000360363 (W 0.00136105) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.11314 ± 0.000788123 (W 0.00139598) | 0.113353 ± 0.000364121 (W 0.00135427) | 0.106188 ± 9.84496e-05 (W 0.000281301) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.486226 ± 0.00287281 (W 0.00177519) | 0.484801 ± 0.00228682 (W 0.00200022) | 0.394613 ± 0.000814125 (W 0.00274933) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 0.503867 ± 0.0011007 (W 0.00288012) | 0.5027 ± 0.0155966 (W 0.00309229) | 0.271285 ± 0.000767817 (W 0.00193652) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` | `!` between-start range over 5% | 0.50918 ± 0.00230485 (W 0.00297454) | 0.509095 ± 0.00260194 (W 0.00353098) | 0.263036 ± 0.00127522 (W 0.0016374) | · | 🔴 faer-fork 1.94× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.16258 ± 0.00269569 (W 0.0021087) | 1.1595 ± 0.00067823 (W 0.00186462) | 0.916487 ± 0.0056814 (W 0.00415681) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 1.22203 ± 0.0133569 (W 0.0241546) | 1.21866 ± 0.0127316 (W 0.0218934) | 0.592472 ± 0.00124244 (W 0.00293578) | · | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  | 1.26306 ± 0.0164814 (W 0.0230672) | 1.25102 ± 0.00694536 (W 0.0163142) | 0.574147 ± 0.00116674 (W 0.00256372) | · | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.26551 ± 0.00782001 (W 0.00352181) | 2.25669 ± 0.00498029 (W 0.00365049) | 1.85894 ± 0.0103505 (W 0.00671954) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 2.31631 ± 0.0308347 (W 0.0463099) | 2.30398 ± 0.0144935 (W 0.0424978) | 1.07321 ± 0.000978164 (W 0.00301333) | · | 🔴 faer-fork 2.16× slower than `lapack-mkl` |  | 2.4062 ± 0.00471449 (W 0.0262878) | 2.35401 ± 0.0294973 (W 0.0267642) | 1.00646 ± 0.0062006 (W 0.00240456) | · | 🔴 faer-fork 2.39× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.83399 ± 0.0320585 (W 0.0248089) | 9.81025 ± 0.0247104 (W 0.0204236) | 10.041 ± 0.0212821 (W 0.0234246) | · | · |  | 6.97264 ± 0.0247331 (W 0.0302384) | 7.00054 ± 0.0399821 (W 0.0376261) | 4.80729 ± 0.0350619 (W 0.0121104) | · | 🔴 faer-fork 1.45× slower than `lapack-mkl` |  | 6.90356 ± 0.0460388 (W 0.0325521) | 7.10439 ± 0.0380088 (W 0.046619) | 4.01513 ± 0.00938138 (W 0.0100527) | · | 🔴 faer-fork 1.72× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 49.1497 ± 0.247154 (W 0.0647879) | 48.7398 ± 0.352167 (W 0.0962929) | 61.3856 ± 0.102693 (W 0.0813046) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 26.4529 ± 0.0453454 (W 0.0554216) | 26.3231 ± 0.111317 (W 0.0560895) | 21.6858 ± 0.141352 (W 0.0464475) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 24.2801 ± 0.0444201 (W 0.0441491) | 25.0036 ± 0.0276514 (W 0.144543) | 15.2359 ± 0.025746 (W 0.0441491) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008205 ± 3.55949e-05 (W 3.52165e-05) | 0.008045 ± 6.245e-05 (W 6.93988e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008165 ± 3.4641e-05 (W 3.97492e-05) | 0.008366 ± 9.76746e-05 (W 5.99516e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008106 ± 2.28108e-05 (W 8.0394e-05) | 0.008386 ± 4.41626e-05 (W 8.94047e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008135 ± 1e-05 (W 3.26221e-05) | 0.008095 ± 1.52753e-05 (W 9.41817e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008205 ± 1.51767e-05 (W 3.68144e-05) | 0.008336 ± 7.03586e-05 (W 3.27109e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008205 ± 4.6188e-05 (W 3.29742e-05) | 0.008416 ± 6.55744e-05 (W 4.32435e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040876 ± 0.0002916 (W 3.90538e-05) | 0.040285 ± 5.32948e-05 (W 7.98261e-05) | - | · | - | `*` one row has no measurement here | 0.024897 ± 0.000324048 (W 0.000427241) | 0.024456 ± 0.00062606 (W 0.000807929) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.019978 ± 8.5967e-05 (W 0.000227806) | 0.028173 ± 0.000823974 (W 0.00118466) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040987 ± 0.000112281 (W 9.79796e-05) | 0.040576 ± 7.64875e-05 (W 0.000115872) | - | · | - | `*` one row has no measurement here | 0.024616 ± 0.000527322 (W 0.0011013) | 0.025018 ± 0.000768283 (W 0.000404068) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.020989 ± 0.000556187 (W 0.000587471) | 0.028273 ± 0.000314696 (W 0.00141641) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.121626 ± 0.000480794 (W 0.000238781) | 0.121305 ± 0.000870501 (W 0.000397923) | - | · | - | `*` one row has no measurement here | 0.049742 ± 0.000462438 (W 0.000402614) | 0.050695 ± 0.000587313 (W 0.000621318) | - | · | - | `*` one row has no measurement here | 0.037711 ± 0.000487925 (W 0.00109756) | 0.062267 ± 6.62596e-05 (W 0.00210664) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.12219 ± 0.000100957 (W 0.00113237) | 0.121018 ± 0.000647759 (W 0.0013416) | - | · | - | `*` one row has no measurement here | 0.050335 ± 0.000553666 (W 0.000402459) | 0.050545 ± 0.00029506 (W 0.00103424) | - | · | - | `*` one row has no measurement here | 0.039515 ± 0.00105623 (W 0.000971014) | 0.06461 ± 0.00182698 (W 0.00194387) | - | 🔵 faer-fork 1.64× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.261026 ± 0.00159006 (W 0.00207419) | 0.258131 ± 0.00288826 (W 0.00293134) | - | · | - | `*` one row has no measurement here | 0.085369 ± 0.000479216 (W 0.000732579) | 0.084469 ± 0.000785979 (W 0.000862468) | - | · | - | `*` one row has no measurement here | 0.060854 ± 0.00131614 (W 0.00147864) | 0.101529 ± 0.00131253 (W 0.00173812) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.261683 ± 0.00173618 (W 0.0016881) | 0.259098 ± 0.00119183 (W 0.00218795) | - | · | - | `*` one row has no measurement here | 0.08526 ± 0.000738307 (W 0.0011733) | 0.084037 ± 0.000917132 (W 0.000680226) | - | · | - | `*` one row has no measurement here | 0.060533 ± 0.00062529 (W 0.000997825) | 0.1023 ± 0.00309303 (W 0.00286396) | - | 🔵 faer-fork 1.69× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.92516 ± 0.0147783 (W 0.00736145) | 1.90831 ± 0.0184681 (W 0.00591971) | - | · | - | `*` one row has no measurement here | 0.521448 ± 0.00418644 (W 0.00343956) | 0.519949 ± 0.00405762 (W 0.00235419) | - | · | - | `*` one row has no measurement here | 0.288089 ± 0.00323698 (W 0.00301801) | 0.407123 ± 0.00810001 (W 0.0294314) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.91051 ± 0.0246454 (W 0.00342407) | 1.91599 ± 0.0195919 (W 0.00787805) | - | · | - | `*` one row has no measurement here | 0.527027 ± 0.00111226 (W 0.00316183) | 0.527007 ± 0.00202549 (W 0.00378886) | - | · | - | `*` one row has no measurement here | 0.285955 ± 0.0031225 (W 0.00241939) | 0.402614 ± 0.012731 (W 0.00952252) | - | 🔵 faer-fork 1.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.9276 ± 0.235065 (W 0.0412146) | 15.828 ± 0.0210649 (W 0.0350083) | - | · | - | `*` one row has no measurement here | 4.20349 ± 0.0899286 (W 0.0108468) | 4.0829 ± 0.0507209 (W 0.0181124) | - | · | - | `*` one row has no measurement here | 2.25571 ± 0.00564611 (W 0.0140883) | 2.60226 ± 0.0532106 (W 0.170611) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.9372 ± 0.232088 (W 0.0510296) | 15.8701 ± 0.0315999 (W 0.0539689) | - | · | - | `*` one row has no measurement here | 4.17721 ± 0.0266466 (W 0.0138404) | 4.10904 ± 0.022704 (W 0.0128815) | - | · | - | `*` one row has no measurement here | 2.25675 ± 0.0244725 (W 0.0137723) | 2.61671 ± 0.053492 (W 0.161836) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.558044 ± 0.000822055 (W 0.00204519) | 0.568343 ± 0.00654928 (W 0.00248959) | - | · | - | `*` one row has no measurement here | 0.18815 ± 0.00490694 (W 0.00413363) | 0.158987 ± 0.00221553 (W 0.00177364) | - | 🔴 faer-fork 1.18× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.152766 ± 0.00237411 (W 0.00719317) | 0.136746 ± 0.000723262 (W 0.000885947) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.556888 ± 0.00155804 (W 0.00241253) | 0.567217 ± 0.00396683 (W 0.00295986) | - | · | - | `*` one row has no measurement here | 0.197279 ± 0.00932098 (W 0.00290655) | 0.168385 ± 0.00631839 (W 0.00347839) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.15508 ± 0.00268686 (W 0.00249989) | 0.138058 ± 0.00079992 (W 0.00193677) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.1153 ± 1.01969 (W 0.0920776) | 34.9891 ± 0.10761 (W 0.0479163) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 9.99801 ± 0.0195884 (W 0.07446) | 9.42894 ± 0.0424292 (W 0.0266249) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 6.46735 ± 0.0404636 (W 0.135541) | 5.01004 ± 1.31279 (W 1.0614) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.1027 ± 1.06758 (W 0.0538922) | 35.0182 ± 0.111181 (W 0.0324867) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 10.1228 ± 0.0698134 (W 0.0533256) | 9.47417 ± 0.0228602 (W 0.0289359) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 6.43943 ± 0.0199133 (W 0.0991966) | 5.02035 ± 0.0440919 (W 0.0527265) | - | 🔴 faer-fork 1.28× slower than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007114 ± 0.0001455 (W 3.50714e-05) | 0.007103 ± 0.000108214 (W 2.36897e-05) | 0.009778 ± 0.000105357 (W 8.06182e-05) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007344 ± 0.000166433 (W 0.000152133) | 0.007064 ± 4.14769e-05 (W 7.61131e-05) | 0.009658 ± 2.88675e-05 (W 6.05161e-05) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007033 ± 4.50925e-05 (W 6.71282e-05) | 0.007104 ± 0.000102357 (W 9.39745e-05) | 0.009668 ± 0.000115902 (W 7.4162e-05) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.025808 ± 0.000243064 (W 0.000161264) | 0.025518 ± 0.000137078 (W 8.56808e-05) | 0.033943 ± 9.58662e-05 (W 0.000116423) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 0.025477 ± 7.37111e-05 (W 0.000135993) | 0.043692 ± 0.00151047 (W 0.00366098) | 0.033533 ± 5.32948e-05 (W 0.000188529) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` | `!` between-start range over 5% | 0.025729 ± 0.000360445 (W 0.000207514) | 0.050194 ± 0.00209863 (W 0.00364342) | 0.033593 ± 0.000121533 (W 0.000175358) | 🔵 faer-fork 1.95× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n96/b1` | 0.065602 ± 0.00142675 (W 0.0019368) | 0.065181 ± 0.00102402 (W 0.00253757) | 0.074489 ± 0.000139658 (W 0.000128141) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 0.06353 ± 0.000334349 (W 0.00228573) | 0.103363 ± 0.00218387 (W 0.00197497) | 0.074731 ± 0.000166626 (W 0.000121656) | 🔵 faer-fork 1.63× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 0.062947 ± 0.0019882 (W 0.00236556) | 0.113312 ± 0.00536368 (W 0.00335239) | 0.07406 ± 0.000280004 (W 0.000170206) | 🔵 faer-fork 1.80× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.144942 ± 0.00102503 (W 0.00276665) | 0.145613 ± 0.000259116 (W 0.000356154) | 0.133751 ± 0.000697784 (W 0.00155026) | · | 🔴 faer-fork 1.08× slower than `lapack-mkl` |  | 0.145432 ± 0.000505939 (W 0.00107043) | 0.219681 ± 0.00198736 (W 0.00731567) | 0.133481 ± 0.000751014 (W 0.00137218) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 0.14526 ± 0.000672106 (W 0.00205396) | 0.236533 ± 0.467151 (W 0.00803218) | 0.132698 ± 0.000625571 (W 0.000442434) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1` | 0.696963 ± 0.116243 (W 0.00295831) | 0.700805 ± 0.114669 (W 0.00304637) | 0.820415 ± 0.00162237 (W 0.00328849) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.706286 ± 0.121592 (W 0.00480334) | 0.844012 ± 0.139558 (W 0.0233631) | 0.32576 ± 0.00122539 (W 0.00219463) | · | 🔴 faer-fork 2.17× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.706427 ± 0.120138 (W 0.00273569) | 0.933339 ± 0.128081 (W 0.0297926) | 0.318698 ± 0.00291055 (W 0.00341108) | · | 🔴 faer-fork 2.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 6.13488 ± 0.018369 (W 0.0124776) | 6.12428 ± 0.011222 (W 0.0145547) | 5.22299 ± 0.0083373 (W 0.0136557) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 4.29465 ± 0.00774283 (W 0.0660933) | 4.62521 ± 0.0149675 (W 0.0648216) | 1.63211 ± 0.00158561 (W 0.00418182) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 2.63× slower than `lapack-mkl` |  | 4.15969 ± 0.0253229 (W 0.0894374) | 4.76538 ± 0.0260119 (W 0.0935461) | 1.23 ± 0.00407332 (W 0.00430772) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 3.38× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.383158 ± 0.000675991 (W 0.00186514) | 0.383605 ± 0.00179899 (W 0.00281058) | 0.284712 ± 0.000323934 (W 0.00194647) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 0.412492 ± 0.000388863 (W 0.0114539) | 0.43332 ± 0.00449272 (W 0.00689981) | 0.286396 ± 0.00189017 (W 0.00218789) | · | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  | 0.394876 ± 0.00190497 (W 0.00413199) | 0.443469 ± 0.0038178 (W 0.00866513) | 0.286585 ± 0.000773505 (W 0.00210231) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  |
| `lu/4096x256/b1` | 13.2669 ± 0.0887733 (W 0.0325057) | 13.3127 ± 0.0427572 (W 0.037151) | 11.6265 ± 0.0121233 (W 0.0199391) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 7.35047 ± 0.0448105 (W 0.0282451) | 7.41967 ± 0.0202064 (W 0.0307956) | 11.6235 ± 0.144997 (W 0.0259701) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 6.6572 ± 0.00776921 (W 0.0278602) | 6.73806 ± 0.0490421 (W 0.0688087) | 3.15461 ± 0.00883087 (W 0.0140469) | · | 🔴 faer-fork 2.11× slower than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 13.3489 ± 0.029216 (W 0.0302612) | 13.325 ± 0.0095243 (W 0.0179743) | 210.367 ± 0.312483 (W 0.24098) | · | 🔵 faer-fork 15.76× faster than `lapack-mkl` |  | 4.39076 ± 0.00588986 (W 0.0197067) | 4.72854 ± 0.0495828 (W 0.0688711) | 5.33875 ± 0.0219105 (W 0.0122136) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 2.91613 ± 0.00332506 (W 0.0340274) | 3.3463 ± 0.0167604 (W 0.0608271) | 3.15523 ± 0.0178401 (W 0.0079401) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.310901 ± 0.000340783 (W 0.00247784) | 0.31115 ± 0.00130702 (W 0.0025747) | 3.13277 ± 0.00614409 (W 0.00577046) | · | 🔵 faer-fork 10.08× faster than `lapack-mkl` |  | 0.138268 ± 0.00613561 (W 0.00230095) | 0.169526 ± 0.000647807 (W 0.0042258) | 0.240719 ± 0.0055234 (W 0.0035142) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.74× faster than `lapack-mkl` | `!` between-start range over 5% | 0.116367 ± 0.00108275 (W 0.00284747) | 0.156111 ± 0.00657915 (W 0.00621377) | 0.132097 ± 0.00101685 (W 0.0016348) | 🔵 faer-fork 1.34× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010519 ± 5.54106e-05 (W 6.0649e-05) | 0.010469 ± 0.000127163 (W 6.32866e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010509 ± 1.70392e-05 (W 0.000103592) | 0.01064 ± 0.000181092 (W 6.77296e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01052 ± 0.000135832 (W 4.60435e-05) | 0.01067 ± 2.64575e-05 (W 7.42577e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.046016 ± 0.000151342 (W 0.000188635) | 0.045866 ± 0.000387779 (W 0.000153321) | - | · | - | `*` one row has no measurement here | 0.045946 ± 0.000318418 (W 0.000213432) | 0.045755 ± 0.000276528 (W 0.000237131) | - | · | - | `*` one row has no measurement here | 0.045616 ± 0.00044736 (W 9.36483e-05) | 0.045926 ± 0.000435431 (W 0.000153643) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.13406 ± 0.00113161 (W 0.00227263) | 0.134079 ± 0.00105869 (W 0.00224715) | - | · | - | `*` one row has no measurement here | 0.132396 ± 0.00049744 (W 0.00232912) | 0.132337 ± 0.000643161 (W 0.00214289) | - | · | - | `*` one row has no measurement here | 0.131747 ± 0.00285901 (W 0.00198116) | 0.131386 ± 0.00218516 (W 0.002462) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.29206 ± 0.000772904 (W 0.00203164) | 0.29027 ± 0.00313138 (W 0.00207672) | - | · | - | `*` one row has no measurement here | 0.290065 ± 0.043065 (W 0.00160952) | 0.290344 ± 0.00211807 (W 0.001526) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.291135 ± 0.00115573 (W 0.0024646) | 0.291396 ± 0.00136583 (W 0.0011761) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.63379 ± 0.0211098 (W 0.012656) | 2.62977 ± 0.021261 (W 0.00997762) | - | · | - | `*` one row has no measurement here | 2.62899 ± 0.119823 (W 0.00586937) | 2.62486 ± 0.0140091 (W 0.00839195) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.61931 ± 0.0157073 (W 0.00685024) | 2.62608 ± 0.0184031 (W 0.00857785) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.4792 ± 0.185432 (W 0.0965288) | 21.4814 ± 0.122223 (W 0.06461) | - | · | - | `*` one row has no measurement here | 16.9437 ± 0.185575 (W 0.159878) | 16.9443 ± 0.0740941 (W 0.0551929) | - | · | - | `*` one row has no measurement here | 16.7712 ± 0.0260299 (W 0.128176) | 16.891 ± 0.0784998 (W 0.110767) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.729315 ± 0.00279467 (W 0.0024863) | 0.72963 ± 0.00170971 (W 0.00235366) | - | · | - | `*` one row has no measurement here | 0.72958 ± 0.000883907 (W 0.00227493) | 0.734404 ± 0.0017338 (W 0.0091474) | - | · | - | `*` one row has no measurement here | 0.731909 ± 0.00109064 (W 0.00418797) | 0.731729 ± 0.00262482 (W 0.00292061) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 46.59 ± 0.185571 (W 0.149086) | 46.63 ± 0.255041 (W 0.0856952) | - | · | - | `*` one row has no measurement here | 17.8042 ± 0.076294 (W 0.263693) | 17.8686 ± 0.113492 (W 0.197771) | - | · | - | `*` one row has no measurement here | 13.5877 ± 0.0467579 (W 0.0521223) | 13.548 ± 0.11559 (W 0.0463279) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 73.5549 ± 0.710529 (W 0.342804) | 73.4514 ± 0.404297 (W 0.411071) | - | · | - | `*` one row has no measurement here | 34.9954 ± 0.202525 (W 0.3133) | 34.9062 ± 0.0431322 (W 0.203882) | - | · | - | `*` one row has no measurement here | 30.4855 ± 0.149526 (W 0.249027) | 30.4272 ± 0.261288 (W 0.110459) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.05715 ± 0.0100594 (W 0.00385599) | 1.05919 ± 0.00301349 (W 0.00269089) | - | · | - | `*` one row has no measurement here | 1.05125 ± 0.00298593 (W 0.00219273) | 1.05516 ± 0.0118549 (W 0.00273446) | - | · | - | `*` one row has no measurement here | 1.05831 ± 0.00350954 (W 0.00240395) | 1.05009 ± 0.0120408 (W 0.00375012) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003396 ± 0.000166934 (W 1.30384e-05) | 0.003386 ± 2.3388e-05 (W 3.26083e-05) | 0.003357 ± 2.51064e-05 (W 2.34521e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003166 ± 0.000167094 (W 1.9321e-05) | 0.003366 ± 4.16333e-05 (W 2.55793e-05) | 0.003366 ± 2.12211e-05 (W 2.11258e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003105 ± 0.000211093 (W 2.30217e-05) | 0.003326 ± 7.0946e-05 (W 2.98714e-05) | 0.003347 ± 1.1547e-05 (W 1.93468e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.016451 ± 0.00100458 (W 3.42053e-05) | 0.01638 ± 8.87149e-05 (W 3.39897e-05) | 0.014137 ± 8.2282e-05 (W 3.42053e-05) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.014697 ± 5.25389e-05 (W 3.04187e-05) | 0.016391 ± 4.53909e-05 (W 4.34419e-05) | 0.014297 ± 0.000197553 (W 5.64473e-05) | 🔵 faer-fork 1.12× faster than `faer-upstream` | · | dispatch-dominated (row under 20 us) | 0.014748 ± 0.000631734 (W 2.94483e-05) | 0.016191 ± 0.000110666 (W 5.02991e-05) | 0.013946 ± 9.96511e-05 (W 7.38051e-05) | 🔵 faer-fork 1.10× faster than `faer-upstream` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.032481 ± 0.00138171 (W 5.73001e-05) | 0.03215 ± 0.000174586 (W 4.47359e-05) | 0.038512 ± 0.00052616 (W 9.3007e-05) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` | `!` between-start range over 5% | 0.050304 ± 0.00399 (W 0.00244413) | 0.060193 ± 0.000953562 (W 0.00144548) | 0.038472 ± 0.00033925 (W 7.18971e-05) | 🔵 faer-fork 1.20× faster than `faer-upstream` (marginal: spread 0.74 of the difference) | 🔴 faer-fork 1.31× slower than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 0.056386 ± 0.00231483 (W 0.00314219) | 0.072356 ± 0.00230281 (W 0.00179614) | 0.038101 ± 0.000201365 (W 8.08412e-05) | 🔵 faer-fork 1.28× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` | `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.060272 ± 0.00284724 (W 0.00013428) | 0.063258 ± 0.00301425 (W 0.000685229) | 0.093947 ± 0.000923763 (W 0.00138628) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | `!` between-start range over 5% | 0.078406 ± 0.000801519 (W 0.00217904) | 0.099928 ± 0.00177735 (W 0.0060838) | 0.094066 ± 0.00122801 (W 0.00180888) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.083165 ± 0.000965152 (W 0.00364812) | 0.099997 ± 0.00085446 (W 0.00126936) | 0.090899 ± 0.000297177 (W 0.00167199) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 0.314299 ± 0.00235722 (W 0.00197745) | 0.323397 ± 0.00419243 (W 0.00242235) | 0.463433 ± 0.0105181 (W 0.00290414) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  | 0.295062 ± 0.0396323 (W 0.0254722) | 0.367374 ± 0.00986424 (W 0.0207625) | 0.238517 ± 0.00272675 (W 0.00324672) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.357709 ± 0.0144629 (W 0.037894) | 0.387857 ± 0.0040291 (W 0.0137634) | 0.194755 ± 0.000645666 (W 0.00343772) | `?` not evidence vs `faer-upstream`: a row's `W` is as large as the difference (rerun) | 🔴 faer-fork 1.84× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.05868 ± 0.00988326 (W 0.00258641) | 2.06267 ± 0.0283792 (W 0.00361697) | 3.3936 ± 0.0135091 (W 0.0171161) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 1.13543 ± 0.016489 (W 0.0145227) | 1.22542 ± 0.0108712 (W 0.0221927) | 1.43064 ± 0.020634 (W 0.00870104) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 1.06819 ± 0.00548058 (W 0.0235068) | 1.22325 ± 0.0179056 (W 0.0396649) | 0.97176 ± 0.0138436 (W 0.0135581) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000761 ± 4.78226e-05 (W 2.17555e-05) | 0.000762 ± 5.1316e-05 (W 1.48762e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000771 ± 3.56417e-05 (W 1.65318e-05) | 0.000742 ± 1.1547e-05 (W 1.76153e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000732 ± 2.85832e-05 (W 1.48762e-05) | 0.000771 ± 1.48436e-05 (W 1.87163e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001864 ± 8.96289e-05 (W 1.58114e-05) | 0.001813 ± 0.000147309 (W 5.85662e-06) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001834 ± 3.51188e-05 (W 1.95013e-05) | 0.001823 ± 3.4356e-05 (W 1.91364e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001803 ± 4.56107e-05 (W 2.07654e-05) | 0.001784 ± 7.02163e-05 (W 1.88494e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.003286 ± 0.000117898 (W 3.78457e-05) | 0.003046 ± 0.000106927 (W 3.36155e-05) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003106 ± 0.000146289 (W 2.68365e-05) | 0.002875 ± 0.000134859 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002825 ± 0.000141234 (W 1.81659e-05) | 0.002865 ± 0.000245704 (W 2.90052e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004939 ± 0.000351241 (W 3.36155e-05) | 0.004889 ± 0.000173782 (W 3.22382e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004268 ± 0.000279321 (W 3.84708e-05) | 0.004619 ± 0.000272423 (W 2.65556e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004228 ± 0.000278425 (W 4.61519e-05) | 0.004679 ± 0.000232711 (W 4.15837e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.012263 ± 0.000791485 (W 3.42053e-05) | 0.012764 ± 0.000135031 (W 7.04982e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012684 ± 0.000308374 (W 6.04152e-05) | 0.013104 ± 0.000330692 (W 4.33624e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011021 ± 0.000152306 (W 0.000237415) | 0.010991 ± 0.000100732 (W 5.07169e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.043852 ± 0.0041773 (W 0.00170906) | 0.044654 ± 0.00356271 (W 0.000343222) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.044533 ± 0.0039328 (W 0.0014504) | 0.047038 ± 0.00590249 (W 0.00239957) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.050664 ± 0.00468821 (W 0.00213534) | 0.050154 ± 0.00294803 (W 0.00294036) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007925 ± 0.00011547 (W 5.37429e-05) | 0.007955 ± 0.00014 (W 9.12688e-05) | 0.009868 ± 3.51188e-05 (W 6.61158e-05) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007795 ± 0.000122312 (W 5.51842e-05) | 0.007794 ± 2.13776e-05 (W 5.54545e-05) | 0.009828 ± 4.68722e-05 (W 4.82721e-05) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.007705 ± 6.68356e-05 (W 3.82387e-05) | 0.007655 ± 7.35323e-05 (W 4.00899e-05) | 0.009829 ± 1.53948e-05 (W 5.70377e-05) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026199 ± 0.00015308 (W 7.13814e-05) | 0.02648 ± 0.000139237 (W 0.00144192) | 0.033863 ± 0.000208167 (W 7.36695e-05) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 0.026319 ± 0.000246395 (W 0.00147634) | 0.044954 ± 0.00140474 (W 0.000872013) | 0.033693 ± 0.000265588 (W 8.37693e-05) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% | 0.025909 ± 0.000191251 (W 0.000119708) | 0.051387 ± 0.00193448 (W 0.00300849) | 0.033612 ± 0.000259669 (W 0.000124556) | 🔵 faer-fork 1.98× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n96/b1` | 0.068097 ± 0.00166176 (W 0.00237601) | 0.068137 ± 0.00129352 (W 0.00250291) | 0.073869 ± 0.000243231 (W 0.00158739) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.065602 ± 0.000313371 (W 0.00261205) | 0.104044 ± 0.00112518 (W 0.00336126) | 0.073416 ± 9.40284e-05 (W 6.72034e-05) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.065522 ± 0.00463912 (W 0.00280568) | 0.116346 ± 0.00651532 (W 0.00403784) | 0.073528 ± 0.000116863 (W 0.000173888) | 🔵 faer-fork 1.78× faster than `faer-upstream` | · | `!` between-start range over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112411 ± 0.000437633 (W 0.00157368) | 0.113351 ± 0.022326 (W 0.0024841) | 0.132296 ± 0.0242557 (W 0.00141175) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.111989 ± 0.000342346 (W 0.000294062) | 0.173856 ± 0.00758318 (W 0.00604883) | 0.132459 ± 0.000494981 (W 0.00134087) | 🔵 faer-fork 1.55× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` | `!` between-start range over 5% | 0.11251 ± 0.000656642 (W 0.0016684) | 0.186808 ± 0.00287207 (W 0.00452494) | 0.131817 ± 0.000858018 (W 0.000502895) | 🔵 faer-fork 1.66× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 0.662283 ± 0.00261976 (W 0.00328858) | 0.661642 ± 0.00536659 (W 0.00282742) | 0.814594 ± 0.00104851 (W 0.00288241) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.679065 ± 0.00383248 (W 0.00427886) | 0.778437 ± 0.0284762 (W 0.0194021) | 0.314345 ± 0.00212198 (W 0.0019414) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 2.16× slower than `lapack-mkl` | `!` between-start range over 5% | 0.67765 ± 0.00113215 (W 0.00251637) | 0.818401 ± 0.00671643 (W 0.0320794) | 0.29883 ± 0.00185804 (W 0.00390115) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔴 faer-fork 2.27× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 6.07502 ± 0.0301355 (W 0.0185589) | 6.05819 ± 0.0192775 (W 0.00843107) | 5.2189 ± 0.00969731 (W 0.00791807) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 4.21826 ± 0.0139397 (W 0.0300258) | 4.41706 ± 0.0279228 (W 0.0362164) | 1.63785 ± 0.0118067 (W 0.00258997) | · | 🔴 faer-fork 2.58× slower than `lapack-mkl` |  | 4.08898 ± 0.0535156 (W 0.0620883) | 4.51495 ± 0.0474616 (W 0.0539205) | 1.18955 ± 0.0141482 (W 0.00792665) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔴 faer-fork 3.44× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.017673 ± 3.84318e-05 (W 6.01099e-05) | 0.018485 ± 6.20511e-05 (W 0.000144635) | 0.011591 ± 0.000147582 (W 6.4608e-05) | · | 🔴 faer-fork 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.017623 ± 0.000128582 (W 7.96003e-05) | 0.084928 ± 0.00270398 (W 0.00465131) | 0.011532 ± 0.000143377 (W 8.93101e-05) | 🔵 faer-fork 4.82× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017733 ± 0.000106927 (W 0.000138406) | 0.115665 ± 0.00418695 (W 0.00775797) | 0.011532 ± 0.000264953 (W 5.89915e-05) | 🔵 faer-fork 6.52× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.073226 ± 0.000562719 (W 0.000282954) | 0.076502 ± 0.000957895 (W 0.00027757) | 0.289809 ± 0.000832979 (W 0.00162843) | · | 🔵 faer-fork 3.96× faster than `lapack-mkl` |  | 0.103955 ± 0.010737 (W 0.00117248) | 0.433155 ± 0.00886842 (W 0.0100001) | 0.289278 ± 0.000313019 (W 0.00162119) | 🔵 faer-fork 4.17× faster than `faer-upstream` | 🔵 faer-fork 2.78× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.092284 ± 0.00112659 (W 0.00117901) | 0.589392 ± 0.0168991 (W 0.00788323) | 0.289476 ± 0.000145885 (W 0.00148751) | 🔵 faer-fork 6.39× faster than `faer-upstream` | 🔵 faer-fork 3.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.160648 ± 0.000432917 (W 0.000306701) | 0.165952 ± 0.00120238 (W 0.00110228) | 0.93066 ± 0.00144752 (W 0.00148529) | · | 🔵 faer-fork 5.79× faster than `lapack-mkl` |  | 0.193009 ± 0.00767616 (W 0.0101059) | 0.843466 ± 0.0264248 (W 0.00811664) | 0.93081 ± 0.000589814 (W 0.00123031) | 🔵 faer-fork 4.37× faster than `faer-upstream` | 🔵 faer-fork 4.82× faster than `lapack-mkl` | `!` between-start range over 5% | 0.187398 ± 0.0179604 (W 0.0114878) | 1.15294 ± 0.0117818 (W 0.0201342) | 0.931437 ± 0.00159422 (W 0.00111925) | 🔵 faer-fork 6.15× faster than `faer-upstream` | 🔵 faer-fork 4.97× faster than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.275769 ± 0.00142188 (W 0.00183076) | 0.283091 ± 0.00168497 (W 0.00138895) | 0.336063 ± 0.00175005 (W 0.00289524) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.344916 ± 0.00907964 (W 0.0177341) | 1.20745 ± 0.0237893 (W 0.0207045) | 0.182412 ± 0.000818594 (W 0.00134111) | 🔵 faer-fork 3.50× faster than `faer-upstream` | 🔴 faer-fork 1.89× slower than `lapack-mkl` | `!` between-start range over 5% | 0.31169 ± 0.0186495 (W 0.00700051) | 1.63741 ± 0.0177352 (W 0.0235671) | 0.146024 ± 0.00207048 (W 0.00191808) | 🔵 faer-fork 5.25× faster than `faer-upstream` | 🔴 faer-fork 2.13× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n256/b1` | 1.36618 ± 0.00633955 (W 0.00157281) | 1.39003 ± 0.0059727 (W 0.00367946) | 1.90244 ± 0.00214756 (W 0.0071897) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.31214 ± 0.0134634 (W 0.0309882) | 3.04946 ± 0.0482125 (W 0.0577225) | 0.620081 ± 0.00271262 (W 0.00232981) | 🔵 faer-fork 2.32× faster than `faer-upstream` | 🔴 faer-fork 2.12× slower than `lapack-mkl` |  | 1.30976 ± 0.00537178 (W 0.013018) | 4.14417 ± 0.0654242 (W 0.0580707) | 0.543378 ± 0.00108159 (W 0.00361029) | 🔵 faer-fork 3.16× faster than `faer-upstream` | 🔴 faer-fork 2.41× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 7.96292 ± 0.0126084 (W 0.0169358) | 7.99631 ± 0.0206432 (W 0.0164414) | 13.4304 ± 0.0556963 (W 0.0345212) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 4.82627 ± 0.014336 (W 0.0199001) | 8.58385 ± 0.0370601 (W 0.115604) | 3.66863 ± 0.00423874 (W 0.00576078) | 🔵 faer-fork 1.78× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 4.54227 ± 0.0170835 (W 0.0155916) | 10.1984 ± 0.191679 (W 0.0663926) | 2.19993 ± 0.0087578 (W 0.00479487) | 🔵 faer-fork 2.25× faster than `faer-upstream` | 🔴 faer-fork 2.06× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.774089 ± 0.00268016 (W 0.00270738) | 0.774043 ± 0.00532288 (W 0.00480104) | 0.7645 ± 0.00286212 (W 0.00308295) | · | · |  | 0.917766 ± 0.000834986 (W 0.00556935) | 1.37421 ± 0.0151479 (W 0.0137545) | 0.419495 ± 0.00450897 (W 0.00491912) | 🔵 faer-fork 1.50× faster than `faer-upstream` | 🔴 faer-fork 2.19× slower than `lapack-mkl` |  | 1.03152 ± 0.0114753 (W 0.011673) | 1.70541 ± 0.0141142 (W 0.0265545) | 0.300271 ± 0.00144517 (W 0.00203974) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔴 faer-fork 3.44× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 25.9977 ± 0.0181633 (W 0.0502818) | 25.9547 ± 0.0281195 (W 0.0352498) | 29.0478 ± 0.0321003 (W 0.0376811) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 13.5852 ± 0.0831698 (W 0.245579) | 18.0317 ± 0.3749 (W 0.103751) | 11.2962 ± 0.0189151 (W 0.11211) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 11.5871 ± 0.0683483 (W 0.0611322) | 19.3504 ± 0.100681 (W 0.166618) | 6.49078 ± 0.0476948 (W 0.0466266) | 🔵 faer-fork 1.67× faster than `faer-upstream` | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 25.4328 ± 0.546094 (W 0.0857183) | 25.676 ± 0.292612 (W 0.078883) | 53.1467 ± 0.878844 (W 0.144615) | · | 🔵 faer-fork 2.09× faster than `lapack-mkl` |  | 7.2478 ± 0.0637922 (W 0.0328714) | 8.58116 ± 0.0813733 (W 0.031353) | 11.3237 ± 0.0152416 (W 0.00924211) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 4.25164 ± 0.0136465 (W 0.0231225) | 7.30886 ± 0.159985 (W 0.209319) | 5.89178 ± 0.0269884 (W 0.0136554) | 🔵 faer-fork 1.72× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.560858 ± 0.00242402 (W 0.00235814) | 0.563113 ± 0.00210853 (W 0.0021614) | 6.30378 ± 0.00960613 (W 0.00786645) | · | 🔵 faer-fork 11.24× faster than `lapack-mkl` |  | 0.255597 ± 0.00230179 (W 0.00341467) | 0.498532 ± 0.00621068 (W 0.00731125) | 0.367737 ± 0.00154743 (W 0.0022446) | 🔵 faer-fork 1.95× faster than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 0.194373 ± 0.000866617 (W 0.00202828) | 0.653259 ± 0.00445463 (W 0.0198954) | 0.216876 ± 0.000866548 (W 0.00227023) | 🔵 faer-fork 3.36× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.031198 ± 0.000170588 (W 0.000188059) | 0.03234 ± 9.2376e-05 (W 0.000174926) | 0.02175 ± 0.000336972 (W 0.000105708) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.031319 ± 0.000117758 (W 0.000152333) | 0.115927 ± 0.00179545 (W 0.00618795) | 0.02147 ± 0.000315769 (W 3.49328e-05) | 🔵 faer-fork 3.70× faster than `faer-upstream` | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  | 0.031348 ± 0.000267564 (W 0.000219856) | 0.143728 ± 0.00160295 (W 0.00344765) | 0.021179 ± 0.00012329 (W 6.30079e-05) | 🔵 faer-fork 4.58× faster than `faer-upstream` | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.114533 ± 0.000516175 (W 0.00122347) | 0.11676 ± 0.000769156 (W 0.00147129) | 0.116807 ± 0.00123462 (W 0.00132376) | · | · |  | 0.148326 ± 0.00285671 (W 0.00174589) | 0.483123 ± 0.00320139 (W 0.00997768) | 0.128072 ± 0.000901462 (W 0.00144302) | 🔵 faer-fork 3.26× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 0.145724 ± 0.0014737 (W 0.0014989) | 0.663676 ± 0.0103403 (W 0.0225598) | 0.13897 ± 0.000600966 (W 0.00169304) | 🔵 faer-fork 4.55× faster than `faer-upstream` | · |  |
| `qr/n96/b1` | 0.286243 ± 0.000268764 (W 0.00367703) | 0.289645 ± 0.00198288 (W 0.00278434) | 0.342837 ± 0.00382305 (W 0.00140269) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.371792 ± 0.005989 (W 0.0209122) | 1.0441 ± 0.0143744 (W 0.0229154) | 0.295075 ± 0.0023272 (W 0.00167709) | 🔵 faer-fork 2.81× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.391629 ± 0.00942245 (W 0.0145052) | 1.41053 ± 0.0195519 (W 0.0289133) | 0.305846 ± 0.00237831 (W 0.00257178) | 🔵 faer-fork 3.60× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.486306 ± 0.00122072 (W 0.00164743) | 0.495132 ± 0.00133044 (W 0.00187188) | 0.6824 ± 0.00254664 (W 0.00556855) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 0.562654 ± 0.00926954 (W 0.029678) | 1.43672 ± 0.029288 (W 0.0344234) | 0.451912 ± 0.00338185 (W 0.00441828) | 🔵 faer-fork 2.55× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  | 0.572703 ± 0.0117659 (W 0.0140272) | 1.94744 ± 0.0341151 (W 0.0299437) | 0.41666 ± 0.000750433 (W 0.00497245) | 🔵 faer-fork 3.40× faster than `faer-upstream` | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 2.78123 ± 0.00698377 (W 0.00409189) | 2.79378 ± 0.00546411 (W 0.00365362) | 4.30771 ± 0.018673 (W 0.0119868) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 1.90127 ± 0.0195573 (W 0.0214783) | 3.76016 ± 0.301229 (W 0.090089) | 2.19816 ± 0.0889444 (W 0.00973189) | 🔵 faer-fork 1.98× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` | `!` between-start range over 5% | 1.70243 ± 0.0162657 (W 0.0128107) | 4.75676 ± 0.0549007 (W 0.065788) | 2.01179 ± 0.00533899 (W 0.00791172) | 🔵 faer-fork 2.79× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 19.6457 ± 0.157103 (W 0.0107959) | 19.8873 ± 0.164485 (W 0.0427192) | 30.2959 ± 0.0660817 (W 0.034365) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 9.70686 ± 1.01014 (W 0.0928006) | 13.4814 ± 1.13705 (W 0.162692) | 13.1395 ± 0.0305215 (W 0.0418168) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 8.30593 ± 0.0382829 (W 0.0714287) | 14.9787 ± 0.0557364 (W 0.0983592) | 10.26 ± 0.0712396 (W 0.0296858) | 🔵 faer-fork 1.80× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.46311 ± 0.00578572 (W 0.00365031) | 1.46777 ± 0.00631211 (W 0.00681105) | 1.58037 ± 0.00217217 (W 0.00330705) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 1.20572 ± 0.00710288 (W 0.0102182) | 1.64611 ± 0.00825232 (W 0.0114494) | 0.985958 ± 0.00533308 (W 0.0115481) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 1.32151 ± 0.0092184 (W 0.012779) | 1.93412 ± 0.00990353 (W 0.0177585) | 0.849755 ± 0.00329915 (W 0.00237162) | 🔵 faer-fork 1.46× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 68.3889 ± 2.40071 (W 0.0862189) | 68.3767 ± 2.4482 (W 0.0504908) | 70.22 ± 0.230654 (W 0.0506676) | · | · | `!` between-start range over 5% | 26.3769 ± 0.174834 (W 0.179099) | 29.7954 ± 0.0832516 (W 0.0834454) | 27.0463 ± 0.0214985 (W 0.0199519) | 🔵 faer-fork 1.13× faster than `faer-upstream` | · |  | 19.8072 ± 0.030668 (W 0.0584624) | 29.9838 ± 0.226231 (W 0.604463) | 19.3433 ± 0.273167 (W 0.0463465) | 🔵 faer-fork 1.51× faster than `faer-upstream` | · |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 28.0562 ± 0.411227 (W 0.0800528) | 27.8133 ± 0.097689 (W 0.0970165) | 65.6785 ± 1.46139 (W 0.510172) | · | 🔵 faer-fork 2.34× faster than `lapack-mkl` |  | 8.40189 ± 3.87557 (W 0.0861017) | 9.57946 ± 0.156003 (W 0.0401808) | 26.6088 ± 0.0544852 (W 0.034908) | · | 🔵 faer-fork 3.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 5.09452 ± 0.0199562 (W 0.0338538) | 8.67795 ± 0.246952 (W 0.29157) | 19.012 ± 0.0548133 (W 0.0380685) | 🔵 faer-fork 1.70× faster than `faer-upstream` | 🔵 faer-fork 3.73× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.626801 ± 0.000458814 (W 0.00197095) | 0.628985 ± 0.000926517 (W 0.00233888) | 1.42651 ± 0.00241156 (W 0.00803868) | · | 🔵 faer-fork 2.28× faster than `lapack-mkl` |  | 0.306453 ± 0.0138439 (W 0.00205272) | 0.579711 ± 0.00268697 (W 0.0111194) | 0.614067 ± 0.000590082 (W 0.00283833) | 🔵 faer-fork 1.89× faster than `faer-upstream` | 🔵 faer-fork 2.00× faster than `lapack-mkl` | `!` between-start range over 5% | 0.27288 ± 0.000607686 (W 0.00222708) | 0.742757 ± 0.00510126 (W 0.0271612) | 0.471602 ± 0.00169342 (W 0.00255107) | 🔵 faer-fork 2.72× faster than `faer-upstream` | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.1436 ± 0.000135471 (W 0.00127985) | 0.142334 ± 0.000387202 (W 0.00174738) | 0.059301 ± 8.28312e-05 (W 8.8274e-05) | · | 🔴 faer-fork 2.42× slower than `lapack-mkl` |  | 0.142289 ± 0.000163004 (W 0.00109546) | 0.142089 ± 0.000251643 (W 0.00134502) | 0.05926 ± 0.00021451 (W 7.63885e-05) | · | 🔴 faer-fork 2.40× slower than `lapack-mkl` |  | 0.142818 ± 0.000542226 (W 0.0013839) | 0.142447 ± 0.000232646 (W 0.0017444) | 0.059251 ± 7.29178e-05 (W 0.00133096) | · | 🔴 faer-fork 2.41× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.538613 ± 0.000901438 (W 0.00195614) | 0.538303 ± 0.00109224 (W 0.00155522) | 0.254749 ± 0.000584898 (W 0.00142753) | · | 🔴 faer-fork 2.11× slower than `lapack-mkl` |  | 0.539574 ± 0.000503449 (W 0.00239099) | 0.539754 ± 0.00168999 (W 0.00227245) | 0.258416 ± 0.000668136 (W 0.0016778) | · | 🔴 faer-fork 2.09× slower than `lapack-mkl` |  | 0.543109 ± 0.00316191 (W 0.00234546) | 0.541727 ± 0.00224636 (W 0.00206807) | 0.257829 ± 0.000530415 (W 0.00180175) | · | 🔴 faer-fork 2.11× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.19824 ± 0.0035841 (W 0.00202786) | 1.19215 ± 0.000628214 (W 0.00158032) | 0.610168 ± 0.00180844 (W 0.001844) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 1.19074 ± 0.00387656 (W 0.00227635) | 1.19319 ± 0.00344983 (W 0.00130169) | 0.602038 ± 0.00025375 (W 0.00153303) | · | 🔴 faer-fork 1.98× slower than `lapack-mkl` |  | 1.18962 ± 0.00610585 (W 0.00150434) | 1.19388 ± 0.00506897 (W 0.0024726) | 0.598258 ± 0.00156842 (W 0.00210536) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.61746 ± 0.0103904 (W 0.00684951) | 2.61734 ± 0.0118001 (W 0.00452257) | 1.15815 ± 0.00174723 (W 0.00282511) | · | 🔴 faer-fork 2.26× slower than `lapack-mkl` |  | 2.18948 ± 0.0135911 (W 0.00975871) | 2.17299 ± 0.0190366 (W 0.00653897) | 1.13334 ± 0.00642096 (W 0.00274688) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  | 2.17021 ± 0.035674 (W 0.0052551) | 2.16689 ± 0.035131 (W 0.00508567) | 1.11717 ± 0.00410172 (W 0.00257708) | · | 🔴 faer-fork 1.94× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.3107 ± 0.0580339 (W 0.0263451) | 12.3041 ± 0.0640639 (W 0.0132452) | 6.85602 ± 0.0490686 (W 0.0143332) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  | 10.7219 ± 0.0956625 (W 0.0472325) | 10.7059 ± 0.089189 (W 0.0611345) | 6.09424 ± 0.0050708 (W 0.0103106) | · | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  | 10.843 ± 0.0544266 (W 0.0289864) | 10.8222 ± 0.0159388 (W 0.0213379) | 6.00722 ± 1.29186 (W 0.0145394) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n512/b1` | 65.3644 ± 0.0932708 (W 0.0512538) | 65.4807 ± 0.0801252 (W 0.0591449) | 47.3175 ± 0.279396 (W 0.0547172) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 47.5135 ± 0.34549 (W 0.456332) | 47.7547 ± 0.256445 (W 0.300772) | 25.746 ± 0.0288153 (W 0.0329903) | · | 🔴 faer-fork 1.85× slower than `lapack-mkl` |  | 48.503 ± 0.283623 (W 0.726837) | 48.6631 ± 0.141687 (W 0.2755) | 22.3376 ± 0.0625262 (W 0.0193658) | · | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.4019 ± 0.00364007 (W 0.00252142) | 1.40344 ± 0.00297481 (W 0.00349639) | 1.24612 ± 0.194494 (W 0.00309527) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 1.57323 ± 0.0100146 (W 0.0150439) | 2.05253 ± 0.023505 (W 0.0341626) | 0.911163 ± 0.00210335 (W 0.00764708) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔴 faer-fork 1.73× slower than `lapack-mkl` |  | 1.71078 ± 0.0110904 (W 0.018594) | 2.39553 ± 0.020625 (W 0.0275553) | 0.789953 ± 0.00935446 (W 0.00360906) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 39.2083 ± 0.0760799 (W 0.0382216) | 39.2774 ± 0.0297767 (W 0.0448588) | 40.4639 ± 0.0635453 (W 0.0320339) | · | · |  | 25.8177 ± 0.213117 (W 0.210854) | 29.9196 ± 0.0539651 (W 0.436165) | 20.9232 ± 0.0584551 (W 0.0779891) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  | 24.1841 ± 0.0944453 (W 0.0684388) | 32.0289 ± 0.167241 (W 0.101044) | 15.8542 ± 0.34927 (W 0.0474294) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 44.8939 ± 0.102884 (W 0.0710412) | 44.9552 ± 0.0889385 (W 0.0479712) | 167.84 ± 1.11137 (W 0.683243) | · | 🔵 faer-fork 3.74× faster than `lapack-mkl` |  | 31.5991 ± 0.109177 (W 0.192324) | 35.6731 ± 0.196832 (W 0.145573) | 92.6727 ± 0.628728 (W 0.387682) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 2.93× faster than `lapack-mkl` |  | 29.86 ± 0.122706 (W 0.15259) | 37.551 ± 0.143782 (W 0.17055) | 77.1404 ± 0.757143 (W 0.158836) | 🔵 faer-fork 1.26× faster than `faer-upstream` | 🔵 faer-fork 2.58× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 1.47057 ± 0.00648259 (W 0.00728511) | 1.4724 ± 0.00412369 (W 0.00377394) | 2.48687 ± 0.00127675 (W 0.00853133) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 1.63592 ± 0.0196143 (W 0.0382607) | 2.1276 ± 0.0328947 (W 0.0139261) | 2.03805 ± 0.0051786 (W 0.00553006) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 1.75243 ± 0.0104333 (W 0.0195206) | 2.46245 ± 0.0271339 (W 0.0425963) | 2.03638 ± 0.0128142 (W 0.00556156) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.186588 ± 0.00115186 (W 0.0012327) | 0.184483 ± 0.000769146 (W 0.00139495) | 0.168617 ± 0.000340726 (W 0.00153048) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 0.18611 ± 0.000879291 (W 0.00225207) | 0.185084 ± 0.000306363 (W 0.00138206) | 0.176111 ± 0.000802714 (W 0.00179614) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 0.186139 ± 0.00104683 (W 0.00199993) | 0.1863 ± 0.000425856 (W 0.0017477) | 0.178322 ± 0.000254449 (W 0.000779693) | · | · |  |
| `svd_thin/n64/b1` | 0.960458 ± 0.00506428 (W 0.00106214) | 0.960508 ± 0.00561428 (W 0.000750335) | 0.695509 ± 0.00103897 (W 0.00243063) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 0.998046 ± 0.00461224 (W 0.00607952) | 1.00598 ± 0.00654036 (W 0.00827438) | 0.639769 ± 0.0045644 (W 0.00260106) | · | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  | 1.00818 ± 0.00412097 (W 0.00510551) | 1.00943 ± 0.000338172 (W 0.00292027) | 0.63098 ± 0.00120329 (W 0.00205505) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 2.15071 ± 0.00802982 (W 0.00153553) | 2.15118 ± 0.0102553 (W 0.00122624) | 1.62529 ± 0.0110264 (W 0.0141556) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 2.32196 ± 0.0323829 (W 0.0195432) | 2.27936 ± 0.0383917 (W 0.0134718) | 1.37351 ± 0.00554588 (W 0.0030355) | · | 🔴 faer-fork 1.69× slower than `lapack-mkl` |  | 2.28147 ± 0.0357987 (W 0.0174171) | 2.33907 ± 0.173496 (W 0.022044) | 1.33068 ± 0.0174429 (W 0.00225444) | · | 🔴 faer-fork 1.71× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.69268 ± 0.00103919 (W 0.0121308) | 3.68895 ± 0.0109812 (W 0.00841204) | 3.31177 ± 0.0124366 (W 0.014075) | · | 🔴 faer-fork 1.12× slower than `lapack-mkl` |  | 3.02664 ± 0.011487 (W 0.0354463) | 3.02242 ± 0.0130369 (W 0.0252517) | 2.61606 ± 0.012141 (W 0.00563252) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 3.0437 ± 0.00622359 (W 0.0137772) | 3.11611 ± 0.0057225 (W 0.027214) | 2.48145 ± 0.0101361 (W 0.00711358) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.4071 ± 0.00492332 (W 0.0291992) | 18.4029 ± 0.0221915 (W 0.0311679) | 17.8436 ± 0.0592267 (W 0.0293135) | · | · |  | 13.6578 ± 0.121558 (W 0.0881513) | 13.6566 ± 0.0743069 (W 0.0597322) | 12.3678 ± 0.100327 (W 0.0313534) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 13.3804 ± 0.0785184 (W 0.0323115) | 13.6561 ± 0.0686165 (W 0.0527133) | 11.4225 ± 0.0370308 (W 0.0175479) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.289 ± 0.245153 (W 0.0842698) | 105.223 ± 0.304825 (W 0.132565) | 116.099 ± 0.45458 (W 0.221617) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 61.0102 ± 0.144995 (W 0.221607) | 61.0674 ± 0.170166 (W 0.325182) | 57.1104 ± 0.240105 (W 0.0931732) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 58.6839 ± 0.182099 (W 1.11466) | 60.108 ± 0.409765 (W 0.351258) | 47.9208 ± 0.184145 (W 0.115052) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.45525 ± 0.00229694 (W 0.00625637) | 2.44946 ± 0.0121989 (W 0.00390707) | 2.81975 ± 0.00745046 (W 0.0085753) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 2.31488 ± 0.00858302 (W 0.018614) | 2.76174 ± 0.0123579 (W 0.0267798) | 1.82585 ± 0.00788947 (W 0.00861286) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 2.47532 ± 0.00688867 (W 0.0224881) | 3.10394 ± 0.0408723 (W 0.0370358) | 1.63676 ± 0.00690984 (W 0.00365628) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 82.9372 ± 0.310623 (W 0.407722) | 82.7519 ± 0.32691 (W 0.0608457) | 109.822 ± 0.116924 (W 0.392458) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 41.2226 ± 0.0829156 (W 0.416732) | 44.9727 ± 0.146378 (W 0.613907) | 45.7292 ± 0.10238 (W 0.108343) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 35.2281 ± 0.0406341 (W 0.106038) | 44.48 ± 0.409634 (W 0.604709) | 34.6342 ± 0.0545836 (W 0.122122) | 🔵 faer-fork 1.26× faster than `faer-upstream` | · |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 88.2801 ± 0.117799 (W 0.105988) | 88.1683 ± 0.259499 (W 0.163284) | 229.275 ± 1.71773 (W 0.905255) | · | 🔵 faer-fork 2.60× faster than `lapack-mkl` |  | 47.0465 ± 0.164318 (W 0.285798) | 50.6315 ± 0.320532 (W 0.139207) | 113.638 ± 0.247877 (W 0.292987) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 2.42× faster than `lapack-mkl` |  | 41.0685 ± 0.162982 (W 0.169119) | 50.5122 ± 0.292422 (W 1.44595) | 99.0734 ± 0.449865 (W 0.460367) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 2.41× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 2.51334 ± 0.0034747 (W 0.00367709) | 2.52128 ± 0.00852463 (W 0.00438927) | 3.96279 ± 0.0319703 (W 0.0099506) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 2.3976 ± 0.0205619 (W 0.018121) | 2.82572 ± 0.0124974 (W 0.0159373) | 2.94435 ± 0.0392725 (W 0.0107786) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.54157 ± 0.00792655 (W 0.0184936) | 3.22489 ± 0.0288499 (W 0.385395) | 2.82199 ± 0.0137379 (W 0.00957334) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.113742 ± 0.000209915 (W 0.000128239) | 0.113391 ± 0.000634252 (W 0.00126546) | 0.098806 ± 0.000244461 (W 0.00133952) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 0.113721 ± 0.00083269 (W 0.000218138) | 0.113204 ± 0.000346697 (W 0.00116465) | 0.103452 ± 0.000150877 (W 0.00100071) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 0.113463 ± 0.00040996 (W 0.00149449) | 0.113162 ± 0.000441362 (W 0.00132256) | 0.104317 ± 0.000169536 (W 0.000265359) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.487518 ± 0.00143598 (W 0.0021433) | 0.486756 ± 0.000694598 (W 0.00162254) | 0.38782 ± 0.00205189 (W 0.0018282) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.502254 ± 0.00140735 (W 0.00404943) | 0.506958 ± 0.0145592 (W 0.00888864) | 0.266265 ± 0.00179536 (W 0.00142122) | · | 🔴 faer-fork 1.89× slower than `lapack-mkl` | `!` between-start range over 5% | 0.512992 ± 0.00365977 (W 0.00485746) | 0.509025 ± 0.000937792 (W 0.00352601) | 0.25786 ± 0.00027935 (W 0.00158912) | · | 🔴 faer-fork 1.99× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.16218 ± 0.00171346 (W 0.00239108) | 1.16397 ± 0.00265182 (W 0.00518662) | 0.898109 ± 0.00410729 (W 0.00544237) | · | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 1.21812 ± 0.00212386 (W 0.0253934) | 1.21713 ± 0.00281989 (W 0.014283) | 0.579655 ± 0.0017932 (W 0.00183903) | · | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  | 1.26938 ± 0.0216611 (W 0.0268211) | 1.25124 ± 0.0157195 (W 0.0176599) | 0.563923 ± 0.00164112 (W 0.00222645) | · | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.25655 ± 0.00630857 (W 0.00242535) | 2.25776 ± 0.00436482 (W 0.00836007) | 1.82603 ± 0.00601037 (W 0.00438787) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  | 2.33522 ± 0.0129831 (W 0.0375764) | 2.29379 ± 0.0436687 (W 0.0110217) | 1.04896 ± 0.0056529 (W 0.0023469) | · | 🔴 faer-fork 2.23× slower than `lapack-mkl` |  | 2.41496 ± 0.006444 (W 0.018747) | 2.31887 ± 0.00520611 (W 0.0271158) | 0.99265 ± 0.0057006 (W 0.00361258) | · | 🔴 faer-fork 2.43× slower than `lapack-mkl` |  |
| `eigh/n256/b1` | 9.78635 ± 0.0473127 (W 0.010742) | 9.75436 ± 0.037215 (W 0.0122878) | 9.86304 ± 0.0437893 (W 0.0101824) | · | · |  | 6.9358 ± 0.0144464 (W 0.0325515) | 6.9235 ± 0.0492327 (W 0.0467077) | 4.68334 ± 0.0272801 (W 0.0128156) | · | 🔴 faer-fork 1.48× slower than `lapack-mkl` |  | 6.8209 ± 0.0718969 (W 0.0300589) | 7.05431 ± 0.0224399 (W 0.0266327) | 3.90271 ± 0.00780314 (W 0.00722537) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 48.4663 ± 0.147251 (W 0.0499687) | 48.3179 ± 0.169548 (W 0.0381155) | 60.2546 ± 0.156186 (W 0.383374) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 25.9768 ± 0.0666518 (W 0.035412) | 25.9102 ± 0.037375 (W 0.0604271) | 21.2396 ± 0.111684 (W 0.0368558) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 23.9152 ± 0.062765 (W 0.0994571) | 24.6531 ± 0.0524513 (W 0.174162) | 14.8291 ± 0.0127626 (W 0.0440947) | · | 🔴 faer-fork 1.61× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008185 ± 5.50757e-05 (W 4.87852e-05) | 0.008156 ± 6.00028e-05 (W 4.7172e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008155 ± 1.48436e-05 (W 3.7085e-05) | 0.008516 ± 9.63898e-05 (W 9.7654e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008116 ± 1.70392e-05 (W 5.65615e-05) | 0.008446 ± 5.56507e-05 (W 6.87023e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008226 ± 4.38216e-05 (W 3.49471e-05) | 0.008266 ± 2.25167e-05 (W 3.58357e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008236 ± 5.55608e-05 (W 5.52476e-05) | 0.008516 ± 3.05505e-05 (W 9.28396e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008205 ± 7e-05 (W 6.32716e-05) | 0.008456 ± 3.4641e-05 (W 6.50385e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040085 ± 0.000190832 (W 5.14782e-05) | 0.040125 ± 8.3865e-05 (W 8.1426e-05) | - | · | - | `*` one row has no measurement here | 0.034766 ± 0.00302837 (W 0.00280832) | 0.024135 ± 0.000286194 (W 0.000989283) | - | 🔴 faer-fork 1.44× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.029265 ± 0.000665674 (W 0.00136193) | 0.028643 ± 0.00110256 (W 0.00126113) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040455 ± 0.000115052 (W 4.20036e-05) | 0.040535 ± 0.000139576 (W 7.03363e-05) | - | · | - | `*` one row has no measurement here | 0.029957 ± 0.00352998 (W 0.00364717) | 0.023835 ± 0.000210927 (W 0.000662677) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.030056 ± 0.00337782 (W 0.0033761) | 0.028283 ± 0.000347304 (W 0.000832489) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.122919 ± 0.000197166 (W 0.000111265) | 0.122819 ± 9.44405e-05 (W 0.000174018) | - | · | - | `*` one row has no measurement here | 0.059923 ± 0.000537625 (W 0.00101389) | 0.049121 ± 0.000560612 (W 0.00230701) | - | 🔴 faer-fork 1.22× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.046247 ± 0.00272783 (W 0.00340785) | 0.061214 ± 0.00949822 (W 0.00262436) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.123382 ± 0.000570594 (W 0.00139022) | 0.122762 ± 0.00010057 (W 0.000170218) | - | · | - | `*` one row has no measurement here | 0.060133 ± 0.00013522 (W 0.00111546) | 0.049802 ± 0.000396117 (W 0.00112159) | - | 🔴 faer-fork 1.21× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.049883 ± 0.00365634 (W 0.00418757) | 0.061645 ± 0.000870476 (W 0.00197783) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.25516 ± 0.00134859 (W 0.00188023) | 0.255189 ± 0.00111578 (W 0.00289638) | - | · | - | `*` one row has no measurement here | 0.094667 ± 0.000573121 (W 0.00309824) | 0.085039 ± 0.00103158 (W 0.000593686) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.069881 ± 0.000653281 (W 0.00125665) | 0.102071 ± 0.00126471 (W 0.00157638) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.256451 ± 0.00168289 (W 0.0017043) | 0.254529 ± 0.000764237 (W 0.00192651) | - | · | - | `*` one row has no measurement here | 0.096491 ± 0.00122966 (W 0.00147595) | 0.08557 ± 0.000521633 (W 0.000726516) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.071083 ± 0.00123231 (W 0.0042903) | 0.102401 ± 0.000315913 (W 0.00142622) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.86957 ± 0.0195345 (W 0.00203181) | 1.8701 ± 0.021332 (W 0.00574724) | - | · | - | `*` one row has no measurement here | 0.534032 ± 0.0052363 (W 0.00524042) | 0.525724 ± 0.00237886 (W 0.00181209) | - | · | - | `*` one row has no measurement here | 0.295654 ± 0.00139282 (W 0.0020521) | 0.383628 ± 0.00824389 (W 0.0195358) | - | 🔵 faer-fork 1.30× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.87716 ± 0.00905699 (W 0.00501323) | 1.8745 ± 0.00872816 (W 0.00325204) | - | · | - | `*` one row has no measurement here | 0.536857 ± 0.00925654 (W 0.00470906) | 0.527269 ± 0.000821962 (W 0.0024327) | - | · | - | `*` one row has no measurement here | 0.296022 ± 0.00196076 (W 0.00181876) | 0.402019 ± 0.0163714 (W 0.0233261) | - | 🔵 faer-fork 1.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.7472 ± 0.0865281 (W 0.034017) | 15.6954 ± 0.0386007 (W 0.0525266) | - | · | - | `*` one row has no measurement here | 4.13222 ± 0.00887458 (W 0.0231885) | 4.1079 ± 0.00997202 (W 0.0123553) | - | · | - | `*` one row has no measurement here | 2.24252 ± 0.00534318 (W 0.0113226) | 2.56904 ± 0.0868464 (W 0.129751) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.7833 ± 0.49947 (W 0.0331143) | 15.7447 ± 0.0352703 (W 0.0696914) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.12435 ± 0.053619 (W 0.0267386) | 4.10491 ± 0.0379085 (W 0.0154806) | - | · | - | `*` one row has no measurement here | 2.26128 ± 0.0428088 (W 0.0125909) | 2.62759 ± 0.0956039 (W 0.139706) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.605834 ± 0.00560667 (W 0.00286024) | 0.60627 ± 0.0106833 (W 0.00173119) | - | · | - | `*` one row has no measurement here | 0.191989 ± 0.00102371 (W 0.00353413) | 0.178153 ± 0.00263646 (W 0.00142603) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.158796 ± 0.00389812 (W 0.00329074) | 0.162274 ± 0.0042512 (W 0.00292814) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.6038 ± 0.0045691 (W 0.00247453) | 0.600483 ± 0.00747247 (W 0.00259584) | - | · | - | `*` one row has no measurement here | 0.204512 ± 0.00555501 (W 0.00421919) | 0.204522 ± 0.00310696 (W 0.0044813) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.153336 ± 0.00799555 (W 0.00491523) | 0.165369 ± 0.00169978 (W 0.00217991) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.447 ± 0.329203 (W 0.0482622) | 35.3734 ± 0.0353669 (W 0.0412354) | - | · | - | `*` one row has no measurement here | 11.2407 ± 0.129118 (W 0.045816) | 10.9492 ± 0.0334091 (W 0.0233053) | - | · | - | `*` one row has no measurement here | 7.66284 ± 0.0977312 (W 0.108312) | 6.8158 ± 0.127425 (W 0.236475) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.3992 ± 0.579423 (W 0.0547442) | 35.4478 ± 0.240911 (W 0.0541202) | - | · | - | `*` one row has no measurement here | 11.3823 ± 0.058848 (W 0.0333919) | 11.2457 ± 0.0238795 (W 0.0112978) | - | · | - | `*` one row has no measurement here | 7.56066 ± 0.0193395 (W 0.368213) | 6.64694 ± 0.179938 (W 0.60596) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.013304 ± 6.29312e-05 (W 0.000142419) | 0.01104 ± 9.03715e-05 (W 8.509e-05) | 0.019887 ± 0.00011415 (W 0.000124729) | 🔴 faer-fork 1.21× slower than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012924 ± 0.000228226 (W 0.000169438) | 0.01102 ± 7.14866e-05 (W 5.54977e-05) | 0.019807 ± 8.88819e-05 (W 5.97495e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.013235 ± 6.65833e-05 (W 8.38451e-05) | 0.011311 ± 9.45163e-05 (W 0.000147241) | 0.019877 ± 5.32948e-05 (W 8.04817e-05) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.057797 ± 0.000298027 (W 0.00145703) | 0.052527 ± 0.000189713 (W 0.000315095) | 0.097101 ± 0.000278755 (W 0.000246096) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.057467 ± 0.000303421 (W 0.000174949) | 0.052507 ± 0.000526405 (W 0.000326214) | 0.095841 ± 0.00045923 (W 0.00106608) | 🔴 faer-fork 1.09× slower than `faer-upstream` | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 0.057689 ± 0.000414344 (W 0.000264213) | 0.052328 ± 0.000172715 (W 0.000307183) | 0.09598 ± 0.000212817 (W 0.00039713) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.66× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.14996 ± 0.000364291 (W 0.00104426) | 0.138488 ± 0.00082662 (W 0.00170262) | 0.258432 ± 0.000378994 (W 0.00196259) | 🔴 faer-fork 1.08× slower than `faer-upstream` | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 0.150814 ± 0.000427035 (W 0.00133949) | 0.153689 ± 0.000219976 (W 0.000875282) | 0.242856 ± 0.000348362 (W 0.00147707) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 0.150122 ± 0.00104261 (W 0.00152916) | 0.167043 ± 1.2496 (W 0.00652684) | 0.243898 ± 0.000328221 (W 0.00155606) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.323022 ± 0.00208399 (W 0.00236313) | 0.328536 ± 0.00101679 (W 0.00182337) | 0.507435 ± 0.00286958 (W 0.00329164) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.32039 ± 0.0023655 (W 0.00209631) | 0.346578 ± 0.00230977 (W 0.00769717) | 0.480189 ± 0.000308523 (W 0.00210674) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 0.32571 ± 0.000873908 (W 0.00197711) | 0.369669 ± 0.0019683 (W 0.00641293) | 0.497802 ± 0.00689823 (W 0.00256765) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 2.10224 ± 0.00297966 (W 0.00264573) | 2.20968 ± 0.00256321 (W 0.00434401) | 3.33272 ± 0.0151844 (W 0.0117446) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 1.57546 ± 0.00991089 (W 0.01493) | 1.70131 ± 0.0104815 (W 0.017396) | 1.0177 ± 0.00496289 (W 0.00233069) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 1.51863 ± 0.00802577 (W 0.011075) | 1.68425 ± 0.00383408 (W 0.0193918) | 0.699921 ± 0.00528723 (W 0.00445578) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔴 faer-fork 2.17× slower than `lapack-mkl` |  |
| `lu/n512/b1` | 14.6538 ± 0.0382905 (W 0.0394679) | 14.903 ± 0.0201963 (W 0.0300346) | 21.1552 ± 0.021342 (W 0.0764788) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 7.32724 ± 0.0674603 (W 0.0262576) | 7.54245 ± 0.0353442 (W 0.0167456) | 6.12729 ± 0.0097125 (W 0.0116917) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 6.24435 ± 0.0642926 (W 0.0389345) | 6.51633 ± 0.0397841 (W 0.0895109) | 3.59038 ± 0.00932054 (W 0.0107918) | · | 🔴 faer-fork 1.74× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.996484 ± 0.00531394 (W 0.00339265) | 0.996505 ± 0.00515252 (W 0.00341854) | 1.23073 ± 0.0250179 (W 0.00433402) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 0.819743 ± 0.0181636 (W 0.0187528) | 0.814653 ± 0.00449817 (W 0.0129195) | 1.08975 ± 0.0080994 (W 0.00213836) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` |  | 0.798744 ± 0.0095388 (W 0.0157423) | 0.791329 ± 0.0141528 (W 0.0133764) | 1.08541 ± 0.00907206 (W 0.00281019) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 46.9685 ± 0.224856 (W 0.147092) | 53.7052 ± 0.0536399 (W 0.10081) | 66.8069 ± 0.0925184 (W 0.150449) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  | 22.8184 ± 0.197632 (W 0.180718) | 29.7244 ± 0.0593932 (W 0.0791201) | 59.2432 ± 0.149296 (W 0.191806) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 2.60× faster than `lapack-mkl` |  | 19.1958 ± 0.240864 (W 0.156034) | 25.8823 ± 0.0097328 (W 0.0423605) | 57.4868 ± 0.465364 (W 0.154715) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 2.99× faster than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 45.9878 ± 0.207423 (W 0.114544) | 46.4243 ± 0.153937 (W 0.0684458) | 87.9219 ± 0.249912 (W 0.38728) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 18.1094 ± 0.229557 (W 0.0709424) | 18.1964 ± 0.134513 (W 0.0786257) | 29.2241 ± 0.182317 (W 0.198009) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 12.8519 ± 0.106947 (W 0.112414) | 12.584 ± 0.124339 (W 0.0628845) | 18.7901 ± 0.0891889 (W 0.213826) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 1.00323 ± 0.00975371 (W 0.00308905) | 1.05197 ± 0.00117962 (W 0.00223991) | 2.29686 ± 0.0247185 (W 0.00467338) | · | 🔵 faer-fork 2.29× faster than `lapack-mkl` |  | 0.431507 ± 0.00122751 (W 0.00331845) | 0.493302 ± 0.00133801 (W 0.00578571) | 0.643442 ± 0.00174897 (W 0.00316834) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 0.34812 ± 0.00182405 (W 0.00352971) | 0.40211 ± 0.00355063 (W 0.00525317) | 0.452123 ± 0.0024525 (W 0.00157571) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.017613 ± 6.55515e-05 (W 0.000151168) | 0.01581 ± 9.70069e-05 (W 0.000120836) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017493 ± 0.000154923 (W 0.000118377) | 0.0159 ± 0.000134288 (W 8.72313e-05) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017694 ± 0.000268099 (W 0.000113886) | 0.01597 ± 0.000145717 (W 8.71562e-05) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.09675 ± 0.00082764 (W 0.00142549) | 0.092805 ± 0.00065369 (W 0.00031402) | - | · | - | `*` one row has no measurement here | 0.096881 ± 0.000408973 (W 0.00041697) | 0.092032 ± 0.000136141 (W 0.0015631) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.096712 ± 0.000276833 (W 0.000453295) | 0.091743 ± 0.000261947 (W 0.000483999) | - | 🔴 faer-fork 1.05× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.279826 ± 0.000860835 (W 0.00155959) | 0.267407 ± 0.000985578 (W 0.00138184) | - | · | - | `*` one row has no measurement here | 0.278536 ± 5.75876e-05 (W 0.00154227) | 0.266606 ± 0.00100824 (W 0.00179232) | - | · | - | `*` one row has no measurement here | 0.278495 ± 0.00160528 (W 0.00170235) | 0.266423 ± 0.00072521 (W 0.00131383) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.767278 ± 0.00617946 (W 0.0062781) | 0.78217 ± 0.00360958 (W 0.00616199) | - | · | - | `*` one row has no measurement here | 0.76872 ± 0.0051805 (W 0.00562287) | 0.770783 ± 0.00805492 (W 0.00641452) | - | · | - | `*` one row has no measurement here | 0.776037 ± 0.00802869 (W 0.00634719) | 0.779583 ± 0.00293132 (W 0.00320068) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.96124 ± 0.0322216 (W 0.0106818) | 6.06899 ± 0.00985928 (W 0.0142126) | - | · | - | `*` one row has no measurement here | 5.89959 ± 0.0348051 (W 0.0265587) | 6.03071 ± 0.0238914 (W 0.0103687) | - | · | - | `*` one row has no measurement here | 5.89876 ± 0.0248755 (W 0.0159362) | 6.02791 ± 0.0191608 (W 0.0237209) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 40.8023 ± 0.270853 (W 0.0517388) | 41.2468 ± 0.287486 (W 0.0337061) | - | · | - | `*` one row has no measurement here | 26.9394 ± 0.0653345 (W 0.0851481) | 27.39 ± 0.038475 (W 0.0611961) | - | · | - | `*` one row has no measurement here | 25.2601 ± 0.144293 (W 0.136684) | 25.6221 ± 0.11535 (W 0.0981719) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.78137 ± 0.00384097 (W 0.00391225) | 1.78159 ± 0.0273398 (W 0.00403162) | - | · | - | `*` one row has no measurement here | 1.78024 ± 0.00307377 (W 0.00352054) | 1.78664 ± 0.00705087 (W 0.00381576) | - | · | - | `*` one row has no measurement here | 1.78048 ± 0.00705422 (W 0.00308708) | 1.78203 ± 0.00557509 (W 0.00234663) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 148.901 ± 0.447974 (W 0.602589) | 156.474 ± 1.16595 (W 1.38274) | - | · | - | `*` one row has no measurement here | 56.5355 ± 1.14012 (W 1.50755) | 65.1498 ± 0.294979 (W 1.11815) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here | 34.6952 ± 0.36149 (W 0.316441) | 41.2087 ± 0.105056 (W 0.243742) | - | 🔵 faer-fork 1.19× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 231.1 ± 6.23526 (W 0.697667) | 232.126 ± 5.02788 (W 1.3642) | - | · | - | `*` one row has no measurement here | 96.3482 ± 0.891377 (W 0.343182) | 97.1888 ± 0.944036 (W 0.442306) | - | · | - | `*` one row has no measurement here | 69.1072 ± 0.97213 (W 0.429923) | 72.4571 ± 1.27554 (W 0.359437) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.44203 ± 0.018936 (W 0.00860687) | 2.53157 ± 0.00878567 (W 0.00854292) | - | · | - | `*` one row has no measurement here | 2.43389 ± 0.0490109 (W 0.00964163) | 2.54544 ± 0.0209306 (W 0.00581749) | - | · | - | `*` one row has no measurement here | 2.42264 ± 0.049543 (W 0.0139927) | 2.51057 ± 0.0529347 (W 0.0130203) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00522 ± 4.93288e-05 (W 5.68331e-05) | 0.00522 ± 9.53939e-05 (W 4.65854e-05) | 0.008936 ± 1e-05 (W 3.30802e-05) | · | 🔵 faer-fork 1.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00519 ± 1.09697e-05 (W 2.70185e-05) | 0.00527 ± 9.38314e-05 (W 0.000145319) | 0.008937 ± 0.000164257 (W 6.30079e-05) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00525 ± 3.49333e-05 (W 2.53417e-05) | 0.00528 ± 7.37111e-05 (W 9.74484e-05) | 0.008786 ± 2.5697e-05 (W 4.54676e-05) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.030347 ± 3.01164e-05 (W 7.07623e-05) | 0.030307 ± 0.000197181 (W 9.497e-05) | 0.051266 ± 0.000458258 (W 0.00135191) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 0.030467 ± 4.45084e-05 (W 5.90948e-05) | 0.030437 ± 0.000147309 (W 5.88073e-05) | 0.051097 ± 0.000728045 (W 0.000273392) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.030577 ± 0.000316223 (W 7.12039e-05) | 0.030207 ± 0.000511035 (W 0.000167207) | 0.051217 ± 0.000483186 (W 0.000275888) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.084317 ± 0.00335854 (W 0.00121997) | 0.084457 ± 0.000441582 (W 0.000227641) | 0.138719 ± 0.00166166 (W 0.00191724) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` | `!` between-start range over 5% | 0.103285 ± 0.0010643 (W 0.00106345) | 0.104947 ± 0.00293085 (W 0.0016202) | 0.138077 ± 0.000431019 (W 0.00188898) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5% | 0.112559 ± 0.000583448 (W 0.00352133) | 0.111758 ± 0.000881194 (W 0.00393061) | 0.139893 ± 0.0013522 (W 0.00157519) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.187833 ± 0.000627098 (W 0.00207086) | 0.18836 ± 0.00416972 (W 0.00174152) | 0.475786 ± 0.0011462 (W 0.00398784) | · | 🔵 faer-fork 2.53× faster than `lapack-mkl` |  | 0.18807 ± 0.00490341 (W 0.00154651) | 0.202147 ± 0.00396536 (W 0.00411171) | 0.478095 ± 0.00169589 (W 0.00301902) | 🔵 faer-fork 1.07× faster than `faer-upstream` (marginal: spread 0.68 of the difference) | 🔵 faer-fork 2.54× faster than `lapack-mkl` | `!` between-start range over 5% | 0.197079 ± 0.0329639 (W 0.00213057) | 0.215962 ± 0.00486306 (W 0.00391077) | 0.480428 ± 0.00144234 (W 0.00277443) | · | 🔵 faer-fork 2.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1` | 1.22613 ± 0.00756642 (W 0.00427881) | 1.22406 ± 0.012702 (W 0.00333749) | 1.85282 ± 0.0110021 (W 0.00463474) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 0.854824 ± 0.0150997 (W 0.00815861) | 0.876494 ± 0.0276885 (W 0.0112724) | 0.800521 ± 0.00329184 (W 0.00522803) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` | `!` between-start range over 5% | 0.835413 ± 0.0104791 (W 0.0225162) | 0.878504 ± 0.0119376 (W 0.0176875) | 0.660297 ± 0.00228153 (W 0.00336872) | 🔵 faer-fork 1.05× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.93919 ± 0.0208216 (W 0.0131869) | 7.92142 ± 0.0148093 (W 0.0169489) | 11.3978 ± 0.0191797 (W 0.0216041) | · | 🔵 faer-fork 1.44× faster than `lapack-mkl` |  | 3.37905 ± 0.00454457 (W 0.0126982) | 3.43048 ± 0.0404452 (W 0.0219855) | 3.6668 ± 0.0108536 (W 0.00656656) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 2.80527 ± 0.00809344 (W 0.0269578) | 2.86885 ± 0.0354709 (W 0.0223577) | 2.25187 ± 0.0153336 (W 0.00898992) | · | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001082 ± 4.04145e-05 (W 1.94936e-05) | 0.001052 ± 5.7735e-06 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001062 ± 5.7735e-06 (W 2e-05) | 0.001072 ± 2.08167e-05 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001062 ± 1e-05 (W 2.36685e-05) | 0.001062 ± 5.7735e-06 (W 1.92354e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002675 ± 8.96289e-05 (W 2.70185e-05) | 0.002705 ± 2.51661e-05 (W 3.67042e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002695 ± 0.000156781 (W 3.43264e-05) | 0.002665 ± 0.000150111 (W 2.90207e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002685 ± 1.1547e-05 (W 1.78885e-05) | 0.002685 ± 2.08167e-05 (W 3.52165e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.004999 ± 4.04145e-05 (W 3.11448e-05) | 0.004989 ± 1.52753e-05 (W 3.57533e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004939 ± 8.02081e-05 (W 3.01712e-05) | 0.004919 ± 0.000127671 (W 2.15221e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004909 ± 2e-05 (W 4.43982e-05) | 0.00488 ± 2.47049e-05 (W 2.30217e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007554 ± 2.64575e-05 (W 3.36155e-05) | 0.007534 ± 1.48436e-05 (W 3.57771e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007565 ± 2.62742e-05 (W 3.28634e-05) | 0.007604 ± 1.52753e-05 (W 4.80229e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007594 ± 4.3589e-05 (W 1.94936e-05) | 0.007624 ± 8.67583e-05 (W 4.96719e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.023984 ± 0.000112434 (W 7.83026e-05) | 0.024116 ± 0.000190526 (W 0.00161335) | - | · | - | `*` one row has no measurement here | 0.023865 ± 0.000189315 (W 0.000205062) | 0.023695 ± 0.000241144 (W 4.76445e-05) | - | · | - | `*` one row has no measurement here | 0.023494 ± 0.000539742 (W 6.4064e-05) | 0.023634 ± 0.000551871 (W 0.000109636) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.085741 ± 0.000780649 (W 0.000261716) | 0.084989 ± 0.000430659 (W 0.00194736) | - | · | - | `*` one row has no measurement here | 0.068548 ± 0.000249969 (W 0.000679696) | 0.068508 ± 0.000612815 (W 0.000742002) | - | · | - | `*` one row has no measurement here | 0.070982 ± 0.000396611 (W 0.00161155) | 0.072535 ± 0.00498641 (W 0.00166604) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.014307 ± 6.40859e-05 (W 5.47567e-05) | 0.012424 ± 0.00015308 (W 6.05492e-05) | 0.020298 ± 4.46132e-05 (W 0.000101095) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.014196 ± 4.03361e-05 (W 4.98227e-05) | 0.012343 ± 0.000102144 (W 8.14389e-05) | 0.020258 ± 9.16515e-05 (W 3.99662e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.014467 ± 5.85947e-05 (W 0.00151183) | 0.012534 ± 0.000161658 (W 8.65985e-05) | 0.020228 ± 3.60555e-05 (W 4.54973e-05) | 🔴 faer-fork 1.15× slower than `faer-upstream` (marginal: spread 0.78 of the difference) | 🔵 faer-fork 1.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.059571 ± 0.000127163 (W 8.80471e-05) | 0.054391 ± 0.000191071 (W 0.000313097) | 0.094375 ± 0.000363115 (W 0.000273909) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 0.059442 ± 6.85006e-05 (W 0.000143587) | 0.054973 ± 0.000573031 (W 0.000303272) | 0.093424 ± 0.000195505 (W 0.0010574) | 🔴 faer-fork 1.08× slower than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.059531 ± 0.000578968 (W 0.000210707) | 0.054361 ± 0.000319439 (W 0.00026098) | 0.093725 ± 0.000178691 (W 0.00054448) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.154721 ± 0.000713617 (W 0.00121126) | 0.142748 ± 0.000354729 (W 0.00155463) | 0.252545 ± 0.000636236 (W 0.00182273) | 🔴 faer-fork 1.08× slower than `faer-upstream` | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  | 0.15432 ± 0.000493041 (W 0.00178195) | 0.158495 ± 0.00129709 (W 0.00134684) | 0.236855 ± 0.000564107 (W 0.00131787) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.154099 ± 0.000308468 (W 0.00140505) | 0.169117 ± 0.00042074 (W 0.00218337) | 0.236871 ± 0.000242232 (W 0.00154888) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.31906 ± 0.00118236 (W 0.00194001) | 0.327294 ± 0.00245906 (W 0.00266983) | 0.491245 ± 0.00326158 (W 0.00257685) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  | 0.317645 ± 0.00257929 (W 0.00260983) | 0.333705 ± 0.00382419 (W 0.00290848) | 0.468649 ± 0.00155479 (W 0.00246705) | · | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  | 0.319668 ± 0.00103075 (W 0.00204424) | 0.354571 ± 0.00499461 (W 0.00792806) | 0.482753 ± 0.00832951 (W 0.00137659) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 2.04121 ± 0.00498602 (W 0.00288919) | 2.14439 ± 0.00667648 (W 0.00539399) | 2.83643 ± 0.00747692 (W 0.00798158) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.4342 ± 0.016341 (W 0.0147528) | 1.55159 ± 0.0347988 (W 0.0224227) | 0.898892 ± 0.00155483 (W 0.0044801) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  | 1.37797 ± 0.00106943 (W 0.0251261) | 1.55281 ± 0.0403661 (W 0.0198616) | 0.662064 ± 0.000505959 (W 0.00247979) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔴 faer-fork 2.08× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1` | 14.6272 ± 0.00502955 (W 0.0472494) | 14.8416 ± 0.0402247 (W 0.0496208) | 18.8142 ± 0.0171974 (W 0.0699519) | · | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 7.2083 ± 0.0114392 (W 0.0307045) | 7.30123 ± 0.00923664 (W 0.0631966) | 5.65832 ± 0.012336 (W 0.0154725) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 6.0831 ± 0.0164865 (W 0.0340819) | 6.23633 ± 0.0774756 (W 0.0410344) | 3.4588 ± 0.0172042 (W 0.00848678) | · | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.040607 ± 0.000253714 (W 0.0001988) | 0.046227 ± 0.000111312 (W 0.000182408) | 0.028764 ± 6e-05 (W 7.73324e-05) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 0.040616 ± 4.16333e-05 (W 0.000333337) | 0.113731 ± 0.00321931 (W 0.00406683) | 0.028714 ± 6.45523e-05 (W 3.78153e-05) | 🔵 faer-fork 2.80× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` | `!` between-start range over 5% | 0.040456 ± 0.000181761 (W 0.000253429) | 0.141176 ± 0.00172023 (W 0.0107453) | 0.028804 ± 0.000166764 (W 0.000113231) | 🔵 faer-fork 3.49× faster than `faer-upstream` | 🔴 faer-fork 1.40× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.178365 ± 0.00194036 (W 0.00113817) | 0.240382 ± 0.001121 (W 0.00153977) | 0.166389 ± 0.000601477 (W 0.00121815) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 0.186587 ± 0.0141355 (W 0.00476292) | 0.626736 ± 0.0166971 (W 0.0110796) | 0.76229 ± 0.346257 (W 0.00117805) | 🔵 faer-fork 3.36× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.181377 ± 0.000757252 (W 0.00269518) | 0.770973 ± 0.00255035 (W 0.0169732) | 0.76306 ± 0.346143 (W 0.00151145) | 🔵 faer-fork 4.25× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.425831 ± 0.00524858 (W 0.00200884) | 0.539493 ± 0.00300258 (W 0.0025306) | 0.515761 ± 0.001825 (W 0.00208344) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 0.375846 ± 0.00720139 (W 0.00210121) | 1.15932 ± 0.00526551 (W 0.0122803) | 2.45676 ± 0.00164265 (W 0.0022846) | 🔵 faer-fork 3.08× faster than `faer-upstream` | 🔵 faer-fork 6.54× faster than `lapack-mkl` |  | 0.396879 ± 0.00320277 (W 0.0050834) | 1.50812 ± 0.0110891 (W 0.0292183) | 2.45278 ± 0.000646534 (W 0.00193224) | 🔵 faer-fork 3.80× faster than `faer-upstream` | 🔵 faer-fork 6.18× faster than `lapack-mkl` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.803401 ± 0.00814352 (W 0.00210481) | 1.0648 ± 0.00146872 (W 0.00192712) | 0.955857 ± 0.00359504 (W 0.00205402) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 0.605425 ± 0.00179061 (W 0.00367933) | 1.82249 ± 0.0269327 (W 0.0220094) | 0.455292 ± 0.00184858 (W 0.00256633) | 🔵 faer-fork 3.01× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  | 0.612992 ± 0.00470863 (W 0.00306809) | 2.32771 ± 0.0271204 (W 0.0324749) | 0.324214 ± 0.00262509 (W 0.00316117) | 🔵 faer-fork 3.80× faster than `faer-upstream` | 🔴 faer-fork 1.89× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.78962 ± 0.0196602 (W 0.0152297) | 6.51951 ± 0.0651471 (W 0.0188277) | 5.66995 ± 0.0111145 (W 0.0115553) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  | 2.93541 ± 0.018505 (W 0.0341659) | 7.37367 ± 0.0813779 (W 0.022889) | 1.63456 ± 0.00401414 (W 0.00420021) | 🔵 faer-fork 2.51× faster than `faer-upstream` | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  | 2.44307 ± 0.0155092 (W 0.0167921) | 8.66054 ± 0.0668077 (W 0.0748425) | 1.62216 ± 0.00702087 (W 0.0026598) | 🔵 faer-fork 3.54× faster than `faer-upstream` | 🔴 faer-fork 1.51× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 30.6813 ± 0.118862 (W 0.0916006) | 37.6293 ± 0.229916 (W 0.0553094) | 39.1042 ± 0.00923051 (W 0.101742) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 12.0666 ± 0.058417 (W 0.0742346) | 27.1104 ± 0.375137 (W 0.35941) | 11.429 ± 0.0194114 (W 0.0287183) | 🔵 faer-fork 2.25× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 9.33986 ± 0.0691648 (W 0.0559809) | 27.8874 ± 0.135103 (W 0.190259) | 5.82975 ± 0.00562041 (W 0.0125269) | 🔵 faer-fork 2.99× faster than `faer-upstream` | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.48747 ± 0.00486395 (W 0.00282702) | 4.01165 ± 0.0674699 (W 0.0184544) | 2.39254 ± 0.00802049 (W 0.0150771) | 🔵 faer-fork 1.61× faster than `faer-upstream` | · |  | 1.92089 ± 0.0381389 (W 0.0360158) | 4.71422 ± 0.0768422 (W 0.0485387) | 1.39093 ± 0.00527193 (W 0.00279242) | 🔵 faer-fork 2.45× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 1.85354 ± 0.00457507 (W 0.0163675) | 5.08675 ± 0.147929 (W 0.101801) | 0.870337 ± 0.0021066 (W 0.00181717) | 🔵 faer-fork 2.74× faster than `faer-upstream` | 🔴 faer-fork 2.13× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 100.88 ± 0.227036 (W 0.291542) | 176.509 ± 0.451914 (W 0.39424) | 110.421 ± 0.0813376 (W 0.38698) | 🔵 faer-fork 1.75× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 41.0451 ± 0.327052 (W 0.151269) | 124.763 ± 0.83957 (W 0.294902) | 34.0116 ± 0.113198 (W 0.166857) | 🔵 faer-fork 3.04× faster than `faer-upstream` | 🔴 faer-fork 1.21× slower than `lapack-mkl` |  | 30.4759 ± 0.0763831 (W 0.125106) | 122.18 ± 0.381813 (W 0.811107) | 19.7629 ± 0.788093 (W 0.104394) | 🔵 faer-fork 4.01× faster than `faer-upstream` | 🔴 faer-fork 1.54× slower than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.7855 ± 0.259512 (W 0.153699) | 97.1823 ± 0.358964 (W 0.0720904) | 156.211 ± 0.51698 (W 0.482119) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 28.153 ± 0.0978633 (W 0.0583966) | 30.8301 ± 0.203089 (W 0.138729) | 39.2086 ± 0.0780266 (W 0.0683491) | 🔵 faer-fork 1.10× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 16.9799 ± 0.124274 (W 0.109295) | 21.9732 ± 0.237356 (W 1.23716) | 21.1994 ± 0.0656158 (W 0.0500609) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 2.58051 ± 0.0168441 (W 0.00734245) | 2.60873 ± 0.0140012 (W 0.00768551) | 3.58079 ± 0.0399272 (W 0.00915966) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.03286 ± 0.00886997 (W 0.0190594) | 1.34052 ± 0.0119926 (W 0.0226172) | 1.35993 ± 0.00232535 (W 0.00433187) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 0.779087 ± 0.0239628 (W 0.00402999) | 1.40808 ± 0.0146599 (W 0.0164187) | 0.761332 ± 0.00503902 (W 0.00267768) | 🔵 faer-fork 1.81× faster than `faer-upstream` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.070351 ± 9.02792e-05 (W 0.000409148) | 0.069038 ± 0.000114053 (W 0.000323932) | 0.05371 ± 0.0896556 (W 0.000118954) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.069902 ± 0.000391317 (W 0.000334316) | 0.182274 ± 0.012942 (W 0.0190506) | 0.05332 ± 0.090535 (W 0.00154832) | 🔵 faer-fork 2.61× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.070032 ± 0.000271738 (W 0.00045125) | 0.188071 ± 0.00597072 (W 0.00643973) | 0.053431 ± 0.0900337 (W 0.00113587) | 🔵 faer-fork 2.69× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n64/b1` | 0.317748 ± 0.00102364 (W 0.00243783) | 0.316699 ± 0.00129329 (W 0.00183386) | 0.339902 ± 0.00156322 (W 0.00159261) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.305344 ± 0.0130226 (W 0.011047) | 0.652025 ± 0.0124563 (W 0.0107995) | 0.305447 ± 0.00287849 (W 0.00247808) | 🔵 faer-fork 2.14× faster than `faer-upstream` | · | `!` between-start range over 5% | 0.309015 ± 0.00281824 (W 0.00624707) | 0.861033 ± 0.00823104 (W 0.0202992) | 0.284637 ± 0.000850255 (W 0.00191096) | 🔵 faer-fork 2.79× faster than `faer-upstream` | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  |
| `qr/n96/b1` | 0.779316 ± 0.00210905 (W 0.00289624) | 0.777238 ± 0.00167155 (W 0.00203056) | 0.999157 ± 0.00420297 (W 0.00113574) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 0.626352 ± 0.0484931 (W 0.00531683) | 1.32479 ± 0.0328926 (W 0.0158136) | 0.76876 ± 0.00121868 (W 0.00208785) | 🔵 faer-fork 2.12× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5% | 0.630538 ± 0.0450868 (W 0.0189806) | 1.75999 ± 0.0662939 (W 0.0401071) | 0.702494 ± 0.00316528 (W 0.00213613) | 🔵 faer-fork 2.79× faster than `faer-upstream` | · | `!` between-start range over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.56992 ± 0.00164791 (W 0.00234247) | 1.58909 ± 0.00465185 (W 0.00317713) | 1.9927 ± 0.00397051 (W 0.00360066) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 1.02816 ± 0.00792201 (W 0.00180758) | 1.95978 ± 0.0157577 (W 0.028204) | 1.04228 ± 0.00184711 (W 0.00177234) | 🔵 faer-fork 1.91× faster than `faer-upstream` | · |  | 0.994531 ± 0.0338996 (W 0.0180789) | 2.52109 ± 0.0101287 (W 0.0411645) | 0.782125 ± 0.00379527 (W 0.00408911) | 🔵 faer-fork 2.53× faster than `faer-upstream` | 🔴 faer-fork 1.27× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n256/b1` | 10.2139 ± 0.0556258 (W 0.0247483) | 10.3307 ± 0.0412165 (W 0.0203271) | 12.3606 ± 0.0311766 (W 0.0237204) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 4.59746 ± 0.00484387 (W 0.0360331) | 6.37678 ± 0.0228396 (W 0.0461113) | 4.81693 ± 0.0301533 (W 0.00863653) | 🔵 faer-fork 1.39× faster than `faer-upstream` | · |  | 3.48341 ± 0.013682 (W 0.0287485) | 7.04136 ± 0.0483523 (W 0.09295) | 3.82905 ± 0.00453521 (W 0.00667041) | 🔵 faer-fork 2.02× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 69.9231 ± 0.0497842 (W 0.0787941) | 70.1354 ± 0.154763 (W 0.387534) | 80.855 ± 0.117135 (W 0.118889) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 23.5186 ± 0.0595325 (W 0.113792) | 27.1363 ± 0.0465525 (W 0.0944328) | 28.6869 ± 0.136515 (W 0.0707225) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 16.0929 ± 0.0628208 (W 0.0632088) | 23.4848 ± 0.230563 (W 0.237165) | 16.0087 ± 0.0466548 (W 0.0259638) | 🔵 faer-fork 1.46× faster than `faer-upstream` | · |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.74191 ± 0.00962614 (W 0.015284) | 4.75957 ± 0.00988973 (W 0.0121037) | 5.11899 ± 0.00542438 (W 0.0147248) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 2.66042 ± 0.0742171 (W 0.0512671) | 3.02784 ± 0.0568506 (W 0.0163704) | 3.12109 ± 0.0623975 (W 0.0402134) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5% | 2.44699 ± 0.0108008 (W 0.0241381) | 3.25 ± 0.00468009 (W 0.0142935) | 2.31752 ± 0.00851449 (W 0.00368893) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `qr/4096x256/b1` | 249.878 ± 0.268703 (W 0.470158) | 255.873 ± 0.345588 (W 0.365293) | 238.21 ± 0.100641 (W 0.518526) | · | · |  | 84.3004 ± 6.12774 (W 0.245105) | 98.8517 ± 5.10739 (W 0.25765) | 80.3311 ± 0.495416 (W 0.357009) | 🔵 faer-fork 1.17× faster than `faer-upstream` (marginal: spread 0.77 of the difference) | · | `!` between-start range over 5% | 57.6989 ± 0.167341 (W 0.225881) | 82.0012 ± 0.123872 (W 0.330943) | 46.2078 ± 0.384052 (W 0.208264) | 🔵 faer-fork 1.42× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 106.994 ± 0.571291 (W 0.190115) | 107.35 ± 0.715694 (W 0.375252) | 176.234 ± 0.556345 (W 0.700728) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 33.4574 ± 0.265111 (W 0.566192) | 35.095 ± 0.177795 (W 0.0887541) | 45.4262 ± 0.0606488 (W 0.0372535) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` |  | 21.0356 ± 0.0701448 (W 0.100741) | 25.9236 ± 0.414648 (W 0.941886) | 26.6624 ± 0.599231 (W 0.101012) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 2.53197 ± 0.0014004 (W 0.0103429) | 2.64064 ± 0.00457387 (W 0.00392782) | 3.92117 ± 0.0454261 (W 0.00389887) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.970144 ± 0.0194707 (W 0.0183673) | 1.31961 ± 0.0292513 (W 0.0132804) | 1.65 ± 0.00561908 (W 0.00312938) | 🔵 faer-fork 1.36× faster than `faer-upstream` | 🔵 faer-fork 1.70× faster than `lapack-mkl` |  | 0.738774 ± 0.021807 (W 0.00784277) | 1.38161 ± 0.00348634 (W 0.0319526) | 1.02533 ± 0.000919401 (W 0.00117879) | 🔵 faer-fork 1.87× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.161594 ± 0.000207126 (W 0.00147726) | 0.161574 ± 0.000845359 (W 0.00131496) | 0.102891 ± 0.121696 (W 0.00159471) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.160662 ± 0.000222147 (W 0.00135316) | 0.161565 ± 0.000209214 (W 0.00116658) | 0.102591 ± 0.121877 (W 0.00146098) | · | · | `!` between-start range over 5%; `p` position effect over 5% | 0.161019 ± 0.0001875 (W 0.00125174) | 0.161664 ± 7.65789e-05 (W 0.0010503) | 0.103673 ± 0.121546 (W 0.00177772) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n64/b1` | 0.653595 ± 0.00348292 (W 0.0025001) | 0.651451 ± 0.00121777 (W 0.00174658) | 0.49422 ± 0.0020937 (W 0.00193822) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 0.650823 ± 0.00250926 (W 0.001922) | 0.651264 ± 0.00210602 (W 0.0020523) | 0.491508 ± 0.000527023 (W 0.00157361) | · | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 0.652914 ± 0.00180109 (W 0.00189448) | 0.649514 ± 0.00218135 (W 0.00219439) | 0.49068 ± 0.00303502 (W 0.00180459) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.50889 ± 0.00207887 (W 0.00188772) | 1.51221 ± 0.00338533 (W 0.00302961) | 1.37366 ± 0.00486648 (W 0.00201908) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 1.50828 ± 0.00364173 (W 0.00215542) | 1.5083 ± 0.00463986 (W 0.00217442) | 1.35507 ± 0.00161325 (W 0.00160796) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.50557 ± 0.00195024 (W 0.00229137) | 1.51009 ± 0.00343625 (W 0.00200819) | 1.35788 ± 0.00370359 (W 0.00173836) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.47948 ± 0.00285355 (W 0.00359604) | 3.47535 ± 0.00543958 (W 0.00348797) | 2.76307 ± 0.00601942 (W 0.00782431) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 3.04885 ± 0.0120191 (W 0.00618492) | 3.05262 ± 0.0126027 (W 0.00449507) | 2.03701 ± 0.0135657 (W 0.00550466) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  | 3.05586 ± 0.0287852 (W 0.00923522) | 3.05343 ± 0.0214309 (W 0.0188533) | 1.92396 ± 0.00303915 (W 0.00478898) | · | 🔴 faer-fork 1.59× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 19.3382 ± 0.0618693 (W 0.0466757) | 19.3092 ± 0.106017 (W 0.0456815) | 18.1466 ± 0.0941777 (W 0.0415447) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 17.1733 ± 0.170845 (W 0.112568) | 17.1055 ± 0.00911149 (W 0.0733696) | 11.0515 ± 0.0282549 (W 0.0182795) | · | 🔴 faer-fork 1.55× slower than `lapack-mkl` |  | 17.1851 ± 0.114847 (W 0.0414456) | 17.2172 ± 0.134041 (W 0.126283) | 9.64889 ± 0.00875342 (W 0.0198027) | · | 🔴 faer-fork 1.78× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 110.597 ± 0.650077 (W 0.389024) | 110.657 ± 0.266811 (W 0.140581) | 122.939 ± 0.540951 (W 0.139626) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 65.2352 ± 0.186307 (W 0.288368) | 65.1851 ± 0.0384443 (W 0.140147) | 55.9925 ± 0.108132 (W 0.0726337) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 61.6085 ± 0.0911155 (W 0.222253) | 61.4316 ± 0.221178 (W 0.370108) | 42.9584 ± 0.0740163 (W 0.060794) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 3.09416 ± 0.0186691 (W 0.00221925) | 3.09989 ± 0.0184577 (W 0.00202502) | 3.83802 ± 0.0163711 (W 0.00753817) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 2.65227 ± 0.021393 (W 0.0182297) | 3.05639 ± 0.0301477 (W 0.0307854) | 2.8274 ± 0.00587274 (W 0.00631479) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 2.64621 ± 0.275395 (W 0.0243663) | 3.35799 ± 0.0299249 (W 0.0458623) | 2.34228 ± 0.0132608 (W 0.00470398) | 🔵 faer-fork 1.27× faster than `faer-upstream` (marginal: spread 0.67 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/4096x256/b1` | 124.025 ± 1.44794 (W 0.0811194) | 124.739 ± 1.51935 (W 0.465836) | 145.02 ± 6.54275 (W 0.219266) | · | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5% | 66.8495 ± 0.0209458 (W 0.195322) | 75.0449 ± 0.162538 (W 0.138668) | 51.744 ± 0.204385 (W 0.392431) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 58.6722 ± 0.111021 (W 0.127521) | 72.7511 ± 0.15598 (W 0.36727) | 34.317 ± 0.430003 (W 0.220782) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.71× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 110.346 ± 0.0997236 (W 0.0650899) | 110.317 ± 0.0791008 (W 0.110722) | 204.499 ± 6.97393 (W 0.940947) | · | 🔵 faer-fork 1.85× faster than `lapack-mkl` | `!` between-start range over 5% | 55.1343 ± 0.049491 (W 0.132319) | 63.296 ± 0.0656218 (W 0.103348) | 88.1253 ± 2.95159 (W 0.157404) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` | `!` between-start range over 5% | 47.3374 ± 0.0907706 (W 0.376868) | 61.1631 ± 0.0805176 (W 0.163642) | 56.7079 ± 1.10027 (W 0.356995) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 2.95235 ± 0.0171127 (W 0.00735054) | 2.95213 ± 0.0165047 (W 0.010053) | 5.62437 ± 0.0832786 (W 0.0196811) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 2.52352 ± 0.0322308 (W 0.0385122) | 2.96902 ± 0.0333886 (W 0.0202743) | 3.74846 ± 0.0109646 (W 0.0135289) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  | 2.54699 ± 0.0141164 (W 0.0106253) | 3.30552 ± 0.00457667 (W 0.0222566) | 3.22821 ± 0.018781 (W 0.0237365) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.23682 ± 0.0148149 (W 0.00190316) | 0.235182 ± 0.0157769 (W 0.00165971) | 0.25265 ± 0.000414508 (W 0.00134569) | · | · | `!` between-start range over 5% | 0.234676 ± 0.00171815 (W 0.0016694) | 0.234821 ± 0.000493737 (W 0.00174245) | 0.261096 ± 0.000146138 (W 0.0013423) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.235361 ± 0.00100321 (W 0.00153492) | 0.235353 ± 0.000820082 (W 0.00202962) | 0.264012 ± 0.000976325 (W 0.00169397) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.22606 ± 0.00806823 (W 0.00167297) | 1.2242 ± 0.0070505 (W 0.00185351) | 1.34324 ± 0.0060285 (W 0.00220809) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 1.20039 ± 0.00253126 (W 0.00383108) | 1.20165 ± 0.00332759 (W 0.00357612) | 1.03202 ± 0.000323471 (W 0.00119592) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 1.20827 ± 0.00110003 (W 0.00317797) | 1.22196 ± 0.0257749 (W 0.00597867) | 0.992802 ± 0.00132589 (W 0.0012722) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.14236 ± 0.0066843 (W 0.00286172) | 3.13411 ± 0.00709625 (W 0.00774512) | 3.50753 ± 0.0564649 (W 0.00915868) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 2.99074 ± 0.00697027 (W 0.0296787) | 2.96091 ± 0.0153957 (W 0.0169254) | 2.52786 ± 0.00295262 (W 0.00349628) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  | 2.97386 ± 0.0117379 (W 0.0149708) | 3.07028 ± 0.00795618 (W 0.0223175) | 2.36849 ± 0.0312913 (W 0.00640712) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.7555 ± 0.0188659 (W 0.0150083) | 5.758 ± 0.0107434 (W 0.0126389) | 7.06023 ± 0.0135532 (W 0.0194369) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 4.37902 ± 0.00525922 (W 0.0255632) | 4.36031 ± 0.00589423 (W 0.0291965) | 4.17282 ± 0.0315089 (W 0.00872211) | · | · |  | 4.27362 ± 0.00366165 (W 0.0189434) | 4.51057 ± 0.0105967 (W 0.0251218) | 3.65071 ± 0.00825282 (W 0.00633745) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 34.3082 ± 0.18431 (W 0.036383) | 34.3008 ± 0.101882 (W 0.0524749) | 43.7692 ± 0.248181 (W 0.0441413) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 22.5799 ± 0.0286702 (W 0.144814) | 22.6267 ± 0.186545 (W 0.0689239) | 21.2829 ± 0.0891242 (W 0.052827) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 21.4521 ± 0.0625784 (W 0.0379346) | 22.0188 ± 0.102089 (W 0.0839034) | 17.1977 ± 0.108734 (W 0.0396941) | · | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 211.525 ± 0.64804 (W 0.641648) | 211.101 ± 0.703743 (W 0.547728) | 279.187 ± 0.860719 (W 0.773149) | · | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  | 94.9609 ± 0.382687 (W 0.564475) | 95.0699 ± 0.258034 (W 0.618895) | 114.458 ± 0.96562 (W 0.128545) | · | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 80.902 ± 0.471678 (W 0.550799) | 82.0215 ± 0.140172 (W 0.257647) | 84.191 ± 0.494471 (W 0.719594) | · | · |  |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 6.02538 ± 0.0159539 (W 0.00392247) | 6.02656 ± 0.044314 (W 0.0162213) | 8.78048 ± 0.0174418 (W 0.023963) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 4.10314 ± 0.0445009 (W 0.0911606) | 4.41093 ± 0.0212225 (W 0.0268501) | 5.53889 ± 0.0335773 (W 0.0330269) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 3.82411 ± 0.0170652 (W 0.0331629) | 4.63983 ± 0.063939 (W 0.0453889) | 4.47312 ± 0.0360105 (W 0.00998398) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 280.942 ± 0.131794 (W 1.02515) | 281.127 ± 0.395846 (W 0.647453) | 379.832 ± 0.118759 (W 0.576133) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 115.306 ± 0.170134 (W 0.234691) | 122.706 ± 0.105553 (W 0.0823375) | 139.906 ± 1.59234 (W 0.543149) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 88.799 ± 0.185226 (W 0.435113) | 105.342 ± 0.0397495 (W 0.178294) | 77.737 ± 3.07098 (W 0.415653) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔴 faer-fork 1.14× slower than `lapack-mkl` | `!` between-start range over 5% |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 269.246 ± 0.19311 (W 2.95764) | 269.768 ± 0.133602 (W 0.467373) | 544.272 ± 1.34202 (W 1.74169) | · | 🔵 faer-fork 2.02× faster than `lapack-mkl` |  | 104.202 ± 0.0307313 (W 0.289592) | 111.614 ± 0.0744641 (W 0.172157) | 191.149 ± 0.900242 (W 0.830674) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.83× faster than `lapack-mkl` |  | 77.0081 ± 0.0626999 (W 0.104372) | 94.3419 ± 0.330888 (W 2.7267) | 117.119 ± 2.78199 (W 0.300235) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔵 faer-fork 1.52× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1` | 5.90991 ± 0.0287227 (W 0.0114569) | 5.91793 ± 0.0371403 (W 0.0130692) | 12.1298 ± 0.186641 (W 0.0257727) | · | 🔵 faer-fork 2.05× faster than `lapack-mkl` |  | 3.99599 ± 0.0576595 (W 0.116028) | 4.28964 ± 0.00945559 (W 0.0113391) | 7.42209 ± 0.0906444 (W 0.0131377) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.86× faster than `lapack-mkl` |  | 3.77896 ± 0.00685481 (W 0.0166323) | 4.61462 ± 0.0254265 (W 0.0463437) | 6.17325 ± 0.0881239 (W 0.0264678) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 1.63× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141844 ± 0.000480429 (W 0.00169092) | 0.141974 ± 0.000564011 (W 0.0016864) | 0.15071 ± 0.000280822 (W 0.00136186) | · | 🔵 faer-fork 1.06× faster than `lapack-mkl` |  | 0.142049 ± 0.000392696 (W 0.00162424) | 0.142479 ± 0.00056803 (W 0.00149158) | 0.155483 ± 9.67075e-05 (W 0.00128891) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 0.141968 ± 0.000354277 (W 0.00158943) | 0.142147 ± 0.000470841 (W 0.00144823) | 0.156896 ± 0.000219779 (W 0.00139351) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.651922 ± 0.00280815 (W 0.00453279) | 0.64951 ± 0.00218897 (W 0.00145399) | 0.812901 ± 0.00348915 (W 0.00152431) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 0.640212 ± 0.00304396 (W 0.00286881) | 0.644416 ± 0.00619499 (W 0.00559108) | 0.566133 ± 0.0011332 (W 0.00154194) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 0.646899 ± 0.005382 (W 0.0042762) | 0.654287 ± 0.00372966 (W 0.00447685) | 0.540915 ± 0.00125517 (W 0.001663) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.62535 ± 0.0101254 (W 0.00261586) | 1.61958 ± 0.00212174 (W 0.00170196) | 2.03479 ± 0.00303856 (W 0.00868397) | · | 🔵 faer-fork 1.25× faster than `lapack-mkl` |  | 1.5597 ± 0.00496205 (W 0.0115609) | 1.54223 ± 0.00763602 (W 0.0149194) | 1.15719 ± 0.00234941 (W 0.00224374) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  | 1.54647 ± 0.00749457 (W 0.0122516) | 1.60558 ± 0.00920515 (W 0.0120646) | 1.04118 ± 0.000530773 (W 0.00224297) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.27731 ± 0.00716865 (W 0.00694485) | 3.27873 ± 0.0122595 (W 0.00606727) | 4.40942 ± 0.00563208 (W 0.00801158) | · | 🔵 faer-fork 1.35× faster than `lapack-mkl` |  | 2.98026 ± 0.0381165 (W 0.0103246) | 2.98618 ± 0.00542644 (W 0.0306207) | 2.05029 ± 0.00268589 (W 0.00394045) | · | 🔴 faer-fork 1.45× slower than `lapack-mkl` |  | 2.93593 ± 0.0188524 (W 0.0289136) | 3.0131 ± 0.0160645 (W 0.016763) | 1.70478 ± 0.206936 (W 0.0211361) | · | 🔴 faer-fork 1.72× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n256/b1` | 17.4766 ± 0.0329042 (W 0.0239696) | 17.4369 ± 0.0746015 (W 0.0284231) | 26.4762 ± 0.0300035 (W 0.0717216) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 11.4642 ± 0.0451125 (W 0.0417267) | 11.5046 ± 0.0442368 (W 0.23066) | 10.1754 ± 0.0152795 (W 0.00933835) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 10.8761 ± 0.0514383 (W 0.0335397) | 11.215 ± 0.0259837 (W 0.0546385) | 8.03793 ± 0.0181005 (W 0.0196217) | · | 🔴 faer-fork 1.35× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 105.843 ± 0.176682 (W 0.0999167) | 106.086 ± 0.216759 (W 0.447585) | 171.424 ± 0.370381 (W 0.1685) | · | 🔵 faer-fork 1.62× faster than `lapack-mkl` |  | 46.5539 ± 0.0581381 (W 0.109258) | 46.6716 ± 0.0914946 (W 0.103832) | 53.4529 ± 0.0693893 (W 0.605979) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 39.3027 ± 0.0915025 (W 0.272575) | 40.1067 ± 0.0842527 (W 0.178003) | 37.1313 ± 0.0693863 (W 0.0290273) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028033 ± 0.00019 (W 7.10788e-05) | 0.027922 ± 9.06661e-05 (W 5.9685e-05) | - | · | - | `*` one row has no measurement here | 0.027923 ± 2.66521e-05 (W 7.43519e-05) | 0.028283 ± 8.14453e-05 (W 9.34302e-05) | - | · | - | `*` one row has no measurement here | 0.027892 ± 5.56776e-05 (W 6.4384e-05) | 0.028404 ± 8.96158e-05 (W 0.000101524) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028132 ± 0.000137961 (W 9.95098e-05) | 0.028133 ± 7.40968e-05 (W 6.07808e-05) | - | · | - | `*` one row has no measurement here | 0.028072 ± 0.000167033 (W 4.25359e-05) | 0.028443 ± 0.000116234 (W 8.60302e-05) | - | · | - | `*` one row has no measurement here | 0.028002 ± 6.02771e-05 (W 7.56307e-05) | 0.028383 ± 3.60555e-05 (W 6.07231e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.158766 ± 0.000863522 (W 0.000204233) | 0.159226 ± 0.000580466 (W 0.000337603) | - | · | - | `*` one row has no measurement here | 0.065371 ± 9.01554e-05 (W 0.00214723) | 0.067445 ± 0.000469083 (W 0.00165363) | - | · | - | `*` one row has no measurement here | 0.042339 ± 0.000205468 (W 0.000613726) | 0.071835 ± 0.00109197 (W 0.00378618) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.159797 ± 0.000719513 (W 0.00175938) | 0.159991 ± 0.000895079 (W 0.00188056) | - | · | - | `*` one row has no measurement here | 0.065714 ± 0.000593549 (W 0.00118482) | 0.068087 ± 0.000832655 (W 0.00254783) | - | · | - | `*` one row has no measurement here | 0.043 ± 0.000466562 (W 0.000458656) | 0.073619 ± 0.00100432 (W 0.00246795) | - | 🔵 faer-fork 1.71× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.466989 ± 0.00417678 (W 0.000368446) | 0.468202 ± 0.0019183 (W 0.00212988) | - | · | - | `*` one row has no measurement here | 0.156554 ± 0.0860899 (W 0.00112454) | 0.155624 ± 0.00119915 (W 0.0020894) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.091853 ± 0.000364862 (W 0.000862194) | 0.162462 ± 0.000106508 (W 0.00334835) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.471358 ± 0.00302957 (W 0.000514928) | 0.472148 ± 0.000533894 (W 0.00199395) | - | · | - | `*` one row has no measurement here | 0.155679 ± 0.000292345 (W 0.0011398) | 0.155093 ± 0.000895928 (W 0.00146673) | - | · | - | `*` one row has no measurement here | 0.092384 ± 0.000499616 (W 0.00114858) | 0.163518 ± 0.000108924 (W 0.00268522) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.05158 ± 0.00744754 (W 0.00200601) | 1.04526 ± 0.00667794 (W 0.00346901) | - | · | - | `*` one row has no measurement here | 0.288267 ± 0.00138394 (W 0.00177187) | 0.289733 ± 0.00187454 (W 0.00175558) | - | · | - | `*` one row has no measurement here | 0.183904 ± 0.000902597 (W 0.000651878) | 0.269484 ± 0.00191882 (W 0.00200976) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.05153 ± 0.00193347 (W 0.00186374) | 1.05805 ± 0.00429812 (W 0.00363501) | - | · | - | `*` one row has no measurement here | 0.291045 ± 0.00178631 (W 0.00118311) | 0.290645 ± 0.000614652 (W 0.00128423) | - | · | - | `*` one row has no measurement here | 0.183752 ± 0.00063222 (W 0.00168376) | 0.271748 ± 0.00258083 (W 0.00262275) | - | 🔵 faer-fork 1.48× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.49978 ± 0.0034579 (W 0.0171111) | 7.5002 ± 0.00242428 (W 0.0448) | - | · | - | `*` one row has no measurement here | 1.94616 ± 0.00244809 (W 0.00837839) | 1.9402 ± 0.00550471 (W 0.0030848) | - | · | - | `*` one row has no measurement here | 1.00708 ± 0.00219817 (W 0.00466583) | 1.29219 ± 0.011867 (W 0.0122897) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.53697 ± 0.032441 (W 0.019981) | 7.5087 ± 0.028645 (W 0.0101423) | - | · | - | `*` one row has no measurement here | 1.95057 ± 0.00335165 (W 0.00736179) | 1.94313 ± 0.00542289 (W 0.00458065) | - | · | - | `*` one row has no measurement here | 1.0112 ± 0.0115856 (W 0.00376746) | 1.28885 ± 0.018668 (W 0.0646981) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.9261 ± 0.034479 (W 0.0361471) | 56.9399 ± 0.0507187 (W 0.12576) | - | · | - | `*` one row has no measurement here | 14.7808 ± 0.0724295 (W 0.0460792) | 14.6967 ± 0.0811286 (W 0.0189531) | - | · | - | `*` one row has no measurement here | 8.11984 ± 0.0238028 (W 0.081836) | 8.74152 ± 0.35946 (W 0.427878) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.9277 ± 0.0654976 (W 0.40385) | 56.9853 ± 0.0264486 (W 0.367393) | - | · | - | `*` one row has no measurement here | 14.7436 ± 0.0870516 (W 0.0263384) | 14.6324 ± 0.0442689 (W 0.0335464) | - | · | - | `*` one row has no measurement here | 8.14244 ± 0.0454957 (W 0.0626583) | 8.67061 ± 0.378614 (W 0.533614) | - | `?` not evidence vs `faer-upstream`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.19809 ± 0.00592755 (W 0.00513843) | 2.22558 ± 0.0158786 (W 0.00310906) | - | · | - | `*` one row has no measurement here | 0.619275 ± 0.007921 (W 0.00502564) | 0.585244 ± 0.0104336 (W 0.00114808) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.414735 ± 0.0140186 (W 0.010577) | 0.409466 ± 0.00362165 (W 0.0030771) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.20849 ± 0.00267914 (W 0.00814184) | 2.2441 ± 0.0265245 (W 0.0107074) | - | · | - | `*` one row has no measurement here | 0.62764 ± 0.0130649 (W 0.00507617) | 0.602537 ± 0.00965498 (W 0.00251895) | - | · | - | `*` one row has no measurement here | 0.414645 ± 0.00853506 (W 0.00609155) | 0.414625 ± 0.00576385 (W 0.00218596) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.289 ± 3.06028 (W 0.0730116) | 137.998 ± 0.167297 (W 0.115532) | - | · | - | `*` one row has no measurement here | 37.135 ± 0.054585 (W 0.161573) | 36.8978 ± 0.0502362 (W 0.0408276) | - | · | - | `*` one row has no measurement here | 21.6623 ± 0.226388 (W 3.59874) | 18.5485 ± 0.0876623 (W 3.70025) | - | `?` not evidence vs `faer-upstream`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 138.272 ± 2.65302 (W 0.414959) | 137.951 ± 0.0686333 (W 0.112019) | - | · | - | `*` one row has no measurement here | 37.1323 ± 0.150068 (W 0.146977) | 37.2543 ± 0.158919 (W 0.199989) | - | · | - | `*` one row has no measurement here | 21.9676 ± 0.607302 (W 0.341059) | 18.7284 ± 0.022746 (W 0.153362) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.011481 ± 5.13842e-05 (W 0.000180666) | 0.011151 ± 0.00011547 (W 6.74537e-05) | 0.017443 ± 1.0504e-05 (W 8.56347e-05) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.011532 ± 0.000188486 (W 9.33767e-05) | 0.011202 ± 3.61985e-05 (W 4.45556e-05) | 0.017313 ± 7.01926e-05 (W 5.44353e-05) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.011351 ± 0.000173782 (W 0.000112309) | 0.011302 ± 6.09945e-05 (W 5.57602e-05) | 0.017392 ± 6.48614e-05 (W 8.61348e-05) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.051246 ± 7.86405e-05 (W 0.000237386) | 0.051076 ± 0.000719155 (W 0.000171001) | 0.08591 ± 0.000411234 (W 0.000178357) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  | 0.051317 ± 0.000135044 (W 0.000214839) | 0.051435 ± 0.000741001 (W 0.00173052) | 0.085539 ± 0.00023988 (W 0.00251438) | · | 🔵 faer-fork 1.67× faster than `lapack-mkl` |  | 0.050996 ± 4.63717e-05 (W 0.000231535) | 0.050956 ± 5.97523e-05 (W 0.000185824) | 0.08559 ± 0.000171027 (W 0.000158367) | · | 🔵 faer-fork 1.68× faster than `lapack-mkl` |  |
| `lu/n96/b1` | 0.136256 ± 0.000273189 (W 0.000297009) | 0.136494 ± 0.000137884 (W 0.00145514) | 0.225941 ± 0.00111708 (W 0.00153388) | · | 🔵 faer-fork 1.66× faster than `lapack-mkl` |  | 0.136006 ± 0.000518923 (W 0.00163547) | 0.15041 ± 0.000629814 (W 0.00367008) | 0.223762 ± 0.00175231 (W 0.00219451) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  | 0.136235 ± 0.000680215 (W 0.00130386) | 0.162065 ± 0.000649143 (W 0.00504616) | 0.224571 ± 0.000446474 (W 0.00142121) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.295941 ± 0.0016078 (W 0.0025447) | 0.295907 ± 0.000967392 (W 0.00227533) | 0.45883 ± 0.00191662 (W 0.00185204) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.296336 ± 0.000723988 (W 0.00225909) | 0.312673 ± 0.00206784 (W 0.007231) | 0.459852 ± 0.00461481 (W 0.00192754) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  | 0.298349 ± 0.000339071 (W 0.00199188) | 0.337902 ± 0.00468037 (W 0.00440521) | 0.458979 ± 0.0001805 (W 0.00255796) | 🔵 faer-fork 1.13× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` |  |
| `lu/n256/b1` | 2.00418 ± 0.0076425 (W 0.00311233) | 2.00517 ± 0.00609524 (W 0.00520898) | 3.15945 ± 0.00542706 (W 0.00950884) | · | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  | 1.46056 ± 0.0140664 (W 0.0111091) | 1.48059 ± 0.0102024 (W 0.0188234) | 0.97696 ± 0.00286262 (W 0.00217502) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  | 1.41491 ± 0.00863842 (W 0.0233815) | 1.49296 ± 6.80575 (W 0.0314464) | 0.679753 ± 0.00666127 (W 0.00549415) | · | 🔴 faer-fork 2.08× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1` | 13.8526 ± 0.00133283 (W 0.0461192) | 13.8677 ± 0.00948701 (W 0.0335289) | 19.7903 ± 0.0282026 (W 0.0394111) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 6.56272 ± 0.0297816 (W 0.0490113) | 6.59917 ± 0.01585 (W 0.0199247) | 5.81274 ± 0.0276221 (W 0.0220752) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 5.43905 ± 0.0274703 (W 0.0323302) | 5.5493 ± 0.0089106 (W 0.0368051) | 3.45366 ± 0.00996 (W 0.0109201) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.872256 ± 0.00696861 (W 0.00202955) | 0.875903 ± 0.00148089 (W 0.000805961) | 1.06703 ± 0.00988478 (W 0.00280117) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.714022 ± 0.0010989 (W 0.0112748) | 0.711697 ± 0.000802631 (W 0.0151817) | 1.05883 ± 0.0093736 (W 0.00246021) | · | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  | 0.696078 ± 0.0040895 (W 0.0144743) | 0.693363 ± 0.00429047 (W 0.00799385) | 1.07906 ± 0.0239025 (W 0.00272305) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  |
| `lu/4096x256/b1` | 41.6459 ± 0.0302758 (W 0.0402893) | 41.593 ± 0.235803 (W 0.0467458) | 49.7436 ± 0.103221 (W 0.141195) | · | 🔵 faer-fork 1.19× faster than `lapack-mkl` |  | 17.3752 ± 0.0325506 (W 0.0553724) | 17.3687 ± 0.033308 (W 0.0624245) | 49.4759 ± 0.0364419 (W 0.0840611) | · | 🔵 faer-fork 2.85× faster than `lapack-mkl` |  | 13.3805 ± 0.083912 (W 0.056888) | 13.5747 ± 0.0187086 (W 0.0326941) | 49.6121 ± 0.125488 (W 0.0900411) | · | 🔵 faer-fork 3.71× faster than `lapack-mkl` |  |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 42.0379 ± 0.0653703 (W 0.0656678) | 42.0445 ± 0.0294812 (W 0.052035) | 73.101 ± 0.108061 (W 0.124808) | · | 🔵 faer-fork 1.74× faster than `lapack-mkl` |  | 13.887 ± 0.12679 (W 0.0458576) | 13.9454 ± 0.073311 (W 0.0722048) | 20.503 ± 0.0294799 (W 0.0156365) | · | 🔵 faer-fork 1.48× faster than `lapack-mkl` |  | 8.2626 ± 0.0113415 (W 0.0754833) | 8.3094 ± 0.0186896 (W 0.0287728) | 11.2918 ± 0.0155562 (W 0.0353997) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  |
| `lu/64x1024/b1` | 0.891582 ± 0.00148527 (W 0.00493088) | 0.894632 ± 0.00189217 (W 0.00410538) | 2.12898 ± 0.00522516 (W 0.00778121) | · | 🔵 faer-fork 2.39× faster than `lapack-mkl` |  | 0.323365 ± 0.00363955 (W 0.00528007) | 0.320848 ± 0.00218922 (W 0.0026213) | 0.589292 ± 0.00259432 (W 0.00379616) | · | 🔵 faer-fork 1.82× faster than `lapack-mkl` |  | 0.238685 ± 0.00298772 (W 0.00324167) | 0.239827 ± 0.000513969 (W 0.00484544) | 0.412892 ± 0.00133347 (W 0.00266121) | · | 🔵 faer-fork 1.73× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.015769 ± 7.99396e-05 (W 8.82043e-05) | 0.01587 ± 6.16468e-05 (W 0.000110952) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015749 ± 1.09697e-05 (W 9.29312e-05) | 0.01585 ± 0.0001395 (W 0.000110685) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015829 ± 1.21244e-05 (W 0.000120786) | 0.015839 ± 5.0797e-05 (W 0.000124893) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.090217 ± 0.000495371 (W 0.000170019) | 0.09045 ± 0.000708968 (W 0.000268376) | - | · | - | `*` one row has no measurement here | 0.090209 ± 0.000250324 (W 0.000346726) | 0.090508 ± 0.000551967 (W 0.000335821) | - | · | - | `*` one row has no measurement here | 0.09019 ± 0.000219973 (W 0.0016015) | 0.089799 ± 0.000311125 (W 0.00157751) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.265032 ± 0.000875181 (W 0.00177875) | 0.265124 ± 0.00064707 (W 0.00173816) | - | · | - | `*` one row has no measurement here | 0.264141 ± 0.00033473 (W 0.00197517) | 0.263821 ± 0.000485376 (W 0.00189928) | - | · | - | `*` one row has no measurement here | 0.264478 ± 0.00150441 (W 0.00155869) | 0.263416 ± 0.000193795 (W 0.00149601) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.75228 ± 0.00338891 (W 0.00572824) | 0.747125 ± 0.00466446 (W 0.00740386) | - | · | - | `*` one row has no measurement here | 0.746551 ± 0.000768136 (W 0.0059731) | 0.746521 ± 0.00317571 (W 0.00633158) | - | · | - | `*` one row has no measurement here | 0.748625 ± 0.00728027 (W 0.00961923) | 0.745877 ± 0.00326337 (W 0.00642337) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 5.78253 ± 0.0272567 (W 0.00953525) | 5.81381 ± 0.025212 (W 0.0137601) | - | · | - | `*` one row has no measurement here | 5.7458 ± 0.00247275 (W 0.0241347) | 5.75226 ± 0.00539835 (W 0.0154958) | - | · | - | `*` one row has no measurement here | 5.75139 ± 0.0231863 (W 0.0224481) | 5.73417 ± 0.0217912 (W 0.0135459) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 40.1626 ± 0.251057 (W 0.0489542) | 40.2222 ± 0.205129 (W 0.0290683) | - | · | - | `*` one row has no measurement here | 26.2268 ± 0.104304 (W 0.0551975) | 26.2769 ± 0.146739 (W 0.162145) | - | · | - | `*` one row has no measurement here | 24.5538 ± 0.0678433 (W 0.094092) | 24.528 ± 0.0924394 (W 0.0995936) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.6667 ± 0.006904 (W 0.0040679) | 1.66457 ± 0.00308564 (W 0.00220885) | - | · | - | `*` one row has no measurement here | 1.66176 ± 0.00736189 (W 0.00193355) | 1.65997 ± 0.011408 (W 0.0012605) | - | · | - | `*` one row has no measurement here | 1.66497 ± 0.00577793 (W 0.00332316) | 1.66362 ± 0.00445225 (W 0.00379408) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 143.455 ± 0.249399 (W 0.675007) | 143.879 ± 0.495958 (W 0.816242) | - | · | - | `*` one row has no measurement here | 52.3333 ± 1.74704 (W 1.04645) | 52.9318 ± 0.0290633 (W 0.498746) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 28.9452 ± 0.087249 (W 0.247594) | 28.9378 ± 0.105802 (W 0.246956) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 228.757 ± 7.32148 (W 0.343549) | 229.316 ± 6.47348 (W 0.837901) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 92.0472 ± 0.846367 (W 0.734797) | 92.36 ± 0.705504 (W 2.60175) | - | · | - | `*` one row has no measurement here | 65.497 ± 1.68953 (W 0.548041) | 66.2854 ± 1.80109 (W 0.594624) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 2.3084 ± 0.00759286 (W 0.00881504) | 2.30063 ± 0.0180183 (W 0.0104414) | - | · | - | `*` one row has no measurement here | 2.31746 ± 0.00565665 (W 0.0101867) | 2.31598 ± 0.0106283 (W 0.00531346) | - | · | - | `*` one row has no measurement here | 2.28735 ± 0.01828 (W 0.00729623) | 2.28416 ± 0.033332 (W 0.00574644) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.005249 ± 1.70392e-05 (W 3.08269e-05) | 0.00517 ± 9.57096e-05 (W 3.29287e-05) | 0.008105 ± 0.000217945 (W 2.18243e-05) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00521 ± 5.7735e-06 (W 2.40042e-05) | 0.00522 ± 5.50757e-05 (W 2.53417e-05) | 0.008135 ± 0.000186747 (W 9.18325e-05) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.00529 ± 8.13654e-05 (W 6.20097e-05) | 0.00528 ± 1.52753e-05 (W 5.93296e-05) | 0.007995 ± 1e-05 (W 8.228e-05) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.029866 ± 8.68927e-05 (W 0.00118429) | 0.029906 ± 0.000219789 (W 0.000992363) | 0.043391 ± 0.00046622 (W 0.000127256) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 0.030177 ± 0.000130615 (W 0.00011327) | 0.030147 ± 0.00023567 (W 7.7758e-05) | 0.043802 ± 0.000190788 (W 0.000108518) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  | 0.029736 ± 0.000162583 (W 3.80789e-05) | 0.029815 ± 0.000225923 (W 3.8695e-05) | 0.043151 ± 0.000422162 (W 0.00132103) | · | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  |
| `cholesky/n96/b1` | 0.083315 ± 0.00351225 (W 0.00013997) | 0.083938 ± 0.000439601 (W 0.000103975) | 0.126285 ± 0.00118586 (W 0.000306383) | · | 🔵 faer-fork 1.52× faster than `lapack-mkl` | `!` between-start range over 5% | 0.102984 ± 0.000875803 (W 0.00172043) | 0.101989 ± 0.00478578 (W 0.00155526) | 0.125383 ± 0.000433547 (W 0.00150933) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5% | 0.111018 ± 0.000307339 (W 0.00394085) | 0.111569 ± 0.0263416 (W 0.967783) | 0.124672 ± 0.00116212 (W 0.00029963) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.175897 ± 0.000362166 (W 0.00150604) | 0.175076 ± 0.005024 (W 0.00164428) | 0.41044 ± 0.000963527 (W 0.00302364) | · | 🔵 faer-fork 2.33× faster than `lapack-mkl` | `!` between-start range over 5% | 0.176171 ± 0.00129625 (W 0.00216427) | 0.192391 ± 0.00163937 (W 0.00296756) | 0.408556 ± 0.00264128 (W 0.002542) | 🔵 faer-fork 1.09× faster than `faer-upstream` | 🔵 faer-fork 2.32× faster than `lapack-mkl` |  | 0.185388 ± 0.00151534 (W 0.00272763) | 0.200915 ± 0.000573121 (W 0.00254361) | 0.412669 ± 0.00248378 (W 0.0033267) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 2.23× faster than `lapack-mkl` |  |
| `cholesky/n256/b1` | 1.13326 ± 0.00196596 (W 0.00182782) | 1.13021 ± 0.00120616 (W 0.00148688) | 1.5976 ± 0.00491149 (W 0.00392273) | · | 🔵 faer-fork 1.41× faster than `lapack-mkl` |  | 0.762129 ± 0.00862216 (W 0.014688) | 0.779031 ± 0.00667628 (W 0.0138441) | 0.600165 ± 0.00717356 (W 0.00817928) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  | 0.737792 ± 0.00450595 (W 0.0143344) | 0.795743 ± 0.00648897 (W 0.0168928) | 0.465853 ± 0.000965615 (W 0.00609638) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔴 faer-fork 1.58× slower than `lapack-mkl` |  |
| `cholesky/n512/b1` | 7.60397 ± 0.0391465 (W 0.02081) | 7.58933 ± 0.0146192 (W 0.0250789) | 12.079 ± 0.0296626 (W 0.0317967) | · | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 3.01712 ± 0.00524877 (W 0.0192943) | 3.05799 ± 0.0115761 (W 0.0160588) | 3.22649 ± 0.00779594 (W 0.0115923) | · | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 2.47051 ± 0.0147868 (W 0.0168263) | 2.51654 ± 0.0138992 (W 0.0273198) | 1.85127 ± 0.00778467 (W 0.0142724) | · | 🔴 faer-fork 1.33× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001182 ± 3.21455e-05 (W 1.41527e-05) | 0.001203 ± 1.18462e-05 (W 2.04255e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001182 ± 1e-05 (W 1.3274e-05) | 0.001182 ± 6.08276e-06 (W 1.65288e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001192 ± 2.70247e-05 (W 2.02287e-05) | 0.001202 ± 3.46458e-05 (W 2.00075e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002826 ± 2.02567e-05 (W 1.66823e-05) | 0.002805 ± 4.95681e-05 (W 1.28919e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002976 ± 0.000102715 (W 1.33529e-05) | 0.002805 ± 0.000110726 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002966 ± 0.000122748 (W 1.35019e-05) | 0.002826 ± 1.53948e-05 (W 2.18472e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00535 ± 0.000205161 (W 2.58844e-05) | 0.00503 ± 0.000182237 (W 1.93468e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.005129 ± 0.000345789 (W 2.94958e-05) | 0.00518 ± 0.000386394 (W 1.2973e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004799 ± 0.000246002 (W 1.20499e-05) | 0.004759 ± 0.000259808 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007193 ± 0.000558499 (W 1.7672e-05) | 0.007174 ± 0.000609866 (W 2.33495e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007454 ± 0.00083496 (W 2.96648e-05) | 0.007444 ± 0.000695017 (W 1.67332e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007153 ± 4.04145e-05 (W 2.04939e-05) | 0.007194 ± 4.2194e-05 (W 1.55016e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.025227 ± 0.00184039 (W 0.000131777) | 0.025208 ± 0.00156047 (W 0.000137369) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.020738 ± 0.00120226 (W 6.75737e-05) | 0.020328 ± 5.85947e-05 (W 4.12311e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.020659 ± 0.00148659 (W 3.20936e-05) | 0.020629 ± 0.0016582 (W 4.31775e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n512/b1` | 0.083317 ± 0.00401147 (W 0.00120569) | 0.083236 ± 0.00369843 (W 0.00123832) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.071694 ± 0.00359728 (W 0.00406866) | 0.071414 ± 0.00163078 (W 0.000894202) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.076153 ± 0.00603849 (W 0.00399681) | 0.076984 ± 0.00327489 (W 0.00244519) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.012423 ± 6.50641e-05 (W 7.10296e-05) | 0.012293 ± 1.73205e-05 (W 5.05895e-05) | 0.017282 ± 8.19776e-05 (W 5.96758e-05) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012394 ± 0.000127071 (W 5.33029e-05) | 0.012252 ± 4.64866e-05 (W 6.50169e-05) | 0.017222 ± 0.000119304 (W 7.32277e-05) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) | 0.012604 ± 7.02163e-05 (W 4.67258e-05) | 0.012484 ± 7.53459e-05 (W 0.000109084) | 0.017302 ± 0.000105532 (W 6.81924e-05) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.053179 ± 0.000282739 (W 0.000128258) | 0.052969 ± 0.000180666 (W 0.000116256) | 0.083255 ± 2.94618e-05 (W 0.000190329) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.053079 ± 0.000268627 (W 0.000156356) | 0.053199 ± 0.000571992 (W 8.7178e-05) | 0.082924 ± 0.000294379 (W 0.000158418) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 0.05321 ± 8.1304e-05 (W 0.00166367) | 0.05303 ± 0.000192382 (W 0.000262736) | 0.083135 ± 0.000191251 (W 0.000241173) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  |
| `solve/n96/b1` | 0.140304 ± 0.00053624 (W 0.00142968) | 0.139711 ± 0.000404694 (W 0.000190794) | 0.219418 ± 0.000898957 (W 0.00209486) | · | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  | 0.139172 ± 0.000936189 (W 0.00147941) | 0.15409 ± 0.00298258 (W 0.00222278) | 0.21846 ± 0.000459224 (W 0.00150868) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 0.13994 ± 0.000436216 (W 0.0010893) | 0.166993 ± 0.00355012 (W 0.00375912) | 0.218813 ± 0.000470754 (W 0.00174216) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.293301 ± 0.000864875 (W 0.00227261) | 0.292244 ± 0.0009002 (W 0.00274975) | 0.447549 ± 0.00119528 (W 0.0035243) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.292385 ± 0.00105142 (W 0.00258395) | 0.301444 ± 0.00510307 (W 0.00699402) | 0.445991 ± 0.000904244 (W 0.00222464) | · | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  | 0.293557 ± 0.00149903 (W 0.00195545) | 0.327273 ± 0.00246791 (W 0.0072976) | 0.449401 ± 0.000834369 (W 0.00249294) | 🔵 faer-fork 1.11× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |
| `solve/n256/b1` | 1.93791 ± 0.00986847 (W 0.00262208) | 1.94556 ± 0.0110196 (W 0.00192927) | 2.67312 ± 0.00965306 (W 0.0080541) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 1.32152 ± 0.00311314 (W 0.0179647) | 1.33767 ± 0.0161149 (W 0.0227141) | 0.86415 ± 0.00298139 (W 0.00307239) | · | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 1.26931 ± 0.00644454 (W 0.0210624) | 1.32327 ± 0.0121649 (W 0.0156228) | 0.650809 ± 0.00346822 (W 0.00442347) | · | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  |
| `solve/n512/b1` | 13.8726 ± 0.0263012 (W 0.0398899) | 13.8453 ± 0.0118436 (W 0.0330728) | 18.0529 ± 0.0318277 (W 0.0326137) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  | 6.41073 ± 0.00919421 (W 0.0261357) | 6.41991 ± 0.0216236 (W 0.03874) | 5.36282 ± 0.0113011 (W 0.0166735) | · | 🔴 faer-fork 1.20× slower than `lapack-mkl` |  | 5.28288 ± 0.0263785 (W 0.0379944) | 5.35046 ± 0.00836962 (W 0.03306) | 3.2944 ± 0.0184943 (W 0.0150422) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.033502 ± 0.000265709 (W 0.000263898) | 0.034494 ± 0.000201636 (W 0.000291514) | 0.026078 ± 5.00033e-05 (W 5.93296e-05) | · | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 0.033612 ± 0.000106604 (W 0.000836359) | 0.099067 ± 0.00173698 (W 0.00304925) | 0.026059 ± 5.80259e-05 (W 5.14607e-05) | 🔵 faer-fork 2.95× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 0.033473 ± 0.000627019 (W 0.000145424) | 0.129693 ± 0.0024243 (W 0.00758588) | 0.026089 ± 0.000246334 (W 8.09321e-05) | 🔵 faer-fork 3.87× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |
| `qr_factor/n64/b1` | 0.161223 ± 0.000314797 (W 0.000390739) | 0.16482 ± 0.000802284 (W 0.00140544) | 0.756703 ± 0.00192264 (W 0.00138467) | · | 🔵 faer-fork 4.69× faster than `lapack-mkl` |  | 0.156877 ± 0.00950861 (W 0.00245492) | 0.513355 ± 0.00218767 (W 0.00948049) | 0.757303 ± 0.00171357 (W 0.00181304) | 🔵 faer-fork 3.27× faster than `faer-upstream` | 🔵 faer-fork 4.83× faster than `lapack-mkl` | `!` between-start range over 5% | 0.168233 ± 0.0150277 (W 0.0039268) | 0.680746 ± 0.0118376 (W 0.0155161) | 0.757279 ± 0.000978943 (W 0.00167182) | 🔵 faer-fork 4.05× faster than `faer-upstream` | 🔵 faer-fork 4.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.390786 ± 0.00131268 (W 0.00182489) | 0.397308 ± 0.00356177 (W 0.00217623) | 2.44167 ± 0.000711053 (W 0.00249854) | · | 🔵 faer-fork 6.25× faster than `lapack-mkl` |  | 0.333621 ± 0.00363031 (W 0.00976655) | 1.01271 ± 0.00899732 (W 0.015656) | 2.44905 ± 0.00346184 (W 0.00477606) | 🔵 faer-fork 3.04× faster than `faer-upstream` | 🔵 faer-fork 7.34× faster than `lapack-mkl` |  | 0.354715 ± 0.00365148 (W 0.00643359) | 1.33832 ± 0.0401933 (W 0.0449308) | 2.44459 ± 0.00440638 (W 0.00387018) | 🔵 faer-fork 3.77× faster than `faer-upstream` | 🔵 faer-fork 6.89× faster than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.739217 ± 0.000802517 (W 0.00152967) | 0.750817 ± 0.00353113 (W 0.00242373) | 0.911888 ± 0.00295237 (W 0.00336572) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.550831 ± 0.000706807 (W 0.00471282) | 1.44302 ± 0.00767294 (W 0.0162903) | 0.435956 ± 0.0020265 (W 0.00149694) | 🔵 faer-fork 2.62× faster than `faer-upstream` | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.557794 ± 0.00429769 (W 0.0037108) | 1.91454 ± 0.0335168 (W 0.0216611) | 0.307834 ± 0.000561803 (W 0.00190314) | 🔵 faer-fork 3.43× faster than `faer-upstream` | 🔴 faer-fork 1.81× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 4.45503 ± 0.0126827 (W 0.00702755) | 4.49484 ± 0.00873528 (W 0.00307849) | 5.49618 ± 0.0378872 (W 0.00958726) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.75666 ± 0.0245649 (W 0.0336053) | 4.35573 ± 0.0173265 (W 0.0276585) | 1.57655 ± 0.000455847 (W 0.00294653) | 🔵 faer-fork 1.58× faster than `faer-upstream` | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  | 2.28038 ± 0.0142315 (W 0.0176405) | 5.38874 ± 0.0488295 (W 0.0629784) | 1.58657 ± 0.00253328 (W 0.00341387) | 🔵 faer-fork 2.36× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 28.9716 ± 0.04437 (W 0.0351329) | 29.0825 ± 0.023873 (W 0.0474082) | 37.9624 ± 0.0458315 (W 0.0460876) | · | 🔵 faer-fork 1.31× faster than `lapack-mkl` |  | 11.3184 ± 0.0324213 (W 0.0371981) | 14.9578 ± 0.0435403 (W 0.0926145) | 11.0172 ± 0.00354522 (W 0.0179527) | 🔵 faer-fork 1.32× faster than `faer-upstream` | · |  | 8.77394 ± 0.0282997 (W 0.0681147) | 14.8723 ± 0.0623451 (W 0.109946) | 5.62693 ± 0.00535107 (W 0.00740395) | 🔵 faer-fork 1.70× faster than `faer-upstream` | 🔴 faer-fork 1.56× slower than `lapack-mkl` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.22377 ± 0.0282836 (W 0.0054072) | 2.20529 ± 0.0317895 (W 0.00204609) | 2.23926 ± 0.0112581 (W 0.00375338) | · | · |  | 1.7356 ± 0.0116236 (W 0.0446906) | 2.17542 ± 0.0142397 (W 0.0181517) | 1.34957 ± 0.00136133 (W 0.00222518) | 🔵 faer-fork 1.25× faster than `faer-upstream` | 🔴 faer-fork 1.29× slower than `lapack-mkl` |  | 1.71653 ± 0.0123631 (W 0.0258569) | 2.47848 ± 0.0128039 (W 0.0252875) | 0.852123 ± 0.00412084 (W 0.00226772) | 🔵 faer-fork 1.44× faster than `faer-upstream` | 🔴 faer-fork 2.01× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 89.0375 ± 0.127088 (W 0.0838609) | 88.9902 ± 0.140168 (W 0.395108) | 103.363 ± 0.0700721 (W 0.266307) | · | 🔵 faer-fork 1.16× faster than `lapack-mkl` |  | 35.9556 ± 0.0249108 (W 0.105633) | 44.1292 ± 0.121087 (W 0.0846743) | 31.7102 ± 0.41825 (W 0.201355) | 🔵 faer-fork 1.23× faster than `faer-upstream` | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 27.5204 ± 0.0785709 (W 0.0936804) | 41.6866 ± 8.43167 (W 0.573037) | 17.6171 ± 0.0344793 (W 0.0927629) | · | 🔴 faer-fork 1.56× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.1137 ± 0.736933 (W 0.36073) | 95.5102 ± 0.329955 (W 0.123012) | 150.5 ± 5.02774 (W 0.250123) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` | `!` between-start range over 5% | 25.8593 ± 0.154423 (W 0.0812534) | 27.1661 ± 0.202807 (W 0.0390958) | 36.2839 ± 0.0785138 (W 0.0346296) | · | 🔵 faer-fork 1.40× faster than `lapack-mkl` |  | 14.1898 ± 0.186088 (W 0.0522828) | 18.7663 ± 0.300982 (W 1.0509) | 18.7473 ± 0.0281531 (W 0.0254571) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 2.22529 ± 0.012629 (W 0.00588495) | 2.22476 ± 0.0145324 (W 0.00376987) | 16.881 ± 0.025744 (W 0.0221913) | · | 🔵 faer-fork 7.59× faster than `lapack-mkl` |  | 0.710267 ± 0.00703965 (W 0.025287) | 0.980543 ± 0.0126148 (W 0.0092392) | 1.28335 ± 0.00174758 (W 0.0069506) | 🔵 faer-fork 1.38× faster than `faer-upstream` | 🔵 faer-fork 1.81× faster than `lapack-mkl` |  | 0.463477 ± 0.00462143 (W 0.00496828) | 0.994059 ± 0.0193211 (W 0.0224051) | 0.709776 ± 0.00210288 (W 0.00229939) | 🔵 faer-fork 2.14× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.068237 ± 8.18189e-05 (W 0.00134544) | 0.069138 ± 0.000473716 (W 0.000296229) | 0.048472 ± 0.000108002 (W 7.98073e-05) | · | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  | 0.068839 ± 0.000400038 (W 0.00159212) | 0.147755 ± 0.00342904 (W 0.00831173) | 0.04817 ± 0.000110907 (W 0.00011566) | 🔵 faer-fork 2.15× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.067957 ± 0.000293655 (W 0.00054734) | 0.18823 ± 0.00449965 (W 0.0120396) | 0.04825 ± 5.04017e-05 (W 9.93479e-05) | 🔵 faer-fork 2.77× faster than `faer-upstream` | 🔴 faer-fork 1.41× slower than `lapack-mkl` |  |
| `qr/n64/b1` | 0.311506 ± 0.00101831 (W 0.00151802) | 0.314596 ± 0.00101286 (W 0.00202208) | 0.319541 ± 0.00222657 (W 0.00200292) | · | · |  | 0.297459 ± 0.00190365 (W 0.00433915) | 0.652185 ± 0.0102553 (W 0.0100664) | 0.287791 ± 0.000766099 (W 0.00153281) | 🔵 faer-fork 2.19× faster than `faer-upstream` | · |  | 0.304818 ± 0.00290921 (W 0.00764832) | 0.88461 ± 0.0098249 (W 0.0213422) | 0.263875 ± 0.000797542 (W 0.0019642) | 🔵 faer-fork 2.90× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  |
| `qr/n96/b1` | 0.764227 ± 0.003204 (W 0.00198671) | 0.770005 ± 0.000411133 (W 0.00119395) | 0.933495 ± 0.000950791 (W 0.00153362) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 0.609024 ± 0.0501522 (W 0.00566408) | 1.33344 ± 0.0396156 (W 0.0139203) | 0.734707 ± 0.00154234 (W 0.00235519) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% | 0.614483 ± 0.091458 (W 0.0109301) | 1.7105 ± 0.0390093 (W 0.0155948) | 0.673954 ± 0.00346872 (W 0.00283339) | 🔵 faer-fork 2.78× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.54295 ± 0.00206591 (W 0.00242625) | 1.55549 ± 0.00612448 (W 0.00255072) | 1.9747 ± 0.00495523 (W 0.0041779) | · | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 1.00168 ± 0.00320309 (W 0.00312706) | 1.937 ± 0.00562329 (W 0.0169855) | 1.06756 ± 0.000554943 (W 0.00558274) | 🔵 faer-fork 1.93× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` |  | 0.953554 ± 0.00900675 (W 0.0133569) | 2.45461 ± 0.00974899 (W 0.0381472) | 0.804218 ± 0.00623423 (W 0.00761942) | 🔵 faer-fork 2.57× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 10.0763 ± 0.0182172 (W 0.0235439) | 10.1654 ± 0.0222857 (W 0.0216684) | 12.3471 ± 0.00789505 (W 0.026476) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 4.46097 ± 0.0279874 (W 0.0427812) | 6.11616 ± 0.0653565 (W 0.0337517) | 5.01921 ± 0.015296 (W 0.00863836) | 🔵 faer-fork 1.37× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  | 3.32468 ± 0.00976164 (W 0.0248035) | 6.77615 ± 0.0552255 (W 0.0491628) | 4.07518 ± 0.0475851 (W 0.00982747) | 🔵 faer-fork 2.04× faster than `faer-upstream` | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 69.0895 ± 0.0263533 (W 0.0805203) | 69.1259 ± 0.0603029 (W 0.0652999) | 79.7902 ± 0.188674 (W 0.0825464) | · | 🔵 faer-fork 1.15× faster than `lapack-mkl` |  | 22.5872 ± 0.0526507 (W 0.0784779) | 26.0681 ± 0.0886995 (W 0.0554095) | 29.1475 ± 0.0593188 (W 0.037259) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.29× faster than `lapack-mkl` |  | 15.1573 ± 0.0208862 (W 0.031645) | 22.2597 ± 0.0526688 (W 0.156652) | 17.0435 ± 0.0644545 (W 0.0403938) | 🔵 faer-fork 1.47× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.61016 ± 0.0162719 (W 0.00842819) | 4.63272 ± 0.0119212 (W 0.0135909) | 4.83011 ± 0.0572407 (W 0.00844841) | · | · |  | 2.52891 ± 0.0621948 (W 0.0192465) | 2.91917 ± 0.0225301 (W 0.0170831) | 3.04843 ± 0.000926952 (W 0.0300602) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` |  | 2.32223 ± 0.00447117 (W 0.0171286) | 3.14041 ± 0.00418836 (W 0.0346884) | 2.27892 ± 0.0109202 (W 0.00415639) | 🔵 faer-fork 1.35× faster than `faer-upstream` | · |  |
| `qr/4096x256/b1` | 243.475 ± 0.139975 (W 0.456282) | 244.031 ± 0.229248 (W 0.46928) | 215.298 ± 0.296569 (W 0.343785) | · | 🔴 faer-fork 1.13× slower than `lapack-mkl` |  | 78.8426 ± 5.57541 (W 0.196867) | 86.7103 ± 5.44599 (W 0.0775673) | 74.4229 ± 0.285294 (W 0.380852) | · | · | `!` between-start range over 5% | 52.4178 ± 0.0782417 (W 0.374351) | 69.7756 ± 0.67189 (W 0.346919) | 42.2055 ± 0.0853398 (W 0.178478) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  |

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 103.398 ± 0.392661 (W 0.40374) | 103.381 ± 0.759089 (W 0.20514) | 189.405 ± 4.93746 (W 0.701672) | · | 🔵 faer-fork 1.83× faster than `lapack-mkl` |  | 29.2411 ± 0.315646 (W 0.110329) | 30.5191 ± 0.176443 (W 0.0779916) | 56.1428 ± 2.81593 (W 0.0724493) | · | 🔵 faer-fork 1.92× faster than `lapack-mkl` | `!` between-start range over 5% | 16.4088 ± 0.105749 (W 0.0589971) | 20.796 ± 0.284122 (W 0.466355) | 36.7621 ± 0.145334 (W 0.0740205) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 2.24× faster than `lapack-mkl` |  |
| `qr/64x1024/b1` | 2.41331 ± 0.00960137 (W 0.00582775) | 2.42401 ± 0.00223413 (W 0.00921869) | 3.98786 ± 0.166203 (W 0.0187201) | · | 🔵 faer-fork 1.65× faster than `lapack-mkl` | `!` between-start range over 5% | 0.887716 ± 0.0122953 (W 0.0111912) | 1.14871 ± 0.0069929 (W 0.0140129) | 1.87447 ± 0.248984 (W 0.0116376) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.641649 ± 0.000812776 (W 0.00339139) | 1.21593 ± 0.0098854 (W 0.0271841) | 1.05805 ± 0.00366074 (W 0.0049202) | 🔵 faer-fork 1.90× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.158465 ± 0.000551919 (W 0.0011517) | 0.159226 ± 0.000959446 (W 0.00015626) | 0.100687 ± 0.000303447 (W 8.99683e-05) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  | 0.15861 ± 0.000416514 (W 0.00146518) | 0.159221 ± 0.000380316 (W 0.00123565) | 0.10075 ± 0.00037781 (W 0.00160231) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  | 0.158497 ± 6.52482e-05 (W 0.00166546) | 0.159597 ± 9.49438e-05 (W 0.00089361) | 0.101199 ± 0.000248572 (W 0.000122597) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |
| `svd_values/n64/b1` | 0.625693 ± 0.000575798 (W 0.00201545) | 0.628012 ± 0.00174225 (W 0.00192799) | 0.482108 ± 0.00169258 (W 0.00223025) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.62504 ± 0.00285661 (W 0.00174287) | 0.625131 ± 0.00173998 (W 0.00197088) | 0.481208 ± 0.000623255 (W 0.00196805) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 0.625724 ± 0.000760909 (W 0.00199551) | 0.628294 ± 0.00339381 (W 0.00268645) | 0.481848 ± 0.00108592 (W 0.001765) | · | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  |
| `svd_values/n96/b1` | 1.48388 ± 0.00333667 (W 0.00277396) | 1.48494 ± 0.00353058 (W 0.00193573) | 1.3397 ± 0.00459279 (W 0.00240547) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 1.47843 ± 0.00315612 (W 0.0024262) | 1.47949 ± 0.00335302 (W 0.0030285) | 1.338 ± 0.00100749 (W 0.00127667) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  | 1.48294 ± 0.00543892 (W 0.0021104) | 1.48273 ± 0.00682212 (W 0.00156189) | 1.34283 ± 0.00783593 (W 0.00171404) | · | 🔴 faer-fork 1.10× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 3.46109 ± 0.00530487 (W 0.00726466) | 3.46158 ± 0.00236171 (W 0.00826895) | 2.70762 ± 0.00782908 (W 0.00308896) | · | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  | 3.01895 ± 0.0302256 (W 0.00431975) | 3.01548 ± 0.00819549 (W 0.0136094) | 2.0229 ± 0.000614736 (W 0.00385493) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 3.05687 ± 0.00652952 (W 0.0152865) | 3.05242 ± 0.042312 (W 0.0133224) | 1.91065 ± 0.10618 (W 0.0061726) | · | 🔴 faer-fork 1.60× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n256/b1` | 19.0459 ± 0.0827122 (W 0.0453201) | 19.0515 ± 0.0799005 (W 0.0571973) | 17.9833 ± 0.0799218 (W 0.0338956) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 16.8403 ± 0.0663439 (W 0.100923) | 16.8396 ± 0.0747831 (W 0.119903) | 11.0864 ± 0.0379677 (W 0.0372328) | · | 🔴 faer-fork 1.52× slower than `lapack-mkl` |  | 16.8616 ± 0.158395 (W 0.142292) | 17.0058 ± 0.0934811 (W 0.0369525) | 9.62421 ± 0.102635 (W 0.0169385) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 109.496 ± 0.255296 (W 0.147431) | 109.618 ± 0.335862 (W 0.0775362) | 150.337 ± 0.788259 (W 0.202751) | · | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 64.4928 ± 0.160422 (W 0.235802) | 64.3374 ± 0.257202 (W 0.337286) | 55.7468 ± 0.159863 (W 0.0833842) | · | 🔴 faer-fork 1.16× slower than `lapack-mkl` |  | 60.7782 ± 0.0888997 (W 0.303603) | 60.8754 ± 0.136666 (W 0.232767) | 42.7442 ± 0.21505 (W 0.0617135) | · | 🔴 faer-fork 1.42× slower than `lapack-mkl` |  |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.97992 ± 0.0158783 (W 0.00965549) | 2.98136 ± 0.0238143 (W 0.00609218) | 3.6509 ± 0.0198647 (W 0.0041902) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 2.55083 ± 0.0191398 (W 0.0573612) | 2.9765 ± 0.0146371 (W 0.0195889) | 2.78784 ± 0.00932466 (W 0.00386234) | 🔵 faer-fork 1.17× faster than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  | 2.55749 ± 0.00878187 (W 0.0139667) | 3.31355 ± 0.015545 (W 0.0319684) | 2.30997 ± 0.0193557 (W 0.00278906) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1` | 110.429 ± 0.185151 (W 0.0891994) | 110.365 ± 0.136058 (W 0.086525) | 138.832 ± 0.274578 (W 0.548191) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 54.9712 ± 0.0847805 (W 0.115531) | 63.226 ± 0.0826006 (W 0.0922971) | 49.5477 ± 0.658166 (W 0.329669) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 47.1923 ± 0.0785784 (W 0.194418) | 61.1009 ± 0.0988199 (W 0.0567576) | 32.7305 ± 0.508723 (W 0.144845) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` |  |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 122.342 ± 0.0795985 (W 0.0968654) | 122.584 ± 0.172192 (W 0.375812) | 191.862 ± 3.00381 (W 0.473649) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 66.9167 ± 0.100922 (W 0.174581) | 75.1592 ± 0.150735 (W 0.126546) | 83.0318 ± 2.17308 (W 0.118605) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 58.3874 ± 0.219269 (W 0.391214) | 72.4748 ± 0.335013 (W 0.559326) | 54.8663 ± 0.473094 (W 0.0917477) | 🔵 faer-fork 1.24× faster than `faer-upstream` | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |
| `svd_values/64x1024/b1` | 3.10239 ± 0.0184214 (W 0.0100284) | 3.08025 ± 0.0189383 (W 0.00216607) | 5.34327 ± 0.0529894 (W 0.0103871) | · | 🔵 faer-fork 1.72× faster than `lapack-mkl` |  | 2.67768 ± 0.0479643 (W 0.0327099) | 3.05995 ± 0.0108168 (W 0.0252702) | 3.70923 ± 0.0147763 (W 0.0127895) | 🔵 faer-fork 1.14× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 2.63895 ± 0.00304115 (W 0.0200614) | 3.39231 ± 0.0346909 (W 0.0251074) | 3.2216 ± 0.037408 (W 0.0126614) | 🔵 faer-fork 1.29× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.232592 ± 0.0156522 (W 0.0013298) | 0.232988 ± 0.014934 (W 0.00197339) | 0.248974 ± 0.000552896 (W 0.00158103) | · | · | `!` between-start range over 5% | 0.232119 ± 0.00141218 (W 0.00228936) | 0.234002 ± 0.00183453 (W 0.00245591) | 0.256813 ± 0.000583298 (W 0.00148414) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.231752 ± 0.000436019 (W 0.00226348) | 0.232853 ± 0.000599367 (W 0.00177867) | 0.259218 ± 0.000548286 (W 0.00162312) | · | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1` | 1.25952 ± 0.00341331 (W 0.00271819) | 1.25775 ± 0.00345411 (W 0.0017706) | 1.31715 ± 0.0018114 (W 0.0033622) | · | · |  | 1.23175 ± 0.00190116 (W 0.00210863) | 1.23584 ± 0.00658041 (W 0.00766651) | 1.00844 ± 0.00168113 (W 0.0011906) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  | 1.24101 ± 0.00375129 (W 0.00451888) | 1.24957 ± 0.00580389 (W 0.0048814) | 0.974556 ± 0.00103195 (W 0.0018358) | · | 🔴 faer-fork 1.27× slower than `lapack-mkl` |  |
| `svd_thin/n96/b1` | 3.10387 ± 0.00718397 (W 0.00890776) | 3.09371 ± 0.00857754 (W 0.00419634) | 3.42235 ± 0.00973314 (W 0.00368109) | · | 🔵 faer-fork 1.10× faster than `lapack-mkl` |  | 2.91989 ± 0.0129258 (W 0.0210661) | 2.92061 ± 0.010445 (W 0.0197238) | 2.50548 ± 0.00227485 (W 0.00399718) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 2.92456 ± 0.026388 (W 0.0152224) | 3.04076 ± 0.0181922 (W 0.0160604) | 2.33307 ± 0.00211918 (W 0.00397719) | · | 🔴 faer-fork 1.25× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.72324 ± 0.0182063 (W 0.0130738) | 5.72495 ± 0.0154803 (W 0.0102114) | 6.96312 ± 0.00621451 (W 0.00918749) | · | 🔵 faer-fork 1.22× faster than `lapack-mkl` |  | 4.35379 ± 0.0191954 (W 0.0228776) | 4.33865 ± 0.00264476 (W 0.0252702) | 4.12262 ± 0.00715713 (W 0.00897021) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 4.24724 ± 0.0217879 (W 0.0254751) | 4.48653 ± 0.0152941 (W 0.0265696) | 3.60157 ± 0.14431 (W 0.00773805) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n256/b1` | 34.016 ± 0.183089 (W 0.0520747) | 34.0437 ± 0.176675 (W 0.0978018) | 43.121 ± 0.196064 (W 0.0505479) | · | 🔵 faer-fork 1.27× faster than `lapack-mkl` |  | 22.3408 ± 0.0493569 (W 0.101326) | 22.3657 ± 0.0442296 (W 0.0820124) | 21.0642 ± 0.0292959 (W 0.0253924) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  | 21.1843 ± 0.0351617 (W 0.0616796) | 21.7962 ± 0.0662575 (W 0.0756806) | 17.1242 ± 0.159671 (W 0.0113936) | · | 🔴 faer-fork 1.24× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 209.339 ± 0.708408 (W 0.729049) | 209.786 ± 0.909628 (W 0.369797) | 305.743 ± 1.90973 (W 0.411321) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 94.1557 ± 0.162253 (W 0.163663) | 94.0972 ± 0.262442 (W 0.15387) | 113.249 ± 2.82997 (W 1.1557) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 79.9198 ± 0.176645 (W 0.448537) | 81.2565 ± 0.413397 (W 0.376497) | 83.6227 ± 2.93508 (W 0.16165) | · | · | `!` between-start range over 5% |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.91702 ± 0.0173345 (W 0.00423982) | 5.92996 ± 0.0166821 (W 0.0157466) | 8.44221 ± 0.0565342 (W 0.0274323) | · | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  | 3.95469 ± 0.040836 (W 0.0883992) | 4.26053 ± 0.024739 (W 0.0272713) | 5.41239 ± 0.0143594 (W 0.0136539) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  | 3.74929 ± 0.0037094 (W 0.0218635) | 4.53977 ± 0.0291509 (W 0.0403888) | 4.41247 ± 0.00550624 (W 0.0096763) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1` | 269.097 ± 0.200936 (W 0.403141) | 268.973 ± 0.237569 (W 0.334466) | 370.235 ± 0.351339 (W 0.54944) | · | 🔵 faer-fork 1.38× faster than `lapack-mkl` |  | 103.281 ± 0.208012 (W 0.278286) | 110.75 ± 0.0532631 (W 0.339249) | 129.994 ± 0.807899 (W 0.358871) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` |  | 76.4966 ± 0.239502 (W 0.257486) | 93.6384 ± 0.310178 (W 0.585119) | 74.0256 ± 0.436487 (W 0.319937) | 🔵 faer-fork 1.22× faster than `faer-upstream` | · |  |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 281.758 ± 0.261614 (W 0.427245) | 282.044 ± 0.294213 (W 0.468612) | 539.479 ± 4.14299 (W 1.63893) | · | 🔵 faer-fork 1.91× faster than `lapack-mkl` |  | 116.124 ± 0.226904 (W 0.144237) | 123.672 ± 0.297251 (W 0.124294) | 185.695 ± 4.23323 (W 0.813373) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` |  | 89.3747 ± 0.212012 (W 0.146225) | 106.42 ± 0.229071 (W 1.78564) | 109.206 ± 3.80858 (W 0.265073) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 6.02899 ± 0.0219158 (W 0.0147178) | 6.04195 ± 0.0225922 (W 0.0152275) | 11.818 ± 0.111475 (W 0.0278106) | · | 🔵 faer-fork 1.96× faster than `lapack-mkl` |  | 4.13345 ± 0.0343754 (W 0.0826321) | 4.43526 ± 0.0144752 (W 0.0228046) | 7.34977 ± 0.026634 (W 0.0154984) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.78× faster than `lapack-mkl` |  | 3.90449 ± 0.026564 (W 0.0139087) | 4.67528 ± 0.0178102 (W 0.0341785) | 6.16795 ± 0.0583885 (W 0.0108434) | 🔵 faer-fork 1.20× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141733 ± 0.00124562 (W 0.00136498) | 0.142285 ± 0.000979306 (W 0.00122397) | 0.148676 ± 0.000204007 (W 0.00103123) | · | · |  | 0.142197 ± 0.000613198 (W 0.00175308) | 0.142508 ± 0.000496236 (W 0.000571105) | 0.15361 ± 0.000232244 (W 0.00152667) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 0.142098 ± 0.000584775 (W 0.00177545) | 0.142367 ± 0.00104344 (W 0.00186851) | 0.155141 ± 0.000231141 (W 0.0017942) | · | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `eigh/n64/b1` | 0.6508 ± 0.00508702 (W 0.00191086) | 0.649261 ± 0.00106766 (W 0.00264716) | 0.802001 ± 0.00226227 (W 0.00185467) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` |  | 0.647933 ± 0.0031472 (W 0.00527684) | 0.642195 ± 0.00852107 (W 0.00366308) | 0.55611 ± 0.000977261 (W 0.00212885) | · | 🔴 faer-fork 1.17× slower than `lapack-mkl` |  | 0.644468 ± 0.00216351 (W 0.00396218) | 0.646002 ± 0.00112638 (W 0.00519697) | 0.529934 ± 0.000956228 (W 0.00140398) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `eigh/n96/b1` | 1.61777 ± 0.00420441 (W 0.00285173) | 1.61761 ± 0.00574919 (W 0.00577589) | 2.01098 ± 0.00495556 (W 0.00180605) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  | 1.54588 ± 0.00767733 (W 0.0118027) | 1.55584 ± 0.0100867 (W 0.0177604) | 1.13873 ± 0.00100203 (W 0.00220181) | · | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 1.54092 ± 0.0221785 (W 0.0203662) | 1.5975 ± 0.00448436 (W 0.0124501) | 1.02794 ± 0.00307756 (W 0.00199665) | · | 🔴 faer-fork 1.50× slower than `lapack-mkl` |  |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.26711 ± 0.0135811 (W 0.0015871) | 3.2746 ± 0.00172777 (W 0.00790157) | 4.36275 ± 0.00732682 (W 0.00943965) | · | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  | 2.99547 ± 0.0144774 (W 0.0183243) | 2.96608 ± 0.0287626 (W 0.0192251) | 2.00745 ± 0.003482 (W 0.00618556) | · | 🔴 faer-fork 1.49× slower than `lapack-mkl` |  | 2.96789 ± 0.032003 (W 0.0434764) | 3.01748 ± 0.00355524 (W 0.0160102) | 1.65615 ± 0.0595298 (W 0.00661499) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1` | 17.3789 ± 0.0501119 (W 0.0126273) | 17.3325 ± 0.0222521 (W 0.0246555) | 26.327 ± 0.0381201 (W 0.0486976) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` |  | 11.3798 ± 0.0371962 (W 0.0497517) | 11.3953 ± 0.0407075 (W 0.0653328) | 10.0233 ± 0.0121021 (W 0.0136423) | · | 🔴 faer-fork 1.14× slower than `lapack-mkl` |  | 10.85 ± 0.0609751 (W 0.0465728) | 11.1004 ± 0.0242383 (W 0.0388003) | 7.8841 ± 0.013822 (W 0.0183012) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  |
| `eigh/n512/b1` | 105.582 ± 0.279247 (W 0.180997) | 105.714 ± 0.0599551 (W 0.158617) | 170.271 ± 0.187685 (W 0.191049) | · | 🔵 faer-fork 1.61× faster than `lapack-mkl` |  | 46.206 ± 0.122679 (W 0.140725) | 46.2303 ± 0.0615601 (W 0.0913624) | 52.8214 ± 0.126001 (W 0.140011) | · | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 38.8957 ± 0.0336059 (W 0.0891555) | 39.9376 ± 0.0682725 (W 0.142432) | 36.587 ± 0.0452532 (W 0.0332094) | · | 🔴 faer-fork 1.06× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.027942 ± 0.000232616 (W 8.54242e-05) | 0.027893 ± 0.000128376 (W 7.49667e-05) | - | · | - | `*` one row has no measurement here | 0.027972 ± 2.64575e-05 (W 8.81431e-05) | 0.028183 ± 9.90168e-05 (W 0.00013585) | - | · | - | `*` one row has no measurement here | 0.027942 ± 5.55908e-05 (W 0.00012089) | 0.028173 ± 2.12211e-05 (W 0.000183563) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.028083 ± 0.000157344 (W 7.19875e-05) | 0.028013 ± 0.00455216 (W 8.59069e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.028163 ± 0.00010843 (W 8.92749e-05) | 0.028123 ± 0.00010065 (W 8.4025e-05) | - | · | - | `*` one row has no measurement here | 0.027922 ± 6.34114e-05 (W 6.66731e-05) | 0.028223 ± 6.65833e-05 (W 0.000123835) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.157533 ± 0.000761472 (W 0.0017278) | 0.157393 ± 0.000376865 (W 0.00120613) | - | · | - | `*` one row has no measurement here | 0.076414 ± 0.000672538 (W 0.00299562) | 0.067146 ± 0.000812829 (W 0.00186353) | - | 🔴 faer-fork 1.14× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.051395 ± 0.000654012 (W 0.00140614) | 0.071483 ± 0.00188514 (W 0.00159873) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.158007 ± 0.000230443 (W 0.00124683) | 0.157576 ± 0.000747604 (W 0.000292849) | - | · | - | `*` one row has no measurement here | 0.075932 ± 0.00393371 (W 0.00146014) | 0.066254 ± 0.000982708 (W 0.00161454) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.050936 ± 0.000363988 (W 0.00334698) | 0.072224 ± 0.000186122 (W 0.00131431) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.462039 ± 0.00194962 (W 0.00136669) | 0.461589 ± 0.00279215 (W 0.00129794) | - | · | - | `*` one row has no measurement here | 0.160802 ± 0.00288261 (W 0.00330411) | 0.153779 ± 0.000143042 (W 0.00104321) | - | · | - | `*` one row has no measurement here | 0.106891 ± 0.000862338 (W 0.00369858) | 0.160558 ± 0.00142915 (W 0.00193043) | - | 🔵 faer-fork 1.50× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.465405 ± 0.00172098 (W 0.000904227) | 0.463402 ± 0.000743251 (W 0.0023643) | - | · | - | `*` one row has no measurement here | 0.164731 ± 0.00319249 (W 0.00438984) | 0.15443 ± 0.00146569 (W 0.0023029) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here | 0.183736 ± 0.04749 (W 0.00606319) | 0.160602 ± 0.00090436 (W 0.00237688) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.03422 ± 0.00190633 (W 0.00117076) | 1.03646 ± 0.00181332 (W 0.00142382) | - | · | - | `*` one row has no measurement here | 0.296886 ± 0.00114132 (W 0.00251344) | 0.287465 ± 0.000294164 (W 0.000871734) | - | · | - | `*` one row has no measurement here | 0.194945 ± 0.00511272 (W 0.000918019) | 0.276487 ± 0.000743739 (W 0.00210855) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.03821 ± 0.00309306 (W 0.00115037) | 1.04161 ± 0.00279861 (W 0.000710994) | - | · | - | `*` one row has no measurement here | 0.299581 ± 0.00194099 (W 0.00201523) | 0.291023 ± 0.00137383 (W 0.00248812) | - | · | - | `*` one row has no measurement here | 0.192961 ± 0.00243932 (W 0.00490793) | 0.277437 ± 0.000904487 (W 0.00401097) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.41723 ± 0.0160581 (W 0.0312287) | 7.39061 ± 0.00919271 (W 0.0147019) | - | · | - | `*` one row has no measurement here | 1.93056 ± 0.00689475 (W 0.00846683) | 1.9268 ± 0.00537872 (W 0.00410599) | - | · | - | `*` one row has no measurement here | 1.01927 ± 0.00371174 (W 0.00473034) | 1.28352 ± 0.00501678 (W 0.0610531) | - | 🔵 faer-fork 1.26× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.41326 ± 0.0064249 (W 0.016241) | 7.41147 ± 0.0043573 (W 0.0170889) | - | · | - | `*` one row has no measurement here | 1.94658 ± 0.00458243 (W 0.00819091) | 1.92857 ± 0.00287638 (W 0.0021405) | - | · | - | `*` one row has no measurement here | 1.01461 ± 0.00368144 (W 0.00318155) | 1.28597 ± 0.00282074 (W 0.0599668) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.7933 ± 0.0582571 (W 0.0711576) | 56.8078 ± 0.0470031 (W 0.135306) | - | · | - | `*` one row has no measurement here | 14.7949 ± 0.0448459 (W 0.0216482) | 14.7445 ± 0.0316252 (W 0.0351791) | - | · | - | `*` one row has no measurement here | 8.23548 ± 0.0207932 (W 0.0232306) | 8.96112 ± 0.617739 (W 0.590264) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.7574 ± 0.0642675 (W 0.215508) | 56.7278 ± 0.0421372 (W 0.0752135) | - | · | - | `*` one row has no measurement here | 14.7825 ± 0.00803186 (W 0.0363064) | 14.7382 ± 0.0304921 (W 0.031983) | - | · | - | `*` one row has no measurement here | 8.21225 ± 0.0129634 (W 0.0422137) | 8.40139 ± 0.332142 (W 0.530079) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.23809 ± 0.0334272 (W 0.0089883) | 2.23718 ± 0.0208699 (W 0.00367329) | - | · | - | `*` one row has no measurement here | 0.647337 ± 0.013602 (W 0.00973681) | 0.642768 ± 0.00754979 (W 0.00399227) | - | · | - | `*` one row has no measurement here | 0.412481 ± 0.0100908 (W 0.00263035) | 0.446784 ± 0.00251295 (W 0.00708812) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.26859 ± 0.0150707 (W 0.00189613) | 2.26832 ± 0.0143161 (W 0.00348966) | - | · | - | `*` one row has no measurement here | 0.649604 ± 0.00155401 (W 0.00984795) | 0.653643 ± 0.0111023 (W 0.00242996) | - | · | - | `*` one row has no measurement here | 0.412471 ± 0.00447853 (W 0.00883057) | 0.464176 ± 0.00428215 (W 0.00378274) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 139.153 ± 0.806764 (W 0.149248) | 138.953 ± 0.109106 (W 0.341886) | - | · | - | `*` one row has no measurement here | 39.4653 ± 0.105035 (W 0.161965) | 39.8522 ± 0.317121 (W 0.111062) | - | · | - | `*` one row has no measurement here | 22.8136 ± 0.251314 (W 0.756925) | 24.9869 ± 3.39284 (W 3.76524) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 139.147 ± 0.582023 (W 0.107748) | 139.19 ± 0.0948159 (W 0.331759) | - | · | - | `*` one row has no measurement here | 39.384 ± 0.030517 (W 0.0631593) | 39.7684 ± 0.101365 (W 0.0773616) | - | · | - | `*` one row has no measurement here | 22.3751 ± 0.379962 (W 0.424561) | 21.4887 ± 0.123496 (W 3.67607) | - | · | - | `*` one row has no measurement here |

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
- harness commit: `4899a0ba93ac37a4549b7100cbf214c552bfd6a7`
- toolkit commit: `95caeefa9ae7c8461ccdf75d3b65455d4ed799b0`
- measured binary SHA-256: `cb28b8103eca9d14565dc5cc5f1a1f9d1b3f7609b96f17c4c81c8581f4fbd476`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --threads 1,4,8 --dtypes f64,c64 --reps 5 --aa 3 --prime-ms 250 --label pub2-50c2b98-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels/20261020T011108Z-pub2-50c2b98-mkl/`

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
