# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-11-13T19:49:45.041330Z`
- colmat (fork, measured) commit: `325e482b6532624d06236ad6991a41c57b0c23d1`, colmat version `0.28.0`, features `std, rayon`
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
Each process retains 5 chronological calls; 6 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.20%, worst 63070.32% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 171 of 2904 engine cells exceed 5% and carry `!`; median within-process relative SD 0.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0023495 ± 2.04841e-05 (W 2.46889e-05) | 0.002224 ± 2.53015e-05 (W 2.49238e-05) | 🔴 faer-fork 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0024245 ± 3.71147e-05 (W 3.68765e-05) | 0.002214 ± 1.6171e-05 (W 2.80997e-05) | 🔴 faer-fork 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0024195 ± 1.01127e-05 (W 1.42019e-05) | 0.002209 ± 2.06559e-05 (W 2.80119e-05) | 🔴 faer-fork 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017057 ± 9.77577e-05 (W 4.63962e-05) | 0.0167865 ± 5.92137e-05 (W 2.66689e-05) | · | dispatch-dominated (row under 20 us) | 0.0115115 ± 2.50426 (W 0.000373465) | 0.0168365 ± 5.83121e-05 (W 3.19239e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 1.50428 ± 2.44415 (W 0.000376873) | 0.016756 ± 7.11067e-05 (W 3.39747e-05) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/96x96x96/b1` | 0.056816 ± 0.000163544 (W 6.44231e-05) | 0.056375 ± 0.000164271 (W 0.000111387) | · |  | 0.023419 ± 1.53588 (W 0.00078165) | 0.0561345 ± 0.000198627 (W 6.53051e-05) | · | `!` between-start range over 5% | 0.0204785 ± 1.33452 (W 0.000142716) | 0.056169 ± 0.000201373 (W 8.54921e-05) | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133524 ± 0.000906684 (W 0.000768853) | 0.162538 ± 0.000549066 (W 0.00147859) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.04552 ± 0.00034443 (W 0.000299019) | 0.050569 ± 0.000287773 (W 0.000388306) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 0.032676 ± 3.07989 (W 0.000943876) | 0.029996 ± 3.61833 (W 0.000691073) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.452065 ± 0.00266697 (W 0.0021919) | 0.538299 ± 0.00277736 (W 0.00222398) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.119668 ± 0.000720815 (W 0.00140495) | 0.149403 ± 0.000825669 (W 0.00173387) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 0.0862305 ± 1.18579 (W 0.00154234) | 0.084422 ± 0.000679083 (W 0.00125854) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.06768 ± 0.0051409 (W 0.00218218) | 1.26431 ± 0.00429194 (W 0.00308541) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 0.290656 ± 0.000835195 (W 0.0016473) | 0.341816 ± 0.0010564 (W 0.00238556) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 0.164311 ± 0.00065662 (W 0.00126324) | 0.182304 ± 0.00074891 (W 0.00157443) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 3.60297 ± 0.0127287 (W 0.00482876) | 4.22771 ± 0.00809665 (W 0.00487213) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 0.913743 ± 0.0033327 (W 0.00466483) | 1.09777 ± 0.00340721 (W 0.00595798) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.479284 ± 0.00164093 (W 0.00262481) | 0.556118 ± 0.00228244 (W 0.00277038) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 8.59143 ± 0.0261621 (W 0.00761514) | 10.0103 ± 0.0341152 (W 0.0156131) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 2.20215 ± 0.00466708 (W 0.00734306) | 2.57821 ± 0.00646408 (W 0.00556027) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 1.14323 ± 0.00598776 (W 0.00299836) | 1.31963 ± 0.0051511 (W 0.00223955) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 29.3544 ± 0.144679 (W 0.0291052) | 33.6846 ± 0.159877 (W 0.0335556) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 7.51015 ± 0.0165089 (W 0.0147158) | 8.69894 ± 0.0186069 (W 0.0162436) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  | 3.90635 ± 0.0142513 (W 0.00825143) | 4.56061 ± 0.0354192 (W 0.030577) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.26968 ± 0.00279976 (W 0.00589726) | 1.63801 ± 0.0214915 (W 0.00555161) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  | 0.427606 ± 0.00213526 (W 0.00398783) | 0.508458 ± 0.00308653 (W 0.0048365) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.423454 ± 0.00245571 (W 0.0026805) | 0.283357 ± 0.00135712 (W 0.00339628) | 🔴 faer-fork 1.49× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.07412 ± 0.00428777 (W 0.00948645) | 1.45749 ± 0.00326735 (W 0.00940777) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  | 0.308751 ± 0.00235047 (W 0.00272055) | 0.476348 ± 0.00181784 (W 0.0111111) | 🔵 faer-fork 1.54× faster than `lapack-openblas` |  | 0.186202 ± 0.000577945 (W 0.00175058) | 0.313093 ± 0.00134155 (W 0.00168625) | 🔵 faer-fork 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.08654 ± 0.00744585 (W 0.00287473) | 1.36284 ± 0.00435343 (W 0.00345077) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 0.275979 ± 2.32205 (W 0.00172746) | 0.346747 ± 0.0016484 (W 0.00235256) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.141624 ± 1.45223 (W 0.00164643) | 0.178773 ± 1.13566 (W 0.00202085) | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.12417 ± 0.00687806 (W 0.00274227) | 1.37978 ± 0.00834962 (W 0.00317453) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.295666 ± 1.08871 (W 0.00237452) | 0.366042 ± 0.00123773 (W 0.00192613) | · | `!` between-start range over 5%; `p` position effect over 5% | 3.05478 ± 3.17792 (W 0.00160199) | 0.196191 ± 0.00154096 (W 0.00181464) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0023595 ± 2.21578e-05 (W 2.48151e-05) | 0.002214 ± 2.13698e-05 (W 2.64548e-05) | 🔴 faer-fork 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.002425 ± 2.96474e-05 (W 2.47668e-05) | 0.0021945 ± 2.16372e-05 (W 2.9857e-05) | 🔴 faer-fork 1.11× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0023995 ± 2.32702e-05 (W 1.29132e-05) | 0.002209 ± 2.04124e-05 (W 2.44872e-05) | 🔴 faer-fork 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017112 ± 3.76386e-05 (W 4.63595e-05) | 0.0168365 ± 2.78382e-05 (W 2.52198e-05) | · | dispatch-dominated (row under 20 us) | 0.011436 ± 0.000233727 (W 0.000290936) | 0.0167715 ± 6.01346e-05 (W 3.57281e-05) | 🔵 faer-fork 1.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 1.50427 ± 2.44433 (W 0.000242839) | 0.016756 ± 0.00011159 (W 0.000192777) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/96x96x96/b1` | 0.056801 ± 0.000154855 (W 0.000142731) | 0.0562395 ± 0.000186504 (W 3.94867e-05) | · |  | 0.022943 ± 1.21482 (W 0.000420361) | 0.0563655 ± 0.000173403 (W 5.43903e-05) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.99818 ± 2.67335 (W 0.000305657) | 0.0562545 ± 0.000221056 (W 0.00145298) | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133864 ± 0.000537116 (W 0.00137105) | 0.162975 ± 0.000710766 (W 0.00160968) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.0453245 ± 0.000293276 (W 0.000240858) | 0.050219 ± 0.000425424 (W 0.000837056) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 0.032205 ± 0.000630598 (W 0.000699327) | 0.0296155 ± 0.000394089 (W 0.000610397) | 🔴 faer-fork 1.09× slower than `lapack-openblas` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.452908 ± 0.00141511 (W 0.00297491) | 0.538012 ± 0.00197527 (W 0.00265423) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.119804 ± 0.00114958 (W 0.00133411) | 0.148622 ± 0.00085135 (W 0.00161727) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 0.08576 ± 0.000275806 (W 0.000848873) | 0.0845075 ± 1.18665 (W 0.000785676) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 1.07237 ± 0.00397168 (W 0.00155215) | 1.26604 ± 0.00398854 (W 0.00204017) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 0.290426 ± 0.0019299 (W 0.00202167) | 0.342384 ± 0.00141042 (W 0.00242549) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 0.165212 ± 0.00150369 (W 0.00102067) | 0.18269 ± 0.000635285 (W 0.00159637) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 3.59616 ± 0.0124416 (W 0.00691574) | 4.21417 ± 0.0286491 (W 0.00391336) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 0.910826 ± 0.00352982 (W 0.0030314) | 1.09929 ± 0.00478588 (W 0.0039788) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 0.480787 ± 0.00344458 (W 0.00254342) | 0.558184 ± 0.0031146 (W 0.00233724) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 8.59274 ± 0.0252532 (W 0.0154337) | 10.0647 ± 0.04006 (W 0.0210252) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 2.20431 ± 0.00687169 (W 0.00614074) | 2.57656 ± 0.00687732 (W 0.00686716) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 1.14235 ± 0.00519538 (W 0.00271809) | 1.32036 ± 0.00633253 (W 0.00295887) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 29.3448 ± 0.0995111 (W 0.0656888) | 33.7348 ± 0.172738 (W 0.0266612) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 7.49221 ± 0.014425 (W 0.0163405) | 8.69202 ± 0.0297926 (W 0.0259972) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  | 3.90915 ± 0.0105724 (W 0.01159) | 4.54875 ± 0.0780861 (W 0.0277642) | 🔵 faer-fork 1.16× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.03226 ± 0.0105133 (W 0.00191391) | 1.69443 ± 0.0180367 (W 0.00473729) | 🔵 faer-fork 1.64× faster than `lapack-openblas` |  | 0.322907 ± 19.4635 (W 0.00391749) | 0.429226 ± 0.0043591 (W 0.00407339) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.197548 ± 0.00209524 (W 0.00332328) | 0.224212 ± 0.00123833 (W 0.00219803) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.09608 ± 0.0124782 (W 0.00383245) | 1.43553 ± 0.0114217 (W 0.00754325) | 🔵 faer-fork 1.31× faster than `lapack-openblas` |  | 0.297733 ± 0.00290045 (W 0.00312438) | 0.483808 ± 0.00207028 (W 0.0027005) | 🔵 faer-fork 1.62× faster than `lapack-openblas` |  | 0.180311 ± 0.00127596 (W 0.00291387) | 0.325501 ± 0.00169399 (W 0.00180451) | 🔵 faer-fork 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.12647 ± 0.00669299 (W 0.00148) | 1.38061 ± 0.0043281 (W 0.00317916) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.294969 ± 2.31373 (W 0.00218562) | 0.364479 ± 0.00113473 (W 0.00212452) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.154888 ± 0.00089271 (W 0.00138208) | 0.196101 ± 0.0015929 (W 0.00194667) | 🔵 faer-fork 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.08588 ± 0.00643891 (W 0.0030703) | 1.3676 ± 0.00415769 (W 0.00425591) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  | 0.277361 ± 1.09489 (W 0.00190644) | 0.34564 ± 0.00103824 (W 0.00201617) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.141238 ± 1.45183 (W 0.00187976) | 0.177706 ± 0.000604183 (W 0.00157163) | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008791 ± 2.44165e-05 (W 3.05717e-05) | 0.011586 ± 3.67899e-05 (W 3.14494e-05) | 🔵 faer-fork 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.009498 ± 2.44555 (W 6.50191e-05) | 0.0115965 ± 4.19066e-05 (W 3.35411e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.0098435 ± 1.54388 (W 7.77546e-05) | 0.011611 ± 3.77571e-05 (W 2.95859e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0673955 ± 0.000263918 (W 0.00107378) | 0.0857695 ± 0.000347899 (W 0.0012335) | 🔵 faer-fork 1.27× faster than `lapack-openblas` |  | 0.0286535 ± 0.000223925 (W 0.000306362) | 0.025813 ± 0.000188362 (W 0.000167432) | 🔴 faer-fork 1.11× slower than `lapack-openblas` |  | 1.51236 ± 1.62736 (W 0.000238907) | 0.0261185 ± 0.000159505 (W 0.000349655) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/96x96x96/b1` | 0.226342 ± 0.00108244 (W 0.00155244) | 0.27606 ± 0.00111461 (W 0.00182035) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.0787365 ± 2.47092 (W 0.000490478) | 0.079167 ± 0.000788535 (W 0.00092383) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.51752 ± 2.42738 (W 0.000259813) | 0.0554185 ± 0.000209476 (W 0.00029591) | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.536682 ± 0.00226649 (W 0.00224213) | 0.658059 ± 0.00203364 (W 0.00435732) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.153315 ± 0.000825183 (W 0.000551215) | 0.178792 ± 0.00190041 (W 0.00162928) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 0.10238 ± 0.000379012 (W 0.000339535) | 0.094195 ± 0.000961636 (W 0.000415127) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 1.80637 ± 0.00783889 (W 0.00533595) | 2.17538 ± 0.00891173 (W 0.00621578) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.457026 ± 0.00236771 (W 0.00200294) | 0.559939 ± 0.00232484 (W 0.00227421) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.236326 ± 0.000820904 (W 0.00129125) | 0.2975 ± 0.00115875 (W 0.00169585) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 4.27458 ± 0.0133921 (W 0.00416897) | 5.17138 ± 0.0139187 (W 0.00567756) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 1.11019 ± 0.00507528 (W 0.00282971) | 1.33171 ± 0.00379754 (W 0.00415996) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.584534 ± 0.00265323 (W 0.00236674) | 0.685847 ± 0.00158656 (W 0.00279647) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 14.4519 ± 0.0512007 (W 0.0180952) | 17.2437 ± 0.0554281 (W 0.014557) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 3.62703 ± 0.0103282 (W 0.00851132) | 4.38313 ± 0.0150805 (W 0.00594852) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 1.83489 ± 0.00335 (W 0.00540801) | 2.2063 ± 0.00262453 (W 0.00250684) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 34.2168 ± 0.102906 (W 0.0369394) | 40.796 ± 0.153565 (W 0.0345581) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 8.66372 ± 0.0181147 (W 0.0173066) | 10.4189 ± 0.0254196 (W 0.0163456) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 4.46132 ± 0.0092701 (W 0.00924017) | 5.25601 ± 0.00495986 (W 0.0047614) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 116.186 ± 0.37529 (W 0.29257) | 136.935 ± 0.407315 (W 0.20679) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 29.4059 ± 0.040778 (W 0.029095) | 34.8346 ± 0.0726586 (W 0.0534516) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 15.0225 ± 0.0264456 (W 0.0120545) | 17.7392 ± 0.0276993 (W 0.0158474) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.12832 ± 0.0155052 (W 0.00589836) | 5.9771 ± 0.0180865 (W 0.0121075) | 🔵 faer-fork 1.45× faster than `lapack-openblas` |  | 1.65776 ± 0.00666096 (W 0.0040193) | 1.72826 ± 0.00628527 (W 0.00522203) | · |  | 0.886762 ± 0.0262754 (W 0.0117335) | 0.942289 ± 0.00811694 (W 0.00983696) | · | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 4.36851 ± 0.0504114 (W 0.0118815) | 5.76071 ± 0.0159459 (W 0.0172008) | 🔵 faer-fork 1.32× faster than `lapack-openblas` |  | 1.15295 ± 0.00499581 (W 0.00428812) | 1.6757 ± 0.0266249 (W 0.0100585) | 🔵 faer-fork 1.45× faster than `lapack-openblas` |  | 0.599227 ± 0.00265917 (W 0.00253969) | 0.999719 ± 0.00149812 (W 0.0096365) | 🔵 faer-fork 1.67× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 4.36287 ± 0.0189184 (W 0.00741303) | 5.39664 ± 0.030082 (W 0.00624998) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 1.12343 ± 0.00201434 (W 0.00281139) | 1.38018 ± 0.00403817 (W 0.00335521) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.570698 ± 0.0018817 (W 0.00267453) | 0.698793 ± 0.0400353 (W 0.00312059) | 🔵 faer-fork 1.22× faster than `lapack-openblas` (marginal: spread 0.81 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.42783 ± 0.0168423 (W 0.0068601) | 5.54906 ± 0.0157854 (W 0.0087869) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 1.16076 ± 0.00511814 (W 0.00480248) | 1.43846 ± 0.00504406 (W 0.00509255) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 0.575379 ± 0.00384232 (W 0.00426909) | 0.76917 ± 0.00493974 (W 0.00380418) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0088065 ± 5.42181e-05 (W 2.78785e-05) | 0.0115215 ± 6.71684e-05 (W 3.3753e-05) | 🔵 faer-fork 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.009583 ± 2.4456 (W 0.000131141) | 0.011632 ± 2.55376e-05 (W 3.31592e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.0098985 ± 1.22072 (W 9.03549e-05) | 0.011622 ± 3.80197e-05 (W 2.59592e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.067726 ± 0.000213934 (W 0.000881995) | 0.085775 ± 0.000281262 (W 0.000714425) | 🔵 faer-fork 1.27× faster than `lapack-openblas` |  | 0.029059 ± 1.53343 (W 0.000286515) | 0.026114 ± 0.000181348 (W 0.000272498) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.51231 ± 1.6271 (W 0.000266396) | 0.0261185 ± 0.000158077 (W 0.000302346) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/96x96x96/b1` | 0.226872 ± 0.000811079 (W 0.00151946) | 0.276456 ± 0.0010999 (W 0.00156246) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.078216 ± 0.00046118 (W 0.00040745) | 0.0789065 ± 0.000592585 (W 0.000569246) | · |  | 0.0395935 ± 0.000152336 (W 0.000106627) | 0.0553075 ± 0.000187542 (W 0.000273445) | 🔵 faer-fork 1.40× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.537796 ± 0.00327693 (W 0.00239375) | 0.656211 ± 0.00189688 (W 0.00197593) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.152685 ± 0.000498668 (W 0.000429251) | 0.177426 ± 0.000977538 (W 0.00127905) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  | 0.102656 ± 0.000289331 (W 0.00065868) | 0.094476 ± 0.000517398 (W 0.00095459) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 1.80796 ± 0.0083793 (W 0.00194464) | 2.17007 ± 0.00808527 (W 0.00312107) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.458951 ± 0.00252116 (W 0.00234576) | 0.558673 ± 0.00209764 (W 0.0023846) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.236256 ± 0.00107079 (W 0.00186858) | 0.296823 ± 0.000553586 (W 0.00177708) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 4.27353 ± 0.0156955 (W 0.00602805) | 5.16866 ± 0.0149324 (W 0.00660461) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 1.10972 ± 0.00169661 (W 0.00292539) | 1.32934 ± 0.00479514 (W 0.00418394) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.582714 ± 0.00192026 (W 0.00290325) | 0.686078 ± 0.00171098 (W 0.00223765) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 14.4258 ± 0.0395187 (W 0.0260695) | 17.2858 ± 0.0499313 (W 0.0206783) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 3.63296 ± 0.0104283 (W 0.00720434) | 4.39494 ± 0.0168266 (W 0.00922715) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 1.83499 ± 0.00763207 (W 0.00355364) | 2.20604 ± 0.00203553 (W 0.0024952) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 34.1995 ± 0.110004 (W 0.0320282) | 40.8743 ± 0.098997 (W 0.0595759) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 8.65449 ± 0.0200848 (W 0.0114764) | 10.4277 ± 0.0216715 (W 0.011082) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 4.45586 ± 0.017906 (W 0.0062282) | 5.25667 ± 0.0109134 (W 0.0050526) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 116.058 ± 0.415583 (W 0.185124) | 136.902 ± 0.44131 (W 0.377943) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 29.42 ± 0.0384552 (W 0.0321275) | 34.8381 ± 0.0621593 (W 0.0387413) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 15.026 ± 0.0132314 (W 0.0170763) | 17.7315 ± 0.018159 (W 0.0575456) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.04796 ± 0.0167996 (W 0.00465933) | 5.73195 ± 0.0374965 (W 0.00802978) | 🔵 faer-fork 1.42× faster than `lapack-openblas` |  | 1.1827 ± 0.00251193 (W 0.00254328) | 1.49466 ± 0.00742559 (W 0.00508942) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  | 0.656842 ± 0.00283449 (W 0.00537064) | 0.825213 ± 0.00350191 (W 0.00509558) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 4.34618 ± 0.0135614 (W 0.00952939) | 5.79248 ± 0.00461389 (W 0.0177243) | 🔵 faer-fork 1.33× faster than `lapack-openblas` |  | 1.15947 ± 0.00355457 (W 0.0059493) | 1.73628 ± 0.00478556 (W 0.00572934) | 🔵 faer-fork 1.50× faster than `lapack-openblas` |  | 0.589958 ± 0.00268821 (W 0.00367569) | 1.00765 ± 0.00539767 (W 0.00591031) | 🔵 faer-fork 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 4.42033 ± 0.0171432 (W 0.00903471) | 5.53543 ± 0.0219741 (W 0.00636352) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 1.15951 ± 0.00312717 (W 0.00346039) | 1.44067 ± 0.00402053 (W 0.00446147) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 0.576344 ± 0.00329904 (W 0.00400996) | 0.771332 ± 0.00142279 (W 0.00364798) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.37599 ± 0.0181905 (W 0.00788422) | 5.41831 ± 0.0181145 (W 0.00999974) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 1.1245 ± 0.004854 (W 0.00245508) | 1.38247 ± 0.00509712 (W 0.00448138) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.569165 ± 0.00174908 (W 0.00287493) | 0.695976 ± 0.00332324 (W 0.00186058) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008952 ± 7.48331e-05 (W 7.41272e-05) | 0.008661 ± 0.00011111 (W 0.000165836) | · | dispatch-dominated (row under 20 us) | 0.009187 ± 0.000118565 (W 0.000102062) | 0.008697 ± 6.59262e-05 (W 0.000132272) | 🔴 faer-fork 1.06× slower than `lapack-openblas` (marginal: spread 0.61 of the difference) | dispatch-dominated (row under 20 us) | 0.009097 ± 8.64099e-05 (W 9.11821e-05) | 0.0086765 ± 0.000174198 (W 0.000138664) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [in_place]` | 0.007995 ± 0.000108704 (W 4.29129e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0080955 ± 5.13446e-05 (W 6.56826e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00807 ± 6.15359e-05 (W 4.60403e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031864 ± 0.000186832 (W 0.000193386) | 0.0336725 ± 0.000612443 (W 0.000165499) | 🔵 faer-fork 1.06× faster than `lapack-openblas` (marginal: spread 0.68 of the difference) |  | 0.0316295 ± 0.000128032 (W 0.000163765) | 0.034109 ± 0.00053957 (W 0.000179988) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.031769 ± 0.000234883 (W 0.000219902) | 0.0344695 ± 0.000511667 (W 0.000222467) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  |
| `lu/n64/b1 [in_place]` | 0.0380855 ± 0.00032298 (W 0.000221218) | - | - | `*` one row has no measurement here | 0.0308125 ± 3.08224 (W 0.0003174) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.031619 ± 0.000203951 (W 0.000234042) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0810465 ± 0.00130637 (W 0.00208529) | 0.081607 ± 0.000561181 (W 0.000601618) | · |  | 0.0805255 ± 0.00118701 (W 0.00223829) | 0.0815815 ± 0.000964062 (W 0.000388013) | · |  | 0.0833105 ± 0.00122108 (W 0.00126107) | 0.081988 ± 0.000639756 (W 0.00116859) | · |  |
| `lu/n96/b1 [in_place]` | 0.087343 ± 0.000441521 (W 0.000364633) | - | - | `*` one row has no measurement here | 0.0695245 ± 0.000305095 (W 0.000433948) | - | - | `*` one row has no measurement here | 0.0660735 ± 0.000289055 (W 0.000384252) | - | - | `*` one row has no measurement here |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.172787 ± 0.00139164 (W 0.00149925) | 0.189082 ± 0.00340903 (W 0.0052171) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.174675 ± 6.05091 (W 0.895319) | 0.185311 ± 0.00483205 (W 0.0035084) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.135107 ± 6.96676 (W 0.000836654) | 0.190806 ± 0.00383659 (W 0.00379419) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [in_place]` | 0.16117 ± 0.000782093 (W 0.00190543) | - | - | `*` one row has no measurement here | 0.1204 ± 0.00337356 (W 0.00148808) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.114623 ± 0.00296751 (W 0.000541444) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.02167 ± 0.00758912 (W 0.00254683) | 1.07712 ± 0.00504336 (W 0.00380658) | 🔵 faer-fork 1.05× faster than `lapack-openblas` |  | 0.839495 ± 0.00551829 (W 0.003911) | 0.753002 ± 0.00582143 (W 0.00255564) | 🔴 faer-fork 1.11× slower than `lapack-openblas` |  | 0.832042 ± 0.00199091 (W 0.00369598) | 0.68388 ± 0.00746618 (W 0.0035379) | 🔴 faer-fork 1.22× slower than `lapack-openblas` |  |
| `lu/n256/b1 [in_place]` | 0.919076 ± 0.0049639 (W 0.00455913) | - | - | `*` one row has no measurement here | 0.536841 ± 0.0020061 (W 0.00367624) | - | - | `*` one row has no measurement here | 0.500968 ± 0.00431963 (W 0.00277725) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 6.76194 ± 0.0316052 (W 0.0130834) | 6.90874 ± 0.0128433 (W 0.00815663) | · |  | 4.40544 ± 0.0132777 (W 0.0095287) | 4.38152 ± 0.0695156 (W 0.00579998) | · |  | 4.15888 ± 0.0193948 (W 0.00639067) | 3.47963 ± 0.0143169 (W 0.0101441) | 🔴 faer-fork 1.20× slower than `lapack-openblas` |  |
| `lu/n512/b1 [in_place]` | 5.99962 ± 0.02172 (W 0.0168998) | - | - | `*` one row has no measurement here | 2.73834 ± 0.00817446 (W 0.0114613) | - | - | `*` one row has no measurement here | 2.39198 ± 0.00986118 (W 0.00762537) | - | - | `*` one row has no measurement here |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.471268 ± 0.00148369 (W 0.00306749) | 0.569133 ± 0.0084701 (W 0.00390484) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 4.71984 ± 8.62568 (W 0.00327202) | 0.510434 ± 0.00523281 (W 0.00287608) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.433279 ± 0.00189033 (W 0.00386503) | 0.491523 ± 0.00417558 (W 0.00267965) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [in_place]` | 0.60627 ± 0.00341196 (W 0.00417067) | - | - | `*` one row has no measurement here | 0.417002 ± 0.001857 (W 0.00293812) | - | - | `*` one row has no measurement here | 0.389819 ± 0.00387392 (W 0.00267427) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4361 ± 0.052773 (W 0.0348388) | 22.1739 ± 0.172163 (W 0.0475234) | 🔵 faer-fork 1.44× faster than `lapack-openblas` |  | 9.13037 ± 0.0456236 (W 0.0533655) | 16.4127 ± 0.453611 (W 0.0582532) | 🔵 faer-fork 1.80× faster than `lapack-openblas` | `!` between-start range over 5% | 8.40066 ± 0.0367067 (W 0.0486653) | 13.8842 ± 0.52821 (W 0.047791) | 🔵 faer-fork 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [in_place]` | 18.4362 ± 0.244959 (W 0.0973445) | - | - | `*` one row has no measurement here | 8.46859 ± 0.012449 (W 0.0379146) | - | - | `*` one row has no measurement here | 6.63096 ± 0.0261915 (W 0.0231909) | - | - | `*` one row has no measurement here |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.1487 ± 0.17901 (W 0.0460874) | 29.3717 ± 0.0507405 (W 0.0592975) | 🔵 faer-fork 1.82× faster than `lapack-openblas` |  | 6.64434 ± 0.0733563 (W 0.051198) | 21.1958 ± 0.062459 (W 0.0543276) | 🔵 faer-fork 3.19× faster than `lapack-openblas` |  | 4.95171 ± 0.0284035 (W 0.0256041) | 18.8727 ± 0.0968309 (W 0.0471824) | 🔵 faer-fork 3.81× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [in_place]` | 110.699 ± 1.55461 (W 0.177993) | - | - | `*` one row has no measurement here | 29.6296 ± 0.34066 (W 0.0862601) | - | - | `*` one row has no measurement here | 16.3185 ± 0.189777 (W 0.0573155) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.397406 ± 0.00130996 (W 0.00384781) | 0.972533 ± 0.00983515 (W 0.00372328) | 🔵 faer-fork 2.45× faster than `lapack-openblas` |  | 0.210703 ± 5.10341 (W 0.00240973) | 0.7479 ± 0.00692347 (W 0.00267995) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.180102 ± 2.37612 (W 0.000461808) | 0.715901 ± 0.00510215 (W 0.00277534) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [in_place]` | 3.17467 ± 0.0057645 (W 0.0163783) | - | - | `*` one row has no measurement here | 0.935834 ± 0.00416893 (W 0.00702078) | - | - | `*` one row has no measurement here | 0.562608 ± 0.00208326 (W 0.00406408) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0129945 ± 3.70266e-05 (W 5.80631e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0142565 ± 7.60675e-05 (W 9.1108e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014091 ± 0.000173206 (W 9.07138e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [in_place]` | 0.009913 ± 0.000151108 (W 6.72004e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011211 ± 0.000172326 (W 8.31543e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0111555 ± 5.51014e-05 (W 8.55118e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.053194 ± 0.00045823 (W 0.000258114) | - | - | `*` one row has no measurement here | 0.0551975 ± 0.000277089 (W 0.00025449) | - | - | `*` one row has no measurement here | 0.054927 ± 0.000394397 (W 0.000219225) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [in_place]` | 0.05918 ± 0.000300647 (W 0.00077357) | - | - | `*` one row has no measurement here | 0.054491 ± 0.000353756 (W 0.000289029) | - | - | `*` one row has no measurement here | 0.0547965 ± 0.000726244 (W 0.000282672) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.150611 ± 0.00136962 (W 0.00256545) | - | - | `*` one row has no measurement here | 0.167081 ± 0.000990155 (W 0.00205356) | - | - | `*` one row has no measurement here | 0.176188 ± 0.00311646 (W 0.00183241) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [in_place]` | 0.156942 ± 0.00094837 (W 0.00183431) | - | - | `*` one row has no measurement here | 0.154637 ± 0.00195629 (W 0.00180021) | - | - | `*` one row has no measurement here | 0.158645 ± 0.00191166 (W 0.00115414) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.312789 ± 0.00202604 (W 0.00236484) | - | - | `*` one row has no measurement here | 0.338201 ± 0.00211385 (W 0.00430772) | - | - | `*` one row has no measurement here | 0.3466 ± 0.0036567 (W 0.00467371) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [in_place]` | 0.339804 ± 0.00146106 (W 0.00281891) | - | - | `*` one row has no measurement here | 0.324319 ± 0.0048955 (W 0.00465175) | - | - | `*` one row has no measurement here | 0.329163 ± 0.00305792 (W 0.00400901) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.94933 ± 0.00733005 (W 0.0124911) | - | - | `*` one row has no measurement here | 2.27459 ± 0.00513558 (W 0.00800207) | - | - | `*` one row has no measurement here | 2.19933 ± 0.00622895 (W 0.00797771) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [in_place]` | 2.80142 ± 0.0172007 (W 0.0102071) | - | - | `*` one row has no measurement here | 1.96203 ± 0.00944437 (W 0.00769525) | - | - | `*` one row has no measurement here | 1.86333 ± 0.0058262 (W 0.010168) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.927 ± 0.15532 (W 0.0599292) | - | - | `*` one row has no measurement here | 13.0929 ± 0.0936706 (W 0.0485261) | - | - | `*` one row has no measurement here | 11.8259 ± 0.0657915 (W 0.0233221) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [in_place]` | 21.0963 ± 0.178342 (W 0.0334457) | - | - | `*` one row has no measurement here | 11.4011 ± 0.0446321 (W 0.0264573) | - | - | `*` one row has no measurement here | 10.0328 ± 0.0284224 (W 0.0277856) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.819246 ± 0.0104308 (W 0.0127697) | - | - | `*` one row has no measurement here | 0.591413 ± 0.00372957 (W 0.00272858) | - | - | `*` one row has no measurement here | 0.580313 ± 0.00208393 (W 0.00315313) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [in_place]` | 0.946048 ± 0.00270396 (W 0.00303411) | - | - | `*` one row has no measurement here | 0.567391 ± 0.00658181 (W 0.00406664) | - | - | `*` one row has no measurement here | 0.537767 ± 0.00806445 (W 0.00334655) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 49.3092 ± 0.368185 (W 0.258435) | - | - | `*` one row has no measurement here | 16.8435 ± 0.0461799 (W 0.0401995) | - | - | `*` one row has no measurement here | 12.1402 ± 0.0443514 (W 0.0477988) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [in_place]` | 52.3527 ± 0.492858 (W 0.385591) | - | - | `*` one row has no measurement here | 16.0783 ± 0.0504329 (W 0.105262) | - | - | `*` one row has no measurement here | 10.2575 ± 0.0629411 (W 0.0496175) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 76.3669 ± 1.06335 (W 0.313606) | - | - | `*` one row has no measurement here | 32.974 ± 0.183061 (W 0.171352) | - | - | `*` one row has no measurement here | 27.2596 ± 0.0951513 (W 0.0553019) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [in_place]` | 52.2438 ± 0.330622 (W 0.0872551) | - | - | `*` one row has no measurement here | 15.6807 ± 0.0413739 (W 0.0396475) | - | - | `*` one row has no measurement here | 10.2198 ± 0.0835402 (W 0.0235335) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.14462 ± 0.0079618 (W 0.00601309) | - | - | `*` one row has no measurement here | 0.724342 ± 0.00169573 (W 0.00298689) | - | - | `*` one row has no measurement here | 0.686824 ± 0.00524817 (W 0.00202498) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [in_place]` | 0.791395 ± 0.00459529 (W 0.00336169) | - | - | `*` one row has no measurement here | 0.462124 ± 0.00128072 (W 0.0028783) | - | - | `*` one row has no measurement here | 0.437819 ± 0.0018406 (W 0.00316994) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003516 ± 3.01579e-05 (W 4.45331e-05) | 0.003837 ± 3.38625e-05 (W 5.67805e-05) | 🔵 faer-fork 1.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.003352 ± 0.000168842 (W 4.23688e-05) | 0.003877 ± 5.23848e-05 (W 5.04794e-05) | 🔵 faer-fork 1.16× faster than `lapack-openblas` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003481 ± 0.000144326 (W 5.06254e-05) | 0.003847 ± 3.36095e-05 (W 6.84347e-05) | 🔵 faer-fork 1.11× faster than `lapack-openblas` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [in_place]` | 0.0042025 ± 0.000103045 (W 2.81824e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004218 ± 0.000109716 (W 2.60592e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004213 ± 0.000100725 (W 2.64243e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01588 ± 0.00108986 (W 5.90547e-05) | 0.0169215 ± 0.000150134 (W 9.51853e-05) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016696 ± 0.000956855 (W 9.67806e-05) | 0.0167765 ± 0.000188792 (W 0.000103737) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0149075 ± 0.00122811 (W 9.15442e-05) | 0.016806 ± 0.000131885 (W 9.0992e-05) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [in_place]` | 0.0335675 ± 0.00103807 (W 2.76343e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.034269 ± 0.00092929 (W 5.09747e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.033377 ± 0.00124533 (W 5.62668e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1` | 0.033428 ± 0.00021078 (W 0.000133029) | 0.0396335 ± 0.00029466 (W 0.000113913) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.032816 ± 0.00121729 (W 0.000153657) | 0.039539 ± 0.000345972 (W 0.000113694) | 🔵 faer-fork 1.20× faster than `lapack-openblas` | `!` between-start range over 5% | 0.0335775 ± 0.00014194 (W 0.000160183) | 0.039443 ± 0.000212674 (W 0.000137968) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [in_place]` | 0.064981 ± 0.000955453 (W 0.000121187) | - | - | `*` one row has no measurement here | 0.066013 ± 0.000778213 (W 0.000146679) | - | - | `*` one row has no measurement here | 0.0640545 ± 0.000843872 (W 0.000132157) | - | - | `*` one row has no measurement here |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.070331 ± 0.000299854 (W 0.000960876) | 0.147535 ± 0.0018707 (W 0.00315061) | 🔵 faer-fork 2.10× faster than `lapack-openblas` |  | 0.0657525 ± 0.00196598 (W 0.000544739) | 0.16072 ± 0.00162996 (W 0.0020062) | 🔵 faer-fork 2.44× faster than `lapack-openblas` | `!` between-start range over 5% | 0.065548 ± 0.00196792 (W 0.00043838) | 0.159933 ± 0.00208798 (W 0.00320153) | 🔵 faer-fork 2.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [in_place]` | 0.199898 ± 0.00109516 (W 0.00149473) | - | - | `*` one row has no measurement here | 0.191248 ± 0.000813648 (W 0.0018497) | - | - | `*` one row has no measurement here | 0.191287 ± 0.00211287 (W 0.00193121) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.387477 ± 0.00300611 (W 0.00309769) | 0.953583 ± 0.00349224 (W 0.00529877) | 🔵 faer-fork 2.46× faster than `lapack-openblas` |  | 0.283187 ± 0.00145109 (W 0.00256888) | 0.847298 ± 0.00416601 (W 0.00344025) | 🔵 faer-fork 2.99× faster than `lapack-openblas` |  | 0.274962 ± 0.00367608 (W 0.00227069) | 0.842089 ± 0.00332948 (W 0.00405129) | 🔵 faer-fork 3.06× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [in_place]` | 0.750579 ± 0.00225314 (W 0.00346773) | - | - | `*` one row has no measurement here | 0.611577 ± 0.0022002 (W 0.00242962) | - | - | `*` one row has no measurement here | 0.624467 ± 0.00115804 (W 0.0030752) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.51797 ± 0.0108043 (W 0.00632983) | 5.73649 ± 0.0398106 (W 0.0096716) | 🔵 faer-fork 2.28× faster than `lapack-openblas` |  | 1.39464 ± 0.00622255 (W 0.00454552) | 4.41935 ± 0.00463309 (W 0.00771871) | 🔵 faer-fork 3.17× faster than `lapack-openblas` |  | 1.25255 ± 0.00803752 (W 0.00306365) | 4.28575 ± 0.0198668 (W 0.010164) | 🔵 faer-fork 3.42× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [in_place]` | 3.58744 ± 0.00890548 (W 0.00948285) | - | - | `*` one row has no measurement here | 2.12044 ± 0.0037832 (W 0.00448314) | - | - | `*` one row has no measurement here | 1.91597 ± 0.00901486 (W 0.00830594) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0007215 ± 1.01472e-05 (W 2.2604e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000932 ± 1.63758e-05 (W 3.24264e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000942 ± 1.96638e-05 (W 2.75289e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001603 ± 8.94427e-06 (W 3.61237e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002144 ± 1.83485e-05 (W 2.35488e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002154 ± 9.83192e-06 (W 3.09526e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002755 ± 3.28253e-05 (W 3.89818e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003747 ± 2.94647e-05 (W 5.18992e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003672 ± 3.93277e-05 (W 4.75982e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004248 ± 3.4448e-05 (W 6.80951e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0054 ± 7.39594e-05 (W 4.89137e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005405 ± 4.93964e-05 (W 7.65639e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011837 ± 0.000129739 (W 0.000140139) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013069 ± 0.000173572 (W 0.00012406) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013074 ± 9.45525e-05 (W 9.9676e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.039884 ± 0.000521951 (W 0.000272145) | - | - | `*` one row has no measurement here | 0.031774 ± 9.86489e-05 (W 0.000251218) | - | - | `*` one row has no measurement here | 0.030005 ± 0.000185913 (W 0.000168012) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009909 ± 8.30841e-05 (W 5.04453e-05) | 0.008782 ± 0.000204451 (W 7.89775e-05) | 🔴 faer-fork 1.13× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0105145 ± 7.8691e-05 (W 9.8526e-05) | 0.008982 ± 0.000126823 (W 8.61701e-05) | 🔴 faer-fork 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0104595 ± 4.84042e-05 (W 8.8935e-05) | 0.0087065 ± 0.000239162 (W 7.88079e-05) | 🔴 faer-fork 1.20× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [in_place]` | 0.0087665 ± 5.53188e-05 (W 4.69236e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009443 ± 5.51268e-05 (W 4.94423e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0093225 ± 0.00013629 (W 7.50269e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0322855 ± 0.00013282 (W 0.000112839) | 0.0342685 ± 0.000519588 (W 0.00072256) | 🔵 faer-fork 1.06× faster than `lapack-openblas` (marginal: spread 0.62 of the difference) |  | 0.033482 ± 0.000146643 (W 0.000138601) | 0.0346395 ± 0.00052943 (W 0.000179532) | · |  | 0.033613 ± 0.00021457 (W 0.000172042) | 0.034083 ± 0.000501458 (W 0.000107054) | · |  |
| `solve/n64/b1 [in_place]` | 0.038422 ± 0.000213627 (W 0.000149078) | - | - | `*` one row has no measurement here | 0.0335325 ± 0.000305275 (W 0.000164022) | - | - | `*` one row has no measurement here | 0.033277 ± 0.000255727 (W 0.000306471) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.080195 ± 0.000854547 (W 0.00260294) | 0.080124 ± 0.000942361 (W 0.000208927) | · |  | 0.084894 ± 0.00126217 (W 0.00247956) | 0.079909 ± 0.000765607 (W 0.00161091) | 🔴 faer-fork 1.06× slower than `lapack-openblas` (marginal: spread 0.70 of the difference) |  | 0.087789 ± 0.00123968 (W 0.00255413) | 0.0796285 ± 0.00075018 (W 0.00194637) | 🔴 faer-fork 1.10× slower than `lapack-openblas` |  |
| `solve/n96/b1 [in_place]` | 0.087463 ± 0.000321054 (W 0.00108162) | - | - | `*` one row has no measurement here | 0.0739625 ± 0.000275785 (W 0.000244389) | - | - | `*` one row has no measurement here | 0.069385 ± 0.00187286 (W 0.000314581) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.133137 ± 0.000832179 (W 0.000255778) | 0.184013 ± 0.00236101 (W 0.00366074) | 🔵 faer-fork 1.38× faster than `lapack-openblas` |  | 0.177475 ± 0.00220848 (W 0.00177267) | 0.152238 ± 0.00276802 (W 0.00350778) | 🔴 faer-fork 1.17× slower than `lapack-openblas` | `!` between-start range over 5% | 0.178618 ± 0.00100546 (W 0.00120376) | 0.187439 ± 0.00308553 (W 0.00375577) | · |  |
| `solve/n128/b1 [in_place]` | 0.159581 ± 0.00129558 (W 0.00159588) | - | - | `*` one row has no measurement here | 0.124272 ± 0.000646691 (W 0.000833461) | - | - | `*` one row has no measurement here | 0.114279 ± 0.000775192 (W 0.000412176) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.746972 ± 0.00317176 (W 0.00360304) | 1.06442 ± 0.00432131 (W 0.00502411) | 🔵 faer-fork 1.42× faster than `lapack-openblas` |  | 0.567868 ± 0.00708454 (W 0.00346218) | 0.726905 ± 0.00900825 (W 0.00554724) | 🔵 faer-fork 1.28× faster than `lapack-openblas` |  | 0.560183 ± 0.0034881 (W 0.0028576) | 0.681509 ± 0.00657309 (W 0.00434397) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  |
| `solve/n256/b1 [in_place]` | 0.849709 ± 0.00256139 (W 0.00295349) | - | - | `*` one row has no measurement here | 0.495764 ± 0.00199911 (W 0.00311148) | - | - | `*` one row has no measurement here | 0.445331 ± 0.00283014 (W 0.00277277) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.19018 ± 0.0549392 (W 0.0164366) | 6.81762 ± 0.0341564 (W 0.0134437) | 🔵 faer-fork 1.31× faster than `lapack-openblas` |  | 2.76378 ± 0.0129173 (W 0.0106686) | 4.24363 ± 0.0369541 (W 0.00543228) | 🔵 faer-fork 1.54× faster than `lapack-openblas` |  | 2.49228 ± 0.00996343 (W 0.00689114) | 3.38933 ± 0.143203 (W 0.00754232) | 🔵 faer-fork 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [in_place]` | 5.55357 ± 0.0554283 (W 0.0177043) | - | - | `*` one row has no measurement here | 2.37246 ± 0.00526202 (W 0.00867249) | - | - | `*` one row has no measurement here | 1.97218 ± 0.00549561 (W 0.00546656) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0231685 ± 0.000169273 (W 0.000106736) | 0.016616 ± 0.000120996 (W 9.4317e-05) | 🔴 faer-fork 1.39× slower than `lapack-openblas` |  | 0.0237745 ± 0.000103506 (W 0.000134764) | 0.016681 ± 0.000386991 (W 0.000100634) | 🔴 faer-fork 1.43× slower than `lapack-openblas` | `!` between-start range over 5% | 0.023594 ± 0.000160094 (W 0.000102081) | 0.016646 ± 0.000288817 (W 0.000107534) | 🔴 faer-fork 1.42× slower than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.0818275 ± 0.000238606 (W 0.00032645) | 0.0635435 ± 0.00113273 (W 0.00137351) | 🔴 faer-fork 1.29× slower than `lapack-openblas` |  | 0.0726505 ± 0.000283885 (W 0.000230441) | 0.0635285 ± 0.00127465 (W 0.000316385) | 🔴 faer-fork 1.14× slower than `lapack-openblas` | `!` between-start range over 5% | 0.0724655 ± 0.000302841 (W 0.000316472) | 0.0627865 ± 0.00105124 (W 0.000208272) | 🔴 faer-fork 1.15× slower than `lapack-openblas` |  |
| `qr_factor/n96/b1` | 0.177616 ± 0.00102033 (W 0.00182367) | 0.177451 ± 0.00306222 (W 0.00178585) | · |  | 0.144334 ± 0.000509123 (W 0.000363857) | 0.178427 ± 0.000477324 (W 0.00169564) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 0.137762 ± 0.000488082 (W 0.000407843) | 0.178202 ± 0.00149938 (W 0.0019574) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.305358 ± 0.00257791 (W 0.00203796) | 0.432361 ± 0.00155356 (W 0.00471423) | 🔵 faer-fork 1.42× faster than `lapack-openblas` |  | 0.221904 ± 0.000651014 (W 0.00173251) | 0.457418 ± 0.00545998 (W 0.00569514) | 🔵 faer-fork 2.06× faster than `lapack-openblas` |  | 0.202323 ± 0.00148813 (W 0.0017086) | 0.458237 ± 0.00307453 (W 0.00488145) | 🔵 faer-fork 2.26× faster than `lapack-openblas` |  |
| `qr_factor/n256/b1` | 1.50611 ± 0.00469992 (W 0.0034391) | 2.09882 ± 0.00877239 (W 0.00446705) | 🔵 faer-fork 1.39× faster than `lapack-openblas` |  | 0.658318 ± 0.00165034 (W 0.0029144) | 1.72693 ± 0.010677 (W 0.00721107) | 🔵 faer-fork 2.62× faster than `lapack-openblas` |  | 0.602127 ± 0.0026962 (W 0.00329147) | 1.69948 ± 0.00595794 (W 0.00450005) | 🔵 faer-fork 2.82× faster than `lapack-openblas` |  |
| `qr_factor/n512/b1` | 8.56469 ± 0.0282988 (W 0.0154611) | 14.1157 ± 0.0419597 (W 0.0174763) | 🔵 faer-fork 1.65× faster than `lapack-openblas` |  | 3.21032 ± 0.0188953 (W 0.0129004) | 9.34268 ± 0.0961664 (W 0.0114276) | 🔵 faer-fork 2.91× faster than `lapack-openblas` |  | 1.86398 ± 0.086376 (W 0.0111061) | 8.49252 ± 0.0222386 (W 0.014649) | 🔵 faer-fork 4.56× faster than `lapack-openblas` | `!` between-start range over 5% |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.887003 ± 0.0015502 (W 0.00357691) | 1.22932 ± 0.00501265 (W 0.00782513) | 🔵 faer-fork 1.39× faster than `lapack-openblas` |  | 0.596807 ± 0.0207243 (W 0.0029364) | 1.28031 ± 0.0103537 (W 0.0054059) | 🔵 faer-fork 2.15× faster than `lapack-openblas` | `!` between-start range over 5% | 0.545737 ± 0.0039366 (W 0.00379417) | 1.29294 ± 0.0130382 (W 0.00389367) | 🔵 faer-fork 2.37× faster than `lapack-openblas` |  |
| `qr_factor/4096x256/b1` | 30.8332 ± 0.255683 (W 0.316975) | 48.5153 ± 1.15205 (W 0.209671) | 🔵 faer-fork 1.57× faster than `lapack-openblas` | `!` between-start range over 5% | 13.1263 ± 0.0302652 (W 0.0404131) | 31.2017 ± 0.611292 (W 0.0979662) | 🔵 faer-fork 2.38× faster than `lapack-openblas` |  | 9.74174 ± 0.03235 (W 0.0294806) | 29.7833 ± 0.501401 (W 0.189387) | 🔵 faer-fork 3.06× faster than `lapack-openblas` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 27.3303 ± 0.23335 (W 0.0338669) | 61.3375 ± 0.404727 (W 0.668169) | 🔵 faer-fork 2.24× faster than `lapack-openblas` |  | 10.0546 ± 0.0588952 (W 0.0293541) | 38.7639 ± 0.231375 (W 0.242367) | 🔵 faer-fork 3.86× faster than `lapack-openblas` |  | 7.20835 ± 0.0415945 (W 0.033023) | 34.8263 ± 0.104618 (W 0.0596709) | 🔵 faer-fork 4.83× faster than `lapack-openblas` |  |
| `qr_factor/64x1024/b1` | 0.990657 ± 0.00630884 (W 0.00574182) | 1.67243 ± 0.016661 (W 0.0166096) | 🔵 faer-fork 1.69× faster than `lapack-openblas` |  | 0.611692 ± 0.0050472 (W 0.00498547) | 1.59782 ± 0.0145128 (W 0.0081701) | 🔵 faer-fork 2.61× faster than `lapack-openblas` |  | 0.547041 ± 0.00372427 (W 0.00655954) | 1.61503 ± 0.00857666 (W 0.00916448) | 🔵 faer-fork 2.95× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.031734 ± 0.000235797 (W 0.000128965) | - | - | `*` one row has no measurement here | 0.032776 ± 0.000222531 (W 0.000193634) | - | - | `*` one row has no measurement here | 0.032656 ± 0.000133379 (W 0.000188867) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.11504 ± 0.000598706 (W 0.00186064) | - | - | `*` one row has no measurement here | 0.107926 ± 0.000576763 (W 0.000488825) | - | - | `*` one row has no measurement here | 0.106574 ± 0.000713495 (W 0.000452488) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.292074 ± 0.001353 (W 0.00305673) | - | - | `*` one row has no measurement here | 0.243068 ± 0.00110397 (W 0.00279861) | - | - | `*` one row has no measurement here | 0.240808 ± 0.0022519 (W 0.00127623) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.561065 ± 0.00207402 (W 0.00375117) | - | - | `*` one row has no measurement here | 0.420844 ± 0.00335748 (W 0.00255883) | - | - | `*` one row has no measurement here | 0.398878 ± 0.00323415 (W 0.00259677) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 3.19823 ± 0.0169627 (W 0.00781913) | - | - | `*` one row has no measurement here | 1.56981 ± 0.00471385 (W 0.00560111) | - | - | `*` one row has no measurement here | 1.38502 ± 0.0077917 (W 0.00476619) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 20.1841 ± 0.0330039 (W 0.0299999) | - | - | `*` one row has no measurement here | 8.4255 ± 0.0377294 (W 0.0333755) | - | - | `*` one row has no measurement here | 6.07008 ± 0.0449641 (W 0.0415744) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.69133 ± 0.0060151 (W 0.00568655) | - | - | `*` one row has no measurement here | 1.122 ± 0.0145917 (W 0.00266135) | - | - | `*` one row has no measurement here | 1.03785 ± 0.00909502 (W 0.00461028) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 71.9764 ± 0.409422 (W 0.235642) | - | - | `*` one row has no measurement here | 31.1048 ± 0.113634 (W 0.119788) | - | - | `*` one row has no measurement here | 25.2549 ± 0.0409738 (W 0.0959795) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 30.4593 ± 0.139714 (W 0.0826011) | - | - | `*` one row has no measurement here | 10.2948 ± 0.120372 (W 0.0390801) | - | - | `*` one row has no measurement here | 6.9289 ± 0.0849829 (W 0.0147133) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.741779 ± 0.00482506 (W 0.00309794) | - | - | `*` one row has no measurement here | 0.364714 ± 0.000925507 (W 0.00231914) | - | - | `*` one row has no measurement here | 0.314485 ± 0.00210911 (W 0.00212946) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0669 ± 0.000539817 (W 7.29184e-05) | 0.076908 ± 0.000426913 (W 0.000635254) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 0.067631 ± 0.000321558 (W 0.00017689) | 0.077154 ± 0.000628708 (W 0.00179416) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 0.0677315 ± 0.000322491 (W 0.000239216) | 0.076588 ± 0.000402647 (W 0.000155276) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  |
| `svd_values/n32/b1 [in_place]` | 0.066289 ± 0.000401478 (W 0.000911227) | - | - | `*` one row has no measurement here | 0.0675455 ± 0.000290348 (W 0.000116034) | - | - | `*` one row has no measurement here | 0.067335 ± 0.000415558 (W 0.000113198) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.241685 ± 0.000662461 (W 0.00174875) | 0.274437 ± 0.00146789 (W 0.00201419) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 0.243354 ± 0.00109559 (W 0.00195394) | 0.272989 ± 0.00110129 (W 0.00186418) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  | 0.243274 ± 0.000913848 (W 0.00175558) | 0.271561 ± 0.000936905 (W 0.0019023) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  |
| `svd_values/n64/b1 [in_place]` | 0.237122 ± 0.00144831 (W 0.00267762) | - | - | `*` one row has no measurement here | 0.243774 ± 0.00174523 (W 0.00157603) | - | - | `*` one row has no measurement here | 0.243024 ± 0.000711626 (W 0.0017492) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.544212 ± 0.00279065 (W 0.00273699) | 0.658584 ± 0.00240312 (W 0.00252107) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 0.587921 ± 0.00241568 (W 0.00224315) | 0.658508 ± 0.00215513 (W 0.00253547) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  | 0.5977 ± 0.00150385 (W 0.00236748) | 0.659679 ± 0.00207613 (W 0.00316655) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  |
| `svd_values/n96/b1 [in_place]` | 0.545036 ± 0.00167127 (W 0.002609) | - | - | `*` one row has no measurement here | 0.580632 ± 0.00119363 (W 0.00188938) | - | - | `*` one row has no measurement here | 0.605378 ± 0.00374641 (W 0.00226375) | - | - | `*` one row has no measurement here |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.03472 ± 0.00426787 (W 0.00257596) | 1.3535 ± 0.00270812 (W 0.00692657) | 🔵 faer-fork 1.31× faster than `lapack-openblas` |  | 1.08135 ± 0.00407569 (W 0.00200699) | 1.42322 ± 0.00328217 (W 0.00304287) | 🔵 faer-fork 1.32× faster than `lapack-openblas` |  | 1.12247 ± 0.00421621 (W 0.00421209) | 1.4177 ± 0.00445891 (W 0.00585074) | 🔵 faer-fork 1.26× faster than `lapack-openblas` |  |
| `svd_values/n128/b1 [in_place]` | 1.03887 ± 0.00268215 (W 0.00359771) | - | - | `*` one row has no measurement here | 1.07781 ± 0.00393606 (W 0.00284848) | - | - | `*` one row has no measurement here | 1.12558 ± 0.00471007 (W 0.00433015) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.35581 ± 0.0171922 (W 0.0183076) | 7.76659 ± 0.0172957 (W 0.0188616) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 5.13442 ± 0.0143704 (W 0.00664277) | 7.5885 ± 0.018064 (W 0.00985056) | 🔵 faer-fork 1.48× faster than `lapack-openblas` |  | 5.01202 ± 0.01491 (W 0.0132684) | 7.60656 ± 0.0710998 (W 0.0126661) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  |
| `svd_values/n256/b1 [in_place]` | 6.34344 ± 0.0169477 (W 0.0153947) | - | - | `*` one row has no measurement here | 5.1356 ± 0.0147058 (W 0.00688956) | - | - | `*` one row has no measurement here | 5.01897 ± 0.0281134 (W 0.00893102) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 41.1468 ± 0.139152 (W 0.0402228) | 53.841 ± 0.502372 (W 0.0695768) | 🔵 faer-fork 1.31× faster than `lapack-openblas` |  | 22.8023 ± 0.0648375 (W 0.0296659) | 50.0587 ± 0.450841 (W 0.0382015) | 🔵 faer-fork 2.20× faster than `lapack-openblas` |  | 20.575 ± 0.0702564 (W 0.0228511) | 49.3046 ± 0.361538 (W 0.0591661) | 🔵 faer-fork 2.40× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [in_place]` | 41.1756 ± 0.220666 (W 0.0424963) | - | - | `*` one row has no measurement here | 22.7309 ± 0.0902766 (W 0.0423651) | - | - | `*` one row has no measurement here | 20.572 ± 0.0620071 (W 0.0288231) | - | - | `*` one row has no measurement here |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.04429 ± 0.00478236 (W 0.00405002) | 1.87231 ± 0.0081965 (W 0.00558267) | 🔵 faer-fork 1.79× faster than `lapack-openblas` |  | 0.912445 ± 0.0101892 (W 0.00638896) | 1.9358 ± 0.0112251 (W 0.00684538) | 🔵 faer-fork 2.12× faster than `lapack-openblas` |  | 0.884586 ± 0.00741915 (W 0.00567238) | 1.93289 ± 0.00914393 (W 0.00358843) | 🔵 faer-fork 2.19× faster than `lapack-openblas` |  |
| `svd_values/1024x64/b1 [in_place]` | 1.04354 ± 0.00577746 (W 0.00467152) | - | - | `*` one row has no measurement here | 0.906177 ± 0.00912933 (W 0.00404788) | - | - | `*` one row has no measurement here | 0.881082 ± 0.00345635 (W 0.00492957) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 38.3736 ± 0.0599813 (W 0.0719294) | 63.9977 ± 0.887212 (W 0.507457) | 🔵 faer-fork 1.67× faster than `lapack-openblas` |  | 23.1511 ± 0.0420083 (W 0.0309378) | 46.1599 ± 0.560586 (W 0.0899549) | 🔵 faer-fork 1.99× faster than `lapack-openblas` |  | 20.6694 ± 0.109467 (W 0.0330092) | 44.3647 ± 0.402961 (W 0.294368) | 🔵 faer-fork 2.15× faster than `lapack-openblas` |  |
| `svd_values/4096x256/b1 [in_place]` | 38.4171 ± 0.0674774 (W 0.23116) | - | - | `*` one row has no measurement here | 23.1453 ± 0.0585185 (W 0.0467941) | - | - | `*` one row has no measurement here | 20.6336 ± 0.450137 (W 0.0419706) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 32.5847 ± 0.0824643 (W 0.0367011) | 99.9697 ± 0.924667 (W 1.05507) | 🔵 faer-fork 3.07× faster than `lapack-openblas` |  | 17.3372 ± 0.0223037 (W 0.0275859) | 76.1724 ± 1.10706 (W 0.205731) | 🔵 faer-fork 4.39× faster than `lapack-openblas` |  | 14.9196 ± 0.0250654 (W 0.0329273) | 73.2653 ± 0.245953 (W 0.212188) | 🔵 faer-fork 4.91× faster than `lapack-openblas` |  |
| `svd_values/256x4096/b1 [in_place]` | 32.6192 ± 0.114224 (W 0.0624783) | - | - | `*` one row has no measurement here | 17.3533 ± 0.0241482 (W 0.0448364) | - | - | `*` one row has no measurement here | 14.8932 ± 0.0266685 (W 0.0310331) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.969113 ± 0.00260242 (W 0.00188757) | 2.48465 ± 0.0171502 (W 0.0195027) | 🔵 faer-fork 2.56× faster than `lapack-openblas` |  | 0.83731 ± 0.00352247 (W 0.0016948) | 2.47162 ± 0.00848871 (W 0.00766068) | 🔵 faer-fork 2.95× faster than `lapack-openblas` |  | 0.809381 ± 0.0034911 (W 0.00325848) | 2.47663 ± 0.015267 (W 0.00937492) | 🔵 faer-fork 3.06× faster than `lapack-openblas` |  |
| `svd_values/64x1024/b1 [in_place]` | 0.968313 ± 0.00326655 (W 0.00321322) | - | - | `*` one row has no measurement here | 0.830903 ± 0.00335854 (W 0.00253077) | - | - | `*` one row has no measurement here | 0.806023 ± 0.00515625 (W 0.00247145) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.169125 ± 0.000805787 (W 0.00176842) | 0.183016 ± 0.000704965 (W 0.00179545) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.171781 ± 0.00598968 (W 0.000291726) | 0.183532 ± 0.000598924 (W 0.00177373) | · | `!` between-start range over 5% | 0.171124 ± 0.00658027 (W 0.000249342) | 0.181674 ± 0.000494454 (W 0.00207288) | · | `!` between-start range over 5% |
| `svd_thin/n32/b1 [in_place]` | 0.170252 ± 0.00223226 (W 0.00159078) | - | - | `*` one row has no measurement here | 0.170818 ± 0.000508249 (W 0.000420796) | - | - | `*` one row has no measurement here | 0.170142 ± 0.000895141 (W 0.000389678) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.862471 ± 0.00317388 (W 0.00280429) | 0.676463 ± 0.00415497 (W 0.00569) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 0.865057 ± 0.0123015 (W 0.00278698) | 0.676442 ± 0.00287765 (W 0.00435294) | 🔴 faer-fork 1.28× slower than `lapack-openblas` |  | 0.866354 ± 0.00996262 (W 0.0036808) | 0.683874 ± 0.00116829 (W 0.00447897) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  |
| `svd_thin/n64/b1 [in_place]` | 0.861781 ± 0.00282652 (W 0.00256063) | - | - | `*` one row has no measurement here | 0.848062 ± 0.00197569 (W 0.0022434) | - | - | `*` one row has no measurement here | 0.850035 ± 0.00300861 (W 0.00186548) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.03466 ± 0.00273518 (W 0.00302241) | 1.60925 ± 0.00458964 (W 0.00494009) | 🔴 faer-fork 1.26× slower than `lapack-openblas` |  | 1.98131 ± 0.0020606 (W 0.00285652) | 1.59599 ± 0.00601647 (W 0.00521413) | 🔴 faer-fork 1.24× slower than `lapack-openblas` |  | 1.99665 ± 0.00194397 (W 0.00251171) | 1.60614 ± 0.00392084 (W 0.00349663) | 🔴 faer-fork 1.24× slower than `lapack-openblas` |  |
| `svd_thin/n96/b1 [in_place]` | 2.03147 ± 0.00869054 (W 0.00184759) | - | - | `*` one row has no measurement here | 1.97331 ± 0.00618285 (W 0.0036193) | - | - | `*` one row has no measurement here | 1.99568 ± 0.0163336 (W 0.00227349) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.40149 ± 0.00544054 (W 0.00599649) | 3.1239 ± 0.00827529 (W 0.0107851) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  | 2.49387 ± 0.0078562 (W 0.00412078) | 3.09462 ± 0.00402328 (W 0.00651903) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 2.4921 ± 0.0173558 (W 0.00738527) | 3.07377 ± 0.0124594 (W 0.0128087) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  |
| `svd_thin/n128/b1 [in_place]` | 3.39162 ± 0.0222028 (W 0.00570275) | - | - | `*` one row has no measurement here | 2.49144 ± 0.00553605 (W 0.00557399) | - | - | `*` one row has no measurement here | 2.4713 ± 0.00876153 (W 0.0043758) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 16.8948 ± 0.0573987 (W 0.0298361) | 18.2572 ± 0.0473561 (W 0.0396383) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 10.3746 ± 0.0176123 (W 0.0170868) | 15.8059 ± 0.0624737 (W 0.0260395) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  | 9.82198 ± 0.0246241 (W 0.0105386) | 15.351 ± 0.0456292 (W 0.0208638) | 🔵 faer-fork 1.56× faster than `lapack-openblas` |  |
| `svd_thin/n256/b1 [in_place]` | 16.8847 ± 0.0456609 (W 0.0312873) | - | - | `*` one row has no measurement here | 10.3967 ± 0.0395351 (W 0.00938954) | - | - | `*` one row has no measurement here | 9.77179 ± 0.0227191 (W 0.013049) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 94.9228 ± 0.116471 (W 0.107519) | 123.436 ± 0.394187 (W 0.329201) | 🔵 faer-fork 1.30× faster than `lapack-openblas` |  | 41.0224 ± 0.151928 (W 0.0477001) | 96.6022 ± 0.606674 (W 0.19122) | 🔵 faer-fork 2.35× faster than `lapack-openblas` |  | 35.3401 ± 0.0561876 (W 0.0383917) | 90.6945 ± 0.559684 (W 0.39459) | 🔵 faer-fork 2.57× faster than `lapack-openblas` |  |
| `svd_thin/n512/b1 [in_place]` | 94.8183 ± 0.216981 (W 0.142156) | - | - | `*` one row has no measurement here | 41.0415 ± 0.155012 (W 0.0822169) | - | - | `*` one row has no measurement here | 35.1905 ± 0.0869659 (W 0.0562912) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.29472 ± 0.00491798 (W 0.00414332) | 4.02726 ± 0.0264196 (W 0.0125616) | 🔵 faer-fork 1.76× faster than `lapack-openblas` |  | 1.76145 ± 0.010814 (W 0.00552449) | 3.88299 ± 0.0211714 (W 0.0111335) | 🔵 faer-fork 2.20× faster than `lapack-openblas` |  | 1.68514 ± 0.0126958 (W 0.00351089) | 3.82817 ± 0.0254189 (W 0.0130139) | 🔵 faer-fork 2.27× faster than `lapack-openblas` |  |
| `svd_thin/1024x64/b1 [in_place]` | 2.2885 ± 0.00409992 (W 0.00629421) | - | - | `*` one row has no measurement here | 1.74727 ± 0.00842706 (W 0.00381749) | - | - | `*` one row has no measurement here | 1.65495 ± 0.00840696 (W 0.00467249) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 86.0641 ± 0.454704 (W 0.528569) | 141.564 ± 1.64151 (W 0.642097) | 🔵 faer-fork 1.64× faster than `lapack-openblas` |  | 39.8598 ± 0.0911555 (W 0.120703) | 86.9297 ± 1.04111 (W 0.364964) | 🔵 faer-fork 2.18× faster than `lapack-openblas` |  | 33.6373 ± 0.0446736 (W 0.0861738) | 80.0674 ± 0.51409 (W 0.711501) | 🔵 faer-fork 2.38× faster than `lapack-openblas` |  |
| `svd_thin/4096x256/b1 [in_place]` | 85.8415 ± 0.176509 (W 0.14937) | - | - | `*` one row has no measurement here | 39.6794 ± 0.0445538 (W 0.0780532) | - | - | `*` one row has no measurement here | 33.4453 ± 0.0844217 (W 0.0615241) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 80.8764 ± 0.292203 (W 0.384931) | 216.734 ± 2.08898 (W 1.65479) | 🔵 faer-fork 2.68× faster than `lapack-openblas` |  | 34.3044 ± 0.0373763 (W 0.043035) | 149.269 ± 0.473578 (W 0.569422) | 🔵 faer-fork 4.35× faster than `lapack-openblas` |  | 28.3894 ± 0.0617111 (W 0.0393516) | 142.457 ± 0.561641 (W 0.987466) | 🔵 faer-fork 5.02× faster than `lapack-openblas` |  |
| `svd_thin/256x4096/b1 [in_place]` | 80.4962 ± 0.173689 (W 0.295907) | - | - | `*` one row has no measurement here | 34.2475 ± 0.0696695 (W 0.0952592) | - | - | `*` one row has no measurement here | 28.2626 ± 0.0810813 (W 0.0751315) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.24546 ± 0.00625479 (W 0.00641183) | 5.25398 ± 0.0258835 (W 0.0172373) | 🔵 faer-fork 2.34× faster than `lapack-openblas` |  | 1.70884 ± 0.00655911 (W 0.00596905) | 4.76273 ± 0.0188466 (W 0.016537) | 🔵 faer-fork 2.79× faster than `lapack-openblas` |  | 1.62068 ± 0.00525212 (W 0.00460776) | 4.70923 ± 0.0184284 (W 0.0140439) | 🔵 faer-fork 2.91× faster than `lapack-openblas` |  |
| `svd_thin/64x1024/b1 [in_place]` | 2.23593 ± 0.00628086 (W 0.00442496) | - | - | `*` one row has no measurement here | 1.68904 ± 0.00650542 (W 0.00488219) | - | - | `*` one row has no measurement here | 1.59563 ± 0.00383822 (W 0.00463559) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.112464 ± 0.00038693 (W 0.00093638) | 0.122218 ± 0.00028198 (W 0.00123168) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.113797 ± 0.000744487 (W 0.000210039) | 0.107415 ± 0.000430056 (W 0.000768287) | 🔴 faer-fork 1.06× slower than `lapack-openblas` |  | 0.113396 ± 0.000354106 (W 0.000236211) | 0.105843 ± 0.000680594 (W 0.000461547) | 🔴 faer-fork 1.07× slower than `lapack-openblas` |  |
| `eigh/n32/b1 [in_place]` | 0.111863 ± 0.000356117 (W 0.000711243) | - | - | `*` one row has no measurement here | 0.113356 ± 0.000606645 (W 0.000203973) | - | - | `*` one row has no measurement here | 0.113351 ± 0.000735933 (W 0.000200368) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.496997 ± 0.00188597 (W 0.00222466) | 0.435837 ± 0.00165435 (W 0.0023008) | 🔴 faer-fork 1.14× slower than `lapack-openblas` |  | 0.487358 ± 0.00223179 (W 0.00185027) | 0.365621 ± 0.00185512 (W 0.00238235) | 🔴 faer-fork 1.33× slower than `lapack-openblas` |  | 0.486757 ± 0.000994248 (W 0.0021723) | 0.357832 ± 0.00151095 (W 0.0019836) | 🔴 faer-fork 1.36× slower than `lapack-openblas` |  |
| `eigh/n64/b1 [in_place]` | 0.494421 ± 0.00239346 (W 0.00217235) | - | - | `*` one row has no measurement here | 0.487724 ± 0.00353943 (W 0.00185222) | - | - | `*` one row has no measurement here | 0.485931 ± 0.00179496 (W 0.00194156) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.21975 ± 0.00509144 (W 0.00375689) | 0.967515 ± 0.000978375 (W 0.00122075) | 🔴 faer-fork 1.26× slower than `lapack-openblas` |  | 1.18624 ± 0.00636769 (W 0.0038388) | 0.792724 ± 0.00511804 (W 0.00276808) | 🔴 faer-fork 1.50× slower than `lapack-openblas` |  | 1.18871 ± 0.00385665 (W 0.00377467) | 0.765722 ± 0.000676651 (W 0.00196893) | 🔴 faer-fork 1.55× slower than `lapack-openblas` |  |
| `eigh/n96/b1 [in_place]` | 1.20354 ± 0.00468693 (W 0.00236239) | - | - | `*` one row has no measurement here | 1.16208 ± 0.00380746 (W 0.00213048) | - | - | `*` one row has no measurement here | 1.1637 ± 0.00316575 (W 0.00132475) | - | - | `*` one row has no measurement here |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.33193 ± 0.0103791 (W 0.0051079) | 1.86431 ± 0.00720962 (W 0.00859913) | 🔴 faer-fork 1.25× slower than `lapack-openblas` |  | 2.21958 ± 0.00391655 (W 0.00480116) | 1.52467 ± 0.00298346 (W 0.00474758) | 🔴 faer-fork 1.46× slower than `lapack-openblas` |  | 2.20865 ± 0.00987821 (W 0.00604644) | 1.46246 ± 0.00550959 (W 0.00506451) | 🔴 faer-fork 1.51× slower than `lapack-openblas` |  |
| `eigh/n128/b1 [in_place]` | 2.33675 ± 0.0116232 (W 0.00500309) | - | - | `*` one row has no measurement here | 2.21019 ± 0.00522984 (W 0.00485083) | - | - | `*` one row has no measurement here | 2.1989 ± 0.00960405 (W 0.00663943) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.076 ± 0.0221794 (W 0.019115) | 9.07349 ± 0.0342157 (W 0.0198615) | 🔴 faer-fork 1.11× slower than `lapack-openblas` |  | 6.40594 ± 0.0259685 (W 0.0134605) | 6.1877 ± 0.0222355 (W 0.00939788) | · |  | 6.18891 ± 0.0218003 (W 0.00757235) | 5.74328 ± 0.0141143 (W 0.0106738) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  |
| `eigh/n256/b1 [in_place]` | 10.0515 ± 0.0149212 (W 0.0169594) | - | - | `*` one row has no measurement here | 6.3812 ± 0.0149618 (W 0.00987439) | - | - | `*` one row has no measurement here | 6.13653 ± 0.0231483 (W 0.0124206) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 50.3768 ± 0.150155 (W 0.0952161) | 51.7823 ± 0.238738 (W 0.0800025) | · |  | 23.9828 ± 0.0331349 (W 0.188466) | 29.1351 ± 0.112227 (W 0.0574814) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 21.4248 ± 0.0541312 (W 0.0215338) | 25.0047 ± 0.116331 (W 0.0492585) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |
| `eigh/n512/b1 [in_place]` | 50.1992 ± 0.283889 (W 0.088919) | - | - | `*` one row has no measurement here | 23.8072 ± 0.061942 (W 0.0114622) | - | - | `*` one row has no measurement here | 21.2649 ± 0.0386367 (W 0.0242096) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0083755 ± 4.66719e-05 (W 6.23837e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006137 ± 0.000128651 (W 0.000140381) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0062015 ± 0.000126054 (W 0.000186943) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008371 ± 7.72539e-05 (W 3.9588e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006011 ± 9.45384e-05 (W 0.000126069) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006236 ± 0.000177907 (W 0.000129342) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040907 ± 0.000150451 (W 0.000107329) | - | - | `*` one row has no measurement here | 0.019226 ± 0.000120734 (W 0.000138733) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.016546 ± 0.000242436 (W 0.000386876) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040811 ± 0.00013688 (W 9.48128e-05) | - | - | `*` one row has no measurement here | 0.019046 ± 0.000147423 (W 0.00014589) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014777 ± 0.000171477 (W 0.000160996) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.122364 ± 0.000260775 (W 0.00188065) | - | - | `*` one row has no measurement here | 0.044553 ± 0.000368559 (W 0.000767513) | - | - | `*` one row has no measurement here | 0.0317895 ± 0.000304668 (W 0.000511006) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.121621 ± 0.000316355 (W 0.000218955) | - | - | `*` one row has no measurement here | 0.044533 ± 0.000351003 (W 0.000801312) | - | - | `*` one row has no measurement here | 0.032611 ± 0.0037269 (W 0.000671261) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.260616 ± 0.00169483 (W 0.00184035) | - | - | `*` one row has no measurement here | 0.084087 ± 0.00117728 (W 0.000592969) | - | - | `*` one row has no measurement here | 0.0592905 ± 0.00116426 (W 0.000937873) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.260467 ± 0.000907443 (W 0.00292372) | - | - | `*` one row has no measurement here | 0.083922 ± 0.000841384 (W 0.000785906) | - | - | `*` one row has no measurement here | 0.0580685 ± 0.000843819 (W 0.000938411) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.90626 ± 0.00326462 (W 0.00684314) | - | - | `*` one row has no measurement here | 0.523149 ± 0.00240489 (W 0.00282944) | - | - | `*` one row has no measurement here | 0.287787 ± 0.00237378 (W 0.00243464) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.90751 ± 0.00773165 (W 0.00592329) | - | - | `*` one row has no measurement here | 0.521717 ± 0.00192695 (W 0.00270656) | - | - | `*` one row has no measurement here | 0.286772 ± 0.00239236 (W 0.00238543) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 16.0171 ± 0.0549329 (W 0.0440426) | - | - | `*` one row has no measurement here | 4.17654 ± 0.010758 (W 0.0126697) | - | - | `*` one row has no measurement here | 2.26706 ± 0.0117724 (W 0.00863523) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.997 ± 0.0389864 (W 0.053041) | - | - | `*` one row has no measurement here | 4.18022 ± 0.0117248 (W 0.012736) | - | - | `*` one row has no measurement here | 2.28001 ± 0.00702446 (W 0.00933952) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.55359 ± 0.00128966 (W 0.00230667) | - | - | `*` one row has no measurement here | 0.167477 ± 0.00220216 (W 0.00157562) | - | - | `*` one row has no measurement here | 0.113542 ± 0.00366501 (W 0.00501438) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.553438 ± 0.00179846 (W 0.0024936) | - | - | `*` one row has no measurement here | 0.166882 ± 0.00431511 (W 0.00225276) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.112729 ± 0.00574783 (W 0.00501731) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 34.9383 ± 0.0351354 (W 0.0638544) | - | - | `*` one row has no measurement here | 9.48091 ± 0.0252756 (W 0.0292844) | - | - | `*` one row has no measurement here | 5.7122 ± 0.0456223 (W 0.035778) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 34.9532 ± 0.0609285 (W 0.0762288) | - | - | `*` one row has no measurement here | 9.50012 ± 0.0254903 (W 0.0328092) | - | - | `*` one row has no measurement here | 5.69501 ± 0.0399062 (W 0.0420191) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0074585 ± 4.10804e-05 (W 6.30756e-05) | 0.007349 ± 7.33048e-05 (W 0.000111463) | · | dispatch-dominated (row under 20 us) | 0.0075545 ± 9.62921e-05 (W 7.26102e-05) | 0.007399 ± 5.09902e-05 (W 9.03207e-05) | · | dispatch-dominated (row under 20 us) | 0.007489 ± 5.26941e-05 (W 7.64567e-05) | 0.007364 ± 0.000130448 (W 0.00011612) | · | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [in_place]` | 0.0061365 ± 4.69059e-05 (W 5.5366e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0060965 ± 5.92981e-05 (W 6.76593e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0061765 ± 8.50821e-05 (W 0.000104747) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0264545 ± 0.000304767 (W 0.000168101) | 0.0303165 ± 0.000251553 (W 0.000134287) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 0.0264645 ± 0.000103571 (W 0.000179217) | 0.030191 ± 0.000275895 (W 0.000177053) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 0.0264995 ± 0.000109886 (W 0.000142648) | 0.0298855 ± 0.000182692 (W 0.000258854) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  |
| `lu/n64/b1 [in_place]` | 0.0233235 ± 0.000122377 (W 0.000114993) | - | - | `*` one row has no measurement here | 0.023073 ± 0.000156418 (W 0.000201747) | - | - | `*` one row has no measurement here | 0.0232535 ± 0.000176205 (W 0.000131698) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.068613 ± 0.000924812 (W 0.0025021) | 0.0702965 ± 0.000341205 (W 0.00106433) | · |  | 0.068703 ± 0.000866717 (W 0.00159543) | 0.06992 ± 0.000399571 (W 0.000211642) | · |  | 0.0706915 ± 0.000580119 (W 0.00228711) | 0.06961 ± 0.000350463 (W 0.00110656) | · |  |
| `lu/n96/b1 [in_place]` | 0.0541905 ± 0.000175785 (W 0.000209443) | - | - | `*` one row has no measurement here | 0.052172 ± 0.000459984 (W 0.000446391) | - | - | `*` one row has no measurement here | 0.0531335 ± 0.000278332 (W 0.000901804) | - | - | `*` one row has no measurement here |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.152774 ± 0.000848769 (W 0.00186717) | 0.140312 ± 0.000804349 (W 0.00190326) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  | 0.1525 ± 0.00191858 (W 0.00236012) | 0.140387 ± 0.000511314 (W 0.00177632) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  | 0.113618 ± 0.00113023 (W 0.000438404) | 0.140157 ± 0.000593868 (W 0.00183686) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  |
| `lu/n128/b1 [in_place]` | 0.10692 ± 0.000829179 (W 0.00155532) | - | - | `*` one row has no measurement here | 0.0982835 ± 0.00192943 (W 0.00191947) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.102457 ± 0.000981955 (W 0.000554826) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.935115 ± 0.00435513 (W 0.00369061) | 0.776783 ± 0.00255143 (W 0.00309062) | 🔴 faer-fork 1.20× slower than `lapack-openblas` |  | 0.752628 ± 0.00352566 (W 0.00325276) | 0.439496 ± 0.000815872 (W 0.00277819) | 🔴 faer-fork 1.71× slower than `lapack-openblas` |  | 0.742885 ± 0.00253544 (W 0.0035702) | 0.374267 ± 0.00259071 (W 0.00294587) | 🔴 faer-fork 1.98× slower than `lapack-openblas` |  |
| `lu/n256/b1 [in_place]` | 0.686099 ± 0.00344935 (W 0.00259087) | - | - | `*` one row has no measurement here | 0.491266 ± 0.00460689 (W 0.00193681) | - | - | `*` one row has no measurement here | 0.480251 ± 0.00304199 (W 0.00279269) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 6.28618 ± 0.0820801 (W 0.0192394) | 4.94161 ± 0.0147254 (W 0.00864566) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 3.90339 ± 0.0170872 (W 0.0137668) | 2.40188 ± 0.00914748 (W 0.0064309) | 🔴 faer-fork 1.63× slower than `lapack-openblas` |  | 3.66738 ± 0.0756947 (W 0.0141864) | 1.51736 ± 0.00650926 (W 0.00583817) | 🔴 faer-fork 2.42× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [in_place]` | 5.03897 ± 0.0124675 (W 0.0109301) | - | - | `*` one row has no measurement here | 2.58741 ± 0.00613586 (W 0.00658601) | - | - | `*` one row has no measurement here | 2.31076 ± 0.0100443 (W 0.00915952) | - | - | `*` one row has no measurement here |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.384051 ± 0.00252418 (W 0.00261777) | 0.254309 ± 0.00146324 (W 0.00211637) | 🔴 faer-fork 1.51× slower than `lapack-openblas` |  | 0.351795 ± 0.000800166 (W 0.00302959) | 0.196537 ± 0.000508607 (W 0.0015734) | 🔴 faer-fork 1.79× slower than `lapack-openblas` |  | 0.346145 ± 0.00192148 (W 0.00317213) | 0.177877 ± 0.0013812 (W 0.00151789) | 🔴 faer-fork 1.95× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [in_place]` | 0.367718 ± 0.00100806 (W 0.0026874) | - | - | `*` one row has no measurement here | 0.325056 ± 0.00120955 (W 0.00234993) | - | - | `*` one row has no measurement here | 0.319699 ± 0.000915139 (W 0.00225221) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 13.2197 ± 0.0360669 (W 0.0357367) | 12.0402 ± 0.0496332 (W 0.0291905) | 🔴 faer-fork 1.10× slower than `lapack-openblas` |  | 6.94102 ± 0.0222777 (W 0.0231418) | 6.21866 ± 0.0120338 (W 0.0107949) | 🔴 faer-fork 1.12× slower than `lapack-openblas` |  | 6.0233 ± 0.0213073 (W 0.0118109) | 3.74662 ± 0.0223618 (W 0.0125222) | 🔴 faer-fork 1.61× slower than `lapack-openblas` |  |
| `lu/4096x256/b1 [in_place]` | 12.6949 ± 0.0174658 (W 0.02625) | - | - | `*` one row has no measurement here | 6.45571 ± 0.0210526 (W 0.0186983) | - | - | `*` one row has no measurement here | 5.50661 ± 0.0159465 (W 0.0142833) | - | - | `*` one row has no measurement here |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 13.2708 ± 0.0214127 (W 0.02026) | 19.2308 ± 0.0711375 (W 0.0220369) | 🔵 faer-fork 1.45× faster than `lapack-openblas` |  | 4.03569 ± 0.00461877 (W 0.0154709) | 10.9809 ± 0.0477605 (W 0.0246038) | 🔵 faer-fork 2.72× faster than `lapack-openblas` |  | 2.53092 ± 0.00528219 (W 0.00763362) | 8.68316 ± 0.0125836 (W 0.0162679) | 🔵 faer-fork 3.43× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [in_place]` | 14.5531 ± 0.0672757 (W 0.0245351) | - | - | `*` one row has no measurement here | 4.03869 ± 0.010015 (W 0.00635154) | - | - | `*` one row has no measurement here | 2.36279 ± 0.00339909 (W 0.0071176) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.312508 ± 0.00158492 (W 0.003226) | 0.6655 ± 0.00609699 (W 0.00350782) | 🔵 faer-fork 2.13× faster than `lapack-openblas` |  | 0.116401 ± 0.00058894 (W 0.000389524) | 0.439062 ± 0.00385076 (W 0.00211775) | 🔵 faer-fork 3.77× faster than `lapack-openblas` |  | 0.0884495 ± 0.00131093 (W 0.000426057) | 0.397219 ± 0.00127108 (W 0.00274395) | 🔵 faer-fork 4.49× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [in_place]` | 0.297859 ± 0.00114041 (W 0.00253292) | - | - | `*` one row has no measurement here | 0.0951675 ± 0.000427059 (W 0.000407676) | - | - | `*` one row has no measurement here | 0.062161 ± 0.000252829 (W 0.000345648) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0113765 ± 4.83215e-05 (W 4.23295e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012553 ± 0.000165361 (W 8.43518e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0124935 ± 8.10368e-05 (W 5.91595e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [in_place]` | 0.0099285 ± 0.000101972 (W 4.23653e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011081 ± 8.26696e-05 (W 4.55243e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011141 ± 9.23038e-05 (W 5.90263e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.0479495 ± 0.0002307 (W 0.00021294) | - | - | `*` one row has no measurement here | 0.049838 ± 0.000386065 (W 0.00020015) | - | - | `*` one row has no measurement here | 0.049722 ± 0.000327097 (W 0.000181999) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [in_place]` | 0.0443775 ± 0.000503318 (W 0.000221859) | - | - | `*` one row has no measurement here | 0.0475785 ± 0.00040554 (W 0.000201399) | - | - | `*` one row has no measurement here | 0.047924 ± 0.000259014 (W 0.000155849) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.139845 ± 0.00162412 (W 0.00259053) | - | - | `*` one row has no measurement here | 0.153411 ± 0.000901397 (W 0.0022018) | - | - | `*` one row has no measurement here | 0.164322 ± 0.000885807 (W 0.00173577) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [in_place]` | 0.124786 ± 0.00102369 (W 0.000405977) | - | - | `*` one row has no measurement here | 0.143168 ± 0.00119559 (W 0.00192551) | - | - | `*` one row has no measurement here | 0.150956 ± 0.000839724 (W 0.00147687) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.290482 ± 0.00119401 (W 0.0019758) | - | - | `*` one row has no measurement here | 0.319777 ± 0.00328772 (W 0.00418151) | - | - | `*` one row has no measurement here | 0.33018 ± 0.00319956 (W 0.00382015) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [in_place]` | 0.312572 ± 0.0016657 (W 0.00210802) | - | - | `*` one row has no measurement here | 0.320667 ± 0.00523036 (W 0.00375228) | - | - | `*` one row has no measurement here | 0.320883 ± 0.0037962 (W 0.00365752) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.85495 ± 0.00425351 (W 0.00868934) | - | - | `*` one row has no measurement here | 2.18224 ± 0.00596198 (W 0.00777098) | - | - | `*` one row has no measurement here | 2.11837 ± 0.019275 (W 0.0102326) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [in_place]` | 2.84645 ± 0.0102111 (W 0.00712713) | - | - | `*` one row has no measurement here | 1.94563 ± 0.00899392 (W 0.00781973) | - | - | `*` one row has no measurement here | 1.86174 ± 0.00695659 (W 0.00937519) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.4293 ± 0.148852 (W 0.0337428) | - | - | `*` one row has no measurement here | 12.6039 ± 0.0362977 (W 0.0339851) | - | - | `*` one row has no measurement here | 11.3235 ± 0.0709499 (W 0.020152) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [in_place]` | 22.2382 ± 0.483023 (W 0.018855) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 11.6431 ± 0.0568919 (W 0.021844) | - | - | `*` one row has no measurement here | 10.1253 ± 0.0668044 (W 0.0206833) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.730811 ± 0.00259234 (W 0.00451473) | - | - | `*` one row has no measurement here | 0.50968 ± 0.00898594 (W 0.00296255) | - | - | `*` one row has no measurement here | 0.495796 ± 0.00346308 (W 0.00296957) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [in_place]` | 0.809212 ± 0.00721516 (W 0.00290225) | - | - | `*` one row has no measurement here | 0.486737 ± 0.00368796 (W 0.00341556) | - | - | `*` one row has no measurement here | 0.461802 ± 0.00180478 (W 0.00360855) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 46.8481 ± 0.324029 (W 0.130911) | - | - | `*` one row has no measurement here | 14.4603 ± 0.113887 (W 0.0406905) | - | - | `*` one row has no measurement here | 9.81802 ± 0.0924346 (W 0.0714036) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [in_place]` | 52.0891 ± 0.670693 (W 0.223295) | - | - | `*` one row has no measurement here | 15.4674 ± 0.0794434 (W 0.0303772) | - | - | `*` one row has no measurement here | 10.0729 ± 0.0802914 (W 0.0391665) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 74.2142 ± 0.602731 (W 0.596271) | - | - | `*` one row has no measurement here | 30.4472 ± 0.47361 (W 0.0841731) | - | - | `*` one row has no measurement here | 24.7915 ± 0.0726407 (W 0.0627153) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [in_place]` | 87.4206 ± 0.953522 (W 0.328007) | - | - | `*` one row has no measurement here | 32.5295 ± 0.283657 (W 0.0540297) | - | - | `*` one row has no measurement here | 25.521 ± 0.093129 (W 0.0583953) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.0592 ± 0.00365309 (W 0.00429412) | - | - | `*` one row has no measurement here | 0.651354 ± 0.00148432 (W 0.00240102) | - | - | `*` one row has no measurement here | 0.607071 ± 0.00576052 (W 0.00325756) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [in_place]` | 1.11642 ± 0.0245062 (W 0.00327047) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.627376 ± 0.00204435 (W 0.00238222) | - | - | `*` one row has no measurement here | 0.576949 ± 0.00541328 (W 0.0030087) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003387 ± 0.00011825 (W 4.29015e-05) | 0.0029455 ± 5.22711e-05 (W 5.92287e-05) | 🔴 faer-fork 1.15× slower than `lapack-openblas` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003106 ± 0.000204961 (W 5.01269e-05) | 0.002945 ± 9.24677e-05 (W 4.93024e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.003246 ± 0.000222646 (W 4.50555e-05) | 0.0029355 ± 4.09911e-05 (W 5.09287e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [in_place]` | 0.002795 ± 0.000155872 (W 2.11106e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00254 ± 0.000182349 (W 2.18639e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00269 ± 0.000249683 (W 2.1936e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0165405 ± 0.00105733 (W 8.22124e-05) | 0.0137405 ± 0.00010768 (W 0.000102477) | 🔴 faer-fork 1.20× slower than `lapack-openblas` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.014783 ± 0.00103362 (W 7.364e-05) | 0.0137105 ± 9.41709e-05 (W 9.00707e-05) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0155395 ± 0.0011137 (W 8.99972e-05) | 0.013666 ± 0.00019098 (W 0.000102079) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [in_place]` | 0.014752 ± 0.000959941 (W 4.03162e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.015068 ± 0.00099484 (W 4.2596e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0131295 ± 0.00134219 (W 4.89857e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0327005 ± 0.00129301 (W 0.000114076) | 0.032761 ± 0.000235143 (W 0.000199197) | · | `!` between-start range over 5% | 0.0318245 ± 0.00134687 (W 0.000128966) | 0.032776 ± 0.000154429 (W 8.87952e-05) | · | `!` between-start range over 5% | 0.032891 ± 0.00169821 (W 0.000110859) | 0.0325 ± 7.5101e-05 (W 0.000117725) | · | `!` between-start range over 5% |
| `cholesky/n96/b1 [in_place]` | 0.0280725 ± 0.001691 (W 9.39325e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.027381 ± 0.000953152 (W 6.28884e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0293145 ± 0.00189443 (W 6.47377e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0639345 ± 0.000179392 (W 9.30198e-05) | 0.0638485 ± 0.000452814 (W 0.00023107) | · |  | 0.059591 ± 0.0012759 (W 0.000359651) | 0.071904 ± 0.00081061 (W 0.000987406) | 🔵 faer-fork 1.21× faster than `lapack-openblas` | `!` between-start range over 5% | 0.059601 ± 0.000314601 (W 0.000297006) | 0.07225 ± 0.00159215 (W 0.00121274) | 🔵 faer-fork 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [in_place]` | 0.057968 ± 0.000120919 (W 0.000102438) | - | - | `*` one row has no measurement here | 0.050224 ± 0.00251953 (W 0.00136637) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0529585 ± 0.00160193 (W 0.00066006) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.325673 ± 0.00160669 (W 0.00232754) | 0.369889 ± 0.000863516 (W 0.00284275) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 0.222164 ± 0.00340603 (W 0.00199327) | 0.246489 ± 0.00201166 (W 0.0025859) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 0.212923 ± 0.00355631 (W 0.00202721) | 0.248589 ± 0.00328245 (W 0.00247818) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [in_place]` | 0.296247 ± 0.00411709 (W 0.00259725) | - | - | `*` one row has no measurement here | 0.192329 ± 0.00310442 (W 0.00186111) | - | - | `*` one row has no measurement here | 0.182456 ± 0.00417716 (W 0.00135649) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.07553 ± 0.0137446 (W 0.00366068) | 2.53641 ± 0.00470414 (W 0.00594967) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.942649 ± 0.00646313 (W 0.00322679) | 1.17 ± 0.00575655 (W 0.00461422) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 0.805083 ± 0.00588907 (W 0.00314652) | 1.04058 ± 0.0328741 (W 0.00587063) | 🔵 faer-fork 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [in_place]` | 1.93616 ± 0.00401059 (W 0.00541254) | - | - | `*` one row has no measurement here | 0.821474 ± 0.00400594 (W 0.00414529) | - | - | `*` one row has no measurement here | 0.677688 ± 0.00378643 (W 0.0033094) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000777 ± 9.9482e-06 (W 2.27125e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001012 ± 1.75547e-05 (W 3.65644e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000982 ± 3.07289e-05 (W 2.82083e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001803 ± 1.23396e-05 (W 3.14545e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0023245 ± 2.44193e-05 (W 4.54325e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002369 ± 4.34312e-05 (W 3.65698e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0029855 ± 2.20068e-05 (W 4.45095e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0039875 ± 3.99036e-05 (W 4.11117e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0039775 ± 4.92571e-05 (W 3.65308e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004674 ± 5.07953e-05 (W 5.3922e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005846 ± 9.61249e-05 (W 4.70921e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0060715 ± 4.23588e-05 (W 5.30395e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0126935 ± 3.66642e-05 (W 9.86269e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015824 ± 0.000301398 (W 0.000266005) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.015524 ± 0.000227944 (W 0.000165128) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0441025 ± 0.000672015 (W 0.000335063) | - | - | `*` one row has no measurement here | 0.0400195 ± 0.000473367 (W 0.000695419) | - | - | `*` one row has no measurement here | 0.037901 ± 0.000315963 (W 0.000367629) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008105 ± 4.93383e-05 (W 5.21154e-05) | 0.007564 ± 5.95169e-05 (W 5.81806e-05) | 🔴 faer-fork 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0086865 ± 6.71459e-05 (W 9.04998e-05) | 0.007569 ± 0.000102307 (W 8.14854e-05) | 🔴 faer-fork 1.15× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0086615 ± 5.18099e-05 (W 7.15598e-05) | 0.007494 ± 4.50185e-05 (W 6.09536e-05) | 🔴 faer-fork 1.16× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [in_place]` | 0.0066325 ± 6.2883e-05 (W 6.6309e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007103 ± 6.27707e-05 (W 7.66076e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007158 ± 6.46954e-05 (W 9.01292e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026755 ± 0.000282178 (W 0.000186143) | 0.0292995 ± 0.000268414 (W 8.46436e-05) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  | 0.0276265 ± 0.000141531 (W 0.000108506) | 0.02947 ± 0.000124582 (W 0.000100891) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  | 0.0278115 ± 0.000238856 (W 0.000160383) | 0.02933 ± 0.000157671 (W 9.31494e-05) | 🔵 faer-fork 1.05× faster than `lapack-openblas` |  |
| `solve/n64/b1 [in_place]` | 0.023509 ± 0.000239076 (W 0.000172094) | - | - | `*` one row has no measurement here | 0.024651 ± 0.000148378 (W 0.00010131) | - | - | `*` one row has no measurement here | 0.024405 ± 0.000188341 (W 0.000134077) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069905 ± 0.0018205 (W 0.00247906) | 0.069429 ± 0.00020801 (W 0.00139207) | · | `!` between-start range over 5% | 0.073342 ± 0.000527307 (W 0.0026612) | 0.069354 ± 0.000618418 (W 0.00018639) | 🔴 faer-fork 1.06× slower than `lapack-openblas` (marginal: spread 0.67 of the difference) |  | 0.075751 ± 0.000452463 (W 0.00251705) | 0.0696145 ± 0.000463064 (W 0.000227403) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `solve/n96/b1 [in_place]` | 0.0549625 ± 0.000260841 (W 0.00103878) | - | - | `*` one row has no measurement here | 0.0560045 ± 0.000296835 (W 0.000342196) | - | - | `*` one row has no measurement here | 0.0561245 ± 0.000234309 (W 0.000200015) | - | - | `*` one row has no measurement here |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112294 ± 0.000766166 (W 0.00158904) | 0.135803 ± 0.000320874 (W 0.000345261) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 0.155811 ± 0.000850574 (W 0.000922406) | 0.103067 ± 0.000567635 (W 0.00183385) | 🔴 faer-fork 1.51× slower than `lapack-openblas` |  | 0.158591 ± 0.00163218 (W 0.00096964) | 0.137672 ± 0.00147622 (W 0.00214824) | 🔴 faer-fork 1.15× slower than `lapack-openblas` |  |
| `solve/n128/b1 [in_place]` | 0.104791 ± 0.000660827 (W 0.000757214) | - | - | `*` one row has no measurement here | 0.100247 ± 0.00109093 (W 0.000625608) | - | - | `*` one row has no measurement here | 0.0993305 ± 0.000551972 (W 0.000335259) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.659098 ± 0.00298507 (W 0.00399928) | 0.757016 ± 0.00282269 (W 0.00276493) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 0.483236 ± 0.00301449 (W 0.00254526) | 0.414223 ± 0.00159478 (W 0.0026829) | 🔴 faer-fork 1.17× slower than `lapack-openblas` |  | 0.473286 ± 0.00214324 (W 0.0028202) | 0.379352 ± 0.00628645 (W 0.00366024) | 🔴 faer-fork 1.25× slower than `lapack-openblas` |  |
| `solve/n256/b1 [in_place]` | 0.622121 ± 0.00248466 (W 0.0043202) | - | - | `*` one row has no measurement here | 0.422091 ± 0.00314333 (W 0.00257469) | - | - | `*` one row has no measurement here | 0.397802 ± 0.00268809 (W 0.00222995) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 4.77772 ± 0.0197716 (W 0.0129817) | 4.86874 ± 0.00968662 (W 0.0103748) | · |  | 2.3914 ± 0.00924107 (W 0.00727091) | 2.30614 ± 0.00851683 (W 0.00400227) | · |  | 2.11965 ± 0.0169299 (W 0.00637779) | 1.47842 ± 0.0058465 (W 0.00559547) | 🔴 faer-fork 1.43× slower than `lapack-openblas` |  |
| `solve/n512/b1 [in_place]` | 4.80329 ± 0.0188174 (W 0.0123479) | - | - | `*` one row has no measurement here | 2.16905 ± 0.00984553 (W 0.00753296) | - | - | `*` one row has no measurement here | 1.82911 ± 0.00982151 (W 0.00462102) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.016205 ± 6.34468e-05 (W 7.24545e-05) | 0.015614 ± 0.000214661 (W 0.000123949) | · | dispatch-dominated (row under 20 us) | 0.0168815 ± 0.000140993 (W 0.000103037) | 0.0152835 ± 7.61332e-05 (W 0.000146382) | 🔴 faer-fork 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.016747 ± 0.000162281 (W 8.67658e-05) | 0.0154085 ± 0.000159538 (W 7.91825e-05) | 🔴 faer-fork 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.066734 ± 0.000417501 (W 0.000238346) | 0.059135 ± 0.000588905 (W 0.000304268) | 🔴 faer-fork 1.13× slower than `lapack-openblas` |  | 0.0659375 ± 0.000339035 (W 0.000234166) | 0.058774 ± 0.000976039 (W 0.000154411) | 🔴 faer-fork 1.12× slower than `lapack-openblas` |  | 0.0657025 ± 0.000412572 (W 0.000267655) | 0.058554 ± 0.000164609 (W 0.000199464) | 🔴 faer-fork 1.12× slower than `lapack-openblas` |  |
| `qr_factor/n96/b1` | 0.144579 ± 0.000175208 (W 0.00144354) | 0.166305 ± 0.000451618 (W 0.00163372) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 0.129106 ± 0.00061374 (W 0.000481294) | 0.167276 ± 0.00140751 (W 0.00170532) | 🔵 faer-fork 1.30× faster than `lapack-openblas` |  | 0.127598 ± 0.000538087 (W 0.000401272) | 0.166174 ± 0.000424969 (W 0.00171649) | 🔵 faer-fork 1.30× faster than `lapack-openblas` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.249655 ± 0.00224627 (W 0.00181835) | 0.368902 ± 0.00225711 (W 0.00245211) | 🔵 faer-fork 1.48× faster than `lapack-openblas` |  | 0.200414 ± 0.000929183 (W 0.00142205) | 0.38913 ± 0.00286938 (W 0.00192381) | 🔵 faer-fork 1.94× faster than `lapack-openblas` |  | 0.191171 ± 0.00642296 (W 0.00171253) | 0.393393 ± 0.00276485 (W 0.00214112) | 🔵 faer-fork 2.06× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.27499 ± 0.00329241 (W 0.0042124) | 1.82233 ± 0.00778781 (W 0.00392617) | 🔵 faer-fork 1.43× faster than `lapack-openblas` |  | 0.580147 ± 0.00229276 (W 0.00294092) | 1.42021 ± 0.00638541 (W 0.00375135) | 🔵 faer-fork 2.45× faster than `lapack-openblas` |  | 0.563905 ± 0.0101446 (W 0.00225764) | 1.39479 ± 0.0870324 (W 0.00361952) | 🔵 faer-fork 2.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n512/b1` | 7.63477 ± 0.018535 (W 0.0155883) | 12.2815 ± 0.0489761 (W 0.0177425) | 🔵 faer-fork 1.61× faster than `lapack-openblas` |  | 2.93069 ± 0.00573915 (W 0.00524271) | 7.43726 ± 0.0191394 (W 0.0125741) | 🔵 faer-fork 2.54× faster than `lapack-openblas` |  | 1.76611 ± 0.0223291 (W 0.00393198) | 6.60431 ± 0.0561962 (W 0.0126064) | 🔵 faer-fork 3.74× faster than `lapack-openblas` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.661794 ± 0.00212411 (W 0.00366097) | 0.925239 ± 0.00378109 (W 0.00286375) | 🔵 faer-fork 1.40× faster than `lapack-openblas` |  | 0.518883 ± 0.00146401 (W 0.00281032) | 0.991575 ± 0.00821039 (W 0.0022355) | 🔵 faer-fork 1.91× faster than `lapack-openblas` |  | 0.496086 ± 0.00211815 (W 0.0029451) | 0.998811 ± 0.00597211 (W 0.00267552) | 🔵 faer-fork 2.01× faster than `lapack-openblas` |  |
| `qr_factor/4096x256/b1` | 24.8004 ± 0.0367599 (W 0.0624196) | 38.5495 ± 0.0933947 (W 0.0616577) | 🔵 faer-fork 1.55× faster than `lapack-openblas` |  | 10.823 ± 0.0177777 (W 0.0192272) | 20.0914 ± 0.102566 (W 0.0526974) | 🔵 faer-fork 1.86× faster than `lapack-openblas` |  | 8.44724 ± 0.430396 (W 0.0235438) | 17.6463 ± 0.200737 (W 0.0253835) | 🔵 faer-fork 2.09× faster than `lapack-openblas` | `!` between-start range over 5% |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 25.0697 ± 0.147837 (W 0.108164) | 51.0249 ± 0.131494 (W 0.216744) | 🔵 faer-fork 2.04× faster than `lapack-openblas` |  | 6.5468 ± 0.0606376 (W 0.0201723) | 28.5255 ± 0.525168 (W 0.153479) | 🔵 faer-fork 4.36× faster than `lapack-openblas` |  | 3.57091 ± 0.0135887 (W 0.0070082) | 24.7574 ± 0.0649041 (W 0.045269) | 🔵 faer-fork 6.93× faster than `lapack-openblas` |  |
| `qr_factor/64x1024/b1` | 0.564825 ± 0.00244721 (W 0.00277699) | 1.37881 ± 0.0054522 (W 0.00539815) | 🔵 faer-fork 2.44× faster than `lapack-openblas` |  | 0.197703 ± 0.00108441 (W 0.00175938) | 1.29711 ± 0.00840729 (W 0.00455857) | 🔵 faer-fork 6.56× faster than `lapack-openblas` |  | 0.147811 ± 0.000915295 (W 0.00095481) | 1.31078 ± 0.00330504 (W 0.003494) | 🔵 faer-fork 8.87× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0301265 ± 0.000207878 (W 0.000177807) | - | - | `*` one row has no measurement here | 0.031008 ± 0.000543934 (W 0.000152971) | - | - | `*` one row has no measurement here | 0.0309075 ± 0.000222318 (W 0.000146598) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.108036 ± 0.000467646 (W 0.000972904) | - | - | `*` one row has no measurement here | 0.0999555 ± 0.000780273 (W 0.000438126) | - | - | `*` one row has no measurement here | 0.100968 ± 0.000375182 (W 0.000399159) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.276134 ± 0.00163273 (W 0.00297644) | - | - | `*` one row has no measurement here | 0.228445 ± 0.000478291 (W 0.00270531) | - | - | `*` one row has no measurement here | 0.227003 ± 0.00142357 (W 0.0031443) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.531535 ± 0.00269557 (W 0.00271399) | - | - | `*` one row has no measurement here | 0.393012 ± 0.0031422 (W 0.00274308) | - | - | `*` one row has no measurement here | 0.371328 ± 0.00176073 (W 0.00250651) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 3.08257 ± 0.00911715 (W 0.0059974) | - | - | `*` one row has no measurement here | 1.46205 ± 0.0063753 (W 0.00784289) | - | - | `*` one row has no measurement here | 1.28624 ± 0.0182539 (W 0.00568966) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 19.5983 ± 0.0461316 (W 0.0306679) | - | - | `*` one row has no measurement here | 7.76381 ± 0.00818908 (W 0.018944) | - | - | `*` one row has no measurement here | 5.47366 ± 0.0129905 (W 0.0163201) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.55757 ± 0.00797576 (W 0.00640172) | - | - | `*` one row has no measurement here | 0.97465 ± 0.0121508 (W 0.00343163) | - | - | `*` one row has no measurement here | 0.901097 ± 0.00266189 (W 0.00501802) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 68.9972 ± 0.154738 (W 0.329016) | - | - | `*` one row has no measurement here | 28.4839 ± 0.06302 (W 0.117669) | - | - | `*` one row has no measurement here | 22.5898 ± 0.0662616 (W 0.114725) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 27.7181 ± 0.239523 (W 0.435195) | - | - | `*` one row has no measurement here | 7.57366 ± 0.0250449 (W 0.0198379) | - | - | `*` one row has no measurement here | 4.34092 ± 0.00826727 (W 0.00869227) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.625149 ± 0.00323501 (W 0.00282981) | - | - | `*` one row has no measurement here | 0.25017 ± 0.00139844 (W 0.00168011) | - | - | `*` one row has no measurement here | 0.201906 ± 0.00164768 (W 0.00219065) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0666545 ± 0.00031946 (W 0.000146525) | 0.0738025 ± 0.000566965 (W 0.000113519) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 0.067711 ± 0.000281463 (W 0.000156158) | 0.073417 ± 0.000324492 (W 0.00176347) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.067511 ± 0.000272028 (W 0.00019828) | 0.0732315 ± 0.000453482 (W 0.00184191) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  |
| `svd_values/n32/b1 [in_place]` | 0.066163 ± 0.000193384 (W 0.000969975) | - | - | `*` one row has no measurement here | 0.067445 ± 0.000425197 (W 0.000154001) | - | - | `*` one row has no measurement here | 0.0669445 ± 0.000314679 (W 0.000155579) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.245624 ± 0.000889637 (W 0.0016903) | 0.268115 ± 0.00141157 (W 0.0017771) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.245729 ± 0.00122818 (W 0.00190056) | 0.267058 ± 0.00121185 (W 0.00185608) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.248167 ± 0.000431138 (W 0.00168188) | 0.266627 ± 0.00143288 (W 0.00229439) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  |
| `svd_values/n64/b1 [in_place]` | 0.24094 ± 0.000781886 (W 0.00171349) | - | - | `*` one row has no measurement here | 0.246864 ± 0.00102794 (W 0.00178372) | - | - | `*` one row has no measurement here | 0.247371 ± 0.00119692 (W 0.00157839) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.554914 ± 0.00137699 (W 0.00228083) | 0.658726 ± 0.0023405 (W 0.00257215) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.595414 ± 0.00246162 (W 0.00201151) | 0.657361 ± 0.00295914 (W 0.00202813) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  | 0.608785 ± 0.00158446 (W 0.00216845) | 0.657525 ± 0.00201576 (W 0.00252864) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  |
| `svd_values/n96/b1 [in_place]` | 0.553651 ± 0.00188279 (W 0.00311157) | - | - | `*` one row has no measurement here | 0.586978 ± 0.0030996 (W 0.00241202) | - | - | `*` one row has no measurement here | 0.614089 ± 0.00228632 (W 0.0025241) | - | - | `*` one row has no measurement here |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.01624 ± 0.00347418 (W 0.00292493) | 1.27508 ± 0.00405389 (W 0.00337984) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 1.05823 ± 0.00340158 (W 0.0032699) | 1.34726 ± 0.00559614 (W 0.00380779) | 🔵 faer-fork 1.27× faster than `lapack-openblas` |  | 1.10868 ± 0.0060248 (W 0.00336995) | 1.35364 ± 0.00252708 (W 0.00335305) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  |
| `svd_values/n128/b1 [in_place]` | 1.01942 ± 0.00325386 (W 0.0026786) | - | - | `*` one row has no measurement here | 1.05914 ± 0.00539902 (W 0.00215302) | - | - | `*` one row has no measurement here | 1.10585 ± 0.00683568 (W 0.00356669) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.21677 ± 0.0354422 (W 0.0109909) | 7.51691 ± 0.0136928 (W 0.0148319) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 5.00038 ± 0.0113193 (W 0.0061712) | 7.32033 ± 0.0201399 (W 0.00808161) | 🔵 faer-fork 1.46× faster than `lapack-openblas` |  | 4.9027 ± 0.019127 (W 0.0109626) | 7.31177 ± 0.0601703 (W 0.0086708) | 🔵 faer-fork 1.49× faster than `lapack-openblas` |  |
| `svd_values/n256/b1 [in_place]` | 6.2265 ± 0.02234 (W 0.0142619) | - | - | `*` one row has no measurement here | 4.99869 ± 0.0225506 (W 0.013117) | - | - | `*` one row has no measurement here | 4.89251 ± 0.020338 (W 0.0107823) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 40.0656 ± 0.145992 (W 0.0703867) | 51.7949 ± 0.247841 (W 0.0773176) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  | 21.6238 ± 0.0344088 (W 0.0301828) | 48.1526 ± 0.373355 (W 0.0565465) | 🔵 faer-fork 2.23× faster than `lapack-openblas` |  | 19.5651 ± 0.0326951 (W 0.0218769) | 47.1435 ± 0.364959 (W 0.036918) | 🔵 faer-fork 2.41× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [in_place]` | 40.1291 ± 0.131417 (W 0.0524654) | - | - | `*` one row has no measurement here | 21.6718 ± 0.0568012 (W 0.031971) | - | - | `*` one row has no measurement here | 19.5689 ± 0.0316221 (W 0.0309898) | - | - | `*` one row has no measurement here |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.968882 ± 0.00170211 (W 0.00255104) | 1.54683 ± 0.00756262 (W 0.00433971) | 🔵 faer-fork 1.60× faster than `lapack-openblas` |  | 0.836124 ± 0.00480597 (W 0.0025247) | 1.63015 ± 0.00560814 (W 0.00507629) | 🔵 faer-fork 1.95× faster than `lapack-openblas` |  | 0.80948 ± 0.00125262 (W 0.0032569) | 1.63082 ± 0.00762518 (W 0.00347431) | 🔵 faer-fork 2.01× faster than `lapack-openblas` |  |
| `svd_values/1024x64/b1 [in_place]` | 0.965952 ± 0.00396153 (W 0.00286361) | - | - | `*` one row has no measurement here | 0.83384 ± 0.00455033 (W 0.00272583) | - | - | `*` one row has no measurement here | 0.807593 ± 0.00439537 (W 0.00258456) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 32.4674 ± 0.0586417 (W 0.0985234) | 53.6226 ± 0.464324 (W 0.0790261) | 🔵 faer-fork 1.65× faster than `lapack-openblas` |  | 17.2796 ± 0.0378331 (W 0.0270219) | 35.338 ± 0.411857 (W 0.0504537) | 🔵 faer-fork 2.05× faster than `lapack-openblas` |  | 14.828 ± 0.0362675 (W 0.0391506) | 32.779 ± 0.0962178 (W 0.0507666) | 🔵 faer-fork 2.21× faster than `lapack-openblas` |  |
| `svd_values/4096x256/b1 [in_place]` | 32.4497 ± 0.125853 (W 0.0483052) | - | - | `*` one row has no measurement here | 17.2513 ± 0.0246096 (W 0.0273042) | - | - | `*` one row has no measurement here | 14.8725 ± 0.0792088 (W 0.0322939) | - | - | `*` one row has no measurement here |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 38.3491 ± 0.0847148 (W 0.0747136) | 88.9158 ± 1.40348 (W 1.15894) | 🔵 faer-fork 2.32× faster than `lapack-openblas` |  | 23.0665 ± 0.0446511 (W 0.0391485) | 64.8054 ± 0.942837 (W 0.526743) | 🔵 faer-fork 2.81× faster than `lapack-openblas` |  | 20.5571 ± 0.0372915 (W 0.0487964) | 60.7158 ± 0.194543 (W 0.0976715) | 🔵 faer-fork 2.95× faster than `lapack-openblas` |  |
| `svd_values/256x4096/b1 [in_place]` | 38.3608 ± 0.123449 (W 0.0770153) | - | - | `*` one row has no measurement here | 23.0117 ± 0.0603212 (W 0.0318591) | - | - | `*` one row has no measurement here | 20.5822 ± 0.0288391 (W 0.0344739) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.0354 ± 0.00542021 (W 0.00385554) | 2.16105 ± 0.0152771 (W 0.0115185) | 🔵 faer-fork 2.09× faster than `lapack-openblas` |  | 0.905507 ± 0.00554445 (W 0.00531914) | 2.18829 ± 0.0146426 (W 0.00698951) | 🔵 faer-fork 2.42× faster than `lapack-openblas` |  | 0.875147 ± 0.00313036 (W 0.00483015) | 2.20751 ± 0.0116023 (W 0.00558024) | 🔵 faer-fork 2.52× faster than `lapack-openblas` |  |
| `svd_values/64x1024/b1 [in_place]` | 1.03097 ± 0.00315111 (W 0.00481085) | - | - | `*` one row has no measurement here | 0.900678 ± 0.00349442 (W 0.00679987) | - | - | `*` one row has no measurement here | 0.873115 ± 0.0049047 (W 0.00490097) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.171454 ± 0.00544998 (W 0.00157513) | 0.177 ± 0.000683402 (W 0.00199861) | · | `!` between-start range over 5% | 0.173338 ± 0.00294695 (W 0.000555816) | 0.178297 ± 0.000710405 (W 0.00161572) | · |  | 0.172967 ± 0.0079574 (W 0.00107631) | 0.177886 ± 0.00111424 (W 0.00188448) | · | `!` between-start range over 5% |
| `svd_thin/n32/b1 [in_place]` | 0.170402 ± 0.000463657 (W 0.00157479) | - | - | `*` one row has no measurement here | 0.172967 ± 0.011241 (W 0.000914971) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.1717 ± 0.000790892 (W 0.000275035) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.907898 ± 0.00151711 (W 0.00150373) | 0.629277 ± 0.00193081 (W 0.00228731) | 🔴 faer-fork 1.44× slower than `lapack-openblas` |  | 0.905137 ± 0.0137345 (W 0.00292361) | 0.62762 ± 0.00331757 (W 0.00196532) | 🔴 faer-fork 1.44× slower than `lapack-openblas` |  | 0.908156 ± 0.00118829 (W 0.002535) | 0.631668 ± 0.000877705 (W 0.0016776) | 🔴 faer-fork 1.44× slower than `lapack-openblas` |  |
| `svd_thin/n64/b1 [in_place]` | 0.905967 ± 0.00377454 (W 0.00212155) | - | - | `*` one row has no measurement here | 0.889393 ± 0.00301985 (W 0.00179198) | - | - | `*` one row has no measurement here | 0.889628 ± 0.00251299 (W 0.00208658) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.03439 ± 0.00524587 (W 0.00215171) | 1.48655 ± 0.00182446 (W 0.00467153) | 🔴 faer-fork 1.37× slower than `lapack-openblas` |  | 1.97955 ± 0.00684303 (W 0.00311344) | 1.46751 ± 0.00633028 (W 0.00380151) | 🔴 faer-fork 1.35× slower than `lapack-openblas` |  | 2.00253 ± 0.00303522 (W 0.00204541) | 1.47627 ± 0.00408849 (W 0.00241716) | 🔴 faer-fork 1.36× slower than `lapack-openblas` |  |
| `svd_thin/n96/b1 [in_place]` | 2.03319 ± 0.00394703 (W 0.00380768) | - | - | `*` one row has no measurement here | 1.97472 ± 0.00611505 (W 0.00230664) | - | - | `*` one row has no measurement here | 1.99507 ± 0.00318233 (W 0.00179629) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.3861 ± 0.00705333 (W 0.00511063) | 3.00562 ± 0.01006 (W 0.00974732) | 🔴 faer-fork 1.13× slower than `lapack-openblas` |  | 2.46275 ± 0.0114704 (W 0.0029583) | 2.97274 ± 0.00574708 (W 0.00686847) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 2.45568 ± 0.00927562 (W 0.00669504) | 2.94885 ± 0.00964153 (W 0.00600072) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  |
| `svd_thin/n128/b1 [in_place]` | 3.37441 ± 0.0282948 (W 0.00726246) | - | - | `*` one row has no measurement here | 2.46687 ± 0.00463462 (W 0.00503712) | - | - | `*` one row has no measurement here | 2.45266 ± 0.00843903 (W 0.0066067) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 16.8418 ± 0.0902413 (W 0.0236244) | 16.8279 ± 0.0793335 (W 0.0195591) | · |  | 10.2821 ± 0.0172886 (W 0.00869551) | 14.3409 ± 0.0396815 (W 0.013297) | 🔵 faer-fork 1.39× faster than `lapack-openblas` |  | 9.7373 ± 0.0455088 (W 0.0176417) | 13.9237 ± 0.0347846 (W 0.0221154) | 🔵 faer-fork 1.43× faster than `lapack-openblas` |  |
| `svd_thin/n256/b1 [in_place]` | 16.8268 ± 0.0455318 (W 0.0230002) | - | - | `*` one row has no measurement here | 10.2784 ± 0.0124206 (W 0.015161) | - | - | `*` one row has no measurement here | 9.69985 ± 0.0300466 (W 0.0148308) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 94.1536 ± 0.182444 (W 0.102387) | 116.164 ± 0.685936 (W 0.324312) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 40.2833 ± 0.100001 (W 0.0435524) | 88.2886 ± 0.346137 (W 0.18637) | 🔵 faer-fork 2.19× faster than `lapack-openblas` |  | 34.3962 ± 0.0631028 (W 0.0365946) | 82.6584 ± 0.434674 (W 0.135166) | 🔵 faer-fork 2.40× faster than `lapack-openblas` |  |
| `svd_thin/n512/b1 [in_place]` | 93.9841 ± 0.148909 (W 0.108133) | - | - | `*` one row has no measurement here | 40.1549 ± 0.0417453 (W 0.0415627) | - | - | `*` one row has no measurement here | 34.3264 ± 0.0383514 (W 0.0517747) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.24161 ± 0.00760428 (W 0.00554849) | 3.20714 ± 0.0104466 (W 0.00814878) | 🔵 faer-fork 1.43× faster than `lapack-openblas` |  | 1.70967 ± 0.00623875 (W 0.0036177) | 3.04772 ± 0.0276922 (W 0.00659613) | 🔵 faer-fork 1.78× faster than `lapack-openblas` |  | 1.61692 ± 0.00613732 (W 0.00557112) | 3.00753 ± 0.0262486 (W 0.00928661) | 🔵 faer-fork 1.86× faster than `lapack-openblas` |  |
| `svd_thin/1024x64/b1 [in_place]` | 2.22874 ± 0.00310693 (W 0.00557691) | - | - | `*` one row has no measurement here | 1.69405 ± 0.00716733 (W 0.00435735) | - | - | `*` one row has no measurement here | 1.59837 ± 0.00828846 (W 0.00651969) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 80.6064 ± 0.100543 (W 0.388349) | 119.759 ± 0.129955 (W 0.375733) | 🔵 faer-fork 1.49× faster than `lapack-openblas` |  | 34.3264 ± 0.0644136 (W 0.0844285) | 65.9577 ± 0.0823016 (W 0.112204) | 🔵 faer-fork 1.92× faster than `lapack-openblas` |  | 28.3298 ± 0.0469257 (W 0.14102) | 58.8875 ± 0.373105 (W 0.0717182) | 🔵 faer-fork 2.08× faster than `lapack-openblas` |  |
| `svd_thin/4096x256/b1 [in_place]` | 80.2127 ± 0.107947 (W 0.276921) | - | - | `*` one row has no measurement here | 34.2085 ± 0.06691 (W 0.0679746) | - | - | `*` one row has no measurement here | 28.1217 ± 0.0467828 (W 0.0524142) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 85.9119 ± 0.139309 (W 0.172739) | 192.461 ± 1.86169 (W 1.15024) | 🔵 faer-fork 2.24× faster than `lapack-openblas` |  | 39.7841 ± 0.0817494 (W 0.180529) | 127.798 ± 1.81122 (W 0.829455) | 🔵 faer-fork 3.21× faster than `lapack-openblas` |  | 33.6797 ± 0.0777061 (W 0.0848769) | 118.628 ± 1.72358 (W 1.21106) | 🔵 faer-fork 3.52× faster than `lapack-openblas` |  |
| `svd_thin/256x4096/b1 [in_place]` | 85.4397 ± 0.187374 (W 0.506134) | - | - | `*` one row has no measurement here | 39.5801 ± 0.0391209 (W 0.0764005) | - | - | `*` one row has no measurement here | 33.4813 ± 0.0834305 (W 0.0610393) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.3194 ± 0.00909365 (W 0.0064814) | 4.51842 ± 0.0297557 (W 0.0147225) | 🔵 faer-fork 1.95× faster than `lapack-openblas` |  | 1.76913 ± 0.00883987 (W 0.00524025) | 4.17086 ± 0.0256042 (W 0.00965708) | 🔵 faer-fork 2.36× faster than `lapack-openblas` |  | 1.68495 ± 0.0109704 (W 0.0045703) | 4.15245 ± 0.0307091 (W 0.0102738) | 🔵 faer-fork 2.46× faster than `lapack-openblas` |  |
| `svd_thin/64x1024/b1 [in_place]` | 2.29982 ± 0.00638822 (W 0.00797573) | - | - | `*` one row has no measurement here | 1.75394 ± 0.0122794 (W 0.00556569) | - | - | `*` one row has no measurement here | 1.65875 ± 0.00868588 (W 0.00546842) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.11285 ± 0.000399436 (W 0.000380116) | 0.121231 ± 0.000911368 (W 0.000883048) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  | 0.113576 ± 0.000654345 (W 0.000253344) | 0.106509 ± 0.000443563 (W 0.00103025) | 🔴 faer-fork 1.07× slower than `lapack-openblas` |  | 0.113772 ± 0.000600976 (W 0.00022862) | 0.104584 ± 0.000417174 (W 0.000454885) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `eigh/n32/b1 [in_place]` | 0.112324 ± 0.000189867 (W 0.000414492) | - | - | `*` one row has no measurement here | 0.113421 ± 0.000656664 (W 0.000289651) | - | - | `*` one row has no measurement here | 0.113246 ± 0.000339702 (W 0.000169315) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.495922 ± 0.00263243 (W 0.00227501) | 0.431029 ± 0.00138956 (W 0.0019714) | 🔴 faer-fork 1.15× slower than `lapack-openblas` |  | 0.486781 ± 0.00210408 (W 0.00218535) | 0.362139 ± 0.00101537 (W 0.00206053) | 🔴 faer-fork 1.34× slower than `lapack-openblas` |  | 0.487119 ± 0.00180513 (W 0.00244779) | 0.354249 ± 0.00072304 (W 0.00223685) | 🔴 faer-fork 1.38× slower than `lapack-openblas` |  |
| `eigh/n64/b1 [in_place]` | 0.493523 ± 0.00217949 (W 0.00231203) | - | - | `*` one row has no measurement here | 0.485629 ± 0.00304451 (W 0.00211186) | - | - | `*` one row has no measurement here | 0.48581 ± 0.00181259 (W 0.00237553) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.21885 ± 0.00395157 (W 0.00366785) | 0.956967 ± 0.00164532 (W 0.00197424) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 1.18303 ± 0.00357692 (W 0.00369288) | 0.784242 ± 0.00281921 (W 0.00231254) | 🔴 faer-fork 1.51× slower than `lapack-openblas` |  | 1.18787 ± 0.00239172 (W 0.0049444) | 0.758935 ± 0.00221158 (W 0.0023958) | 🔴 faer-fork 1.57× slower than `lapack-openblas` |  |
| `eigh/n96/b1 [in_place]` | 1.20381 ± 0.00384028 (W 0.00321329) | - | - | `*` one row has no measurement here | 1.16275 ± 0.00384814 (W 0.0030167) | - | - | `*` one row has no measurement here | 1.15963 ± 0.00318029 (W 0.00272285) | - | - | `*` one row has no measurement here |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.32663 ± 0.00530403 (W 0.00416809) | 1.79147 ± 0.00560258 (W 0.0079042) | 🔴 faer-fork 1.30× slower than `lapack-openblas` |  | 2.21818 ± 0.00698894 (W 0.00342555) | 1.45732 ± 0.00450418 (W 0.00492857) | 🔴 faer-fork 1.52× slower than `lapack-openblas` |  | 2.20523 ± 0.0081775 (W 0.00530685) | 1.38994 ± 0.00513917 (W 0.00359174) | 🔴 faer-fork 1.59× slower than `lapack-openblas` |  |
| `eigh/n128/b1 [in_place]` | 2.33223 ± 0.0101411 (W 0.00612039) | - | - | `*` one row has no measurement here | 2.20118 ± 0.00566232 (W 0.00271432) | - | - | `*` one row has no measurement here | 2.19464 ± 0.00722568 (W 0.00525958) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.0476 ± 0.0477715 (W 0.0174894) | 8.67686 ± 0.0111353 (W 0.0199888) | 🔴 faer-fork 1.16× slower than `lapack-openblas` |  | 6.34969 ± 0.0200459 (W 0.00757379) | 5.72496 ± 0.0182292 (W 0.00765948) | 🔴 faer-fork 1.11× slower than `lapack-openblas` |  | 6.12225 ± 0.0246737 (W 0.0140331) | 5.29398 ± 0.019428 (W 0.00771738) | 🔴 faer-fork 1.16× slower than `lapack-openblas` |  |
| `eigh/n256/b1 [in_place]` | 10.0432 ± 0.0457491 (W 0.0199491) | - | - | `*` one row has no measurement here | 6.32728 ± 0.0163356 (W 0.0108801) | - | - | `*` one row has no measurement here | 6.08304 ± 0.00636629 (W 0.00808846) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 49.9804 ± 0.275556 (W 0.211125) | 49.1587 ± 0.245639 (W 0.223153) | · |  | 23.5142 ± 0.189236 (W 0.200366) | 26.3671 ± 0.0755468 (W 0.0509328) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  | 20.973 ± 0.0389538 (W 0.0135486) | 22.3305 ± 0.132392 (W 0.0324934) | 🔵 faer-fork 1.06× faster than `lapack-openblas` |  |
| `eigh/n512/b1 [in_place]` | 49.7326 ± 0.248484 (W 0.06723) | - | - | `*` one row has no measurement here | 23.3771 ± 0.0642033 (W 0.0192484) | - | - | `*` one row has no measurement here | 20.9183 ± 0.0401364 (W 0.0191203) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008571 ± 7.30525e-05 (W 7.80834e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0064975 ± 0.000133047 (W 0.000188588) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0057905 ± 7.14255e-05 (W 8.61696e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008526 ± 4.96655e-05 (W 4.73329e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006462 ± 0.000132214 (W 0.000165528) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.005866 ± 8.93682e-05 (W 9.69739e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.0410865 ± 0.000151775 (W 0.000184853) | - | - | `*` one row has no measurement here | 0.0195615 ± 0.000105538 (W 0.000226006) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014787 ± 6.52301e-05 (W 0.000120471) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0405955 ± 0.000235557 (W 7.40759e-05) | - | - | `*` one row has no measurement here | 0.019606 ± 0.000172343 (W 0.00023026) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014898 ± 7.48331e-05 (W 0.000144942) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.124958 ± 0.00052172 (W 0.0012158) | - | - | `*` one row has no measurement here | 0.044548 ± 0.00030519 (W 0.000262866) | - | - | `*` one row has no measurement here | 0.030331 ± 0.000245077 (W 0.000275046) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.124507 ± 0.000182461 (W 0.000671392) | - | - | `*` one row has no measurement here | 0.0443075 ± 0.000173732 (W 0.000364524) | - | - | `*` one row has no measurement here | 0.030507 ± 0.000155641 (W 0.000303479) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.25712 ± 0.00107903 (W 0.00220209) | - | - | `*` one row has no measurement here | 0.084372 ± 0.000457447 (W 0.000337953) | - | - | `*` one row has no measurement here | 0.056731 ± 0.00101686 (W 0.00109571) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.257284 ± 0.00156704 (W 0.0019256) | - | - | `*` one row has no measurement here | 0.084097 ± 0.000186573 (W 0.00108381) | - | - | `*` one row has no measurement here | 0.0570515 ± 0.000645995 (W 0.000992362) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.8858 ± 0.00542485 (W 0.00452445) | - | - | `*` one row has no measurement here | 0.527448 ± 0.00442036 (W 0.00239215) | - | - | `*` one row has no measurement here | 0.290031 ± 0.00350568 (W 0.00210867) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.87803 ± 0.00499591 (W 0.00725387) | - | - | `*` one row has no measurement here | 0.528006 ± 0.00259358 (W 0.00202718) | - | - | `*` one row has no measurement here | 0.292596 ± 0.002446 (W 0.00153593) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.8601 ± 0.0404799 (W 0.0380275) | - | - | `*` one row has no measurement here | 4.18313 ± 0.0119112 (W 0.00735013) | - | - | `*` one row has no measurement here | 2.29313 ± 0.00968017 (W 0.00840827) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.8726 ± 0.101563 (W 0.0327985) | - | - | `*` one row has no measurement here | 4.18434 ± 0.014043 (W 0.0073529) | - | - | `*` one row has no measurement here | 2.28847 ± 0.0123083 (W 0.00887448) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.59256 ± 0.00287267 (W 0.00351784) | - | - | `*` one row has no measurement here | 0.204091 ± 0.00145218 (W 0.000866391) | - | - | `*` one row has no measurement here | 0.127964 ± 0.0100096 (W 0.00173265) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.595668 ± 0.00367943 (W 0.00382683) | - | - | `*` one row has no measurement here | 0.202263 ± 0.0014109 (W 0.00102585) | - | - | `*` one row has no measurement here | 0.128309 ± 0.00268712 (W 0.00132172) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.7141 ± 0.109193 (W 0.076419) | - | - | `*` one row has no measurement here | 11.1306 ± 0.0297804 (W 0.0226246) | - | - | `*` one row has no measurement here | 8.84348 ± 0.0183881 (W 0.0260069) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.7567 ± 0.041437 (W 0.0776134) | - | - | `*` one row has no measurement here | 11.131 ± 0.0290488 (W 0.0152012) | - | - | `*` one row has no measurement here | 8.84765 ± 0.0195104 (W 0.0205091) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.014647 ± 0.000114724 (W 5.8562e-05) | 0.012493 ± 7.18621e-05 (W 9.7676e-05) | 🔴 faer-fork 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0148025 ± 6.42983e-05 (W 8.54278e-05) | 0.012508 ± 5.92748e-05 (W 0.000106642) | 🔴 faer-fork 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.014738 ± 6.34949e-05 (W 7.3889e-05) | 0.012428 ± 2.85774e-05 (W 5.48389e-05) | 🔴 faer-fork 1.19× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [in_place]` | 0.011216 ± 0.000110212 (W 3.30238e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0112555 ± 5.99347e-05 (W 7.2791e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011206 ± 3.86868e-05 (W 6.23891e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0626215 ± 0.000210397 (W 0.000215351) | 0.063058 ± 0.000388436 (W 0.000479108) | · |  | 0.0635985 ± 0.00024087 (W 0.000181287) | 0.063173 ± 0.000300853 (W 0.00184171) | · |  | 0.067125 ± 0.000300888 (W 0.000312547) | 0.0634285 ± 0.00039073 (W 0.000807937) | 🔴 faer-fork 1.06× slower than `lapack-openblas` |  |
| `lu/n64/b1 [in_place]` | 0.067455 ± 0.000344417 (W 0.000141515) | - | - | `*` one row has no measurement here | 0.062251 ± 0.000974777 (W 0.00109592) | - | - | `*` one row has no measurement here | 0.0645705 ± 0.000215766 (W 0.000217644) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.214354 ± 0.0020193 (W 0.00246444) | 0.168649 ± 0.000803977 (W 0.00159277) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 0.211338 ± 0.00307435 (W 0.00188107) | 0.168278 ± 0.000421308 (W 0.00224717) | 🔴 faer-fork 1.26× slower than `lapack-openblas` |  | 0.215791 ± 0.00190354 (W 0.00246502) | 0.168424 ± 0.000710602 (W 0.00202069) | 🔴 faer-fork 1.28× slower than `lapack-openblas` |  |
| `lu/n96/b1 [in_place]` | 0.17483 ± 0.000546839 (W 0.00183874) | - | - | `*` one row has no measurement here | 0.157483 ± 0.00212888 (W 0.00228088) | - | - | `*` one row has no measurement here | 0.149033 ± 0.00104957 (W 0.000450663) | - | - | `*` one row has no measurement here |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.449553 ± 0.00488886 (W 0.00305199) | 0.401382 ± 0.00300961 (W 0.00424167) | 🔴 faer-fork 1.12× slower than `lapack-openblas` |  | 0.412028 ± 0.00159012 (W 0.00294836) | 0.290342 ± 0.00148499 (W 0.00273421) | 🔴 faer-fork 1.42× slower than `lapack-openblas` |  | 0.405983 ± 0.00186342 (W 0.00272341) | 0.278846 ± 0.00184316 (W 0.00311348) | 🔴 faer-fork 1.46× slower than `lapack-openblas` |  |
| `lu/n128/b1 [in_place]` | 0.362837 ± 0.0011853 (W 0.00244959) | - | - | `*` one row has no measurement here | 0.275518 ± 0.00143528 (W 0.00259081) | - | - | `*` one row has no measurement here | 0.261833 ± 0.00142965 (W 0.00204482) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 2.78271 ± 0.0070547 (W 0.00901971) | 2.67539 ± 0.0066737 (W 0.0065322) | · |  | 1.96379 ± 0.00788631 (W 0.00508664) | 1.60317 ± 0.00628033 (W 0.00383744) | 🔴 faer-fork 1.22× slower than `lapack-openblas` |  | 1.83534 ± 0.0153834 (W 0.00678254) | 1.23232 ± 0.00425239 (W 0.00480642) | 🔴 faer-fork 1.49× slower than `lapack-openblas` |  |
| `lu/n256/b1 [in_place]` | 2.31587 ± 0.00794231 (W 0.00439332) | - | - | `*` one row has no measurement here | 1.21035 ± 0.00395269 (W 0.00365979) | - | - | `*` one row has no measurement here | 1.11641 ± 0.0198354 (W 0.00572314) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 18.1237 ± 0.062889 (W 0.0360789) | 17.9237 ± 0.0563811 (W 0.0384903) | · |  | 9.92021 ± 0.0896875 (W 0.0258636) | 6.95186 ± 0.0223601 (W 0.0151644) | 🔴 faer-fork 1.43× slower than `lapack-openblas` |  | 8.43833 ± 0.0322028 (W 0.0239684) | 4.74547 ± 0.0985851 (W 0.0115279) | 🔴 faer-fork 1.78× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [in_place]` | 15.6533 ± 0.0472073 (W 0.0528953) | - | - | `*` one row has no measurement here | 5.71471 ± 0.0138895 (W 0.0119972) | - | - | `*` one row has no measurement here | 4.35067 ± 0.015686 (W 0.00656903) | - | - | `*` one row has no measurement here |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 1.04709 ± 0.000938878 (W 0.00320833) | 1.19941 ± 0.010267 (W 0.00476616) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 0.803101 ± 0.00283485 (W 0.00278586) | 0.910275 ± 0.00884567 (W 0.00207146) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  | 0.75389 ± 0.0044306 (W 0.00181313) | 0.802302 ± 0.0130253 (W 0.00250101) | 🔵 faer-fork 1.06× faster than `lapack-openblas` (marginal: spread 0.60 of the difference) |  |
| `lu/1024x64/b1 [in_place]` | 1.19691 ± 0.00324181 (W 0.00337323) | - | - | `*` one row has no measurement here | 0.737461 ± 0.00237524 (W 0.00378118) | - | - | `*` one row has no measurement here | 0.668223 ± 0.00287716 (W 0.0041026) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 47.1045 ± 0.176055 (W 0.114684) | 61.8119 ± 1.69942 (W 0.211555) | 🔵 faer-fork 1.31× faster than `lapack-openblas` | `!` between-start range over 5% | 23.0452 ± 0.106097 (W 0.102461) | 39.0194 ± 0.0751434 (W 0.0785493) | 🔵 faer-fork 1.69× faster than `lapack-openblas` |  | 18.5859 ± 0.0679483 (W 0.0623058) | 28.9504 ± 0.0882387 (W 0.0747444) | 🔵 faer-fork 1.56× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [in_place]` | 51.5307 ± 0.261768 (W 0.125174) | - | - | `*` one row has no measurement here | 20.4535 ± 0.0715121 (W 0.0702509) | - | - | `*` one row has no measurement here | 15.4439 ± 0.115246 (W 0.0464038) | - | - | `*` one row has no measurement here |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 46.0243 ± 0.174221 (W 0.259737) | 70.5582 ± 2.33349 (W 0.195694) | 🔵 faer-fork 1.53× faster than `lapack-openblas` | `!` between-start range over 5% | 17.1249 ± 0.0718778 (W 0.032462) | 45.2926 ± 1.99194 (W 0.0525172) | 🔵 faer-fork 2.64× faster than `lapack-openblas` | `!` between-start range over 5% | 11.3785 ± 0.0537191 (W 0.0501343) | 38.2515 ± 0.0754614 (W 0.0645262) | 🔵 faer-fork 3.36× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [in_place]` | 140.028 ± 1.69301 (W 0.247071) | - | - | `*` one row has no measurement here | 37.3929 ± 0.470199 (W 0.0530647) | - | - | `*` one row has no measurement here | 20.4991 ± 0.159517 (W 0.0435045) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 1.00747 ± 0.00753569 (W 0.00458805) | 1.53305 ± 0.00986715 (W 0.00526595) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  | 0.419627 ± 0.0395245 (W 0.0397975) | 1.05428 ± 0.0189184 (W 0.00134976) | 🔵 faer-fork 2.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 0.364941 ± 0.00318765 (W 0.00238532) | 0.933193 ± 0.0210888 (W 0.00224828) | 🔵 faer-fork 2.56× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [in_place]` | 3.77617 ± 0.0164706 (W 0.00816505) | - | - | `*` one row has no measurement here | 1.11397 ± 0.0085183 (W 0.00637906) | - | - | `*` one row has no measurement here | 0.654223 ± 0.00791254 (W 0.00418868) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.019502 ± 0.00010568 (W 0.000113773) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.020819 ± 0.000135824 (W 0.000114789) | - | - | `*` one row has no measurement here | 0.0206585 ± 0.000101043 (W 0.000132234) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1 [in_place]` | 0.015268 ± 0.000165768 (W 0.00010309) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0168915 ± 0.000175587 (W 9.14228e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0166865 ± 0.00186694 (W 8.72031e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.10239 ± 0.00436376 (W 0.00103718) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.107389 ± 0.000797384 (W 0.000379656) | - | - | `*` one row has no measurement here | 0.112409 ± 0.000862396 (W 0.000716377) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [in_place]` | 0.107084 ± 0.000592806 (W 0.00167591) | - | - | `*` one row has no measurement here | 0.103307 ± 0.000801738 (W 0.000661912) | - | - | `*` one row has no measurement here | 0.108643 ± 0.000805908 (W 0.000797879) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.336759 ± 0.00150949 (W 0.00220495) | - | - | `*` one row has no measurement here | 0.304468 ± 0.00398959 (W 0.00247872) | - | - | `*` one row has no measurement here | 0.308089 ± 0.00254715 (W 0.00239065) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [in_place]` | 0.298903 ± 0.00066827 (W 0.00166895) | - | - | `*` one row has no measurement here | 0.244335 ± 0.00198034 (W 0.0019825) | - | - | `*` one row has no measurement here | 0.243594 ± 0.0025821 (W 0.00229535) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.888569 ± 0.00773747 (W 0.00531271) | - | - | `*` one row has no measurement here | 0.721652 ± 0.00427534 (W 0.00538988) | - | - | `*` one row has no measurement here | 0.707849 ± 0.00516076 (W 0.00488324) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [in_place]` | 0.808164 ± 0.0125537 (W 0.00688865) | - | - | `*` one row has no measurement here | 0.592704 ± 0.00532964 (W 0.00525872) | - | - | `*` one row has no measurement here | 0.572483 ± 0.00491837 (W 0.00436995) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 6.54324 ± 0.0341519 (W 0.0252592) | - | - | `*` one row has no measurement here | 4.08391 ± 0.0180549 (W 0.00913117) | - | - | `*` one row has no measurement here | 3.74348 ± 0.0179508 (W 0.0106149) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [in_place]` | 6.01429 ± 0.0371585 (W 0.0158201) | - | - | `*` one row has no measurement here | 3.33926 ± 0.0134572 (W 0.00865456) | - | - | `*` one row has no measurement here | 2.96881 ± 0.0143209 (W 0.0083378) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 43.888 ± 0.21045 (W 0.0836236) | - | - | `*` one row has no measurement here | 20.7333 ± 0.231182 (W 0.0609014) | - | - | `*` one row has no measurement here | 17.0571 ± 0.121624 (W 0.0342084) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [in_place]` | 41.213 ± 0.0894466 (W 0.104294) | - | - | `*` one row has no measurement here | 16.6304 ± 0.0736254 (W 0.0362063) | - | - | `*` one row has no measurement here | 12.9495 ± 0.0742207 (W 0.031684) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.78035 ± 0.00472892 (W 0.00595219) | - | - | `*` one row has no measurement here | 0.936166 ± 0.00749913 (W 0.0038746) | - | - | `*` one row has no measurement here | 0.820235 ± 0.00473892 (W 0.00416117) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [in_place]` | 1.91672 ± 0.0055802 (W 0.00621995) | - | - | `*` one row has no measurement here | 0.858535 ± 0.00899673 (W 0.00351295) | - | - | `*` one row has no measurement here | 0.726977 ± 0.0158721 (W 0.00377137) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 147.91 ± 0.628985 (W 0.852838) | - | - | `*` one row has no measurement here | 52.1122 ± 0.278148 (W 0.16419) | - | - | `*` one row has no measurement here | 28.9238 ± 0.163809 (W 0.0854545) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [in_place]` | 152.761 ± 0.973136 (W 0.483682) | - | - | `*` one row has no measurement here | 49.9443 ± 0.187965 (W 0.19189) | - | - | `*` one row has no measurement here | 25.7731 ± 0.40774 (W 0.261619) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 219.13 ± 0.893036 (W 1.1645) | - | - | `*` one row has no measurement here | 86.2409 ± 0.264741 (W 0.606664) | - | - | `*` one row has no measurement here | 53.7844 ± 0.321099 (W 0.154653) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [in_place]` | 149.285 ± 0.587171 (W 0.662465) | - | - | `*` one row has no measurement here | 47.0003 ± 0.111374 (W 0.0999507) | - | - | `*` one row has no measurement here | 23.1666 ± 0.136641 (W 0.0861973) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.41419 ± 0.0198695 (W 0.00959144) | - | - | `*` one row has no measurement here | 1.35486 ± 0.00467428 (W 0.00311461) | - | - | `*` one row has no measurement here | 1.21824 ± 0.0137848 (W 0.00483322) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [in_place]` | 1.6637 ± 0.00691261 (W 0.00573976) | - | - | `*` one row has no measurement here | 0.734094 ± 0.00544273 (W 0.00795831) | - | - | `*` one row has no measurement here | 0.609231 ± 0.0126491 (W 0.00341105) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.005019 ± 6.31836e-05 (W 5.22899e-05) | 0.0058105 ± 7.09753e-05 (W 3.29627e-05) | 🔵 faer-fork 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.005014 ± 3.07831e-05 (W 6.73442e-05) | 0.005841 ± 3.20936e-05 (W 0.000219461) | 🔵 faer-fork 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0050745 ± 7.5465e-05 (W 6.2551e-05) | 0.0058305 ± 4.57839e-05 (W 7.661e-05) | 🔵 faer-fork 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [in_place]` | 0.0127985 ± 9.10906e-05 (W 3.93318e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012784 ± 0.000105433 (W 2.47564e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012754 ± 4.49463e-05 (W 2.94648e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0298455 ± 0.000181614 (W 0.000104788) | 0.0357415 ± 0.000158969 (W 0.000735181) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.0299005 ± 0.000132636 (W 0.00011296) | 0.0393635 ± 0.000380935 (W 0.000569182) | 🔵 faer-fork 1.32× faster than `lapack-openblas` |  | 0.0298455 ± 0.000134537 (W 0.000133991) | 0.040666 ± 0.000697066 (W 0.000638203) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  |
| `cholesky/n64/b1 [in_place]` | 0.101519 ± 0.000401121 (W 0.00109208) | - | - | `*` one row has no measurement here | 0.101299 ± 0.000408504 (W 0.00012827) | - | - | `*` one row has no measurement here | 0.100798 ± 0.000313861 (W 0.000232399) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.085529 ± 0.000381813 (W 0.00147366) | 0.086887 ± 0.000414637 (W 0.00163087) | · |  | 0.079127 ± 0.000307847 (W 0.000418082) | 0.087178 ± 0.000942604 (W 0.00094315) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  | 0.079538 ± 0.000136764 (W 0.000325838) | 0.0916905 ± 0.000446552 (W 0.00186023) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [in_place]` | 0.195253 ± 0.000792739 (W 0.00150036) | - | - | `*` one row has no measurement here | 0.188296 ± 0.000549059 (W 0.00155849) | - | - | `*` one row has no measurement here | 0.188816 ± 0.000293336 (W 0.00141849) | - | - | `*` one row has no measurement here |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.188011 ± 0.00122797 (W 0.00143502) | 0.308465 ± 0.00413842 (W 0.001826) | 🔵 faer-fork 1.64× faster than `lapack-openblas` |  | 0.159768 ± 0.000856013 (W 0.00189953) | 0.260431 ± 0.00106588 (W 0.00293713) | 🔵 faer-fork 1.63× faster than `lapack-openblas` |  | 0.150035 ± 0.00100747 (W 0.00135344) | 0.291193 ± 0.00121338 (W 0.0034169) | 🔵 faer-fork 1.94× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [in_place]` | 0.572272 ± 0.00108656 (W 0.00270655) | - | - | `*` one row has no measurement here | 0.53675 ± 0.00211402 (W 0.00356143) | - | - | `*` one row has no measurement here | 0.524307 ± 0.00223416 (W 0.00271154) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 1.23181 ± 0.00656273 (W 0.00381883) | 2.0274 ± 0.00697533 (W 0.00790179) | 🔵 faer-fork 1.65× faster than `lapack-openblas` |  | 0.745471 ± 0.00723854 (W 0.00386097) | 1.36576 ± 0.00290016 (W 0.0061495) | 🔵 faer-fork 1.83× faster than `lapack-openblas` |  | 0.6783 ± 0.00482968 (W 0.00354639) | 1.31815 ± 0.0161258 (W 0.00520098) | 🔵 faer-fork 1.94× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [in_place]` | 2.16688 ± 0.00762629 (W 0.00439754) | - | - | `*` one row has no measurement here | 1.64345 ± 0.00200267 (W 0.00569177) | - | - | `*` one row has no measurement here | 1.56044 ± 0.00375084 (W 0.00561884) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 7.92384 ± 0.0593817 (W 0.0147962) | 12.0399 ± 0.0175344 (W 0.0143089) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  | 3.16865 ± 0.0215855 (W 0.0113627) | 6.61832 ± 0.0360123 (W 0.0151647) | 🔵 faer-fork 2.09× faster than `lapack-openblas` |  | 2.55707 ± 0.0131634 (W 0.00840451) | 5.51545 ± 0.123422 (W 0.0161576) | 🔵 faer-fork 2.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [in_place]` | 9.73881 ± 0.0124935 (W 0.0228926) | - | - | `*` one row has no measurement here | 4.87526 ± 0.00870039 (W 0.00656134) | - | - | `*` one row has no measurement here | 4.17091 ± 0.0105796 (W 0.00753308) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0011625 ± 1.1726e-05 (W 2.0115e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001433 ± 2.00566e-05 (W 2.5371e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001428 ± 9.83192e-06 (W 2.30683e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00287 ± 1.69755e-05 (W 3.58177e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0034665 ± 0.000559948 (W 4.91733e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003461 ± 1.53058e-05 (W 3.4164e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.005245 ± 4.53008e-05 (W 3.5997e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006091 ± 3.92959e-05 (W 4.05284e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0061015 ± 6.60172e-05 (W 3.27147e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00794 ± 3.34888e-05 (W 5.0428e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009132 ± 2.78687e-05 (W 4.24916e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009142 ± 4.98548e-05 (W 4.76837e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.02431 ± 0.00023281 (W 0.000120985) | - | - | `*` one row has no measurement here | 0.0218055 ± 0.000177505 (W 0.000129244) | - | - | `*` one row has no measurement here | 0.021054 ± 0.00013403 (W 7.82322e-05) | - | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.0883095 ± 0.000680113 (W 0.000513629) | - | - | `*` one row has no measurement here | 0.05628 ± 0.00081197 (W 0.000327833) | - | - | `*` one row has no measurement here | 0.050535 ± 0.000848855 (W 0.000243408) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.015519 ± 9.36598e-05 (W 5.74046e-05) | 0.013996 ± 6.8324e-05 (W 9.37359e-05) | 🔴 faer-fork 1.11× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.016205 ± 0.000103603 (W 8.13314e-05) | 0.0139105 ± 0.000106965 (W 8.39882e-05) | 🔴 faer-fork 1.16× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0162205 ± 6.46759e-05 (W 8.08464e-05) | 0.013896 ± 7.33258e-05 (W 9.06922e-05) | 🔴 faer-fork 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [in_place]` | 0.012278 ± 4.76445e-05 (W 5.34311e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012989 ± 9.41099e-05 (W 5.87677e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012869 ± 9.54996e-05 (W 8.96174e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.064039 ± 0.000294723 (W 0.000135323) | 0.066655 ± 0.000174752 (W 0.00108332) | · |  | 0.069174 ± 0.00189731 (W 0.000240397) | 0.0664835 ± 0.000389989 (W 0.000376217) | · | `!` between-start range over 5% | 0.070952 ± 0.000310274 (W 0.000217311) | 0.066544 ± 0.000510163 (W 0.000300504) | 🔴 faer-fork 1.07× slower than `lapack-openblas` |  |
| `solve/n64/b1 [in_place]` | 0.0695295 ± 0.000221785 (W 0.00126511) | - | - | `*` one row has no measurement here | 0.066223 ± 0.00101077 (W 0.000773594) | - | - | `*` one row has no measurement here | 0.069199 ± 0.000278454 (W 0.00035794) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.212311 ± 0.000893346 (W 0.00351213) | 0.175336 ± 0.000715608 (W 0.00184392) | 🔴 faer-fork 1.21× slower than `lapack-openblas` |  | 0.212265 ± 0.00304582 (W 0.00277864) | 0.17412 ± 0.0008225 (W 0.00219247) | 🔴 faer-fork 1.22× slower than `lapack-openblas` |  | 0.21501 ± 0.0020587 (W 0.00260739) | 0.174885 ± 0.000671105 (W 0.0021643) | 🔴 faer-fork 1.23× slower than `lapack-openblas` |  |
| `solve/n96/b1 [in_place]` | 0.177731 ± 0.000496421 (W 0.00161421) | - | - | `*` one row has no measurement here | 0.156456 ± 0.000499183 (W 0.00119219) | - | - | `*` one row has no measurement here | 0.146989 ± 0.000222416 (W 0.00165934) | - | - | `*` one row has no measurement here |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.446184 ± 0.00189092 (W 0.00340809) | 0.424351 ± 0.00138988 (W 0.00298779) | 🔴 faer-fork 1.05× slower than `lapack-openblas` |  | 0.409208 ± 0.00239117 (W 0.00360878) | 0.279436 ± 0.00371127 (W 0.00304438) | 🔴 faer-fork 1.46× slower than `lapack-openblas` |  | 0.401531 ± 0.00249481 (W 0.00254632) | 0.272968 ± 0.00156035 (W 0.00286929) | 🔴 faer-fork 1.47× slower than `lapack-openblas` |  |
| `solve/n128/b1 [in_place]` | 0.357452 ± 0.000725068 (W 0.00290512) | - | - | `*` one row has no measurement here | 0.273265 ± 0.00217472 (W 0.00317679) | - | - | `*` one row has no measurement here | 0.25675 ± 0.00127519 (W 0.00169167) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 2.10622 ± 0.00683346 (W 0.0038432) | 2.80328 ± 0.00863608 (W 0.0084876) | 🔵 faer-fork 1.33× faster than `lapack-openblas` |  | 1.2694 ± 0.0049156 (W 0.00508383) | 1.56141 ± 0.00977216 (W 0.00985079) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 1.15253 ± 0.00333088 (W 0.00307165) | 1.20129 ± 0.0117659 (W 0.00485829) | · |  |
| `solve/n256/b1 [in_place]` | 2.19358 ± 0.00625431 (W 0.00380078) | - | - | `*` one row has no measurement here | 1.12518 ± 0.00678221 (W 0.00364651) | - | - | `*` one row has no measurement here | 0.972202 ± 0.00328494 (W 0.00336358) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 14.7462 ± 0.112217 (W 0.0194088) | 18.1531 ± 0.126494 (W 0.0475012) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 6.43634 ± 0.050517 (W 0.0250604) | 6.83774 ± 0.0211052 (W 0.010574) | 🔵 faer-fork 1.06× faster than `lapack-openblas` |  | 5.04064 ± 0.0408548 (W 0.0106963) | 4.65918 ± 0.0980507 (W 0.0134471) | 🔴 faer-fork 1.08× slower than `lapack-openblas` (marginal: spread 0.69 of the difference) | `!` between-start range over 5% |
| `solve/n512/b1 [in_place]` | 15.2393 ± 0.0410838 (W 0.0561163) | - | - | `*` one row has no measurement here | 5.56802 ± 0.00979646 (W 0.0065126) | - | - | `*` one row has no measurement here | 3.97828 ± 0.0357916 (W 0.0103324) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.039734 ± 0.000163279 (W 0.000172745) | 0.029324 ± 0.000219191 (W 7.16037e-05) | 🔴 faer-fork 1.35× slower than `lapack-openblas` |  | 0.039714 ± 0.000131098 (W 0.000324498) | 0.029295 ± 0.000209505 (W 7.50929e-05) | 🔴 faer-fork 1.36× slower than `lapack-openblas` |  | 0.038998 ± 0.000191524 (W 0.000231326) | 0.02951 ± 0.000289881 (W 7.37553e-05) | 🔴 faer-fork 1.32× slower than `lapack-openblas` |  |
| `qr_factor/n64/b1` | 0.170958 ± 0.000411311 (W 0.00158287) | 0.135232 ± 0.00100674 (W 0.00166439) | 🔴 faer-fork 1.26× slower than `lapack-openblas` |  | 0.124638 ± 0.000487031 (W 0.000391561) | 0.135468 ± 0.00094487 (W 0.00183939) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.121051 ± 0.000381038 (W 0.000560052) | 0.135076 ± 0.00122377 (W 0.00194043) | 🔵 faer-fork 1.12× faster than `lapack-openblas` |  |
| `qr_factor/n96/b1` | 0.409348 ± 0.0018198 (W 0.00268458) | 0.38648 ± 0.00186572 (W 0.00382348) | 🔴 faer-fork 1.06× slower than `lapack-openblas` |  | 0.267653 ± 0.001295 (W 0.00164259) | 0.486051 ± 0.0039141 (W 0.00399584) | 🔵 faer-fork 1.82× faster than `lapack-openblas` |  | 0.241434 ± 0.000862189 (W 0.00192665) | 0.520795 ± 0.0025686 (W 0.00291535) | 🔵 faer-fork 2.16× faster than `lapack-openblas` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.778871 ± 0.002915 (W 0.00276923) | 0.801799 ± 0.00522467 (W 0.00357665) | · |  | 0.440511 ± 0.00154388 (W 0.00211229) | 0.72378 ± 0.00337603 (W 0.00247246) | 🔵 faer-fork 1.64× faster than `lapack-openblas` |  | 0.383437 ± 0.00318024 (W 0.00220803) | 0.717733 ± 0.00321109 (W 0.00432056) | 🔵 faer-fork 1.87× faster than `lapack-openblas` |  |
| `qr_factor/n256/b1` | 4.67642 ± 0.0242477 (W 0.0092046) | 5.59133 ± 0.0177153 (W 0.0126068) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 1.64695 ± 0.0047781 (W 0.00582923) | 3.46695 ± 0.0187333 (W 0.008876) | 🔵 faer-fork 2.11× faster than `lapack-openblas` |  | 1.30903 ± 0.00477558 (W 0.00441585) | 3.17076 ± 0.0264948 (W 0.0105924) | 🔵 faer-fork 2.42× faster than `lapack-openblas` |  |
| `qr_factor/n512/b1` | 30.1535 ± 0.0979354 (W 0.0457857) | 37.0902 ± 0.125819 (W 0.062364) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 9.51652 ± 0.0407441 (W 0.0172293) | 16.885 ± 0.0628578 (W 0.0349355) | 🔵 faer-fork 1.77× faster than `lapack-openblas` |  | 5.07043 ± 0.0380383 (W 0.0117467) | 13.8009 ± 0.123398 (W 0.0275468) | 🔵 faer-fork 2.72× faster than `lapack-openblas` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.27997 ± 0.00801193 (W 0.00648173) | 2.12502 ± 0.010748 (W 0.00572947) | 🔴 faer-fork 1.07× slower than `lapack-openblas` |  | 1.26791 ± 0.0209937 (W 0.00332584) | 1.08408 ± 0.0132857 (W 0.00427523) | 🔴 faer-fork 1.17× slower than `lapack-openblas` |  | 1.11434 ± 0.0039782 (W 0.00267332) | 0.932883 ± 0.00731576 (W 0.00293834) | 🔴 faer-fork 1.19× slower than `lapack-openblas` |  |
| `qr_factor/4096x256/b1` | 98.1708 ± 0.354662 (W 0.241505) | 133.062 ± 0.577839 (W 0.314368) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  | 36.545 ± 0.098558 (W 0.132274) | 56.8705 ± 2.3476 (W 0.25386) | 🔵 faer-fork 1.56× faster than `lapack-openblas` | `!` between-start range over 5% | 26.7085 ± 0.0732909 (W 0.0724152) | 40.9636 ± 0.1183 (W 0.0906095) | 🔵 faer-fork 1.53× faster than `lapack-openblas` |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.9423 ± 0.193984 (W 0.343476) | 164.27 ± 3.20382 (W 3.14266) | 🔵 faer-fork 1.69× faster than `lapack-openblas` |  | 27.8269 ± 0.129127 (W 0.0966774) | 71.8845 ± 2.0335 (W 1.45088) | 🔵 faer-fork 2.58× faster than `lapack-openblas` | `!` between-start range over 5% | 16.1867 ± 0.128333 (W 0.022562) | 53.3681 ± 0.879341 (W 0.118101) | 🔵 faer-fork 3.30× faster than `lapack-openblas` |  |
| `qr_factor/64x1024/b1` | 2.58911 ± 0.0126604 (W 0.00921901) | 3.30681 ± 0.0535094 (W 0.00818086) | 🔵 faer-fork 1.28× faster than `lapack-openblas` |  | 0.97856 ± 0.00246396 (W 0.00598525) | 1.33036 ± 0.0193049 (W 0.00446997) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  | 0.718257 ± 0.00325007 (W 0.00498053) | 1.05047 ± 0.00546468 (W 0.00172995) | 🔵 faer-fork 1.46× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0685175 ± 0.000515289 (W 0.000227327) | - | - | `*` one row has no measurement here | 0.063368 ± 0.000347506 (W 0.000390283) | - | - | `*` one row has no measurement here | 0.063583 ± 0.000364418 (W 0.000377693) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.332916 ± 0.00157568 (W 0.00372255) | - | - | `*` one row has no measurement here | 0.219329 ± 0.00201498 (W 0.00320464) | - | - | `*` one row has no measurement here | 0.216208 ± 0.000679338 (W 0.00214912) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.846301 ± 0.0023665 (W 0.00338471) | - | - | `*` one row has no measurement here | 0.513297 ± 0.00390412 (W 0.00451271) | - | - | `*` one row has no measurement here | 0.460167 ± 0.00490653 (W 0.00416567) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.71343 ± 0.00694622 (W 0.00477163) | - | - | `*` one row has no measurement here | 0.92007 ± 0.00383305 (W 0.00318893) | - | - | `*` one row has no measurement here | 0.793828 ± 0.00501072 (W 0.00283768) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 11.0478 ± 0.0301654 (W 0.0170612) | - | - | `*` one row has no measurement here | 4.19627 ± 0.0175219 (W 0.00686311) | - | - | `*` one row has no measurement here | 3.27853 ± 0.0251667 (W 0.0105475) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 74.2236 ± 0.19621 (W 0.296459) | - | - | `*` one row has no measurement here | 25.5009 ± 0.0728018 (W 0.0464978) | - | - | `*` one row has no measurement here | 16.5904 ± 0.0327547 (W 0.0476321) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 5.11328 ± 0.0131269 (W 0.0100112) | - | - | `*` one row has no measurement here | 2.58702 ± 0.00718007 (W 0.00792099) | - | - | `*` one row has no measurement here | 2.23559 ± 0.00713763 (W 0.0110222) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 249.49 ± 0.54466 (W 0.475953) | - | - | `*` one row has no measurement here | 92.4518 ± 0.1716 (W 0.221178) | - | - | `*` one row has no measurement here | 69.2492 ± 0.177476 (W 0.304732) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 106.337 ± 0.642929 (W 0.300975) | - | - | `*` one row has no measurement here | 31.5497 ± 0.0520822 (W 0.107863) | - | - | `*` one row has no measurement here | 19.1506 ± 0.100926 (W 0.0975013) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 2.52105 ± 0.00649962 (W 0.0051814) | - | - | `*` one row has no measurement here | 0.872891 ± 0.00407985 (W 0.00385545) | - | - | `*` one row has no measurement here | 0.612146 ± 0.00125186 (W 0.00310406) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0832 ± 0.000177843 (W 0.000199312) | 0.102135 ± 0.000301274 (W 0.000981178) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.084412 ± 0.000466126 (W 0.000203443) | 0.10173 ± 0.000535333 (W 0.00134731) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  | 0.083801 ± 0.000245376 (W 0.000154489) | 0.101765 ± 0.000182931 (W 0.000136155) | 🔵 faer-fork 1.21× faster than `lapack-openblas` |  |
| `svd_values/n32/b1 [in_place]` | 0.0827395 ± 0.000301542 (W 0.000827777) | - | - | `*` one row has no measurement here | 0.084026 ± 0.000431378 (W 0.000132609) | - | - | `*` one row has no measurement here | 0.084086 ± 0.000272067 (W 0.000173752) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.344242 ± 0.00173177 (W 0.00182404) | 0.420345 ± 0.00399023 (W 0.00324693) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.350604 ± 0.00104643 (W 0.0017578) | 0.417654 ± 0.004966 (W 0.00303629) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 0.360628 ± 0.00123006 (W 0.0016217) | 0.414022 ± 0.00215036 (W 0.00291709) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  |
| `svd_values/n64/b1 [in_place]` | 0.348284 ± 0.00521585 (W 0.00246017) | - | - | `*` one row has no measurement here | 0.353138 ± 0.00126365 (W 0.00202269) | - | - | `*` one row has no measurement here | 0.361243 ± 0.00160071 (W 0.00188696) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.862214 ± 0.00241428 (W 0.00155235) | 1.06133 ± 0.0017681 (W 0.00234451) | 🔵 faer-fork 1.23× faster than `lapack-openblas` |  | 0.800461 ± 0.00188323 (W 0.0019408) | 1.31118 ± 0.00406033 (W 0.00419923) | 🔵 faer-fork 1.64× faster than `lapack-openblas` |  | 0.823748 ± 0.0058059 (W 0.00274956) | 1.40413 ± 0.00723504 (W 0.0044863) | 🔵 faer-fork 1.70× faster than `lapack-openblas` |  |
| `svd_values/n96/b1 [in_place]` | 0.860233 ± 0.00290557 (W 0.00213893) | - | - | `*` one row has no measurement here | 0.803218 ± 0.00493628 (W 0.00253533) | - | - | `*` one row has no measurement here | 0.829255 ± 0.00508476 (W 0.0025232) | - | - | `*` one row has no measurement here |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.75996 ± 0.00322711 (W 0.00396647) | 2.38454 ± 0.00458772 (W 0.0046536) | 🔵 faer-fork 1.35× faster than `lapack-openblas` |  | 1.42626 ± 0.00680229 (W 0.00511308) | 2.5237 ± 0.00947885 (W 0.00888235) | 🔵 faer-fork 1.77× faster than `lapack-openblas` |  | 1.42609 ± 0.00651841 (W 0.00240654) | 2.61497 ± 0.0117105 (W 0.00683706) | 🔵 faer-fork 1.83× faster than `lapack-openblas` |  |
| `svd_values/n128/b1 [in_place]` | 1.75719 ± 0.0042728 (W 0.00640213) | - | - | `*` one row has no measurement here | 1.42357 ± 0.00686037 (W 0.00427528) | - | - | `*` one row has no measurement here | 1.42541 ± 0.00619725 (W 0.00509766) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 12.7155 ± 0.0534796 (W 0.0220625) | 16.1187 ± 0.0806974 (W 0.0264046) | 🔵 faer-fork 1.27× faster than `lapack-openblas` |  | 7.53141 ± 0.0633695 (W 0.0236364) | 11.9974 ± 0.0458574 (W 0.017372) | 🔵 faer-fork 1.59× faster than `lapack-openblas` |  | 7.01192 ± 0.0352774 (W 0.0128224) | 11.8111 ± 0.0119995 (W 0.0267644) | 🔵 faer-fork 1.68× faster than `lapack-openblas` |  |
| `svd_values/n256/b1 [in_place]` | 12.6758 ± 0.0416771 (W 0.0315667) | - | - | `*` one row has no measurement here | 7.49913 ± 0.0283875 (W 0.0187822) | - | - | `*` one row has no measurement here | 6.96636 ± 0.0369949 (W 0.0134675) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 89.5991 ± 0.6007 (W 0.608918) | 99.6726 ± 0.918347 (W 0.493555) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 38.9554 ± 0.292128 (W 0.0644618) | 53.4496 ± 0.24618 (W 0.0821854) | 🔵 faer-fork 1.37× faster than `lapack-openblas` |  | 31.4473 ± 0.13766 (W 0.0625086) | 47.6635 ± 0.207213 (W 0.0841102) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [in_place]` | 89.7524 ± 0.395711 (W 0.251545) | - | - | `*` one row has no measurement here | 38.9169 ± 0.138684 (W 0.0477751) | - | - | `*` one row has no measurement here | 31.2418 ± 0.112103 (W 0.0448432) | - | - | `*` one row has no measurement here |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.56293 ± 0.00843301 (W 0.00468242) | 3.01139 ± 0.0079977 (W 0.00588306) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 1.69813 ± 0.00882157 (W 0.00597163) | 1.96895 ± 0.00612535 (W 0.00539305) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  | 1.59045 ± 0.00748128 (W 0.00371417) | 1.83336 ± 0.00975347 (W 0.00296895) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  |
| `svd_values/1024x64/b1 [in_place]` | 2.54105 ± 0.0138958 (W 0.00853073) | - | - | `*` one row has no measurement here | 1.69212 ± 0.00666968 (W 0.00405886) | - | - | `*` one row has no measurement here | 1.58183 ± 0.00268908 (W 0.00479655) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 114.905 ± 0.918154 (W 0.631716) | 157.491 ± 0.792295 (W 1.28127) | 🔵 faer-fork 1.37× faster than `lapack-openblas` |  | 53.5477 ± 0.259716 (W 0.09486) | 75.3885 ± 2.26535 (W 0.44643) | 🔵 faer-fork 1.41× faster than `lapack-openblas` | `!` between-start range over 5% | 44.6799 ± 0.0801616 (W 0.0787302) | 59.9105 ± 0.373033 (W 0.103595) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |
| `svd_values/4096x256/b1 [in_place]` | 115.074 ± 1.08642 (W 0.462305) | - | - | `*` one row has no measurement here | 53.4533 ± 0.188987 (W 0.0827565) | - | - | `*` one row has no measurement here | 44.5675 ± 1.01419 (W 0.195887) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 101.496 ± 0.241345 (W 0.208115) | 304.027 ± 2.24796 (W 3.47586) | 🔵 faer-fork 3.00× faster than `lapack-openblas` |  | 41.4557 ± 0.170674 (W 0.133678) | 214.241 ± 0.585259 (W 0.341668) | 🔵 faer-fork 5.17× faster than `lapack-openblas` |  | 32.744 ± 0.150236 (W 0.0542624) | 199.492 ± 0.35272 (W 0.547484) | 🔵 faer-fork 6.09× faster than `lapack-openblas` |  |
| `svd_values/256x4096/b1 [in_place]` | 101.638 ± 0.155742 (W 0.150749) | - | - | `*` one row has no measurement here | 41.5504 ± 0.113636 (W 0.0685869) | - | - | `*` one row has no measurement here | 32.6706 ± 0.0587956 (W 0.0382762) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.43837 ± 0.00817245 (W 0.00533581) | 5.66516 ± 0.0943195 (W 0.0243074) | 🔵 faer-fork 2.32× faster than `lapack-openblas` |  | 1.60593 ± 0.00521767 (W 0.00434571) | 4.92444 ± 0.0538958 (W 0.0134669) | 🔵 faer-fork 3.07× faster than `lapack-openblas` |  | 1.50073 ± 0.0022799 (W 0.00482687) | 4.89685 ± 0.0476695 (W 0.0192813) | 🔵 faer-fork 3.26× faster than `lapack-openblas` |  |
| `svd_values/64x1024/b1 [in_place]` | 2.41566 ± 0.0169725 (W 0.00706623) | - | - | `*` one row has no measurement here | 1.59483 ± 0.00474165 (W 0.00436768) | - | - | `*` one row has no measurement here | 1.4887 ± 0.00338136 (W 0.00316111) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.220726 ± 0.000345093 (W 0.00148894) | 0.228235 ± 0.000299888 (W 0.00143683) | · |  | 0.214309 ± 0.00156659 (W 0.00159231) | 0.228722 ± 0.00108745 (W 0.00236344) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  | 0.21475 ± 0.000598923 (W 0.00170437) | 0.228135 ± 0.000624793 (W 0.00188057) | 🔵 faer-fork 1.06× faster than `lapack-openblas` |  |
| `svd_thin/n32/b1 [in_place]` | 0.219184 ± 0.000544776 (W 0.00178329) | - | - | `*` one row has no measurement here | 0.213342 ± 0.000815333 (W 0.00159261) | - | - | `*` one row has no measurement here | 0.21473 ± 0.00157321 (W 0.00174909) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 1.16757 ± 0.00359433 (W 0.00301283) | 1.03526 ± 0.00494093 (W 0.00458461) | 🔴 faer-fork 1.13× slower than `lapack-openblas` |  | 1.00647 ± 0.0028171 (W 0.00259143) | 1.03996 ± 0.00740914 (W 0.00300212) | · |  | 0.998441 ± 0.00226145 (W 0.000784221) | 1.04196 ± 0.00348063 (W 0.003124) | · |  |
| `svd_thin/n64/b1 [in_place]` | 1.16828 ± 0.00251339 (W 0.0038411) | - | - | `*` one row has no measurement here | 1.0111 ± 0.00295608 (W 0.00185565) | - | - | `*` one row has no measurement here | 1.00104 ± 0.00117054 (W 0.00133981) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 3.00977 ± 0.00391854 (W 0.00408344) | 2.77056 ± 0.00768153 (W 0.0054375) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  | 2.51217 ± 0.00340201 (W 0.0036113) | 2.69042 ± 0.00945955 (W 0.00546071) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  | 2.46271 ± 0.00892983 (W 0.00411355) | 2.7709 ± 0.0113639 (W 0.0063372) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  |
| `svd_thin/n96/b1 [in_place]` | 3.01559 ± 0.00341573 (W 0.00225923) | - | - | `*` one row has no measurement here | 2.52033 ± 0.00338592 (W 0.00359172) | - | - | `*` one row has no measurement here | 2.47094 ± 0.00623272 (W 0.00467465) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.32296 ± 0.0147977 (W 0.00861042) | 6.03623 ± 0.0200279 (W 0.0122156) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  | 3.18629 ± 0.0134321 (W 0.00717513) | 5.17189 ± 0.0142036 (W 0.0243869) | 🔵 faer-fork 1.62× faster than `lapack-openblas` |  | 2.99106 ± 0.0202867 (W 0.00663117) | 5.13759 ± 0.015314 (W 0.0110031) | 🔵 faer-fork 1.72× faster than `lapack-openblas` |  |
| `svd_thin/n128/b1 [in_place]` | 5.28123 ± 0.0103439 (W 0.00830653) | - | - | `*` one row has no measurement here | 3.1719 ± 0.0125554 (W 0.00642421) | - | - | `*` one row has no measurement here | 2.97956 ± 0.0498529 (W 0.00717936) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 31.9635 ± 0.126036 (W 0.048616) | 38.839 ± 0.0707805 (W 0.0734248) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 15.2025 ± 0.0718922 (W 0.0233441) | 25.4214 ± 0.149534 (W 0.0452632) | 🔵 faer-fork 1.67× faster than `lapack-openblas` |  | 13.2418 ± 0.209159 (W 0.0239726) | 23.4321 ± 0.0984808 (W 0.0488164) | 🔵 faer-fork 1.77× faster than `lapack-openblas` |  |
| `svd_thin/n256/b1 [in_place]` | 31.99 ± 0.0438823 (W 0.0696683) | - | - | `*` one row has no measurement here | 15.1212 ± 0.0328927 (W 0.0258267) | - | - | `*` one row has no measurement here | 13.1743 ± 0.0364268 (W 0.0224118) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 204.18 ± 0.679918 (W 0.727985) | 245.103 ± 0.913535 (W 0.714598) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 73.7492 ± 0.0814011 (W 0.0958727) | 124.928 ± 0.612763 (W 0.396885) | 🔵 faer-fork 1.69× faster than `lapack-openblas` |  | 54.8191 ± 0.217236 (W 0.0985138) | 107.048 ± 1.07738 (W 0.73783) | 🔵 faer-fork 1.95× faster than `lapack-openblas` |  |
| `svd_thin/n512/b1 [in_place]` | 203.492 ± 0.602721 (W 0.542611) | - | - | `*` one row has no measurement here | 73.331 ± 0.128501 (W 0.0878586) | - | - | `*` one row has no measurement here | 54.4964 ± 0.0804765 (W 0.0635732) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.71487 ± 0.0118166 (W 0.0105101) | 7.40002 ± 0.0366983 (W 0.0131318) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  | 3.10844 ± 0.0234035 (W 0.00446077) | 4.19205 ± 0.0468083 (W 0.029277) | 🔵 faer-fork 1.35× faster than `lapack-openblas` |  | 2.70405 ± 0.0190427 (W 0.00471784) | 3.75929 ± 0.0396438 (W 0.0245951) | 🔵 faer-fork 1.39× faster than `lapack-openblas` |  |
| `svd_thin/1024x64/b1 [in_place]` | 5.68075 ± 0.0147051 (W 0.00952909) | - | - | `*` one row has no measurement here | 3.0703 ± 0.0254497 (W 0.00379619) | - | - | `*` one row has no measurement here | 2.71729 ± 0.0243911 (W 0.00506104) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 274.857 ± 0.339596 (W 6.19401) | 383.699 ± 1.62333 (W 1.82782) | 🔵 faer-fork 1.40× faster than `lapack-openblas` |  | 101.892 ± 0.172169 (W 0.193895) | 157.187 ± 1.79777 (W 0.474773) | 🔵 faer-fork 1.54× faster than `lapack-openblas` |  | 77.3519 ± 0.122419 (W 0.0642404) | 117.318 ± 0.584656 (W 0.32116) | 🔵 faer-fork 1.52× faster than `lapack-openblas` |  |
| `svd_thin/4096x256/b1 [in_place]` | 274.462 ± 0.34807 (W 0.554068) | - | - | `*` one row has no measurement here | 101.119 ± 0.105476 (W 0.154509) | - | - | `*` one row has no measurement here | 76.441 ± 0.082963 (W 0.136245) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 263.785 ± 0.825272 (W 6.46066) | 687.874 ± 1.19528 (W 4.07055) | 🔵 faer-fork 2.61× faster than `lapack-openblas` |  | 90.4381 ± 0.145882 (W 0.115266) | 441.314 ± 1.44069 (W 2.59283) | 🔵 faer-fork 4.88× faster than `lapack-openblas` |  | 65.6226 ± 0.107858 (W 0.0806681) | 402.175 ± 3.15914 (W 3.703) | 🔵 faer-fork 6.13× faster than `lapack-openblas` |  |
| `svd_thin/256x4096/b1 [in_place]` | 263.424 ± 0.523957 (W 0.606488) | - | - | `*` one row has no measurement here | 89.7572 ± 0.0728047 (W 0.126745) | - | - | `*` one row has no measurement here | 64.7952 ± 0.10262 (W 0.142071) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 5.64228 ± 0.0100078 (W 0.00654488) | 12.1914 ± 0.119484 (W 0.151485) | 🔵 faer-fork 2.16× faster than `lapack-openblas` |  | 3.01813 ± 0.0104961 (W 0.00330928) | 10.0963 ± 0.114047 (W 0.0451693) | 🔵 faer-fork 3.35× faster than `lapack-openblas` |  | 2.63359 ± 0.0102257 (W 0.00981765) | 9.94081 ± 0.0278347 (W 0.0350925) | 🔵 faer-fork 3.77× faster than `lapack-openblas` |  |
| `svd_thin/64x1024/b1 [in_place]` | 5.59771 ± 0.018239 (W 0.00759019) | - | - | `*` one row has no measurement here | 3.01005 ± 0.00350576 (W 0.00372419) | - | - | `*` one row has no measurement here | 2.60937 ± 0.0111626 (W 0.00930798) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141273 ± 0.000297695 (W 0.00092372) | 0.153712 ± 0.000246431 (W 0.00167679) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 0.138498 ± 0.0005538 (W 0.000310128) | 0.140432 ± 0.000448057 (W 0.00129249) | · |  | 0.138754 ± 0.00021387 (W 0.000311494) | 0.139665 ± 0.000528786 (W 0.00135389) | · |  |
| `eigh/n32/b1 [in_place]` | 0.140637 ± 0.0005407 (W 0.00191771) | - | - | `*` one row has no measurement here | 0.137848 ± 0.000681208 (W 0.000412248) | - | - | `*` one row has no measurement here | 0.137906 ± 0.000656481 (W 0.000400419) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.680601 ± 0.00255783 (W 0.0037276) | 0.683129 ± 0.00151097 (W 0.0051607) | · |  | 0.597758 ± 0.00155298 (W 0.00400266) | 0.608469 ± 0.00342784 (W 0.00460403) | · |  | 0.595881 ± 0.00377018 (W 0.00426487) | 0.597117 ± 0.00153276 (W 0.00392966) | · |  |
| `eigh/n64/b1 [in_place]` | 0.659662 ± 0.00174253 (W 0.00292162) | - | - | `*` one row has no measurement here | 0.572917 ± 0.00228604 (W 0.00212756) | - | - | `*` one row has no measurement here | 0.566681 ± 0.00292901 (W 0.00226597) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.66054 ± 0.00189473 (W 0.00374568) | 1.70376 ± 0.0050432 (W 0.0055572) | · |  | 1.36767 ± 0.00400936 (W 0.00328271) | 1.69636 ± 0.00304662 (W 0.00523595) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 1.33835 ± 0.00415163 (W 0.00314561) | 1.72299 ± 0.00646403 (W 0.00546492) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  |
| `eigh/n96/b1 [in_place]` | 1.65829 ± 0.0050642 (W 0.0042997) | - | - | `*` one row has no measurement here | 1.36156 ± 0.00214511 (W 0.00272781) | - | - | `*` one row has no measurement here | 1.3311 ± 0.003565 (W 0.00263464) | - | - | `*` one row has no measurement here |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.3321 ± 0.0088984 (W 0.00926596) | 3.45295 ± 0.0137692 (W 0.00726935) | · |  | 2.58564 ± 0.0115134 (W 0.00619932) | 2.79522 ± 0.00744557 (W 0.0070103) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 2.47998 ± 0.0067326 (W 0.00333993) | 2.67877 ± 0.0126868 (W 0.00551891) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  |
| `eigh/n128/b1 [in_place]` | 3.33485 ± 0.00881169 (W 0.00553872) | - | - | `*` one row has no measurement here | 2.58211 ± 0.00526582 (W 0.00860776) | - | - | `*` one row has no measurement here | 2.46239 ± 0.00684863 (W 0.00264019) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 17.6693 ± 0.0456008 (W 0.0258141) | 20.7669 ± 0.0778452 (W 0.0570336) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 8.62338 ± 0.0293585 (W 0.0132459) | 12.5543 ± 0.0358728 (W 0.0215651) | 🔵 faer-fork 1.46× faster than `lapack-openblas` |  | 7.66334 ± 0.03934 (W 0.0153012) | 11.3836 ± 0.0470121 (W 0.0235524) | 🔵 faer-fork 1.49× faster than `lapack-openblas` |  |
| `eigh/n256/b1 [in_place]` | 17.6432 ± 0.0925139 (W 0.0232917) | - | - | `*` one row has no measurement here | 8.58452 ± 0.0292207 (W 0.0137776) | - | - | `*` one row has no measurement here | 7.61624 ± 0.0351981 (W 0.0101274) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 106.709 ± 0.0968666 (W 0.185589) | 145.073 ± 0.741121 (W 0.646373) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  | 39.5357 ± 0.186767 (W 0.493719) | 58.3596 ± 0.085459 (W 0.0896466) | 🔵 faer-fork 1.48× faster than `lapack-openblas` |  | 30.6323 ± 0.0638971 (W 0.350006) | 46.0155 ± 0.0820763 (W 0.162042) | 🔵 faer-fork 1.50× faster than `lapack-openblas` |  |
| `eigh/n512/b1 [in_place]` | 106.594 ± 0.272874 (W 0.0777823) | - | - | `*` one row has no measurement here | 39.3073 ± 0.107344 (W 0.0378437) | - | - | `*` one row has no measurement here | 30.5435 ± 0.087427 (W 0.026517) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028478 ± 8.32867e-05 (W 7.85643e-05) | - | - | `*` one row has no measurement here | 0.0144315 ± 0.000119248 (W 0.000175813) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011146 ± 5.22446e-05 (W 0.00023573) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0283225 ± 4.63051e-05 (W 0.000244896) | - | - | `*` one row has no measurement here | 0.014477 ± 7.65654e-05 (W 0.000196616) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0106895 ± 0.00150831 (W 0.000143173) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.161226 ± 0.000427351 (W 0.00183161) | - | - | `*` one row has no measurement here | 0.0618405 ± 0.000165159 (W 0.000407464) | - | - | `*` one row has no measurement here | 0.0377755 ± 0.000302136 (W 0.000413451) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.160239 ± 0.000138539 (W 0.00104635) | - | - | `*` one row has no measurement here | 0.061009 ± 0.000542504 (W 0.000404833) | - | - | `*` one row has no measurement here | 0.037079 ± 0.000328568 (W 0.000373464) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.476173 ± 0.00224019 (W 0.00089055) | - | - | `*` one row has no measurement here | 0.153346 ± 0.000583985 (W 0.00124773) | - | - | `*` one row has no measurement here | 0.0874635 ± 0.000761681 (W 0.000560032) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.475943 ± 0.00206967 (W 0.000562248) | - | - | `*` one row has no measurement here | 0.1525 ± 0.000594182 (W 0.00119183) | - | - | `*` one row has no measurement here | 0.087418 ± 0.000480406 (W 0.000477714) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.05662 ± 0.00266921 (W 0.00429982) | - | - | `*` one row has no measurement here | 0.285237 ± 0.00216977 (W 0.0016085) | - | - | `*` one row has no measurement here | 0.177837 ± 0.00164266 (W 0.00184751) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.05631 ± 0.00337141 (W 0.00221166) | - | - | `*` one row has no measurement here | 0.285222 ± 0.00137526 (W 0.00188291) | - | - | `*` one row has no measurement here | 0.179349 ± 0.00148459 (W 0.00203387) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.57578 ± 0.0131423 (W 0.017645) | - | - | `*` one row has no measurement here | 1.96637 ± 0.00676602 (W 0.00238939) | - | - | `*` one row has no measurement here | 1.01627 ± 0.00558858 (W 0.00373582) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.58185 ± 0.0101103 (W 0.0133134) | - | - | `*` one row has no measurement here | 1.96503 ± 0.00747847 (W 0.00280132) | - | - | `*` one row has no measurement here | 1.02256 ± 0.0267374 (W 0.00335248) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 57.0656 ± 0.0855953 (W 0.0807973) | - | - | `*` one row has no measurement here | 14.6186 ± 0.0100069 (W 0.0165465) | - | - | `*` one row has no measurement here | 7.94743 ± 0.0456417 (W 0.0731336) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 57.0901 ± 0.0793859 (W 0.096721) | - | - | `*` one row has no measurement here | 14.6236 ± 0.0114576 (W 0.0172219) | - | - | `*` one row has no measurement here | 7.92232 ± 0.0288697 (W 0.0494309) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.19281 ± 0.00415953 (W 0.00633894) | - | - | `*` one row has no measurement here | 0.597249 ± 0.00147902 (W 0.00238366) | - | - | `*` one row has no measurement here | 0.315342 ± 0.00533523 (W 0.00282501) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.19183 ± 0.00456766 (W 0.00355653) | - | - | `*` one row has no measurement here | 0.597674 ± 0.00192737 (W 0.00222876) | - | - | `*` one row has no measurement here | 0.314867 ± 0.00204593 (W 0.0036099) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 137.31 ± 0.340423 (W 0.188729) | - | - | `*` one row has no measurement here | 36.6742 ± 0.169202 (W 0.313009) | - | - | `*` one row has no measurement here | 23.9877 ± 0.0504522 (W 0.143806) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 137.443 ± 0.308049 (W 0.16008) | - | - | `*` one row has no measurement here | 36.6522 ± 0.0964168 (W 0.078712) | - | - | `*` one row has no measurement here | 23.9657 ± 0.142892 (W 0.118606) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0127735 ± 8.57337e-05 (W 7.12662e-05) | 0.011266 ± 6.02218e-05 (W 9.33561e-05) | 🔴 faer-fork 1.13× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.012919 ± 6.51153e-05 (W 8.84807e-05) | 0.011246 ± 6.74697e-05 (W 9.9078e-05) | 🔴 faer-fork 1.15× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0127885 ± 6.55917e-05 (W 6.36991e-05) | 0.011231 ± 0.000117417 (W 9.53925e-05) | 🔴 faer-fork 1.14× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [in_place]` | 0.010509 ± 2.83478e-05 (W 5.11325e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010544 ± 4.54786e-05 (W 5.57225e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01053 ± 7.64995e-05 (W 7.12275e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0554285 ± 0.000242595 (W 0.000185245) | 0.055153 ± 0.000147328 (W 0.000123004) | · |  | 0.060042 ± 0.00125228 (W 0.000253521) | 0.054947 ± 0.000240061 (W 0.000193749) | 🔴 faer-fork 1.09× slower than `lapack-openblas` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% | 0.059872 ± 0.0002779 (W 0.000197382) | 0.0548125 ± 0.000127533 (W 0.000205221) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `lu/n64/b1 [in_place]` | 0.049222 ± 0.00078944 (W 0.000982373) | - | - | `*` one row has no measurement here | 0.052478 ± 0.000339282 (W 0.000494475) | - | - | `*` one row has no measurement here | 0.052859 ± 0.00015238 (W 0.00062642) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.193641 ± 0.00210201 (W 0.00202618) | 0.154407 ± 0.000453538 (W 0.00189718) | 🔴 faer-fork 1.25× slower than `lapack-openblas` |  | 0.19594 ± 0.0021001 (W 0.00320253) | 0.153786 ± 0.000754058 (W 0.00119448) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 0.197724 ± 0.00123728 (W 0.00266993) | 0.153411 ± 0.000761828 (W 0.00203424) | 🔴 faer-fork 1.29× slower than `lapack-openblas` |  |
| `lu/n96/b1 [in_place]` | 0.133975 ± 0.000716592 (W 0.000855506) | - | - | `*` one row has no measurement here | 0.132482 ± 0.000890668 (W 0.00157667) | - | - | `*` one row has no measurement here | 0.132873 ± 0.000592442 (W 0.000588224) | - | - | `*` one row has no measurement here |

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.421037 ± 0.00256584 (W 0.00305679) | 0.330095 ± 0.00206669 (W 0.00206705) | 🔴 faer-fork 1.28× slower than `lapack-openblas` |  | 0.383856 ± 0.00360617 (W 0.00303023) | 0.214043 ± 0.000959148 (W 0.00180585) | 🔴 faer-fork 1.79× slower than `lapack-openblas` |  | 0.378687 ± 0.00353283 (W 0.00252313) | 0.202008 ± 0.000746586 (W 0.00227218) | 🔴 faer-fork 1.87× slower than `lapack-openblas` |  |
| `lu/n128/b1 [in_place]` | 0.29177 ± 0.00137743 (W 0.00252821) | - | - | `*` one row has no measurement here | 0.25191 ± 0.00206354 (W 0.00217573) | - | - | `*` one row has no measurement here | 0.246 ± 0.0017409 (W 0.00176773) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 2.62362 ± 0.00774123 (W 0.00743702) | 2.24866 ± 0.00909101 (W 0.00640008) | 🔴 faer-fork 1.17× slower than `lapack-openblas` |  | 1.80923 ± 0.00467694 (W 0.0049092) | 1.16584 ± 0.0047861 (W 0.00315543) | 🔴 faer-fork 1.55× slower than `lapack-openblas` |  | 1.68751 ± 0.00825655 (W 0.00602095) | 0.798222 ± 0.00255393 (W 0.00386236) | 🔴 faer-fork 2.11× slower than `lapack-openblas` |  |
| `lu/n256/b1 [in_place]` | 2.01794 ± 0.003924 (W 0.00464259) | - | - | `*` one row has no measurement here | 1.16241 ± 0.00421234 (W 0.00484055) | - | - | `*` one row has no measurement here | 1.03906 ± 0.00902665 (W 0.00309249) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 17.1123 ± 0.0466537 (W 0.0357765) | 15.9029 ± 0.0413438 (W 0.0297022) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  | 8.86303 ± 0.0382721 (W 0.0147206) | 5.08759 ± 0.0113641 (W 0.0104283) | 🔴 faer-fork 1.74× slower than `lapack-openblas` |  | 7.43329 ± 0.0292343 (W 0.0155592) | 2.86015 ± 0.00555208 (W 0.00438067) | 🔴 faer-fork 2.60× slower than `lapack-openblas` |  |
| `lu/n512/b1 [in_place]` | 13.7381 ± 0.0447255 (W 0.0275416) | - | - | `*` one row has no measurement here | 5.41862 ± 0.012081 (W 0.0172056) | - | - | `*` one row has no measurement here | 4.0626 ± 0.0127325 (W 0.0087992) | - | - | `*` one row has no measurement here |

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.929478 ± 0.00678968 (W 0.00198398) | 0.843437 ± 0.00319132 (W 0.00227772) | 🔴 faer-fork 1.10× slower than `lapack-openblas` |  | 0.693551 ± 0.00162314 (W 0.00265596) | 0.565239 ± 0.00166741 (W 0.00310569) | 🔴 faer-fork 1.23× slower than `lapack-openblas` |  | 0.642149 ± 0.00948877 (W 0.00280648) | 0.44566 ± 0.00243395 (W 0.00247286) | 🔴 faer-fork 1.44× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [in_place]` | 0.898231 ± 0.00358418 (W 0.00244351) | - | - | `*` one row has no measurement here | 0.633548 ± 0.00244486 (W 0.00334949) | - | - | `*` one row has no measurement here | 0.58502 ± 0.00217299 (W 0.00265108) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 42.0712 ± 0.0589901 (W 0.087775) | 44.8667 ± 0.0810153 (W 0.0496372) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  | 17.6929 ± 0.0352699 (W 0.0572656) | 22.1008 ± 0.061003 (W 0.0172097) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 13.6371 ± 0.0425394 (W 0.0188574) | 12.6141 ± 0.0408816 (W 0.0108481) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  |
| `lu/4096x256/b1 [in_place]` | 41.0272 ± 0.0528075 (W 0.0462829) | - | - | `*` one row has no measurement here | 16.5664 ± 0.0507643 (W 0.0355892) | - | - | `*` one row has no measurement here | 12.5922 ± 0.0253668 (W 0.035793) | - | - | `*` one row has no measurement here |

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 41.9976 ± 0.122725 (W 0.0453676) | 53.6254 ± 0.0866969 (W 0.0583941) | 🔵 faer-fork 1.28× faster than `lapack-openblas` |  | 13.2554 ± 0.027103 (W 0.0184001) | 28.5631 ± 0.0493135 (W 0.0403446) | 🔵 faer-fork 2.15× faster than `lapack-openblas` |  | 7.74757 ± 0.200467 (W 0.0294869) | 21.7097 ± 0.0256956 (W 0.0159726) | 🔵 faer-fork 2.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [in_place]` | 42.9926 ± 0.0453274 (W 0.0470934) | - | - | `*` one row has no measurement here | 12.7369 ± 0.0263681 (W 0.0201673) | - | - | `*` one row has no measurement here | 6.95894 ± 0.00475889 (W 0.0171847) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.892922 ± 0.00367963 (W 0.00336705) | 1.17902 ± 0.00598337 (W 0.00439867) | 🔵 faer-fork 1.32× faster than `lapack-openblas` |  | 0.384166 ± 0.0318544 (W 0.0409913) | 0.695241 ± 0.00445246 (W 0.00214286) | 🔵 faer-fork 1.81× faster than `lapack-openblas` | `!` between-start range over 5% | 0.250933 ± 0.0012022 (W 0.00194171) | 0.565896 ± 0.0031773 (W 0.00313044) | 🔵 faer-fork 2.26× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [in_place]` | 0.862087 ± 0.00369849 (W 0.00416165) | - | - | `*` one row has no measurement here | 0.298996 ± 0.0457816 (W 0.0193841) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.199968 ± 0.00116684 (W 0.00190453) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.017488 ± 0.000135367 (W 9.83882e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01879 ± 0.00018713 (W 0.000108887) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.018835 ± 0.000160163 (W 0.000129797) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [in_place]` | 0.015243 ± 0.000235467 (W 7.5548e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.016852 ± 0.00146353 (W 0.000106136) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016711 ± 0.000258937 (W 6.05148e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.094596 ± 0.000318937 (W 0.00139009) | - | - | `*` one row has no measurement here | 0.0992655 ± 0.000435616 (W 0.00064372) | - | - | `*` one row has no measurement here | 0.103988 ± 0.0005661 (W 0.000507989) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [in_place]` | 0.0883745 ± 0.000362046 (W 0.00145529) | - | - | `*` one row has no measurement here | 0.0946365 ± 0.000594021 (W 0.000590131) | - | - | `*` one row has no measurement here | 0.098909 ± 0.000837971 (W 0.000561259) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.321018 ± 0.00172247 (W 0.00331871) | - | - | `*` one row has no measurement here | 0.288828 ± 0.00299709 (W 0.00272749) | - | - | `*` one row has no measurement here | 0.292013 ± 0.0027643 (W 0.00217254) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [in_place]` | 0.270739 ± 0.000298182 (W 0.00190731) | - | - | `*` one row has no measurement here | 0.227955 ± 0.00242311 (W 0.00232038) | - | - | `*` one row has no measurement here | 0.22829 ± 0.00289457 (W 0.00180209) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.871505 ± 0.0120343 (W 0.00636482) | - | - | `*` one row has no measurement here | 0.694072 ± 0.00885819 (W 0.00415436) | - | - | `*` one row has no measurement here | 0.678637 ± 0.00424351 (W 0.0051886) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [in_place]` | 0.767625 ± 0.00653615 (W 0.00619434) | - | - | `*` one row has no measurement here | 0.575379 ± 0.00566334 (W 0.00407565) | - | - | `*` one row has no measurement here | 0.561146 ± 0.00378279 (W 0.00268133) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 6.34589 ± 0.0285616 (W 0.0179465) | - | - | `*` one row has no measurement here | 3.87323 ± 0.00815657 (W 0.0139084) | - | - | `*` one row has no measurement here | 3.54442 ± 0.0236482 (W 0.00655971) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [in_place]` | 5.9154 ± 0.0282199 (W 0.0159821) | - | - | `*` one row has no measurement here | 3.27397 ± 0.014165 (W 0.00763288) | - | - | `*` one row has no measurement here | 2.91798 ± 0.0153967 (W 0.0139343) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 42.6386 ± 0.175093 (W 0.0795042) | - | - | `*` one row has no measurement here | 19.5335 ± 0.0448264 (W 0.0560365) | - | - | `*` one row has no measurement here | 16.1075 ± 0.0842289 (W 0.0200578) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [in_place]` | 42.8673 ± 1.10134 (W 0.0599527) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 16.9916 ± 0.107326 (W 0.0227622) | - | - | `*` one row has no measurement here | 13.0855 ± 0.05738 (W 0.0176134) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.66244 ± 0.00645857 (W 0.00443631) | - | - | `*` one row has no measurement here | 0.831361 ± 0.006251 (W 0.00443223) | - | - | `*` one row has no measurement here | 0.723831 ± 0.00856928 (W 0.00296474) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [in_place]` | 1.70181 ± 0.00784473 (W 0.00534663) | - | - | `*` one row has no measurement here | 0.780487 ± 0.00742296 (W 0.0047159) | - | - | `*` one row has no measurement here | 0.656098 ± 0.00876106 (W 0.00330956) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 142.995 ± 0.916581 (W 0.976527) | - | - | `*` one row has no measurement here | 46.7535 ± 0.229646 (W 0.139309) | - | - | `*` one row has no measurement here | 23.8567 ± 0.151566 (W 0.080528) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [in_place]` | 149.143 ± 0.55486 (W 0.534877) | - | - | `*` one row has no measurement here | 47.4443 ± 0.137238 (W 0.107452) | - | - | `*` one row has no measurement here | 23.5686 ± 0.0872156 (W 0.049475) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 215.426 ± 1.55997 (W 1.04306) | - | - | `*` one row has no measurement here | 81.6402 ± 0.3876 (W 0.734581) | - | - | `*` one row has no measurement here | 50.0321 ± 0.26047 (W 0.433157) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [in_place]` | 249.906 ± 16.2365 (W 0.905165) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 88.5948 ± 2.27928 (W 0.537132) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 52.2037 ± 0.8481 (W 0.235527) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.26911 ± 0.0359132 (W 0.0159942) | - | - | `*` one row has no measurement here | 1.21407 ± 0.00887756 (W 0.00436819) | - | - | `*` one row has no measurement here | 1.07069 ± 0.0109976 (W 0.00362309) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [in_place]` | 2.36401 ± 0.0148248 (W 0.0106793) | - | - | `*` one row has no measurement here | 1.17127 ± 0.00557714 (W 0.00480285) | - | - | `*` one row has no measurement here | 1.00175 ± 0.00899403 (W 0.00435778) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.005019 ± 3.11063e-05 (W 7.63478e-05) | 0.004884 ± 4.16733e-05 (W 5.50301e-05) | · | dispatch-dominated (row under 20 us) | 0.0050895 ± 4.93589e-05 (W 5.18747e-05) | 0.0049345 ± 9.13579e-05 (W 6.47647e-05) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.005079 ± 4.07464e-05 (W 6.31947e-05) | 0.004869 ± 3.45856e-05 (W 4.33367e-05) | · | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [in_place]` | 0.004283 ± 0.000135012 (W 3.51622e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0041675 ± 0.000534221 (W 4.38254e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004187 ± 4.38516e-05 (W 6.25568e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0296205 ± 0.000147274 (W 0.00011438) | 0.0282175 ± 9.48418e-05 (W 9.28762e-05) | · |  | 0.02961 ± 0.000147343 (W 0.000155626) | 0.032851 ± 0.000281587 (W 0.000900043) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 0.029495 ± 0.000198324 (W 0.000102124) | 0.0344045 ± 0.000554941 (W 0.000934588) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  |
| `cholesky/n64/b1 [in_place]` | 0.027106 ± 8.52307e-05 (W 9.83167e-05) | - | - | `*` one row has no measurement here | 0.026229 ± 0.000174081 (W 0.000111959) | - | - | `*` one row has no measurement here | 0.026264 ± 0.000171818 (W 0.000104341) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.0845875 ± 0.000193335 (W 0.000263663) | 0.078521 ± 0.00032873 (W 0.000181947) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  | 0.078231 ± 0.000351925 (W 0.000462536) | 0.079493 ± 0.00118165 (W 0.00119953) | · |  | 0.078672 ± 0.00017793 (W 0.000377906) | 0.0796335 ± 0.000677299 (W 0.000774244) | · |  |
| `cholesky/n96/b1 [in_place]` | 0.076928 ± 8.03633e-05 (W 0.000128214) | - | - | `*` one row has no measurement here | 0.070146 ± 0.000284148 (W 0.000175918) | - | - | `*` one row has no measurement here | 0.070442 ± 0.000320775 (W 0.000264675) | - | - | `*` one row has no measurement here |

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.176339 ± 0.000958954 (W 0.00184581) | 0.16925 ± 0.000417042 (W 0.00140824) | · |  | 0.146423 ± 0.00118353 (W 0.00186822) | 0.116237 ± 0.00117793 (W 0.00186568) | 🔴 faer-fork 1.26× slower than `lapack-openblas` |  | 0.137948 ± 0.0017402 (W 0.00108131) | 0.143222 ± 0.000692065 (W 0.0016024) | · |  |
| `cholesky/n128/b1 [in_place]` | 0.163248 ± 0.000580784 (W 0.00110022) | - | - | `*` one row has no measurement here | 0.134606 ± 0.000928909 (W 0.00186757) | - | - | `*` one row has no measurement here | 0.125756 ± 0.00163394 (W 0.00160613) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 1.13784 ± 0.00442161 (W 0.00165856) | 1.22556 ± 0.00635426 (W 0.00382342) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.650186 ± 0.0023699 (W 0.00260716) | 0.546069 ± 0.00283611 (W 0.00251181) | 🔴 faer-fork 1.19× slower than `lapack-openblas` |  | 0.58282 ± 0.00223013 (W 0.00350163) | 0.489445 ± 0.00323565 (W 0.00355888) | 🔴 faer-fork 1.19× slower than `lapack-openblas` |  |
| `cholesky/n256/b1 [in_place]` | 1.0807 ± 0.0043421 (W 0.00196944) | - | - | `*` one row has no measurement here | 0.596975 ± 0.00278077 (W 0.00358824) | - | - | `*` one row has no measurement here | 0.526807 ± 0.00201174 (W 0.00339751) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 7.55303 ± 0.0262556 (W 0.0145478) | 8.71619 ± 0.045506 (W 0.0224289) | 🔵 faer-fork 1.15× faster than `lapack-openblas` |  | 2.77718 ± 0.0168908 (W 0.0052171) | 3.24674 ± 0.00865085 (W 0.00573851) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 2.2091 ± 0.0415679 (W 0.00779341) | 2.11553 ± 0.00578589 (W 0.00454448) | · | `!` between-start range over 5% |
| `cholesky/n512/b1 [in_place]` | 7.24443 ± 0.0225198 (W 0.0126603) | - | - | `*` one row has no measurement here | 2.4969 ± 0.0098067 (W 0.00421467) | - | - | `*` one row has no measurement here | 1.88798 ± 0.00928848 (W 0.0065836) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001142 ± 1.50555e-05 (W 2.01767e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001458 ± 1.23356e-05 (W 2.60169e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001453 ± 1.32916e-05 (W 3.44921e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002735 ± 5.43716e-05 (W 1.94126e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0034665 ± 3.38669e-05 (W 4.1075e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003692 ± 2.25093e-05 (W 4.96662e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0048995 ± 3.88008e-05 (W 3.63771e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0060615 ± 6.34213e-05 (W 4.11213e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0060115 ± 4.32223e-05 (W 5.02179e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007339 ± 5.00017e-05 (W 5.28322e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009002 ± 6.3289e-05 (W 9.10048e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009027 ± 3.61478e-05 (W 9.7251e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.021605 ± 0.000445128 (W 0.000126292) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0224315 ± 0.000127218 (W 0.000219245) | - | - | `*` one row has no measurement here | 0.022998 ± 9.35236e-05 (W 0.000181904) | - | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.0860505 ± 0.000740776 (W 0.00192143) | - | - | `*` one row has no measurement here | 0.0585895 ± 0.000695318 (W 0.000426866) | - | - | `*` one row has no measurement here | 0.0586245 ± 0.000944143 (W 0.000393456) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0134605 ± 4.66923e-05 (W 7.77585e-05) | 0.0125335 ± 0.000127516 (W 7.20313e-05) | 🔴 faer-fork 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.0141965 ± 0.00012472 (W 8.87329e-05) | 0.0125985 ± 8.07193e-05 (W 8.77147e-05) | 🔴 faer-fork 1.13× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) | 0.014357 ± 0.000123278 (W 8.2654e-05) | 0.0126185 ± 2.64858e-05 (W 7.66324e-05) | 🔴 faer-fork 1.14× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [in_place]` | 0.011236 ± 1.78885e-05 (W 4.87987e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011772 ± 7.11102e-05 (W 9.08591e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011702 ± 9.26643e-05 (W 6.11855e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.056831 ± 0.000218141 (W 0.000146551) | 0.0588195 ± 0.00029843 (W 0.000140829) | · |  | 0.063539 ± 0.00125092 (W 0.00165777) | 0.0594705 ± 0.0001569 (W 0.000147428) | 🔴 faer-fork 1.07× slower than `lapack-openblas` (marginal: spread 0.80 of the difference) | `!` between-start range over 5% | 0.0636935 ± 0.000336904 (W 0.000241025) | 0.0592405 ± 0.000152041 (W 0.000196417) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  |
| `solve/n64/b1 [in_place]` | 0.0509295 ± 0.000189749 (W 0.00156085) | - | - | `*` one row has no measurement here | 0.055929 ± 0.00118412 (W 0.000169063) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0560745 ± 0.000140756 (W 0.000329255) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.197968 ± 0.00299026 (W 0.00326716) | 0.162092 ± 0.000627741 (W 0.00155255) | 🔴 faer-fork 1.22× slower than `lapack-openblas` |  | 0.196231 ± 0.00100761 (W 0.00251949) | 0.161136 ± 0.000656977 (W 0.000888038) | 🔴 faer-fork 1.22× slower than `lapack-openblas` |  | 0.196997 ± 0.00152403 (W 0.00325675) | 0.160444 ± 0.00034402 (W 0.00199202) | 🔴 faer-fork 1.23× slower than `lapack-openblas` |  |
| `solve/n96/b1 [in_place]` | 0.137316 ± 0.000613738 (W 0.00183225) | - | - | `*` one row has no measurement here | 0.133854 ± 0.000671117 (W 0.000632972) | - | - | `*` one row has no measurement here | 0.131445 ± 0.000789875 (W 0.0011531) | - | - | `*` one row has no measurement here |

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.417092 ± 0.0029788 (W 0.00335817) | 0.347823 ± 0.00250044 (W 0.00269903) | 🔴 faer-fork 1.20× slower than `lapack-openblas` |  | 0.378887 ± 0.00199582 (W 0.00324477) | 0.206775 ± 0.000546024 (W 0.00172722) | 🔴 faer-fork 1.83× slower than `lapack-openblas` |  | 0.375941 ± 0.0024562 (W 0.00320329) | 0.199597 ± 0.00179635 (W 0.00281775) | 🔴 faer-fork 1.88× slower than `lapack-openblas` |  |
| `solve/n128/b1 [in_place]` | 0.290637 ± 0.00125177 (W 0.00212495) | - | - | `*` one row has no measurement here | 0.244492 ± 0.0026574 (W 0.00269963) | - | - | `*` one row has no measurement here | 0.234068 ± 0.000836796 (W 0.0017923) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 1.98672 ± 0.00742914 (W 0.0063262) | 2.36104 ± 0.0111583 (W 0.00686654) | 🔵 faer-fork 1.19× faster than `lapack-openblas` |  | 1.16906 ± 0.00501359 (W 0.00341803) | 1.12509 ± 0.00282583 (W 0.00195357) | · |  | 1.04442 ± 0.00360258 (W 0.00275077) | 0.775912 ± 0.00519114 (W 0.0035831) | 🔴 faer-fork 1.35× slower than `lapack-openblas` |  |
| `solve/n256/b1 [in_place]` | 1.94902 ± 0.00590788 (W 0.00559184) | - | - | `*` one row has no measurement here | 1.0892 ± 0.00565512 (W 0.00510063) | - | - | `*` one row has no measurement here | 0.899912 ± 0.00338347 (W 0.00239432) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 13.9985 ± 0.0204345 (W 0.0317991) | 16.2014 ± 0.0348439 (W 0.0264232) | 🔵 faer-fork 1.16× faster than `lapack-openblas` |  | 5.7025 ± 0.0201391 (W 0.0122068) | 5.01682 ± 0.0196311 (W 0.012647) | 🔴 faer-fork 1.14× slower than `lapack-openblas` |  | 4.33714 ± 0.0168854 (W 0.00972765) | 2.81686 ± 0.0112702 (W 0.00549423) | 🔴 faer-fork 1.54× slower than `lapack-openblas` |  |
| `solve/n512/b1 [in_place]` | 13.5877 ± 0.0360199 (W 0.0249317) | - | - | `*` one row has no measurement here | 5.28952 ± 0.0161876 (W 0.0129755) | - | - | `*` one row has no measurement here | 3.71601 ± 0.0122905 (W 0.0152913) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0317345 ± 0.000200952 (W 0.000273875) | 0.028157 ± 0.000127453 (W 8.43689e-05) | 🔴 faer-fork 1.13× slower than `lapack-openblas` |  | 0.0304215 ± 0.000178334 (W 0.000221143) | 0.028132 ± 0.000290958 (W 0.000158995) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  | 0.0303615 ± 0.000123492 (W 0.000274138) | 0.027877 ± 0.000180334 (W 6.23667e-05) | 🔴 faer-fork 1.09× slower than `lapack-openblas` |  |
| `qr_factor/n64/b1` | 0.152144 ± 0.000492609 (W 0.00204656) | 0.127001 ± 0.00113953 (W 0.00184752) | 🔴 faer-fork 1.20× slower than `lapack-openblas` |  | 0.114969 ± 0.000541536 (W 0.000512246) | 0.12617 ± 0.000410763 (W 0.00173942) | 🔵 faer-fork 1.10× faster than `lapack-openblas` |  | 0.111482 ± 0.000256196 (W 0.000503109) | 0.126826 ± 0.0016954 (W 0.00157201) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  |
| `qr_factor/n96/b1` | 0.370596 ± 0.000713152 (W 0.00225492) | 0.350699 ± 0.00138626 (W 0.00284183) | 🔴 faer-fork 1.06× slower than `lapack-openblas` |  | 0.244331 ± 0.00110812 (W 0.00202677) | 0.444753 ± 0.00164752 (W 0.00207562) | 🔵 faer-fork 1.82× faster than `lapack-openblas` |  | 0.227274 ± 0.00167009 (W 0.00203651) | 0.480666 ± 0.00157819 (W 0.00145919) | 🔵 faer-fork 2.11× faster than `lapack-openblas` |  |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.710292 ± 0.00346456 (W 0.00376003) | 0.738726 ± 0.0055895 (W 0.00251349) | · |  | 0.411665 ± 0.00275747 (W 0.0024703) | 0.647671 ± 0.00239015 (W 0.00286854) | 🔵 faer-fork 1.57× faster than `lapack-openblas` |  | 0.365548 ± 0.0122529 (W 0.00365426) | 0.644308 ± 0.00426637 (W 0.00303629) | 🔵 faer-fork 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 4.38165 ± 0.0143088 (W 0.00835236) | 5.17467 ± 0.0103823 (W 0.0112902) | 🔵 faer-fork 1.18× faster than `lapack-openblas` |  | 1.54998 ± 0.00215487 (W 0.00535096) | 3.01624 ± 0.0110479 (W 0.00616776) | 🔵 faer-fork 1.95× faster than `lapack-openblas` |  | 1.26886 ± 0.0387665 (W 0.00322875) | 2.72778 ± 0.0162242 (W 0.0076307) | 🔵 faer-fork 2.15× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n512/b1` | 28.3711 ± 0.123091 (W 0.0626239) | 35.302 ± 0.0554139 (W 0.0613501) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 8.97384 ± 0.0264846 (W 0.0146492) | 15.0163 ± 0.0574835 (W 0.0202688) | 🔵 faer-fork 1.67× faster than `lapack-openblas` |  | 4.85913 ± 0.00934433 (W 0.00712706) | 11.8155 ± 0.0381041 (W 0.0252962) | 🔵 faer-fork 2.43× faster than `lapack-openblas` |  |

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.01877 ± 0.00673842 (W 0.00549428) | 1.7562 ± 0.00567504 (W 0.00416363) | 🔴 faer-fork 1.15× slower than `lapack-openblas` |  | 1.15464 ± 0.00635662 (W 0.00320041) | 0.724793 ± 0.00530333 (W 0.00371353) | 🔴 faer-fork 1.59× slower than `lapack-openblas` |  | 1.03404 ± 0.00743701 (W 0.00409157) | 0.581679 ± 0.00196051 (W 0.0033997) | 🔴 faer-fork 1.78× slower than `lapack-openblas` |  |
| `qr_factor/4096x256/b1` | 87.4423 ± 0.275494 (W 0.122143) | 111.891 ± 0.327056 (W 0.188693) | 🔵 faer-fork 1.28× faster than `lapack-openblas` |  | 32.2363 ± 0.0319849 (W 0.0392166) | 35.903 ± 0.125594 (W 0.0559295) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 23.8639 ± 0.0513709 (W 0.0641386) | 24.284 ± 0.0642035 (W 0.0283906) | · |  |

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 95.6609 ± 0.307259 (W 0.195288) | 149.557 ± 0.304844 (W 0.674592) | 🔵 faer-fork 1.56× faster than `lapack-openblas` |  | 24.6614 ± 0.085857 (W 0.0601651) | 53.1665 ± 0.281306 (W 0.0908582) | 🔵 faer-fork 2.16× faster than `lapack-openblas` |  | 13.0054 ± 0.0281463 (W 0.0175058) | 36.8193 ± 0.192295 (W 0.0868432) | 🔵 faer-fork 2.83× faster than `lapack-openblas` |  |
| `qr_factor/64x1024/b1` | 2.21832 ± 0.0111099 (W 0.00525048) | 2.94373 ± 0.0281576 (W 0.00557031) | 🔵 faer-fork 1.33× faster than `lapack-openblas` |  | 0.652103 ± 0.00255927 (W 0.00329864) | 0.957923 ± 0.00300502 (W 0.00171975) | 🔵 faer-fork 1.47× faster than `lapack-openblas` |  | 0.393926 ± 0.0231399 (W 0.00293519) | 0.69077 ± 0.00324406 (W 0.00263642) | 🔵 faer-fork 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.066819 ± 0.000654829 (W 0.000425265) | - | - | `*` one row has no measurement here | 0.062176 ± 0.000381411 (W 0.000457285) | - | - | `*` one row has no measurement here | 0.06155 ± 0.000353797 (W 0.000318963) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.327175 ± 0.0017883 (W 0.00346448) | - | - | `*` one row has no measurement here | 0.212122 ± 0.00147571 (W 0.00203597) | - | - | `*` one row has no measurement here | 0.208303 ± 0.00290969 (W 0.00244006) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.832379 ± 0.0019447 (W 0.00235959) | - | - | `*` one row has no measurement here | 0.496115 ± 0.000736477 (W 0.0028621) | - | - | `*` one row has no measurement here | 0.444663 ± 0.00373735 (W 0.00373101) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.68197 ± 0.0067174 (W 0.00605898) | - | - | `*` one row has no measurement here | 0.895832 ± 0.00567783 (W 0.00290817) | - | - | `*` one row has no measurement here | 0.765012 ± 0.0066449 (W 0.00486679) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 10.894 ± 0.0208034 (W 0.0179054) | - | - | `*` one row has no measurement here | 4.03977 ± 0.00817104 (W 0.00635958) | - | - | `*` one row has no measurement here | 3.12009 ± 0.0218351 (W 0.0105048) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 73.3638 ± 0.135504 (W 0.0770657) | - | - | `*` one row has no measurement here | 24.4648 ± 0.0526942 (W 0.0381912) | - | - | `*` one row has no measurement here | 15.6176 ± 0.361121 (W 0.0326016) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.94405 ± 0.0174912 (W 0.00780223) | - | - | `*` one row has no measurement here | 2.40454 ± 0.0121086 (W 0.00696884) | - | - | `*` one row has no measurement here | 2.05538 ± 0.0116635 (W 0.00737756) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 243.25 ± 0.37622 (W 0.372563) | - | - | `*` one row has no measurement here | 85.7324 ± 0.101291 (W 0.148363) | - | - | `*` one row has no measurement here | 62.6432 ± 0.175362 (W 0.201894) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 102.792 ± 0.290369 (W 0.442593) | - | - | `*` one row has no measurement here | 27.7684 ± 0.0936885 (W 0.063363) | - | - | `*` one row has no measurement here | 15.3015 ± 0.0153585 (W 0.0379469) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 2.40019 ± 0.00316447 (W 0.005315) | - | - | `*` one row has no measurement here | 0.766095 ± 0.00139647 (W 0.00290283) | - | - | `*` one row has no measurement here | 0.501124 ± 0.00194642 (W 0.00186177) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.083731 ± 0.000299444 (W 0.000238728) | 0.102071 ± 0.000915712 (W 0.000248472) | 🔵 faer-fork 1.22× faster than `lapack-openblas` |  | 0.0846125 ± 0.00051629 (W 0.00016263) | 0.101434 ± 0.000504557 (W 0.00096138) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  | 0.0844875 ± 0.000186646 (W 0.000125465) | 0.101069 ± 0.000356658 (W 0.00146061) | 🔵 faer-fork 1.20× faster than `lapack-openblas` |  |
| `svd_values/n32/b1 [in_place]` | 0.083 ± 0.000528648 (W 0.000299204) | - | - | `*` one row has no measurement here | 0.085129 ± 0.000610006 (W 0.00175427) | - | - | `*` one row has no measurement here | 0.0845625 ± 0.000543716 (W 0.00020662) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.341271 ± 0.00123552 (W 0.00232124) | 0.398888 ± 0.00183794 (W 0.00240842) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 0.349507 ± 0.00199158 (W 0.0021019) | 0.395587 ± 0.00310557 (W 0.00251887) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  | 0.357822 ± 0.00216634 (W 0.00182057) | 0.397251 ± 0.00163682 (W 0.002051) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  |
| `svd_values/n64/b1 [in_place]` | 0.345069 ± 0.00127034 (W 0.00165147) | - | - | `*` one row has no measurement here | 0.352397 ± 0.000974105 (W 0.00180858) | - | - | `*` one row has no measurement here | 0.359499 ± 0.00203879 (W 0.00253043) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.861758 ± 0.0032129 (W 0.00141597) | 1.01027 ± 0.00406259 (W 0.0021137) | 🔵 faer-fork 1.17× faster than `lapack-openblas` |  | 0.799858 ± 0.00292978 (W 0.00227594) | 1.25182 ± 0.00308103 (W 0.00243823) | 🔵 faer-fork 1.57× faster than `lapack-openblas` |  | 0.824698 ± 0.00597812 (W 0.00278769) | 1.3482 ± 0.00617114 (W 0.00257756) | 🔵 faer-fork 1.63× faster than `lapack-openblas` |  |
| `svd_values/n96/b1 [in_place]` | 0.86149 ± 0.00226041 (W 0.00215059) | - | - | `*` one row has no measurement here | 0.80223 ± 0.00196484 (W 0.00214956) | - | - | `*` one row has no measurement here | 0.821827 ± 0.00383027 (W 0.00283253) | - | - | `*` one row has no measurement here |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.73452 ± 0.00825576 (W 0.00454984) | 2.2367 ± 0.00878026 (W 0.00723797) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  | 1.40614 ± 0.00635954 (W 0.00374557) | 2.38956 ± 0.00856851 (W 0.00526242) | 🔵 faer-fork 1.70× faster than `lapack-openblas` |  | 1.40538 ± 0.00488073 (W 0.00293243) | 2.48478 ± 0.00652717 (W 0.00604604) | 🔵 faer-fork 1.77× faster than `lapack-openblas` |  |
| `svd_values/n128/b1 [in_place]` | 1.72834 ± 0.00346915 (W 0.00619422) | - | - | `*` one row has no measurement here | 1.40289 ± 0.00918895 (W 0.00496884) | - | - | `*` one row has no measurement here | 1.40375 ± 0.00541896 (W 0.00388874) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 12.4717 ± 0.0369227 (W 0.031556) | 15.6517 ± 0.0341998 (W 0.0302719) | 🔵 faer-fork 1.25× faster than `lapack-openblas` |  | 7.44127 ± 0.125236 (W 0.0159495) | 11.5609 ± 0.0531646 (W 0.0194703) | 🔵 faer-fork 1.55× faster than `lapack-openblas` |  | 6.82945 ± 0.0109328 (W 0.0111843) | 11.4088 ± 0.0936789 (W 0.0207754) | 🔵 faer-fork 1.67× faster than `lapack-openblas` |  |
| `svd_values/n256/b1 [in_place]` | 12.4454 ± 0.0399121 (W 0.0537761) | - | - | `*` one row has no measurement here | 7.33621 ± 0.024063 (W 0.0156802) | - | - | `*` one row has no measurement here | 6.82502 ± 0.0207308 (W 0.0199747) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 87.9893 ± 0.472296 (W 0.494948) | 97.4219 ± 1.41934 (W 0.646846) | 🔵 faer-fork 1.11× faster than `lapack-openblas` |  | 38.2243 ± 0.128865 (W 0.0732558) | 51.3187 ± 0.0871803 (W 0.209859) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  | 30.4395 ± 0.0957287 (W 0.0351581) | 45.7611 ± 0.147043 (W 0.169122) | 🔵 faer-fork 1.50× faster than `lapack-openblas` |  |
| `svd_values/n512/b1 [in_place]` | 88.1159 ± 0.414409 (W 0.46803) | - | - | `*` one row has no measurement here | 38.0763 ± 0.0850725 (W 0.0425719) | - | - | `*` one row has no measurement here | 30.2549 ± 0.159852 (W 0.0327915) | - | - | `*` one row has no measurement here |

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.44814 ± 0.00418917 (W 0.00564094) | 2.63444 ± 0.00699254 (W 0.00529665) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 1.62022 ± 0.00762455 (W 0.00273349) | 1.60202 ± 0.00997611 (W 0.00335602) | · |  | 1.51238 ± 0.00549132 (W 0.00386533) | 1.46336 ± 0.00943462 (W 0.00541204) | · |  |
| `svd_values/1024x64/b1 [in_place]` | 2.42096 ± 0.00316002 (W 0.00404929) | - | - | `*` one row has no measurement here | 1.61565 ± 0.00460108 (W 0.00561953) | - | - | `*` one row has no measurement here | 1.49757 ± 0.107367 (W 0.00408698) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 101.593 ± 0.363275 (W 0.228952) | 136.2 ± 0.278827 (W 0.496875) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  | 41.5234 ± 0.085611 (W 0.102301) | 55.3071 ± 0.250058 (W 0.0518094) | 🔵 faer-fork 1.33× faster than `lapack-openblas` |  | 32.6761 ± 0.0528324 (W 0.0523034) | 43.6827 ± 0.328048 (W 0.0561407) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |
| `svd_values/4096x256/b1 [in_place]` | 101.58 ± 0.325708 (W 0.100347) | - | - | `*` one row has no measurement here | 41.4445 ± 0.144132 (W 0.050786) | - | - | `*` one row has no measurement here | 32.6533 ± 0.10475 (W 0.0495328) | - | - | `*` one row has no measurement here |

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 114.596 ± 1.1327 (W 0.52482) | 287.852 ± 0.575379 (W 1.37394) | 🔵 faer-fork 2.51× faster than `lapack-openblas` |  | 53.7376 ± 0.107996 (W 0.0893452) | 197.361 ± 0.264999 (W 0.222841) | 🔵 faer-fork 3.67× faster than `lapack-openblas` |  | 44.6548 ± 0.114522 (W 0.0632427) | 183.917 ± 0.523378 (W 0.214777) | 🔵 faer-fork 4.12× faster than `lapack-openblas` |  |
| `svd_values/256x4096/b1 [in_place]` | 115.505 ± 1.03855 (W 0.427246) | - | - | `*` one row has no measurement here | 53.6799 ± 0.121932 (W 0.0781142) | - | - | `*` one row has no measurement here | 44.7014 ± 0.0762726 (W 0.0679992) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.57787 ± 0.0140805 (W 0.00934164) | 5.23544 ± 0.111186 (W 0.0185732) | 🔵 faer-fork 2.03× faster than `lapack-openblas` | `!` between-start range over 5% | 1.6995 ± 0.00637575 (W 0.00534674) | 4.66392 ± 0.0555426 (W 0.0165463) | 🔵 faer-fork 2.74× faster than `lapack-openblas` |  | 1.58593 ± 0.0190081 (W 0.00602018) | 4.63747 ± 0.0268634 (W 0.0167077) | 🔵 faer-fork 2.92× faster than `lapack-openblas` |  |
| `svd_values/64x1024/b1 [in_place]` | 2.5398 ± 0.00525218 (W 0.00802774) | - | - | `*` one row has no measurement here | 1.69541 ± 0.00393506 (W 0.00500404) | - | - | `*` one row has no measurement here | 1.58262 ± 0.0171798 (W 0.00502503) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.219545 ± 0.00524778 (W 0.00204677) | 0.227009 ± 0.000460552 (W 0.00181489) | · | `!` between-start range over 5% | 0.211539 ± 0.00116655 (W 0.00167026) | 0.227785 ± 0.000792325 (W 0.00204412) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.212321 ± 0.000609247 (W 0.00146466) | 0.226818 ± 0.00100008 (W 0.00188671) | 🔵 faer-fork 1.07× faster than `lapack-openblas` |  |
| `svd_thin/n32/b1 [in_place]` | 0.216533 ± 0.000362713 (W 0.00178772) | - | - | `*` one row has no measurement here | 0.211128 ± 0.00053952 (W 0.0015629) | - | - | `*` one row has no measurement here | 0.211419 ± 0.011536 (W 0.00129233) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 1.1977 ± 0.00108679 (W 0.0026748) | 0.940338 ± 0.00268248 (W 0.00169621) | 🔴 faer-fork 1.27× slower than `lapack-openblas` |  | 1.03934 ± 0.00221989 (W 0.00213818) | 0.94775 ± 0.00375859 (W 0.0024436) | 🔴 faer-fork 1.10× slower than `lapack-openblas` |  | 1.02872 ± 0.000804927 (W 0.00181698) | 0.948391 ± 0.00160363 (W 0.000945459) | 🔴 faer-fork 1.08× slower than `lapack-openblas` |  |
| `svd_thin/n64/b1 [in_place]` | 1.20043 ± 0.00140395 (W 0.00270751) | - | - | `*` one row has no measurement here | 1.04173 ± 0.0011265 (W 0.00259198) | - | - | `*` one row has no measurement here | 1.03045 ± 0.00308577 (W 0.00144601) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.96483 ± 0.00615673 (W 0.00393614) | 2.53129 ± 0.00193383 (W 0.00473392) | 🔴 faer-fork 1.17× slower than `lapack-openblas` |  | 2.46578 ± 0.00241657 (W 0.00391628) | 2.45769 ± 0.00421162 (W 0.0031522) | · |  | 2.42234 ± 0.00266044 (W 0.00317142) | 2.53199 ± 0.0103834 (W 0.00613136) | · |  |
| `svd_thin/n96/b1 [in_place]` | 2.97348 ± 0.0120084 (W 0.00939) | - | - | `*` one row has no measurement here | 2.47366 ± 0.00631363 (W 0.00472972) | - | - | `*` one row has no measurement here | 2.43025 ± 0.00651645 (W 0.0062663) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 5.27145 ± 0.00967385 (W 0.0106027) | 5.4824 ± 0.0070362 (W 0.0110224) | · |  | 3.16112 ± 0.00991643 (W 0.00626413) | 4.63575 ± 0.0205757 (W 0.0086824) | 🔵 faer-fork 1.47× faster than `lapack-openblas` |  | 2.98737 ± 0.0064739 (W 0.00863323) | 4.59437 ± 0.00817805 (W 0.0110832) | 🔵 faer-fork 1.54× faster than `lapack-openblas` |  |
| `svd_thin/n128/b1 [in_place]` | 5.26124 ± 0.0311836 (W 0.0129739) | - | - | `*` one row has no measurement here | 3.15859 ± 0.00883556 (W 0.0071966) | - | - | `*` one row has no measurement here | 2.97442 ± 0.00725357 (W 0.00519382) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 31.6631 ± 0.104128 (W 0.0570946) | 35.7499 ± 0.129419 (W 0.0403695) | 🔵 faer-fork 1.13× faster than `lapack-openblas` |  | 14.9444 ± 0.0418153 (W 0.0193209) | 22.3283 ± 0.0760854 (W 0.0291506) | 🔵 faer-fork 1.49× faster than `lapack-openblas` |  | 12.9875 ± 0.0413409 (W 0.0245795) | 20.6961 ± 0.0327885 (W 0.0396274) | 🔵 faer-fork 1.59× faster than `lapack-openblas` |  |
| `svd_thin/n256/b1 [in_place]` | 31.5882 ± 0.0783791 (W 0.0841977) | - | - | `*` one row has no measurement here | 14.8148 ± 0.0109982 (W 0.0212786) | - | - | `*` one row has no measurement here | 12.8657 ± 0.034942 (W 0.0247893) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 203.024 ± 0.730725 (W 0.602256) | 230.537 ± 0.423811 (W 0.264575) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 72.7696 ± 0.215949 (W 0.0948783) | 113.135 ± 0.142765 (W 0.146989) | 🔵 faer-fork 1.55× faster than `lapack-openblas` |  | 53.8285 ± 0.125379 (W 0.0928497) | 93.0829 ± 0.0739574 (W 0.103011) | 🔵 faer-fork 1.73× faster than `lapack-openblas` |  |
| `svd_thin/n512/b1 [in_place]` | 202.662 ± 0.45665 (W 0.502443) | - | - | `*` one row has no measurement here | 72.4119 ± 0.188219 (W 0.088442) | - | - | `*` one row has no measurement here | 53.5595 ± 0.0922598 (W 0.129333) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.61673 ± 0.0180891 (W 0.00876701) | 6.11878 ± 0.0161661 (W 0.00790246) | 🔵 faer-fork 1.09× faster than `lapack-openblas` |  | 2.98853 ± 0.00570839 (W 0.00426216) | 3.01334 ± 0.014019 (W 0.00791483) | · |  | 2.59983 ± 0.0056981 (W 0.00892184) | 2.5518 ± 0.0128445 (W 0.00492347) | · |  |
| `svd_thin/1024x64/b1 [in_place]` | 5.58531 ± 0.0158076 (W 0.0184299) | - | - | `*` one row has no measurement here | 2.96961 ± 0.00743968 (W 0.00732115) | - | - | `*` one row has no measurement here | 2.57834 ± 0.0856109 (W 0.00686309) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 262.747 ± 0.377192 (W 6.55204) | 347.004 ± 0.426888 (W 1.06307) | 🔵 faer-fork 1.32× faster than `lapack-openblas` |  | 89.9201 ± 0.259562 (W 0.254085) | 121.853 ± 0.22974 (W 0.127412) | 🔵 faer-fork 1.36× faster than `lapack-openblas` |  | 64.9991 ± 0.087336 (W 0.102064) | 86.7981 ± 0.22166 (W 0.495817) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  |
| `svd_thin/4096x256/b1 [in_place]` | 262.119 ± 0.348664 (W 0.444608) | - | - | `*` one row has no measurement here | 89.1308 ± 0.154743 (W 0.384291) | - | - | `*` one row has no measurement here | 64.1966 ± 0.296035 (W 0.112867) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 275.701 ± 0.268868 (W 6.13455) | 640.819 ± 2.89437 (W 2.29289) | 🔵 faer-fork 2.32× faster than `lapack-openblas` |  | 102.698 ± 0.191635 (W 0.269971) | 396.252 ± 0.770086 (W 0.820248) | 🔵 faer-fork 3.86× faster than `lapack-openblas` |  | 77.9618 ± 0.15543 (W 0.201944) | 358.192 ± 0.858286 (W 1.17628) | 🔵 faer-fork 4.59× faster than `lapack-openblas` |  |
| `svd_thin/256x4096/b1 [in_place]` | 274.913 ± 0.671479 (W 0.252729) | - | - | `*` one row has no measurement here | 101.954 ± 0.0899968 (W 0.140197) | - | - | `*` one row has no measurement here | 77.1252 ± 0.0806669 (W 0.118306) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 5.75802 ± 0.0167802 (W 0.0077767) | 11.1033 ± 0.209529 (W 0.0305474) | 🔵 faer-fork 1.93× faster than `lapack-openblas` |  | 3.13312 ± 0.0250955 (W 0.00426198) | 9.29127 ± 0.0625816 (W 0.0224231) | 🔵 faer-fork 2.97× faster than `lapack-openblas` |  | 2.74706 ± 0.0245755 (W 0.0068237) | 9.26738 ± 0.0898991 (W 0.0290992) | 🔵 faer-fork 3.37× faster than `lapack-openblas` |  |
| `svd_thin/64x1024/b1 [in_place]` | 5.71197 ± 0.0137779 (W 0.00793112) | - | - | `*` one row has no measurement here | 3.11943 ± 0.00638215 (W 0.0108121) | - | - | `*` one row has no measurement here | 2.77429 ± 0.0316826 (W 0.00543168) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.140912 ± 0.000560329 (W 0.00200625) | 0.152589 ± 0.000464367 (W 0.00138127) | 🔵 faer-fork 1.08× faster than `lapack-openblas` |  | 0.137937 ± 0.000711217 (W 0.000283536) | 0.139034 ± 0.000363271 (W 0.00142936) | · |  | 0.138733 ± 0.000472336 (W 0.000408383) | 0.138042 ± 0.000740917 (W 0.000534647) | · |  |
| `eigh/n32/b1 [in_place]` | 0.140406 ± 0.000455724 (W 0.000946279) | - | - | `*` one row has no measurement here | 0.137316 ± 0.000770089 (W 0.000317471) | - | - | `*` one row has no measurement here | 0.138067 ± 0.000558703 (W 0.000300466) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.678518 ± 0.00257128 (W 0.00404544) | 0.65848 ± 0.00208964 (W 0.00249539) | · |  | 0.60079 ± 0.00179059 (W 0.00324108) | 0.583811 ± 0.00243682 (W 0.00210072) | · |  | 0.596181 ± 0.00516621 (W 0.00298494) | 0.571048 ± 0.0028958 (W 0.0039365) | · |  |
| `eigh/n64/b1 [in_place]` | 0.658743 ± 0.00207763 (W 0.00285853) | - | - | `*` one row has no measurement here | 0.575663 ± 0.00342255 (W 0.0024366) | - | - | `*` one row has no measurement here | 0.567448 ± 0.00232395 (W 0.00264685) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.66023 ± 0.00449936 (W 0.00269053) | 1.69646 ± 0.00205645 (W 0.00439555) | · |  | 1.36998 ± 0.00366355 (W 0.00344367) | 1.69751 ± 0.00293955 (W 0.00532502) | 🔵 faer-fork 1.24× faster than `lapack-openblas` |  | 1.33567 ± 0.00297 (W 0.00368335) | 1.72099 ± 0.00616031 (W 0.00445795) | 🔵 faer-fork 1.29× faster than `lapack-openblas` |  |
| `eigh/n96/b1 [in_place]` | 1.65794 ± 0.00480006 (W 0.00492328) | - | - | `*` one row has no measurement here | 1.36379 ± 0.00453986 (W 0.00312261) | - | - | `*` one row has no measurement here | 1.3298 ± 0.00454984 (W 0.00228077) | - | - | `*` one row has no measurement here |

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.3226 ± 0.0076004 (W 0.00820901) | 3.36334 ± 0.011814 (W 0.00610262) | · |  | 2.57751 ± 0.00842569 (W 0.00492045) | 2.706 ± 0.00319172 (W 0.00447992) | · |  | 2.47219 ± 0.00394292 (W 0.00417377) | 2.59213 ± 0.00778699 (W 0.00473946) | · |  |
| `eigh/n128/b1 [in_place]` | 3.31468 ± 0.00701569 (W 0.00647896) | - | - | `*` one row has no measurement here | 2.56644 ± 0.00834381 (W 0.00420442) | - | - | `*` one row has no measurement here | 2.46158 ± 0.00149451 (W 0.003139) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 17.5714 ± 0.0519897 (W 0.018979) | 20.0671 ± 0.047144 (W 0.0458531) | 🔵 faer-fork 1.14× faster than `lapack-openblas` |  | 8.5656 ± 0.0231686 (W 0.0144668) | 11.9179 ± 0.0616276 (W 0.0198751) | 🔵 faer-fork 1.39× faster than `lapack-openblas` |  | 7.57962 ± 0.0267507 (W 0.0122968) | 10.7759 ± 0.0373555 (W 0.0179488) | 🔵 faer-fork 1.42× faster than `lapack-openblas` |  |
| `eigh/n256/b1 [in_place]` | 17.5146 ± 0.0649338 (W 0.0194363) | - | - | `*` one row has no measurement here | 8.51041 ± 0.0218598 (W 0.00980419) | - | - | `*` one row has no measurement here | 7.53481 ± 0.023787 (W 0.00945713) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 106.153 ± 0.258775 (W 0.192169) | 142.059 ± 0.410111 (W 0.608056) | 🔵 faer-fork 1.34× faster than `lapack-openblas` |  | 39.2025 ± 0.103039 (W 0.411926) | 55.4848 ± 0.0944614 (W 0.109977) | 🔵 faer-fork 1.42× faster than `lapack-openblas` |  | 30.3198 ± 0.0270535 (W 0.212087) | 43.2463 ± 0.0800622 (W 0.210081) | 🔵 faer-fork 1.43× faster than `lapack-openblas` |  |
| `eigh/n512/b1 [in_place]` | 105.954 ± 0.0786454 (W 0.159753) | - | - | `*` one row has no measurement here | 38.9727 ± 0.108433 (W 0.0339306) | - | - | `*` one row has no measurement here | 30.2149 ± 0.0438073 (W 0.0434171) | - | - | `*` one row has no measurement here |

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028388 ± 0.000104544 (W 9.13674e-05) | - | - | `*` one row has no measurement here | 0.015093 ± 5.09526e-05 (W 0.000168028) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0110455 ± 6.41425e-05 (W 0.000164156) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0283875 ± 4.68999e-05 (W 6.84674e-05) | - | - | `*` one row has no measurement here | 0.015043 ± 0.0001435 (W 0.000193496) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011196 ± 5.71548e-05 (W 0.000157901) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.159067 ± 0.000320385 (W 0.00197313) | - | - | `*` one row has no measurement here | 0.061509 ± 0.000413743 (W 0.000259454) | - | - | `*` one row has no measurement here | 0.038517 ± 0.000266982 (W 0.000313738) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.158911 ± 0.00032847 (W 0.000798831) | - | - | `*` one row has no measurement here | 0.0614595 ± 0.00011748 (W 0.000294079) | - | - | `*` one row has no measurement here | 0.038176 ± 0.000187719 (W 0.00034348) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.465602 ± 0.00184195 (W 0.000290462) | - | - | `*` one row has no measurement here | 0.151943 ± 0.000491672 (W 0.00128295) | - | - | `*` one row has no measurement here | 0.087288 ± 0.000360329 (W 0.00120034) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.467626 ± 0.00204308 (W 0.00187681) | - | - | `*` one row has no measurement here | 0.151918 ± 0.000715927 (W 0.00143597) | - | - | `*` one row has no measurement here | 0.086741 ± 0.000455013 (W 0.000531854) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.04378 ± 0.00312089 (W 0.00235772) | - | - | `*` one row has no measurement here | 0.288026 ± 0.00134171 (W 0.00197896) | - | - | `*` one row has no measurement here | 0.179946 ± 0.00131327 (W 0.00189023) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.04676 ± 0.0020532 (W 0.0033291) | - | - | `*` one row has no measurement here | 0.286694 ± 0.00131115 (W 0.00196973) | - | - | `*` one row has no measurement here | 0.181355 ± 0.000950596 (W 0.00175252) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.50111 ± 0.0085507 (W 0.016342) | - | - | `*` one row has no measurement here | 1.95233 ± 0.0111397 (W 0.00516801) | - | - | `*` one row has no measurement here | 1.0225 ± 0.00287959 (W 0.00184246) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.50799 ± 0.0184896 (W 0.0106131) | - | - | `*` one row has no measurement here | 1.95412 ± 0.00707096 (W 0.0025483) | - | - | `*` one row has no measurement here | 1.02411 ± 0.00422201 (W 0.00241067) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.8186 ± 0.0561408 (W 0.0842735) | - | - | `*` one row has no measurement here | 14.6805 ± 0.0272947 (W 0.0228445) | - | - | `*` one row has no measurement here | 8.1335 ± 0.0370447 (W 0.0900741) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.8486 ± 0.0356662 (W 0.140622) | - | - | `*` one row has no measurement here | 14.6852 ± 0.0248575 (W 0.024185) | - | - | `*` one row has no measurement here | 8.05256 ± 0.137301 (W 0.117444) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | faer-fork 4T | lapack-openblas 4T | vs `lapack-openblas` 4T | notes 4T | faer-fork 8T | lapack-openblas 8T | vs `lapack-openblas` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.25514 ± 0.00930638 (W 0.00394568) | - | - | `*` one row has no measurement here | 0.662181 ± 0.0058103 (W 0.00308935) | - | - | `*` one row has no measurement here | 0.389302 ± 0.00529704 (W 0.00279692) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.25647 ± 0.00834678 (W 0.00271431) | - | - | `*` one row has no measurement here | 0.665236 ± 0.0067466 (W 0.00369677) | - | - | `*` one row has no measurement here | 0.388981 ± 0.00287033 (W 0.00421494) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.13 ± 0.140905 (W 0.188944) | - | - | `*` one row has no measurement here | 39.1758 ± 0.0648725 (W 0.118808) | - | - | `*` one row has no measurement here | 24.9591 ± 0.724378 (W 1.16209) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 138.099 ± 0.141602 (W 0.167773) | - | - | `*` one row has no measurement here | 39.2053 ± 0.0547043 (W 0.111023) | - | - | `*` one row has no measurement here | 25.8488 ± 0.607153 (W 1.11026) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `40d4801d3eefd6ac5b1b5d124151a5990c61cac9`
- toolkit commit: `d487991f2fa2e1a151f78389c5ef449a614e750c`
- measured binary SHA-256: `3a4a0f9413b5180191d62b274e8507303a63c0369bc8fa5749368025696a9d52`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --checkout extern/t4a-faer --upstream ./extern/upstream-faer --vendor openblas --engines faer-fork,lapack-openblas --dtypes f64,c64 --reps 5 --aa 6 --prime-ms 250 --label pub-325e482-20261113-openblas --no-publish --threads 1,4,8`
- raw data: `data/results/zen5-cpu/faer-kernels/20261113T163232Z-pub-325e482-20261113-openblas/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=24`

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
