# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `f990be0ea5d6`
- timestamp: `2026-11-21T03:40:41.611941Z`
- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `aocl` 6.0.0, linked shared, kernel `blis=zen5, flame=avx512dq`, openmp threading, config `AOCL-BLAS 6.0.0 Build 20261026; AOCL-LAPACK 6.0.0 Build 20261026, supports LAPACK 3.12.1 w/o Index-64 interfaces; mapped=/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libaoclutils.so:/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libblis-mt.so.6.0.0:/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.35%, worst 120.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 422 of 5064 engine cells exceed 5% and carry `!`; median within-process relative SD 0.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002354 ± 1.56258e-05 (W 1.95621e-05) | 0.0023195 ± 1.2502e-05 (W 3.8204e-05) | · | dispatch-dominated (row under 20 us) | 0.0024195 ± 3.05117e-05 (W 3.51123e-05) | 0.0023095 ± 2.90907e-05 (W 3.20444e-05) | · | dispatch-dominated (row under 20 us) | 0.002409 ± 1.84472e-05 (W 2.96251e-05) | 0.002314 ± 1.46617e-05 (W 2.87944e-05) | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017167 ± 2.84113e-05 (W 7.24323e-05) | 0.016941 ± 2.15932e-05 (W 4.73267e-05) | · | dispatch-dominated (row under 20 us) | 0.0112355 ± 0.000199436 (W 0.000274779) | 0.006227 ± 7.02778e-05 (W 8.22762e-05) | 🔴 faer-fork 1.80× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0096175 ± 6.10107e-05 (W 0.000110002) | 0.004549 ± 6.17759e-05 (W 9.66076e-05) | 🔴 faer-fork 2.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056794 ± 0.000292648 (W 0.000521212) | 0.0565705 ± 0.000186756 (W 8.52535e-05) | · |  | 0.0227475 ± 0.000276165 (W 0.000337437) | 0.0161745 ± 7.3283e-05 (W 8.86647e-05) | 🔴 faer-fork 1.41× slower than `lapack-aocl` |  | 0.020017 ± 6.12321e-05 (W 8.11854e-05) | 0.009643 ± 7.20555e-05 (W 0.000206226) | 🔴 faer-fork 2.08× slower than `lapack-aocl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133721 ± 0.000198474 (W 0.00105581) | 0.133062 ± 0.000400591 (W 0.00108391) | · |  | 0.0453185 ± 0.000360049 (W 0.00024671) | 0.0356335 ± 0.000382914 (W 0.000150257) | 🔴 faer-fork 1.27× slower than `lapack-aocl` |  | 0.0327705 ± 0.000668019 (W 0.000924027) | 0.0212395 ± 0.000127387 (W 0.000604309) | 🔴 faer-fork 1.54× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.453478 ± 0.0026618 (W 0.00198484) | 0.447754 ± 0.00252884 (W 0.00187624) | · |  | 0.120569 ± 0.000757084 (W 0.00158641) | 0.114365 ± 0.000410772 (W 0.000997593) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 0.0859405 ± 0.000429591 (W 0.000840656) | 0.058925 ± 0.000220745 (W 0.000160611) | 🔴 faer-fork 1.46× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 1.07032 ± 0.00264316 (W 0.00232913) | 1.06458 ± 0.0164365 (W 0.001511) | · |  | 0.289467 ± 0.000967567 (W 0.00176065) | 0.269312 ± 0.000667709 (W 0.00156545) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  | 0.164386 ± 0.00187651 (W 0.00180523) | 0.143704 ± 0.000364582 (W 0.00115163) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 3.60505 ± 0.00772801 (W 0.00536997) | 3.66314 ± 0.0579338 (W 0.00947559) | · |  | 0.914567 ± 0.00443882 (W 0.00283956) | 0.908205 ± 0.00571184 (W 0.00147199) | · |  | 0.47804 ± 0.00190081 (W 0.00288932) | 0.459275 ± 0.00500673 (W 0.00176765) | · |  |
| `gemm/512x512x512/b1` | 8.57605 ± 0.030898 (W 0.0131394) | 8.73597 ± 0.0209827 (W 0.0157152) | · |  | 2.20296 ± 0.00646489 (W 0.00386882) | 2.18846 ± 0.00935091 (W 0.00418235) | · |  | 1.13065 ± 0.00477173 (W 0.00242044) | 1.13042 ± 0.00412788 (W 0.00375473) | · |  |
| `gemm/768x768x768/b1` | 29.2533 ± 0.110015 (W 0.0445264) | 29.1961 ± 0.204964 (W 0.0323453) | · |  | 7.49199 ± 0.0195764 (W 0.00637086) | 7.43196 ± 0.0145239 (W 0.0119908) | · |  | 3.87013 ± 0.00915093 (W 0.012942) | 3.79083 ± 0.031787 (W 0.0147374) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.27375 ± 0.00255696 (W 0.004893) | 1.03081 ± 0.00458987 (W 0.00158631) | 🔴 faer-fork 1.24× slower than `lapack-aocl` |  | 0.423152 ± 0.00344088 (W 0.00446335) | 0.311711 ± 0.00104764 (W 0.0039895) | 🔴 faer-fork 1.36× slower than `lapack-aocl` |  | 0.419705 ± 0.002407 (W 0.00289634) | 0.163481 ± 0.00101298 (W 0.000590617) | 🔴 faer-fork 2.57× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.07948 ± 0.00377236 (W 0.00659457) | 1.16432 ± 0.0171761 (W 0.00904547) | 🔵 faer-fork 1.08× faster than `lapack-aocl` |  | 0.309215 ± 0.00293055 (W 0.00183286) | 0.285916 ± 0.00185796 (W 0.00169105) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  | 0.186885 ± 0.000767353 (W 0.00248862) | 0.201342 ± 0.00187094 (W 0.0109253) | 🔵 faer-fork 1.08× faster than `lapack-aocl` (marginal: spread 0.76 of the difference) |  |
| `gemm/4096x64x64/b1` | 1.0892 ± 0.00645632 (W 0.00122635) | 1.10338 ± 0.00330393 (W 0.00308152) | · |  | 0.276634 ± 0.000332285 (W 0.00149794) | 0.275357 ± 0.00111195 (W 0.00156734) | · |  | 0.141312 ± 0.00091504 (W 0.00163983) | 0.138953 ± 0.00127354 (W 0.00140137) | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.13099 ± 0.00426719 (W 0.00196976) | 1.12544 ± 0.0097146 (W 0.00210404) | · |  | 0.296936 ± 0.00132707 (W 0.00194858) | 0.280104 ± 0.0016391 (W 0.00161304) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  | 0.154418 ± 0.000537499 (W 0.00130993) | 0.142925 ± 0.000897522 (W 0.00103078) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002359 ± 3.55382e-05 (W 1.58021e-05) | 0.0023195 ± 1.36235e-05 (W 4.0848e-05) | · | dispatch-dominated (row under 20 us) | 0.0024495 ± 3.60966e-05 (W 3.92778e-05) | 0.0023195 ± 1.14441e-05 (W 6.14959e-05) | 🔴 faer-fork 1.06× slower than `lapack-aocl` (marginal: spread 0.70 of the difference) | dispatch-dominated (row under 20 us) | 0.0024195 ± 4.11372e-05 (W 2.61707e-05) | 0.0023195 ± 1.28167e-05 (W 3.68741e-05) | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0171575 ± 0.000109788 (W 4.98041e-05) | 0.016901 ± 6.77112e-05 (W 6.1374e-05) | · | dispatch-dominated (row under 20 us) | 0.011057 ± 9.91457e-05 (W 0.000112562) | 0.0061565 ± 4.42071e-05 (W 0.000102371) | 🔴 faer-fork 1.80× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0096535 ± 5.57079e-05 (W 7.73867e-05) | 0.004589 ± 7.01589e-05 (W 8.57761e-05) | 🔴 faer-fork 2.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.056699 ± 0.00018721 (W 8.04071e-05) | 0.0565445 ± 0.000275395 (W 7.83134e-05) | · |  | 0.0229225 ± 0.000240827 (W 0.00031314) | 0.01621 ± 8.14903e-05 (W 0.000138595) | 🔴 faer-fork 1.41× slower than `lapack-aocl` |  | 0.019954 ± 0.000109753 (W 8.15017e-05) | 0.009543 ± 6.23263e-05 (W 0.000136455) | 🔴 faer-fork 2.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.133088 ± 0.000573685 (W 0.000736586) | 0.133094 ± 0.000412415 (W 0.00124605) | · |  | 0.045429 ± 0.000290538 (W 0.000687858) | 0.035636 ± 0.000134977 (W 0.000121463) | 🔴 faer-fork 1.27× slower than `lapack-aocl` |  | 0.0320445 ± 0.000709771 (W 0.000972482) | 0.021239 ± 0.00013195 (W 0.000104651) | 🔴 faer-fork 1.51× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.451513 ± 0.00167049 (W 0.00185088) | 0.447183 ± 0.00189861 (W 0.00192945) | · |  | 0.120205 ± 0.00130338 (W 0.00155893) | 0.114293 ± 0.000338407 (W 0.000302957) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 0.086064 ± 0.000464054 (W 0.000983706) | 0.058794 ± 0.000318198 (W 0.000175711) | 🔴 faer-fork 1.46× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 1.06937 ± 0.00567373 (W 0.00253337) | 1.06558 ± 0.00467395 (W 0.00376116) | · |  | 0.290467 ± 0.00105345 (W 0.00148302) | 0.268896 ± 0.00118194 (W 0.00142654) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  | 0.164397 ± 0.00165071 (W 0.00172219) | 0.143642 ± 0.000549124 (W 0.00134941) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 3.60943 ± 0.0207152 (W 0.0115328) | 3.67245 ± 0.0392716 (W 0.00649818) | · |  | 0.9135 ± 0.00275918 (W 0.00231198) | 0.912378 ± 0.00383145 (W 0.00164061) | · |  | 0.475495 ± 0.00257525 (W 0.00244181) | 0.456464 ± 0.00296296 (W 0.00196155) | · |  |
| `gemm/512x512x512/b1` | 8.56171 ± 0.0204764 (W 0.0158153) | 8.72305 ± 0.0269436 (W 0.0156721) | · |  | 2.20182 ± 0.00496003 (W 0.00358541) | 2.18838 ± 0.00873335 (W 0.00324918) | · |  | 1.12981 ± 0.00297771 (W 0.0033482) | 1.12553 ± 0.00459385 (W 0.0031595) | · |  |
| `gemm/768x768x768/b1` | 29.3542 ± 0.132724 (W 0.0450271) | 29.2377 ± 0.192019 (W 0.0511661) | · |  | 7.48739 ± 0.0141456 (W 0.00543592) | 7.42 ± 0.0343703 (W 0.00766128) | · |  | 3.86623 ± 0.0177837 (W 0.0164391) | 3.79561 ± 0.016422 (W 0.0241116) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.02451 ± 0.0207931 (W 0.00327997) | 1.05777 ± 0.0103335 (W 0.00179536) | · | `!` between-start range over 5% | 0.323286 ± 0.00141608 (W 0.00407089) | 0.276705 ± 0.00165163 (W 0.00327129) | 🔴 faer-fork 1.17× slower than `lapack-aocl` |  | 0.195227 ± 0.00196878 (W 0.00357279) | 0.144362 ± 0.000611709 (W 0.00248526) | 🔴 faer-fork 1.35× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.09409 ± 0.00305734 (W 0.00827584) | 1.13726 ± 0.0045127 (W 0.0073831) | · |  | 0.298314 ± 0.00321905 (W 0.00242922) | 0.29488 ± 0.00204013 (W 0.00143222) | · |  | 0.180765 ± 0.00141351 (W 0.00310911) | 0.200601 ± 0.00256811 (W 0.00306755) | 🔵 faer-fork 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.12884 ± 0.00513235 (W 0.0023627) | 1.12358 ± 0.00579351 (W 0.00230937) | · |  | 0.296218 ± 0.000920822 (W 0.00156687) | 0.279982 ± 0.00181394 (W 0.00134259) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  | 0.154318 ± 0.000598655 (W 0.00125317) | 0.142323 ± 0.000540343 (W 0.0011842) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.08587 ± 0.0022029 (W 0.00430844) | 1.1027 ± 0.00383117 (W 0.00212661) | · |  | 0.276767 ± 0.000973536 (W 0.00203536) | 0.275277 ± 0.00045328 (W 0.00177495) | · |  | 0.141279 ± 0.000543994 (W 0.000737773) | 0.13801 ± 0.000677663 (W 0.000787639) | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0088675 ± 3.4506e-05 (W 3.25673e-05) | 0.0086715 ± 2.84605e-05 (W 4.90901e-05) | · | dispatch-dominated (row under 20 us) | 0.009412 ± 0.000186932 (W 8.48093e-05) | 0.0041175 ± 4.25864e-05 (W 6.90985e-05) | 🔴 faer-fork 2.29× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.009744 ± 9.53702e-05 (W 9.40297e-05) | 0.0034665 ± 9.62718e-05 (W 0.000100442) | 🔴 faer-fork 2.81× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0676805 ± 6.43988e-05 (W 6.13052e-05) | 0.0667495 ± 8.40185e-05 (W 8.92048e-05) | · |  | 0.0288835 ± 0.000178003 (W 0.000200441) | 0.0187405 ± 7.90479e-05 (W 0.000131809) | 🔴 faer-fork 1.54× slower than `lapack-aocl` |  | 0.0266015 ± 6.43721e-05 (W 6.9533e-05) | 0.011696 ± 4.62025e-05 (W 0.000111729) | 🔴 faer-fork 2.27× slower than `lapack-aocl` |  |
| `gemm/96x96x96/b1` | 0.226595 ± 0.000359503 (W 0.00123731) | 0.223939 ± 0.000112636 (W 0.00106526) | · |  | 0.078472 ± 0.000210458 (W 0.00049221) | 0.05861 ± 0.000204521 (W 7.51688e-05) | 🔴 faer-fork 1.34× slower than `lapack-aocl` |  | 0.0396465 ± 0.000184141 (W 7.3007e-05) | 0.0311185 ± 0.000225203 (W 0.000150086) | 🔴 faer-fork 1.27× slower than `lapack-aocl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.537183 ± 0.00366493 (W 0.00193992) | 0.530844 ± 0.00209096 (W 0.0023036) | · |  | 0.153319 ± 0.000812671 (W 0.00113223) | 0.135945 ± 0.000564475 (W 0.00116621) | 🔴 faer-fork 1.13× slower than `lapack-aocl` |  | 0.102989 ± 0.000741983 (W 0.000796987) | 0.0738915 ± 0.000354651 (W 0.000149788) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 1.80291 ± 0.00922227 (W 0.00406789) | 1.79345 ± 0.00839084 (W 0.00345018) | · |  | 0.456763 ± 0.00120918 (W 0.00214867) | 0.456604 ± 0.00226743 (W 0.00161205) | · |  | 0.233363 ± 0.000380517 (W 0.00139306) | 0.227905 ± 0.00107042 (W 0.00110992) | · |  |
| `gemm/256x256x256/b1` | 4.27208 ± 0.0170766 (W 0.00487406) | 4.39828 ± 0.103981 (W 0.00617058) | · | `!` between-start range over 5% | 1.10796 ± 0.00343025 (W 0.00211114) | 1.10912 ± 0.00457396 (W 0.00157921) | · |  | 0.578201 ± 0.00308775 (W 0.00238382) | 0.568142 ± 0.00174021 (W 0.00213785) | · |  |
| `gemm/384x384x384/b1` | 14.3601 ± 0.0534059 (W 0.0262853) | 14.6592 ± 0.0358395 (W 0.0199794) | · |  | 3.62337 ± 0.0131586 (W 0.00406318) | 3.66041 ± 0.015241 (W 0.00632567) | · |  | 1.81601 ± 0.00558112 (W 0.00409785) | 1.83238 ± 0.00936168 (W 0.00194583) | · |  |
| `gemm/512x512x512/b1` | 34.1072 ± 0.0854158 (W 0.0333277) | 35.5195 ± 0.137553 (W 0.0834823) | · |  | 8.62776 ± 0.0215103 (W 0.0118804) | 8.86576 ± 0.0239829 (W 0.016281) | · |  | 4.42302 ± 0.00931811 (W 0.00936548) | 4.53062 ± 0.0154873 (W 0.00504844) | · |  |
| `gemm/768x768x768/b1` | 116.015 ± 0.233577 (W 0.106992) | 122.09 ± 0.291802 (W 0.232683) | 🔵 faer-fork 1.05× faster than `lapack-aocl` |  | 29.3599 ± 0.0621912 (W 0.0337336) | 30.7813 ± 0.0437888 (W 0.0609068) | · |  | 14.8674 ± 0.0439621 (W 0.0216171) | 15.5941 ± 0.047277 (W 0.019237) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.14928 ± 0.0111723 (W 0.00578136) | 4.6995 ± 0.0124929 (W 0.0126031) | 🔵 faer-fork 1.13× faster than `lapack-aocl` |  | 1.65218 ± 0.00549195 (W 0.00652598) | 1.28777 ± 0.00666743 (W 0.00427444) | 🔴 faer-fork 1.28× slower than `lapack-aocl` |  | 0.893222 ± 0.00921256 (W 0.0185467) | 0.784676 ± 0.00216557 (W 0.00475065) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 4.37067 ± 0.020824 (W 0.00968539) | 4.15478 ± 0.0205923 (W 0.0027315) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 1.15455 ± 0.005077 (W 0.00355265) | 1.03952 ± 0.0045255 (W 0.0010816) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  | 0.590957 ± 0.00475887 (W 0.00170164) | 0.524466 ± 0.001626 (W 0.0036667) | 🔴 faer-fork 1.13× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 4.37845 ± 0.0204016 (W 0.00703538) | 4.31585 ± 0.00485812 (W 0.00599313) | · |  | 1.1268 ± 0.00283498 (W 0.00218644) | 1.08115 ± 0.00490335 (W 0.00215947) | · |  | 0.56834 ± 0.0028124 (W 0.00310589) | 0.538422 ± 0.00140689 (W 0.0026897) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.4338 ± 0.010002 (W 0.00917194) | 4.44547 ± 0.0290356 (W 0.00456873) | · |  | 1.16508 ± 0.00658014 (W 0.00426122) | 1.10587 ± 0.00623649 (W 0.0019294) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 0.569877 ± 0.00150648 (W 0.00370846) | 0.546542 ± 0.00191296 (W 0.00171424) | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.008831 ± 3.1676e-05 (W 4.18181e-05) | 0.008652 ± 1.19164e-05 (W 4.97962e-05) | · | dispatch-dominated (row under 20 us) | 0.009788 ± 0.000274933 (W 0.000215074) | 0.0041125 ± 2.96018e-05 (W 0.000119634) | 🔴 faer-fork 2.38× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0096825 ± 5.65028e-05 (W 0.000145314) | 0.0034315 ± 4.87606e-05 (W 8.88003e-05) | 🔴 faer-fork 2.82× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0678125 ± 0.000100822 (W 8.8146e-05) | 0.0667445 ± 0.000163357 (W 0.00143503) | · |  | 0.0288135 ± 0.000263095 (W 0.000441765) | 0.0186745 ± 7.32487e-05 (W 7.62507e-05) | 🔴 faer-fork 1.54× slower than `lapack-aocl` |  | 0.026694 ± 0.0001446 (W 8.22662e-05) | 0.011817 ± 8.43801e-05 (W 0.000118604) | 🔴 faer-fork 2.26× slower than `lapack-aocl` |  |
| `gemm/96x96x96/b1` | 0.226614 ± 0.000866708 (W 0.0014483) | 0.223812 ± 0.000340477 (W 0.00115062) | · |  | 0.078261 ± 0.000307509 (W 0.000477888) | 0.058509 ± 0.00028805 (W 0.000119813) | 🔴 faer-fork 1.34× slower than `lapack-aocl` |  | 0.0395975 ± 0.000173546 (W 7.88512e-05) | 0.030963 ± 0.000151256 (W 0.00014095) | 🔴 faer-fork 1.28× slower than `lapack-aocl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.537151 ± 0.00212378 (W 0.00168261) | 0.529287 ± 0.00166295 (W 0.00163709) | · |  | 0.153229 ± 0.000734851 (W 0.00123265) | 0.135877 ± 0.00050436 (W 0.00134621) | 🔴 faer-fork 1.13× slower than `lapack-aocl` |  | 0.10272 ± 0.000324988 (W 0.00052743) | 0.073547 ± 0.00029149 (W 0.000147874) | 🔴 faer-fork 1.40× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 1.8053 ± 0.00406488 (W 0.00239528) | 1.78939 ± 0.00588405 (W 0.00321592) | · |  | 0.457348 ± 0.00167903 (W 0.00227726) | 0.455432 ± 0.00151573 (W 0.00172531) | · |  | 0.233708 ± 0.000961616 (W 0.00154676) | 0.228293 ± 0.000681384 (W 0.00163856) | · |  |
| `gemm/256x256x256/b1` | 4.26153 ± 0.0145778 (W 0.00927845) | 4.3698 ± 0.0229711 (W 0.00720334) | · |  | 1.10928 ± 0.00208073 (W 0.00188423) | 1.10442 ± 0.00358859 (W 0.00125679) | · |  | 0.577826 ± 0.00200599 (W 0.00205648) | 0.566561 ± 0.00178903 (W 0.00201746) | · |  |
| `gemm/384x384x384/b1` | 14.4009 ± 0.0841008 (W 0.0277753) | 14.6306 ± 0.0821069 (W 0.0207665) | · |  | 3.6185 ± 0.00723862 (W 0.00602927) | 3.65378 ± 0.0128693 (W 0.00433375) | · |  | 1.81902 ± 0.0194228 (W 0.0058734) | 1.83249 ± 0.00727583 (W 0.00335935) | · |  |
| `gemm/512x512x512/b1` | 34.1994 ± 0.0526326 (W 0.0452341) | 35.4792 ± 0.107898 (W 0.052187) | · |  | 8.62862 ± 0.0185475 (W 0.0199618) | 8.86069 ± 0.0221642 (W 0.0111494) | · |  | 4.42169 ± 0.0109958 (W 0.00786142) | 4.53117 ± 0.0165746 (W 0.0059816) | · |  |
| `gemm/768x768x768/b1` | 115.973 ± 0.226679 (W 0.102335) | 121.831 ± 1.16564 (W 0.124693) | · |  | 29.366 ± 0.0913591 (W 0.0258817) | 30.7294 ± 0.088007 (W 0.0693935) | · |  | 14.8546 ± 0.0464041 (W 0.018281) | 15.6018 ± 0.0555008 (W 0.0175263) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 4.06584 ± 0.0119 (W 0.00750749) | 4.17948 ± 0.00942902 (W 0.0119087) | · |  | 1.1777 ± 0.0066389 (W 0.00482938) | 1.06015 ± 0.00932763 (W 0.00182845) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  | 0.650678 ± 0.00162491 (W 0.0072121) | 0.570951 ± 0.00564192 (W 0.00485559) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 4.3607 ± 0.0163552 (W 0.00658183) | 4.17216 ± 0.00762657 (W 0.00960171) | · |  | 1.15801 ± 0.00357079 (W 0.00530581) | 1.05519 ± 0.00286005 (W 0.00412948) | 🔴 faer-fork 1.10× slower than `lapack-aocl` |  | 0.585457 ± 0.00266816 (W 0.00334896) | 0.554742 ± 0.00404506 (W 0.00558428) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 4.42324 ± 0.0140793 (W 0.00756334) | 4.43698 ± 0.0118821 (W 0.00961519) | · |  | 1.15944 ± 0.0101935 (W 0.00437036) | 1.10566 ± 0.00476147 (W 0.00234312) | · |  | 0.572375 ± 0.000947299 (W 0.00334009) | 0.547114 ± 0.00107087 (W 0.00270751) | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 4.37701 ± 0.00487799 (W 0.00496487) | 4.31626 ± 0.00640709 (W 0.00497462) | · |  | 1.12808 ± 0.00441019 (W 0.00218261) | 1.08083 ± 0.00557774 (W 0.00260877) | · |  | 0.571112 ± 0.0041941 (W 0.00289624) | 0.538348 ± 0.00192445 (W 0.0018142) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001287 ± 1.46379e-05 (W 3.49309e-05) | 0.001267 ± 1.18392e-05 (W 3.63477e-05) | · | dispatch-dominated (row under 20 us) | 0.001323 ± 1.45006e-05 (W 3.38704e-05) | 0.0023995 ± 6.6204e-05 (W 7.39329e-05) | 🔵 faer-fork 1.81× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001343 ± 1.56301e-05 (W 2.37213e-05) | 0.0026 ± 1.96342e-05 (W 7.74199e-05) | 🔵 faer-fork 1.94× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0086265 ± 3.39043e-05 (W 3.04855e-05) | 0.0085455 ± 4.18796e-05 (W 0.00053585) | · | dispatch-dominated (row under 20 us) | 0.0061615 ± 0.000105966 (W 0.000159454) | 0.0062365 ± 7.84576e-05 (W 8.89365e-05) | · | dispatch-dominated (row under 20 us) | 0.0054005 ± 8.35953e-05 (W 0.000101671) | 0.0046035 ± 6.24628e-05 (W 0.000112942) | 🔴 faer-fork 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.028467 ± 0.000137706 (W 3.93493e-05) | 0.029038 ± 0.000100749 (W 5.35913e-05) | · |  | 0.0128785 ± 8.87771e-05 (W 0.000206453) | 0.011331 ± 7.15849e-05 (W 0.000119607) | 🔴 faer-fork 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.01075 ± 7.40342e-05 (W 0.000103914) | 0.0070485 ± 7.28533e-05 (W 0.000124185) | 🔴 faer-fork 1.53× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0667475 ± 0.000279398 (W 0.000542077) | 0.0674695 ± 0.000250417 (W 9.56947e-05) | · |  | 0.021886 ± 0.000190605 (W 0.000356898) | 0.019331 ± 0.000124233 (W 0.000675078) | 🔴 faer-fork 1.13× slower than `lapack-aocl` |  | 0.0221475 ± 0.000117937 (W 0.000370068) | 0.0117265 ± 6.70266e-05 (W 0.000119425) | 🔴 faer-fork 1.89× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.223795 ± 0.00108026 (W 0.00122054) | 0.22315 ± 0.000797279 (W 0.00162583) | · |  | 0.0838055 ± 0.000725048 (W 0.000801656) | 0.076498 ± 0.000327827 (W 0.000685058) | 🔴 faer-fork 1.10× slower than `lapack-aocl` |  | 0.048552 ± 0.000610811 (W 0.00138888) | 0.0401495 ± 4.65389e-05 (W 0.000158077) | 🔴 faer-fork 1.21× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.531371 ± 0.00112316 (W 0.0018464) | 0.544624 ± 0.00191977 (W 0.00219265) | · |  | 0.157965 ± 0.000359079 (W 0.0010439) | 0.136722 ± 0.000161734 (W 0.000139915) | 🔴 faer-fork 1.16× slower than `lapack-aocl` |  | 0.107329 ± 0.000564694 (W 0.000942428) | 0.0707515 ± 0.000294681 (W 0.000242532) | 🔴 faer-fork 1.52× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.79097 ± 0.00644383 (W 0.00301186) | 1.81792 ± 0.00525385 (W 0.00418482) | · |  | 0.46339 ± 0.00224469 (W 0.00321995) | 0.451019 ± 0.000455655 (W 0.00187817) | · |  | 0.247038 ± 0.00228408 (W 0.00267869) | 0.225137 ± 0.000587407 (W 0.0015249) | 🔴 faer-fork 1.10× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 4.2468 ± 0.0160677 (W 0.00452003) | 4.28353 ± 0.00990821 (W 0.00861058) | · |  | 1.11307 ± 0.0030927 (W 0.00305292) | 1.09254 ± 0.00549891 (W 0.00361993) | · |  | 0.591059 ± 0.00243523 (W 0.00262506) | 0.561985 ± 0.00513981 (W 0.00195247) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 14.4763 ± 0.0567524 (W 0.0268056) | 14.4711 ± 0.0362668 (W 0.0188211) | · |  | 3.66406 ± 0.0118344 (W 0.00665204) | 3.61689 ± 0.00978612 (W 0.0049845) | · |  | 1.87109 ± 0.00531271 (W 0.00419389) | 1.8227 ± 0.00538024 (W 0.00224657) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.531118 ± 0.0114077 (W 0.00241591) | 0.505601 ± 0.0032799 (W 0.00220242) | · |  | 0.406516 ± 0.00103347 (W 0.0018158) | 0.137425 ± 0.000449156 (W 0.000845934) | 🔴 faer-fork 2.96× slower than `lapack-aocl` |  | 0.407883 ± 0.00092958 (W 0.00175579) | 0.13846 ± 0.00463795 (W 0.00141755) | 🔴 faer-fork 2.95× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.540601 ± 0.00205566 (W 0.00160941) | 0.538231 ± 0.00150568 (W 0.00211965) | · |  | 0.143776 ± 0.00154059 (W 0.00126648) | 0.136475 ± 0.000416137 (W 0.00127443) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 0.077067 ± 0.00026865 (W 0.000549496) | 0.072223 ± 0.00102867 (W 0.000636199) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.543394 ± 0.00491753 (W 0.00202386) | 0.546655 ± 0.0033423 (W 0.00216199) | · |  | 0.139628 ± 0.000497837 (W 0.00114297) | 0.136442 ± 0.000428406 (W 0.00112921) | · |  | 0.071528 ± 0.000219521 (W 0.000216012) | 0.069663 ± 0.000315027 (W 0.000625331) | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.554156 ± 0.000908219 (W 0.00185016) | 0.554377 ± 0.00261098 (W 0.00237738) | · |  | 0.156318 ± 0.00123669 (W 0.00189908) | 0.140505 ± 0.000446028 (W 0.0012636) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  | 0.0783205 ± 0.000206404 (W 0.000297724) | 0.0722585 ± 0.000309745 (W 0.000953691) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001253 ± 1.16733e-05 (W 2.48056e-05) | 0.001272 ± 1.61297e-05 (W 3.32483e-05) | · | dispatch-dominated (row under 20 us) | 0.0013325 ± 1.92942e-05 (W 3.21123e-05) | 0.002409 ± 1.94079e-05 (W 6.43139e-05) | 🔵 faer-fork 1.81× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.001327 ± 1.44741e-05 (W 2.44458e-05) | 0.002615 ± 8.95777e-05 (W 0.000113484) | 🔵 faer-fork 1.97× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.008616 ± 9.69536e-06 (W 3.12249e-05) | 0.008561 ± 4.30368e-05 (W 6.81125e-05) | · | dispatch-dominated (row under 20 us) | 0.0061715 ± 9.16764e-05 (W 0.000155196) | 0.0061415 ± 8.47247e-05 (W 9.26345e-05) | · | dispatch-dominated (row under 20 us) | 0.0054505 ± 5.00759e-05 (W 7.2909e-05) | 0.004624 ± 7.86655e-05 (W 0.000113581) | 🔴 faer-fork 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0284475 ± 0.00012123 (W 8.0532e-05) | 0.029084 ± 0.000108454 (W 9.07276e-05) | · |  | 0.012935 ± 0.00018515 (W 0.000188514) | 0.01126 ± 8.78941e-05 (W 9.36726e-05) | 🔴 faer-fork 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.010766 ± 0.000104693 (W 7.94387e-05) | 0.007003 ± 6.42923e-05 (W 8.81226e-05) | 🔴 faer-fork 1.54× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.066983 ± 0.000203277 (W 7.44822e-05) | 0.0674595 ± 0.000259897 (W 0.000562044) | · |  | 0.02186 ± 0.000103612 (W 0.00029542) | 0.0192265 ± 7.78965e-05 (W 0.00011346) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  | 0.022057 ± 0.000227059 (W 0.00041249) | 0.0117165 ± 7.41478e-05 (W 9.5234e-05) | 🔴 faer-fork 1.88× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.223302 ± 0.00131387 (W 0.00147904) | 0.224409 ± 0.000801398 (W 0.00150445) | · |  | 0.0836605 ± 0.000778239 (W 0.00080433) | 0.0768225 ± 0.000311415 (W 0.000630971) | 🔴 faer-fork 1.09× slower than `lapack-aocl` |  | 0.048489 ± 0.000938067 (W 0.000956758) | 0.040104 ± 0.000155864 (W 0.000228826) | 🔴 faer-fork 1.21× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.532754 ± 0.00220792 (W 0.00275976) | 0.5441 ± 0.00244159 (W 0.00233448) | · |  | 0.158002 ± 0.000705666 (W 0.000674103) | 0.136675 ± 9.46898e-05 (W 0.00100888) | 🔴 faer-fork 1.16× slower than `lapack-aocl` |  | 0.107618 ± 0.00059957 (W 0.000761841) | 0.0707315 ± 0.000215485 (W 0.000608847) | 🔴 faer-fork 1.52× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.79105 ± 0.0073145 (W 0.00401632) | 1.8164 ± 0.00450046 (W 0.00311296) | · |  | 0.463082 ± 0.00164544 (W 0.00283707) | 0.452806 ± 0.000925861 (W 0.00180341) | · |  | 0.247 ± 0.0022078 (W 0.00305331) | 0.225612 ± 0.000808546 (W 0.00146353) | 🔴 faer-fork 1.09× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 4.24742 ± 0.00869658 (W 0.00653196) | 4.28188 ± 0.0113606 (W 0.00657211) | · |  | 1.11287 ± 0.00226652 (W 0.00247842) | 1.09472 ± 0.00331722 (W 0.00159169) | · |  | 0.591804 ± 0.0030011 (W 0.00264102) | 0.555067 ± 0.00602853 (W 0.0017396) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 14.4987 ± 0.0450906 (W 0.0170161) | 14.5131 ± 0.0321852 (W 0.025964) | · |  | 3.65541 ± 0.011493 (W 0.00421629) | 3.61095 ± 0.0163138 (W 0.00500608) | · |  | 1.87062 ± 0.00778047 (W 0.00715926) | 1.81697 ± 0.0103984 (W 0.00387261) | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.54025 ± 0.0034629 (W 0.0027636) | 0.525054 ± 0.00169609 (W 0.00226894) | · |  | 0.176311 ± 0.00103589 (W 0.00170318) | 0.261028 ± 0.00116749 (W 0.00146619) | 🔵 faer-fork 1.48× faster than `lapack-aocl` |  | 0.109329 ± 0.00153657 (W 0.00107257) | 0.130374 ± 0.000498299 (W 0.00187426) | 🔵 faer-fork 1.19× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.544981 ± 0.00295107 (W 0.00179669) | 0.571712 ± 0.00328271 (W 0.00326742) | · |  | 0.145433 ± 0.000619955 (W 0.00136704) | 0.15206 ± 0.00134643 (W 0.00194358) | · |  | 0.0810105 ± 0.000428945 (W 0.000452102) | 0.0755645 ± 0.000555402 (W 0.000386537) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.553573 ± 0.00159869 (W 0.00237268) | 0.553601 ± 0.00192668 (W 0.00260254) | · |  | 0.155435 ± 0.00134189 (W 0.00224728) | 0.14027 ± 0.000644945 (W 0.0013634) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  | 0.0778395 ± 0.000500234 (W 0.000491297) | 0.0722335 ± 0.000368484 (W 0.000453968) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.542467 ± 0.00257339 (W 0.00179574) | 0.544042 ± 0.00256242 (W 0.00195347) | · |  | 0.139856 ± 0.000228419 (W 0.000923474) | 0.136597 ± 0.00131511 (W 0.00124959) | · |  | 0.0717075 ± 0.000540367 (W 0.00031232) | 0.0699045 ± 0.000243338 (W 0.000183078) | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.004518 ± 3.73095e-05 (W 3.23095e-05) | 0.004388 ± 1.45006e-05 (W 5.51239e-05) | · | dispatch-dominated (row under 20 us) | 0.005009 ± 0.000116632 (W 6.35008e-05) | 0.004373 ± 2.24559e-05 (W 4.76451e-05) | 🔴 faer-fork 1.15× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00516 ± 0.000136633 (W 7.37408e-05) | 0.004379 ± 1.88406e-05 (W 6.72597e-05) | 🔴 faer-fork 1.18× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.034018 ± 0.000125629 (W 4.79302e-05) | 0.0333925 ± 0.000143138 (W 4.70635e-05) | · |  | 0.019741 ± 8.95665e-05 (W 0.00014479) | 0.0102345 ± 7.10823e-05 (W 9.03556e-05) | 🔴 faer-fork 1.93× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0181155 ± 0.000122957 (W 7.90575e-05) | 0.0065025 ± 3.38172e-05 (W 7.84554e-05) | 🔴 faer-fork 2.79× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.113322 ± 0.000353676 (W 0.000912177) | 0.112082 ± 0.000125688 (W 0.000273528) | · |  | 0.04173 ± 0.000221368 (W 0.000205704) | 0.0300025 ± 9.28648e-05 (W 8.48957e-05) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  | 0.038937 ± 0.000176823 (W 8.34048e-05) | 0.016416 ± 7.04831e-05 (W 6.39018e-05) | 🔴 faer-fork 2.37× slower than `lapack-aocl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.26557 ± 0.000994845 (W 0.00168673) | 0.264756 ± 0.0010718 (W 0.00143291) | · |  | 0.087643 ± 0.000415842 (W 0.000179286) | 0.068468 ± 0.000125815 (W 9.94992e-05) | 🔴 faer-fork 1.28× slower than `lapack-aocl` |  | 0.0557485 ± 0.00027208 (W 0.000558373) | 0.035546 ± 0.000148761 (W 0.000547343) | 🔴 faer-fork 1.57× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.89733 ± 0.00345476 (W 0.00159783) | 0.889359 ± 0.00335803 (W 0.00196783) | · |  | 0.233137 ± 0.000424716 (W 0.00111427) | 0.225786 ± 0.000517301 (W 0.00161245) | · |  | 0.158354 ± 0.000281906 (W 0.00116302) | 0.114287 ± 0.000304976 (W 0.00128056) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 2.13013 ± 0.00746753 (W 0.00475247) | 2.12407 ± 0.0156214 (W 0.00526549) | · |  | 0.572408 ± 0.00170289 (W 0.00143967) | 0.537484 ± 0.00316264 (W 0.00167314) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  | 0.308327 ± 0.00139268 (W 0.00207796) | 0.26768 ± 0.000513083 (W 0.0014215) | 🔴 faer-fork 1.15× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 7.1525 ± 0.0230316 (W 0.00661031) | 7.16112 ± 0.0190265 (W 0.00781116) | · |  | 1.80638 ± 0.00270252 (W 0.00289713) | 1.79879 ± 0.00478049 (W 0.00187513) | · |  | 0.913115 ± 0.00669307 (W 0.00327403) | 0.905388 ± 0.00304236 (W 0.00210676) | · |  |
| `gemm/512x512x512/b1` | 16.9373 ± 0.0645351 (W 0.0114249) | 17.1283 ± 0.0719191 (W 0.0164517) | · |  | 4.3503 ± 0.00955116 (W 0.00923508) | 4.30379 ± 0.0121862 (W 0.00353377) | · |  | 2.20974 ± 0.0248556 (W 0.00529915) | 2.168 ± 0.00896536 (W 0.00197031) | · |  |
| `gemm/768x768x768/b1` | 57.8808 ± 0.177037 (W 0.0521939) | 58.2394 ± 0.206154 (W 0.10116) | · |  | 14.6659 ± 0.0418795 (W 0.0115424) | 15.078 ± 0.0345829 (W 0.0282399) | · |  | 7.44562 ± 0.0136366 (W 0.014911) | 7.99614 ± 0.0230632 (W 0.0375359) | 🔵 faer-fork 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 2.12837 ± 0.00512586 (W 0.00559877) | 2.05703 ± 0.00679563 (W 0.00780663) | · |  | 0.815125 ± 0.00350615 (W 0.00345771) | 0.629014 ± 0.00438466 (W 0.00502698) | 🔴 faer-fork 1.30× slower than `lapack-aocl` |  | 0.812594 ± 0.00298377 (W 0.00274256) | 0.324357 ± 0.00337821 (W 0.00642045) | 🔴 faer-fork 2.51× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 2.16353 ± 0.00816411 (W 0.0044496) | 2.12872 ± 0.0144893 (W 0.00384362) | · |  | 0.579197 ± 0.000886284 (W 0.00190219) | 0.536468 ± 0.00463897 (W 0.00198754) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  | 0.299504 ± 0.00293888 (W 0.00289451) | 0.280423 ± 0.00149712 (W 0.00226999) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 2.16436 ± 0.00524084 (W 0.00202866) | 2.14486 ± 0.00402605 (W 0.00281839) | · |  | 0.549177 ± 0.00236315 (W 0.00183794) | 0.535649 ± 0.00262622 (W 0.00257528) | · |  | 0.276756 ± 0.005083 (W 0.00169942) | 0.268918 ± 0.00114649 (W 0.00136786) | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 2.19509 ± 0.00223002 (W 0.00398521) | 2.15773 ± 0.00912831 (W 0.00374939) | · |  | 0.570854 ± 0.00331666 (W 0.00191441) | 0.545553 ± 0.00212711 (W 0.00171113) | · |  | 0.308035 ± 0.00108193 (W 0.00194298) | 0.278259 ± 0.00144864 (W 0.00170771) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.004513 ± 1.70763e-05 (W 3.20429e-05) | 0.004403 ± 2.74985e-05 (W 7.49604e-05) | · | dispatch-dominated (row under 20 us) | 0.0050045 ± 8.65348e-05 (W 9.2278e-05) | 0.004378 ± 1.83485e-05 (W 5.79615e-05) | 🔴 faer-fork 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.00525 ± 0.000239138 (W 7.32512e-05) | 0.0043835 ± 1.15873e-05 (W 4.39032e-05) | 🔴 faer-fork 1.20× slower than `lapack-aocl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0340135 ± 0.000118754 (W 4.56495e-05) | 0.033433 ± 3.17343e-05 (W 4.96209e-05) | · |  | 0.0198235 ± 0.000127857 (W 0.000153988) | 0.010274 ± 9.34889e-05 (W 9.14576e-05) | 🔴 faer-fork 1.93× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.018113 ± 7.13265e-05 (W 6.22997e-05) | 0.0065225 ± 5.1539e-05 (W 6.7546e-05) | 🔴 faer-fork 2.78× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.113217 ± 0.000325298 (W 0.00107905) | 0.11196 ± 5.84354e-05 (W 0.000681907) | · |  | 0.0416455 ± 0.00026598 (W 0.000122079) | 0.0299655 ± 7.08623e-05 (W 0.000208412) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  | 0.038987 ± 0.000129299 (W 5.2632e-05) | 0.0164105 ± 5.01468e-05 (W 0.000109823) | 🔴 faer-fork 2.38× slower than `lapack-aocl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.266354 ± 0.000995879 (W 0.00139169) | 0.263056 ± 0.000776589 (W 0.00150531) | · |  | 0.087459 ± 0.00031018 (W 0.00018627) | 0.0684475 ± 0.000267715 (W 9.61732e-05) | 🔴 faer-fork 1.28× slower than `lapack-aocl` |  | 0.0558685 ± 0.000505277 (W 0.000656006) | 0.0355305 ± 0.000223071 (W 0.000157) | 🔴 faer-fork 1.57× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.896948 ± 0.00293512 (W 0.00196812) | 0.895207 ± 0.00216615 (W 0.00155531) | · |  | 0.233573 ± 0.000592137 (W 0.00126169) | 0.225592 ± 0.000560632 (W 0.00140643) | · |  | 0.158243 ± 0.00085592 (W 0.00121648) | 0.114104 ± 0.000822906 (W 0.00139889) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 2.13222 ± 0.0102549 (W 0.00288158) | 2.11124 ± 0.00815372 (W 0.00436371) | · |  | 0.572386 ± 0.000959714 (W 0.00167405) | 0.53579 ± 0.00357927 (W 0.00182919) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  | 0.309171 ± 0.00137095 (W 0.00138451) | 0.26797 ± 0.00105886 (W 0.00157952) | 🔴 faer-fork 1.15× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 7.1465 ± 0.0243705 (W 0.00821376) | 7.13911 ± 0.0230109 (W 0.00945164) | · |  | 1.80722 ± 0.00333231 (W 0.0026259) | 1.80057 ± 0.00523927 (W 0.00172095) | · |  | 0.913614 ± 0.00297815 (W 0.00317302) | 0.904679 ± 0.00438762 (W 0.0016158) | · |  |
| `gemm/512x512x512/b1` | 16.9702 ± 0.0566276 (W 0.0174545) | 17.1444 ± 0.114498 (W 0.0121458) | · |  | 4.34705 ± 0.0110718 (W 0.00335547) | 4.30604 ± 0.0185897 (W 0.00485011) | · |  | 2.2033 ± 0.0211915 (W 0.00388774) | 2.16724 ± 0.0115748 (W 0.00250744) | · |  |
| `gemm/768x768x768/b1` | 57.6246 ± 0.228791 (W 0.0518636) | 58.1527 ± 0.134501 (W 0.0406068) | · |  | 14.6598 ± 0.0192788 (W 0.0154346) | 15.0538 ± 0.0307766 (W 0.0194606) | · |  | 7.44868 ± 0.0157014 (W 0.0119884) | 7.97497 ± 0.0223339 (W 0.0379675) | 🔵 faer-fork 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 2.03609 ± 0.0101585 (W 0.00227407) | 2.03035 ± 0.0142164 (W 0.00445123) | · |  | 0.588168 ± 0.00231055 (W 0.0024727) | 0.509989 ± 0.00237669 (W 0.00261981) | 🔴 faer-fork 1.15× slower than `lapack-aocl` |  | 0.323721 ± 0.000555975 (W 0.00298219) | 0.272055 ± 0.000612275 (W 0.00268814) | 🔴 faer-fork 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 2.17539 ± 0.00574363 (W 0.00521035) | 2.08482 ± 0.0132888 (W 0.00404867) | · |  | 0.571395 ± 0.00206572 (W 0.00279103) | 0.525355 ± 0.00291115 (W 0.00182693) | 🔴 faer-fork 1.09× slower than `lapack-aocl` |  | 0.288206 ± 0.0007096 (W 0.00207285) | 0.271309 ± 0.00122991 (W 0.00160379) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 2.19249 ± 0.00505724 (W 0.00233309) | 2.16065 ± 0.0160987 (W 0.00280033) | · |  | 0.570593 ± 0.00257837 (W 0.00175172) | 0.545323 ± 0.00134374 (W 0.00172482) | · |  | 0.308088 ± 0.00103981 (W 0.00181112) | 0.278739 ± 0.00129895 (W 0.00146952) | 🔴 faer-fork 1.11× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 2.1622 ± 0.00664863 (W 0.00463046) | 2.14686 ± 0.00871451 (W 0.00266343) | · |  | 0.550384 ± 0.00244123 (W 0.00161528) | 0.534485 ± 0.00343886 (W 0.00176119) | · |  | 0.276244 ± 0.00124385 (W 0.00132312) | 0.267544 ± 0.00101802 (W 0.00164) | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006437 ± 5.25357e-05 (W 7.51375e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0065275 ± 0.000179296 (W 6.6759e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.006592 ± 6.37704e-05 (W 7.66597e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008161 ± 7.9693e-05 (W 0.000134703) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008436 ± 9.45313e-05 (W 7.6854e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0083355 ± 5.52051e-05 (W 6.83378e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023283 ± 0.000111802 (W 7.15621e-05) | - | - | `*` one row has no measurement here | 0.030046 ± 0.00032531 (W 0.000618269) | - | - | `*` one row has no measurement here | 0.026775 ± 0.00022772 (W 0.000234479) | - | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.0290895 ± 3.14876e-05 (W 0.000566115) | - | - | `*` one row has no measurement here | 0.029456 ± 0.000165982 (W 0.000242711) | - | - | `*` one row has no measurement here | 0.02959 ± 0.00025984 (W 0.000217299) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0552255 ± 0.000378971 (W 0.000124919) | - | - | `*` one row has no measurement here | 0.0678805 ± 0.000784418 (W 0.00125827) | - | - | `*` one row has no measurement here | 0.069424 ± 0.000954456 (W 0.000855885) | - | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.074923 ± 0.000424913 (W 0.0013832) | - | - | `*` one row has no measurement here | 0.0716215 ± 0.000323904 (W 0.00143838) | - | - | `*` one row has no measurement here | 0.0739795 ± 0.000588084 (W 0.00239297) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104709 ± 0.000348988 (W 0.000863134) | - | - | `*` one row has no measurement here | 0.119139 ± 0.000834805 (W 0.00162457) | - | - | `*` one row has no measurement here | 0.12373 ± 0.0016583 (W 0.00136823) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.162745 ± 0.00529296 (W 0.00154984) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.155014 ± 0.000410968 (W 0.00092909) | - | - | `*` one row has no measurement here | 0.153331 ± 0.0209047 (W 0.00138125) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.573696 ± 0.00354718 (W 0.00315871) | - | - | `*` one row has no measurement here | 0.388716 ± 0.00377423 (W 0.00378296) | - | - | `*` one row has no measurement here | 0.325155 ± 0.0020396 (W 0.00214788) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.931777 ± 0.00850085 (W 0.00323706) | - | - | `*` one row has no measurement here | 0.707029 ± 0.00642948 (W 0.0033605) | - | - | `*` one row has no measurement here | 0.675773 ± 0.00821214 (W 0.00309708) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.87517 ± 0.0208314 (W 0.007737) | - | - | `*` one row has no measurement here | 1.82404 ± 0.00739533 (W 0.00663473) | - | - | `*` one row has no measurement here | 1.3535 ± 0.00722748 (W 0.00607798) | - | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 5.61699 ± 0.0270436 (W 0.016637) | - | - | `*` one row has no measurement here | 3.52317 ± 0.026582 (W 0.0143842) | - | - | `*` one row has no measurement here | 3.17812 ± 0.0582448 (W 0.0116449) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.327309 ± 0.0188336 (W 0.0024969) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.277916 ± 0.00119058 (W 0.00199496) | - | - | `*` one row has no measurement here | 0.247065 ± 0.00726479 (W 0.00236977) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.337727 ± 0.0492963 (W 0.00239379) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.300411 ± 0.00853427 (W 0.00190795) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.293721 ± 0.0344883 (W 0.00167204) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 12.647 ± 0.22617 (W 0.0304919) | - | - | `*` one row has no measurement here | 6.17419 ± 0.036339 (W 0.0452409) | - | - | `*` one row has no measurement here | 4.27285 ± 0.0157988 (W 0.0149652) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 13.5813 ± 0.0578097 (W 0.0824779) | - | - | `*` one row has no measurement here | 7.11618 ± 0.0644178 (W 0.0359038) | - | - | `*` one row has no measurement here | 6.11513 ± 0.0878299 (W 0.055893) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 11.6242 ± 0.0493938 (W 0.0156804) | - | - | `*` one row has no measurement here | 3.52137 ± 0.0145269 (W 0.0109752) | - | - | `*` one row has no measurement here | 2.12489 ± 0.00699202 (W 0.0113291) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 15.6772 ± 0.075699 (W 0.103011) | - | - | `*` one row has no measurement here | 6.36967 ± 0.0606427 (W 0.0710011) | - | - | `*` one row has no measurement here | 4.75758 ± 0.0396262 (W 0.0538781) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.281712 ± 0.00157325 (W 0.00209278) | - | - | `*` one row has no measurement here | 0.121039 ± 0.00240252 (W 0.00200262) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.094152 ± 0.000541815 (W 0.0012269) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.419574 ± 0.00584687 (W 0.00171236) | - | - | `*` one row has no measurement here | 0.207463 ± 0.00443555 (W 0.00133957) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.178855 ± 0.00418938 (W 0.00133514) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0105905 ± 0.000149037 (W 4.31648e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011691 ± 0.000222626 (W 3.84348e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0115915 ± 0.000117866 (W 5.26917e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01367 ± 0.000119281 (W 3.43145e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014767 ± 0.000357343 (W 9.84941e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0146275 ± 0.000311364 (W 7.47677e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.0495235 ± 0.000375918 (W 0.000196153) | - | - | `*` one row has no measurement here | 0.053053 ± 0.000509554 (W 0.000119494) | - | - | `*` one row has no measurement here | 0.051312 ± 0.000556114 (W 0.000134513) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.0585285 ± 0.00659446 (W 0.000204171) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0601465 ± 0.000356079 (W 0.000182454) | - | - | `*` one row has no measurement here | 0.0604775 ± 0.000855987 (W 0.000159221) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.136896 ± 0.000918926 (W 0.0012497) | - | - | `*` one row has no measurement here | 0.149738 ± 0.00142746 (W 0.000840879) | - | - | `*` one row has no measurement here | 0.152568 ± 0.000898223 (W 0.00112175) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.164523 ± 0.000895191 (W 0.00248442) | - | - | `*` one row has no measurement here | 0.172068 ± 0.00102187 (W 0.00264435) | - | - | `*` one row has no measurement here | 0.180916 ± 0.000722194 (W 0.00260874) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.360214 ± 0.0011419 (W 0.00249889) | - | - | `*` one row has no measurement here | 0.337641 ± 0.00265345 (W 0.00399823) | - | - | `*` one row has no measurement here | 0.335843 ± 0.00209555 (W 0.00392319) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.338731 ± 0.0303948 (W 0.00158354) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.341101 ± 0.00365602 (W 0.00403942) | - | - | `*` one row has no measurement here | 0.351475 ± 0.00226019 (W 0.00345884) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.89347 ± 0.00854758 (W 0.00951037) | - | - | `*` one row has no measurement here | 1.9784 ± 0.00546463 (W 0.00931873) | - | - | `*` one row has no measurement here | 1.87306 ± 0.00688466 (W 0.00669179) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.04601 ± 0.0130978 (W 0.0113942) | - | - | `*` one row has no measurement here | 2.27175 ± 0.00914818 (W 0.00673038) | - | - | `*` one row has no measurement here | 2.19462 ± 0.00911015 (W 0.00726075) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 21.4167 ± 0.106111 (W 0.0927756) | - | - | `*` one row has no measurement here | 11.4236 ± 0.0370358 (W 0.0285578) | - | - | `*` one row has no measurement here | 10.1505 ± 0.0613991 (W 0.0262453) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 22.3236 ± 0.0542934 (W 0.0338532) | - | - | `*` one row has no measurement here | 13.0437 ± 0.0401569 (W 0.0226111) | - | - | `*` one row has no measurement here | 11.8298 ± 0.0235253 (W 0.016934) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.950413 ± 0.00707992 (W 0.00368127) | - | - | `*` one row has no measurement here | 0.574402 ± 0.00389171 (W 0.00345751) | - | - | `*` one row has no measurement here | 0.533706 ± 0.0044949 (W 0.0042421) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.827313 ± 0.00282856 (W 0.00808697) | - | - | `*` one row has no measurement here | 0.590124 ± 0.00165495 (W 0.00441983) | - | - | `*` one row has no measurement here | 0.576744 ± 0.00480917 (W 0.00641255) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 53.3565 ± 0.286787 (W 0.268229) | - | - | `*` one row has no measurement here | 16.0284 ± 0.10759 (W 0.0544085) | - | - | `*` one row has no measurement here | 10.1691 ± 0.046832 (W 0.0401475) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 49.7937 ± 0.451347 (W 0.194786) | - | - | `*` one row has no measurement here | 16.7962 ± 0.0886551 (W 0.0840758) | - | - | `*` one row has no measurement here | 12.0015 ± 0.0577571 (W 0.0766303) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 52.1779 ± 0.414093 (W 0.114972) | - | - | `*` one row has no measurement here | 15.501 ± 0.0550911 (W 0.0481162) | - | - | `*` one row has no measurement here | 10.0875 ± 0.103792 (W 0.0306192) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 77.0398 ± 0.370009 (W 0.42788) | - | - | `*` one row has no measurement here | 33.7007 ± 0.110255 (W 0.223562) | - | - | `*` one row has no measurement here | 27.6357 ± 0.0702751 (W 0.143624) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.790415 ± 0.0126798 (W 0.00445918) | - | - | `*` one row has no measurement here | 0.466519 ± 0.00324791 (W 0.00240482) | - | - | `*` one row has no measurement here | 0.439969 ± 0.00362695 (W 0.00439307) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.25325 ± 0.250614 (W 0.00502255) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.747174 ± 0.0049439 (W 0.00574647) | - | - | `*` one row has no measurement here | 0.703331 ± 0.00616474 (W 0.00377221) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003852 ± 0.000257061 (W 3.41024e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003992 ± 0.000203997 (W 4.13913e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003997 ± 0.000293027 (W 4.39205e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003211 ± 0.000141625 (W 5.83854e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003451 ± 0.000176572 (W 5.09226e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0033255 ± 0.000148679 (W 5.41572e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0139815 ± 0.000347415 (W 0.000100173) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013686 ± 0.000484823 (W 9.29582e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0139815 ± 0.000512549 (W 9.26293e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0123375 ± 0.00035007 (W 8.59246e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012097 ± 0.000306212 (W 7.51503e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0123835 ± 0.000359042 (W 6.24406e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0311275 ± 0.000435264 (W 0.000165906) | - | - | `*` one row has no measurement here | 0.0310275 ± 0.000489869 (W 0.000128181) | - | - | `*` one row has no measurement here | 0.0314185 ± 0.000702458 (W 0.000143934) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.028383 ± 0.000336544 (W 0.000111508) | - | - | `*` one row has no measurement here | 0.0281725 ± 0.000520394 (W 0.000132733) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0287985 ± 0.00059996 (W 0.000120756) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0587845 ± 0.000836818 (W 0.000193134) | - | - | `*` one row has no measurement here | 0.049251 ± 0.00037591 (W 0.00036748) | - | - | `*` one row has no measurement here | 0.049614 ± 0.00132069 (W 0.00021562) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.0614895 ± 0.000762013 (W 0.00140556) | - | - | `*` one row has no measurement here | 0.057422 ± 0.000506781 (W 0.000487973) | - | - | `*` one row has no measurement here | 0.057122 ± 0.000892216 (W 0.000686499) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.340919 ± 0.00232755 (W 0.00190626) | - | - | `*` one row has no measurement here | 0.180183 ± 0.00135216 (W 0.0017995) | - | - | `*` one row has no measurement here | 0.170376 ± 0.0011727 (W 0.0014482) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.343145 ± 0.00288397 (W 0.00170673) | - | - | `*` one row has no measurement here | 0.222913 ± 0.00128547 (W 0.00146929) | - | - | `*` one row has no measurement here | 0.208176 ± 0.00172631 (W 0.00181259) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.8958 ± 0.0147209 (W 0.00635428) | - | - | `*` one row has no measurement here | 1.01908 ± 0.00408553 (W 0.00248935) | - | - | `*` one row has no measurement here | 0.857236 ± 0.00142148 (W 0.00334426) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.14272 ± 0.0118521 (W 0.00492637) | - | - | `*` one row has no measurement here | 0.969145 ± 0.0119968 (W 0.00217188) | - | - | `*` one row has no measurement here | 0.808091 ± 0.0119607 (W 0.00267221) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0007165 ± 2.0791e-05 (W 3.07378e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000982 ± 2.45798e-05 (W 2.71005e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0010015 ± 5.47869e-05 (W 3.7037e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001613 ± 2.2286e-05 (W 4.35091e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002214 ± 2.33809e-05 (W 3.12263e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002139 ± 2.88097e-05 (W 3.54962e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0027405 ± 3.13927e-05 (W 4.29209e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003812 ± 6.03324e-05 (W 5.20754e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003527 ± 3.51611e-05 (W 4.79457e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004303 ± 4.46094e-05 (W 7.74813e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0054405 ± 5.5174e-05 (W 4.9573e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00533 ± 5.0892e-05 (W 4.51306e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0118975 ± 7.87164e-05 (W 9.48214e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01344 ± 9.75713e-05 (W 0.000185364) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012714 ± 0.000114123 (W 0.000103123) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.042014 ± 0.000699723 (W 0.000913721) | - | - | `*` one row has no measurement here | 0.0329665 ± 0.000570127 (W 0.000182926) | - | - | `*` one row has no measurement here | 0.02943 ± 0.000294778 (W 0.000166763) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006678 ± 3.43841e-05 (W 3.96887e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0074135 ± 3.66083e-05 (W 8.49263e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007469 ± 4.8787e-05 (W 5.32694e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009472 ± 3.70122e-05 (W 6.08798e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0098985 ± 8.13816e-05 (W 8.31527e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009954 ± 9.91169e-05 (W 9.65182e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021986 ± 0.000166524 (W 6.26352e-05) | - | - | `*` one row has no measurement here | 0.026404 ± 0.000216073 (W 0.00037639) | - | - | `*` one row has no measurement here | 0.026225 ± 0.000111915 (W 0.000215663) | - | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.0301025 ± 0.000171151 (W 0.000148324) | - | - | `*` one row has no measurement here | 0.03188 ± 0.000230359 (W 0.000178594) | - | - | `*` one row has no measurement here | 0.0320245 ± 0.000173322 (W 0.000101916) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.0500575 ± 0.000249745 (W 0.000256565) | - | - | `*` one row has no measurement here | 0.0557025 ± 0.000637454 (W 0.000860026) | - | - | `*` one row has no measurement here | 0.058338 ± 0.000726228 (W 0.000663213) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.0758495 ± 0.000318015 (W 0.00249313) | - | - | `*` one row has no measurement here | 0.0766225 ± 0.000579948 (W 0.00257488) | - | - | `*` one row has no measurement here | 0.0793135 ± 0.000185462 (W 0.00066874) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.095397 ± 0.000481834 (W 0.000232297) | - | - | `*` one row has no measurement here | 0.0878745 ± 0.000505172 (W 0.000787113) | - | - | `*` one row has no measurement here | 0.0956475 ± 0.000480496 (W 0.000635175) | - | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.124773 ± 0.000643457 (W 0.00126735) | - | - | `*` one row has no measurement here | 0.117429 ± 0.000441939 (W 0.00058702) | - | - | `*` one row has no measurement here | 0.115657 ± 0.000577132 (W 0.000825855) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.53523 ± 0.00251477 (W 0.00272068) | - | - | `*` one row has no measurement here | 0.383998 ± 0.00403592 (W 0.00320045) | - | - | `*` one row has no measurement here | 0.326772 ± 0.00171941 (W 0.00220458) | - | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.681175 ± 0.00535327 (W 0.00305236) | - | - | `*` one row has no measurement here | 0.71947 ± 0.00343821 (W 0.00320913) | - | - | `*` one row has no measurement here | 0.685147 ± 0.0040873 (W 0.00339691) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 3.7252 ± 0.0140599 (W 0.00999408) | - | - | `*` one row has no measurement here | 1.70508 ± 0.0064059 (W 0.00788195) | - | - | `*` one row has no measurement here | 1.23519 ± 0.00608708 (W 0.00364349) | - | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 4.21664 ± 0.0238146 (W 0.00879209) | - | - | `*` one row has no measurement here | 3.44112 ± 0.00878297 (W 0.0128009) | - | - | `*` one row has no measurement here | 3.1059 ± 0.0402011 (W 0.0113506) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0243305 ± 0.000191205 (W 0.000135364) | - | - | `*` one row has no measurement here | 0.025007 ± 8.43526e-05 (W 8.24597e-05) | - | - | `*` one row has no measurement here | 0.0251065 ± 0.000150534 (W 0.000117802) | - | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.0675355 ± 0.000565561 (W 0.000217278) | - | - | `*` one row has no measurement here | 0.075317 ± 0.000226272 (W 0.00025545) | - | - | `*` one row has no measurement here | 0.0753595 ± 0.000442056 (W 0.000678792) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.13878 ± 0.000836938 (W 0.00077051) | - | - | `*` one row has no measurement here | 0.146446 ± 0.000792204 (W 0.000725352) | - | - | `*` one row has no measurement here | 0.139579 ± 0.000706651 (W 0.000388666) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.24515 ± 0.00182529 (W 0.0015519) | - | - | `*` one row has no measurement here | 0.221876 ± 0.00133199 (W 0.00167285) | - | - | `*` one row has no measurement here | 0.207819 ± 0.00188159 (W 0.00117412) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.50448 ± 0.00935669 (W 0.00473916) | - | - | `*` one row has no measurement here | 0.659531 ± 0.00273875 (W 0.0021462) | - | - | `*` one row has no measurement here | 0.615631 ± 0.00336106 (W 0.00198315) | - | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 8.36898 ± 0.0639368 (W 0.0229846) | - | - | `*` one row has no measurement here | 3.21002 ± 0.0106688 (W 0.00655063) | - | - | `*` one row has no measurement here | 1.88111 ± 0.00730225 (W 0.00658422) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.923002 ± 0.0018949 (W 0.00193391) | - | - | `*` one row has no measurement here | 0.584215 ± 0.00240165 (W 0.00253341) | - | - | `*` one row has no measurement here | 0.564072 ± 0.00372598 (W 0.00242061) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 31.7376 ± 0.287506 (W 0.162065) | - | - | `*` one row has no measurement here | 13.0542 ± 0.0752 (W 0.0362211) | - | - | `*` one row has no measurement here | 9.67552 ± 0.0566712 (W 0.0505705) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 27.3978 ± 0.442837 (W 0.214634) | - | - | `*` one row has no measurement here | 10.1327 ± 0.0608073 (W 0.0274563) | - | - | `*` one row has no measurement here | 7.2674 ± 0.0505687 (W 0.0264202) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.988614 ± 0.00638539 (W 0.00422225) | - | - | `*` one row has no measurement here | 0.613285 ± 0.00382964 (W 0.00469129) | - | - | `*` one row has no measurement here | 0.550446 ± 0.00398227 (W 0.00613396) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0361775 ± 0.000234409 (W 0.000119788) | - | - | `*` one row has no measurement here | 0.037271 ± 0.000294756 (W 0.000164887) | - | - | `*` one row has no measurement here | 0.037375 ± 0.00018355 (W 0.000160078) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.031544 ± 0.000308149 (W 0.000526048) | - | - | `*` one row has no measurement here | 0.033068 ± 0.000306953 (W 0.000119069) | - | - | `*` one row has no measurement here | 0.0331425 ± 0.000181134 (W 0.000133999) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.105455 ± 0.000926582 (W 0.000635725) | - | - | `*` one row has no measurement here | 0.106066 ± 0.000516538 (W 0.000457085) | - | - | `*` one row has no measurement here | 0.114654 ± 0.000761929 (W 0.000854176) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.115104 ± 0.000849182 (W 0.00102509) | - | - | `*` one row has no measurement here | 0.109137 ± 0.000437693 (W 0.000436092) | - | - | `*` one row has no measurement here | 0.107581 ± 0.000356219 (W 0.000525738) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.23224 ± 0.00147255 (W 0.00151565) | - | - | `*` one row has no measurement here | 0.205359 ± 0.00117777 (W 0.00154611) | - | - | `*` one row has no measurement here | 0.205575 ± 0.00101339 (W 0.00136274) | - | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.291551 ± 0.00149266 (W 0.0029754) | - | - | `*` one row has no measurement here | 0.244933 ± 0.00143706 (W 0.00247855) | - | - | `*` one row has no measurement here | 0.242951 ± 0.00154734 (W 0.00257233) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.448841 ± 0.00405373 (W 0.00189326) | - | - | `*` one row has no measurement here | 0.339557 ± 0.00119474 (W 0.00227586) | - | - | `*` one row has no measurement here | 0.3232 ± 0.00138545 (W 0.00209687) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.558028 ± 0.00154665 (W 0.00222501) | - | - | `*` one row has no measurement here | 0.420764 ± 0.00124194 (W 0.00249959) | - | - | `*` one row has no measurement here | 0.405643 ± 0.00164644 (W 0.00226766) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.88081 ± 0.0144774 (W 0.0027739) | - | - | `*` one row has no measurement here | 1.04577 ± 0.00414252 (W 0.00234179) | - | - | `*` one row has no measurement here | 0.85211 ± 0.00258982 (W 0.0020654) | - | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 3.18323 ± 0.0206367 (W 0.00343666) | - | - | `*` one row has no measurement here | 1.57237 ± 0.0075337 (W 0.00679612) | - | - | `*` one row has no measurement here | 1.41037 ± 0.00755294 (W 0.00743337) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 18.468 ± 0.113553 (W 0.035867) | - | - | `*` one row has no measurement here | 5.94825 ± 0.0402246 (W 0.0156889) | - | - | `*` one row has no measurement here | 3.42441 ± 0.0081367 (W 0.00604554) | - | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 20.0799 ± 0.0922782 (W 0.0276776) | - | - | `*` one row has no measurement here | 8.32669 ± 0.0291795 (W 0.019743) | - | - | `*` one row has no measurement here | 6.06813 ± 0.0285606 (W 0.0207027) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.45686 ± 0.00871066 (W 0.00416388) | - | - | `*` one row has no measurement here | 0.742736 ± 0.00563566 (W 0.00411062) | - | - | `*` one row has no measurement here | 0.674556 ± 0.00446803 (W 0.00392542) | - | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.69913 ± 0.00516022 (W 0.00479111) | - | - | `*` one row has no measurement here | 1.11317 ± 0.00288089 (W 0.00479419) | - | - | `*` one row has no measurement here | 1.02906 ± 0.00516098 (W 0.00727126) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 67.6841 ± 0.429077 (W 0.269649) | - | - | `*` one row has no measurement here | 23.8952 ± 0.102577 (W 0.148921) | - | - | `*` one row has no measurement here | 16.2668 ± 0.0516392 (W 0.0642167) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 71.9272 ± 0.203201 (W 0.583334) | - | - | `*` one row has no measurement here | 31.0887 ± 0.085048 (W 0.0902628) | - | - | `*` one row has no measurement here | 25.2546 ± 0.109447 (W 0.0904404) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 28.8247 ± 0.227102 (W 0.0496083) | - | - | `*` one row has no measurement here | 10.514 ± 0.0363183 (W 0.0314133) | - | - | `*` one row has no measurement here | 7.56154 ± 0.0339849 (W 0.0241274) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 30.4797 ± 0.279835 (W 0.260222) | - | - | `*` one row has no measurement here | 10.3196 ± 0.0611498 (W 0.0312822) | - | - | `*` one row has no measurement here | 6.98562 ± 0.134748 (W 0.0459833) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.02963 ± 0.0287519 (W 0.00392644) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.636151 ± 0.00380956 (W 0.00494676) | - | - | `*` one row has no measurement here | 0.572827 ± 0.0057477 (W 0.00417124) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.739388 ± 0.00246404 (W 0.00178722) | - | - | `*` one row has no measurement here | 0.365976 ± 0.0018801 (W 0.00209336) | - | - | `*` one row has no measurement here | 0.31551 ± 0.00137914 (W 0.00156696) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0572915 ± 0.000370695 (W 0.000111786) | - | - | `*` one row has no measurement here | 0.0584505 ± 0.00028769 (W 0.000169673) | - | - | `*` one row has no measurement here | 0.0585585 ± 0.000396192 (W 0.000122035) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.057815 ± 0.000342757 (W 0.000136947) | - | - | `*` one row has no measurement here | 0.059043 ± 0.000190717 (W 0.000128364) | - | - | `*` one row has no measurement here | 0.058859 ± 0.000321206 (W 0.00013607) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.207394 ± 0.00136816 (W 0.00161531) | - | - | `*` one row has no measurement here | 0.213403 ± 0.00104703 (W 0.00172547) | - | - | `*` one row has no measurement here | 0.214246 ± 0.00144889 (W 0.00105496) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.207166 ± 0.000659173 (W 0.00134802) | - | - | `*` one row has no measurement here | 0.217139 ± 0.00165871 (W 0.00104315) | - | - | `*` one row has no measurement here | 0.214674 ± 0.00135194 (W 0.0012725) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.477856 ± 0.00197231 (W 0.0019596) | - | - | `*` one row has no measurement here | 0.515777 ± 0.00245216 (W 0.00219) | - | - | `*` one row has no measurement here | 0.530587 ± 0.00249011 (W 0.00180248) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.47806 ± 0.00199273 (W 0.00155092) | - | - | `*` one row has no measurement here | 0.514712 ± 0.00395063 (W 0.00179795) | - | - | `*` one row has no measurement here | 0.539108 ± 0.00175497 (W 0.00134609) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.925509 ± 0.0111802 (W 0.0027086) | - | - | `*` one row has no measurement here | 0.958587 ± 0.0039627 (W 0.00243612) | - | - | `*` one row has no measurement here | 1.00113 ± 0.00526096 (W 0.0034899) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.923512 ± 0.00428557 (W 0.0029454) | - | - | `*` one row has no measurement here | 0.9579 ± 0.0034882 (W 0.00300945) | - | - | `*` one row has no measurement here | 1.00559 ± 0.00484474 (W 0.00448109) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.47194 ± 0.0209643 (W 0.0114681) | - | - | `*` one row has no measurement here | 4.12348 ± 0.0107255 (W 0.00722827) | - | - | `*` one row has no measurement here | 4.0181 ± 0.00742158 (W 0.00474759) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 5.45455 ± 0.0264269 (W 0.00599205) | - | - | `*` one row has no measurement here | 4.13012 ± 0.0109461 (W 0.00676856) | - | - | `*` one row has no measurement here | 4.01264 ± 0.00682701 (W 0.00907178) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 37.1461 ± 0.164727 (W 0.0311515) | - | - | `*` one row has no measurement here | 18.4954 ± 0.0551366 (W 0.0285311) | - | - | `*` one row has no measurement here | 16.4074 ± 0.0471671 (W 0.0189882) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 37.2378 ± 0.181217 (W 0.0726887) | - | - | `*` one row has no measurement here | 18.552 ± 0.0318915 (W 0.0217163) | - | - | `*` one row has no measurement here | 16.3988 ± 0.0480867 (W 0.0177896) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.00804 ± 0.00674931 (W 0.00517733) | - | - | `*` one row has no measurement here | 0.864264 ± 0.0107411 (W 0.00386223) | - | - | `*` one row has no measurement here | 0.838902 ± 0.00708318 (W 0.00495877) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.01627 ± 0.00293663 (W 0.00388351) | - | - | `*` one row has no measurement here | 0.868328 ± 0.00870898 (W 0.00396532) | - | - | `*` one row has no measurement here | 0.836801 ± 0.00517167 (W 0.00596137) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 37.4401 ± 0.0776779 (W 0.0410854) | - | - | `*` one row has no measurement here | 21.9829 ± 0.0417768 (W 0.0362529) | - | - | `*` one row has no measurement here | 19.5378 ± 0.0279102 (W 0.0332202) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 37.3817 ± 0.0850557 (W 0.0728943) | - | - | `*` one row has no measurement here | 21.9824 ± 0.0541928 (W 0.0270272) | - | - | `*` one row has no measurement here | 19.4776 ± 0.0464195 (W 0.0455897) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 31.5404 ± 0.0504365 (W 0.0542433) | - | - | `*` one row has no measurement here | 16.1805 ± 0.0541422 (W 0.0341886) | - | - | `*` one row has no measurement here | 13.8277 ± 0.0862123 (W 0.024924) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 31.5286 ± 0.0384854 (W 0.0528087) | - | - | `*` one row has no measurement here | 16.2492 ± 0.0612324 (W 0.0662554) | - | - | `*` one row has no measurement here | 13.7705 ± 0.0923183 (W 0.0317904) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.925396 ± 0.00265899 (W 0.00228002) | - | - | `*` one row has no measurement here | 0.784346 ± 0.00220769 (W 0.00288253) | - | - | `*` one row has no measurement here | 0.762845 ± 0.00119014 (W 0.00242788) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.930241 ± 0.00347124 (W 0.00126219) | - | - | `*` one row has no measurement here | 0.787432 ± 0.00159275 (W 0.00302683) | - | - | `*` one row has no measurement here | 0.763516 ± 0.00270436 (W 0.00320348) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.167939 ± 0.00194143 (W 0.00150095) | - | - | `*` one row has no measurement here | 0.169282 ± 0.00107725 (W 0.00146961) | - | - | `*` one row has no measurement here | 0.169 ± 0.00213292 (W 0.0013157) | - | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.171485 ± 0.00614046 (W 0.00137989) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.171177 ± 0.00105723 (W 0.00135845) | - | - | `*` one row has no measurement here | 0.171344 ± 0.0040541 (W 0.00125688) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.672619 ± 0.00371097 (W 0.0021479) | - | - | `*` one row has no measurement here | 0.55473 ± 0.00187874 (W 0.00208974) | - | - | `*` one row has no measurement here | 0.550663 ± 0.00209019 (W 0.00183613) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.676352 ± 0.00396331 (W 0.00169216) | - | - | `*` one row has no measurement here | 0.56042 ± 0.00480586 (W 0.00214549) | - | - | `*` one row has no measurement here | 0.554354 ± 0.00355696 (W 0.00203491) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.55368 ± 0.0157273 (W 0.0021181) | - | - | `*` one row has no measurement here | 1.13349 ± 0.00520197 (W 0.00147653) | - | - | `*` one row has no measurement here | 1.13742 ± 0.00497925 (W 0.00221543) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.55865 ± 0.0102934 (W 0.00498248) | - | - | `*` one row has no measurement here | 1.1365 ± 0.00410693 (W 0.00237623) | - | - | `*` one row has no measurement here | 1.14624 ± 0.0056125 (W 0.00268848) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.8554 ± 0.0255062 (W 0.0053498) | - | - | `*` one row has no measurement here | 1.99121 ± 0.0058046 (W 0.00347586) | - | - | `*` one row has no measurement here | 1.98377 ± 0.0115078 (W 0.00341876) | - | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.8743 ± 0.0130818 (W 0.00613333) | - | - | `*` one row has no measurement here | 1.9914 ± 0.0123613 (W 0.00419022) | - | - | `*` one row has no measurement here | 1.98881 ± 0.00517329 (W 0.00261311) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.441 ± 0.0694793 (W 0.0266367) | - | - | `*` one row has no measurement here | 8.0543 ± 0.038311 (W 0.0142672) | - | - | `*` one row has no measurement here | 7.3746 ± 0.0190338 (W 0.0128145) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 14.4401 ± 0.0640498 (W 0.0165134) | - | - | `*` one row has no measurement here | 8.0914 ± 0.0217465 (W 0.0141809) | - | - | `*` one row has no measurement here | 7.39604 ± 0.0253994 (W 0.0100403) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 86.1743 ± 0.4145 (W 0.0889941) | - | - | `*` one row has no measurement here | 36.5579 ± 0.0745892 (W 0.0372998) | - | - | `*` one row has no measurement here | 30.4016 ± 0.0529549 (W 0.0276313) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 86.5925 ± 0.346182 (W 0.302374) | - | - | `*` one row has no measurement here | 36.7862 ± 0.0538316 (W 0.0309395) | - | - | `*` one row has no measurement here | 30.4253 ± 0.0615465 (W 0.0432903) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.02572 ± 0.00381656 (W 0.00366087) | - | - | `*` one row has no measurement here | 1.32882 ± 0.00965243 (W 0.00457361) | - | - | `*` one row has no measurement here | 1.25408 ± 0.00374594 (W 0.00557975) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.03224 ± 0.0100664 (W 0.00451924) | - | - | `*` one row has no measurement here | 1.34214 ± 0.00233282 (W 0.00331589) | - | - | `*` one row has no measurement here | 1.27364 ± 0.00776949 (W 0.00332029) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 83.1465 ± 0.194267 (W 0.384677) | - | - | `*` one row has no measurement here | 36.6797 ± 0.145355 (W 0.0517791) | - | - | `*` one row has no measurement here | 30.5648 ± 0.0801963 (W 0.0599095) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 83.3584 ± 0.141124 (W 0.27974) | - | - | `*` one row has no measurement here | 36.9486 ± 0.0859739 (W 0.0955378) | - | - | `*` one row has no measurement here | 30.7246 ± 0.0641552 (W 0.0718054) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 77.3865 ± 0.114861 (W 0.390195) | - | - | `*` one row has no measurement here | 31.2965 ± 0.134893 (W 0.0673894) | - | - | `*` one row has no measurement here | 24.9252 ± 0.0632412 (W 0.0635917) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 77.8415 ± 0.432079 (W 0.109912) | - | - | `*` one row has no measurement here | 31.5404 ± 0.0688955 (W 0.0689256) | - | - | `*` one row has no measurement here | 25.1326 ± 0.0550295 (W 0.0611921) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.97816 ± 0.0158096 (W 0.00281162) | - | - | `*` one row has no measurement here | 1.29193 ± 0.00331569 (W 0.00330059) | - | - | `*` one row has no measurement here | 1.20296 ± 0.00414515 (W 0.00526947) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.98904 ± 0.00724465 (W 0.00200672) | - | - | `*` one row has no measurement here | 1.30533 ± 0.00456397 (W 0.00361363) | - | - | `*` one row has no measurement here | 1.22071 ± 0.00373557 (W 0.00321821) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.111527 ± 0.00869419 (W 0.000837183) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.076187 ± 0.000417928 (W 0.00029679) | - | - | `*` one row has no measurement here | 0.0715125 ± 0.000438334 (W 0.000268216) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.111837 ± 0.000606706 (W 0.000818931) | - | - | `*` one row has no measurement here | 0.076245 ± 0.000743168 (W 0.000276001) | - | - | `*` one row has no measurement here | 0.071829 ± 0.000317187 (W 0.000205039) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.571786 ± 0.0028556 (W 0.00186069) | - | - | `*` one row has no measurement here | 0.315476 ± 0.00188365 (W 0.00132949) | - | - | `*` one row has no measurement here | 0.234351 ± 0.00166355 (W 0.0024155) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.574952 ± 0.00202284 (W 0.00197557) | - | - | `*` one row has no measurement here | 0.32424 ± 0.0020592 (W 0.00171816) | - | - | `*` one row has no measurement here | 0.248089 ± 0.0012401 (W 0.00272061) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.33721 ± 0.00496435 (W 0.00265217) | - | - | `*` one row has no measurement here | 0.770155 ± 0.00274258 (W 0.00188518) | - | - | `*` one row has no measurement here | 0.500415 ± 0.00183939 (W 0.00245381) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 1.35881 ± 0.00463048 (W 0.00360573) | - | - | `*` one row has no measurement here | 0.770874 ± 0.00265342 (W 0.00167438) | - | - | `*` one row has no measurement here | 0.500571 ± 0.00190824 (W 0.00216486) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.56454 ± 0.0125438 (W 0.00396993) | - | - | `*` one row has no measurement here | 1.4464 ± 0.00594302 (W 0.00343777) | - | - | `*` one row has no measurement here | 0.940075 ± 0.00332701 (W 0.00167449) | - | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 2.55473 ± 0.0143883 (W 0.00777286) | - | - | `*` one row has no measurement here | 1.44883 ± 0.00470105 (W 0.00405926) | - | - | `*` one row has no measurement here | 0.944147 ± 0.00285409 (W 0.00277091) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.5904 ± 0.0378025 (W 0.0159027) | - | - | `*` one row has no measurement here | 5.71097 ± 0.0272994 (W 0.00795882) | - | - | `*` one row has no measurement here | 4.01298 ± 0.0113306 (W 0.00673428) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 10.6244 ± 0.0318075 (W 0.0151548) | - | - | `*` one row has no measurement here | 5.67755 ± 0.0119615 (W 0.00885521) | - | - | `*` one row has no measurement here | 3.99156 ± 0.0125658 (W 0.00715408) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 50.8844 ± 0.383793 (W 0.086839) | - | - | `*` one row has no measurement here | 24.9896 ± 0.0943645 (W 0.0245417) | - | - | `*` one row has no measurement here | 16.6479 ± 0.0308785 (W 0.0286935) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 51.1507 ± 0.273897 (W 0.0654727) | - | - | `*` one row has no measurement here | 24.7035 ± 0.0350893 (W 0.0205878) | - | - | `*` one row has no measurement here | 16.5845 ± 0.0317064 (W 0.0250553) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008345 ± 3.56674e-05 (W 6.56329e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007083 ± 0.000281658 (W 0.000354657) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0068975 ± 0.000127052 (W 0.000325983) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00839 ± 8.69592e-05 (W 3.34994e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0061665 ± 5.9416e-05 (W 0.000108297) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0063515 ± 0.000164281 (W 0.000103233) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040793 ± 0.000153149 (W 0.000138667) | - | - | `*` one row has no measurement here | 0.021139 ± 0.000282226 (W 0.000436401) | - | - | `*` one row has no measurement here | 0.0169615 ± 0.000281829 (W 0.000481923) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0408805 ± 0.000215683 (W 0.00010759) | - | - | `*` one row has no measurement here | 0.021019 ± 0.000218164 (W 0.000391375) | - | - | `*` one row has no measurement here | 0.016676 ± 0.000359476 (W 0.00052466) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.121525 ± 0.000670463 (W 0.000761163) | - | - | `*` one row has no measurement here | 0.046702 ± 0.00029158 (W 0.000585769) | - | - | `*` one row has no measurement here | 0.033577 ± 0.000484376 (W 0.00070475) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.121476 ± 0.000538799 (W 0.000393435) | - | - | `*` one row has no measurement here | 0.0468785 ± 0.00019627 (W 0.0008998) | - | - | `*` one row has no measurement here | 0.0325155 ± 0.000455455 (W 0.000514168) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.259343 ± 0.0010906 (W 0.00172578) | - | - | `*` one row has no measurement here | 0.083785 ± 0.000796633 (W 0.000745674) | - | - | `*` one row has no measurement here | 0.0614135 ± 0.000787599 (W 0.0012022) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.258408 ± 0.00126012 (W 0.00145516) | - | - | `*` one row has no measurement here | 0.083813 ± 0.000683865 (W 0.000867158) | - | - | `*` one row has no measurement here | 0.0617455 ± 0.000665556 (W 0.00115058) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.89914 ± 0.0120313 (W 0.00769369) | - | - | `*` one row has no measurement here | 0.516712 ± 0.0162877 (W 0.00181095) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.285099 ± 0.0119454 (W 0.00247969) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.89502 ± 0.00954317 (W 0.00435869) | - | - | `*` one row has no measurement here | 0.514964 ± 0.0203479 (W 0.00143715) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.285435 ± 0.0128625 (W 0.00285262) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.8849 ± 0.246326 (W 0.0250028) | - | - | `*` one row has no measurement here | 4.16946 ± 0.292271 (W 0.0108109) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.24524 ± 0.261799 (W 0.00855168) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.9852 ± 0.225555 (W 0.165772) | - | - | `*` one row has no measurement here | 4.16746 ± 0.302687 (W 0.0138073) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.25178 ± 0.258681 (W 0.0102869) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.555005 ± 0.0441664 (W 0.00239935) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.168215 ± 0.00203786 (W 0.00210593) | - | - | `*` one row has no measurement here | 0.107337 ± 0.0018803 (W 0.00448424) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.554467 ± 0.0420414 (W 0.00210499) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.166063 ± 0.00116719 (W 0.00330804) | - | - | `*` one row has no measurement here | 0.106638 ± 0.00183837 (W 0.00465601) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.0484 ± 3.28034 (W 0.084252) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 9.45282 ± 0.018308 (W 0.0225543) | - | - | `*` one row has no measurement here | 5.70726 ± 0.0453915 (W 0.0403536) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.0398 ± 3.22889 (W 0.0684662) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 9.44744 ± 0.0265114 (W 0.0256791) | - | - | `*` one row has no measurement here | 5.71231 ± 0.0378045 (W 0.0252676) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.005219 ± 3.56408e-05 (W 7.67941e-05) | 0.004664 ± 9.56112e-05 (W 5.61654e-05) | 🔴 faer-fork 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.005395 ± 0.000226234 (W 7.34196e-05) | 0.004653 ± 7.52967e-05 (W 5.06648e-05) | 🔴 faer-fork 1.16× slower than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0054255 ± 0.000225957 (W 7.45722e-05) | 0.0046235 ± 5.58176e-05 (W 4.19017e-05) | 🔴 faer-fork 1.17× slower than `lapack-aocl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.006557 ± 4.02028e-05 (W 8.13416e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006823 ± 0.000126715 (W 9.67374e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0066675 ± 6.19699e-05 (W 9.27496e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0207635 ± 0.000202082 (W 0.000198057) | 0.029044 ± 0.000302435 (W 0.000506557) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  | 0.0210655 ± 0.00026011 (W 0.000142671) | 0.027351 ± 0.000280052 (W 7.77422e-05) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  | 0.021906 ± 0.000213608 (W 0.000183644) | 0.028524 ± 0.000549209 (W 6.63409e-05) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.0236845 ± 0.000156373 (W 0.000177926) | - | - | `*` one row has no measurement here | 0.02417 ± 0.000192169 (W 0.0001821) | - | - | `*` one row has no measurement here | 0.024024 ± 0.000372299 (W 0.000240738) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0491755 ± 0.000264349 (W 0.000200292) | 0.078707 ± 0.000252041 (W 0.000135601) | 🔵 faer-fork 1.60× faster than `lapack-aocl` |  | 0.0436255 ± 0.000322189 (W 0.000278171) | 0.0726075 ± 0.000236654 (W 0.000145112) | 🔵 faer-fork 1.66× faster than `lapack-aocl` |  | 0.0440975 ± 0.000267925 (W 0.000331572) | 0.0713495 ± 0.000363777 (W 0.000103663) | 🔵 faer-fork 1.62× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.061639 ± 0.000275251 (W 0.00122837) | - | - | `*` one row has no measurement here | 0.0593095 ± 0.000306303 (W 0.0021068) | - | - | `*` one row has no measurement here | 0.060908 ± 0.000391265 (W 0.00185765) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097257 ± 0.000871554 (W 0.000448636) | 0.139808 ± 0.00131286 (W 0.00185666) | 🔵 faer-fork 1.44× faster than `lapack-aocl` |  | 0.0805665 ± 0.00140112 (W 0.00127492) | 0.129663 ± 0.0010892 (W 0.00124961) | 🔵 faer-fork 1.61× faster than `lapack-aocl` |  | 0.07951 ± 0.000726755 (W 0.000629764) | 0.130118 ± 0.000430498 (W 0.00160838) | 🔵 faer-fork 1.64× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.143817 ± 0.00105872 (W 0.00126881) | - | - | `*` one row has no measurement here | 0.134937 ± 0.000552151 (W 0.00112998) | - | - | `*` one row has no measurement here | 0.133089 ± 0.00089843 (W 0.000543468) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.56183 ± 0.00381882 (W 0.0023816) | 1.00121 ± 0.00489619 (W 0.00454574) | 🔵 faer-fork 1.78× faster than `lapack-aocl` |  | 0.330913 ± 0.00222625 (W 0.0030643) | 0.436409 ± 0.00238285 (W 0.00176489) | 🔵 faer-fork 1.32× faster than `lapack-aocl` |  | 0.293515 ± 0.00200254 (W 0.00166615) | 0.360373 ± 0.00308181 (W 0.00373525) | 🔵 faer-fork 1.23× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.845935 ± 0.00406743 (W 0.00318301) | - | - | `*` one row has no measurement here | 0.614451 ± 0.00347201 (W 0.00409019) | - | - | `*` one row has no measurement here | 0.58221 ± 0.00244719 (W 0.00243234) | - | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.70501 ± 0.0206486 (W 0.00437902) | 9.40658 ± 0.0518741 (W 0.0264641) | 🔵 faer-fork 2.54× faster than `lapack-aocl` |  | 1.56719 ± 0.00765548 (W 0.00545979) | 3.24796 ± 0.00500254 (W 0.0100297) | 🔵 faer-fork 2.07× faster than `lapack-aocl` |  | 1.20599 ± 0.00607231 (W 0.00386968) | 2.84425 ± 0.00827189 (W 0.00821575) | 🔵 faer-fork 2.36× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 5.10243 ± 0.0425257 (W 0.0121942) | - | - | `*` one row has no measurement here | 2.97985 ± 0.0153107 (W 0.00873358) | - | - | `*` one row has no measurement here | 2.64744 ± 0.00653701 (W 0.00962601) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.22584 ± 0.000681745 (W 0.00164408) | 0.272521 ± 0.00180891 (W 0.0020862) | 🔵 faer-fork 1.21× faster than `lapack-aocl` |  | 0.184618 ± 0.00126768 (W 0.00182833) | 0.235909 ± 0.000758275 (W 0.00197031) | 🔵 faer-fork 1.28× faster than `lapack-aocl` |  | 0.177623 ± 0.00164165 (W 0.00131803) | 0.280918 ± 0.00254079 (W 0.00424384) | 🔵 faer-fork 1.58× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.241081 ± 0.0016138 (W 0.00154427) | - | - | `*` one row has no measurement here | 0.214689 ± 0.0014407 (W 0.00202669) | - | - | `*` one row has no measurement here | 0.207522 ± 0.00173955 (W 0.00222024) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.8165 ± 0.0380395 (W 0.021932) | 11.4836 ± 0.0305534 (W 0.0327921) | 🔵 faer-fork 1.06× faster than `lapack-aocl` |  | 4.2776 ± 0.0176893 (W 0.00956281) | 9.59863 ± 0.0419313 (W 0.0134259) | 🔵 faer-fork 2.24× faster than `lapack-aocl` |  | 3.23745 ± 0.0170229 (W 0.0108658) | 9.57772 ± 0.00427651 (W 0.0153621) | 🔵 faer-fork 2.96× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 11.3149 ± 0.0756547 (W 0.0378069) | - | - | `*` one row has no measurement here | 4.73478 ± 0.00596949 (W 0.0108836) | - | - | `*` one row has no measurement here | 3.76067 ± 0.0115243 (W 0.0134183) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 12.5469 ± 0.0337545 (W 0.0412056) | 26.5763 ± 0.0433582 (W 0.0614211) | 🔵 faer-fork 2.12× faster than `lapack-aocl` |  | 3.36824 ± 0.0163312 (W 0.00914495) | 8.51774 ± 0.0209561 (W 0.0250223) | 🔵 faer-fork 2.53× faster than `lapack-aocl` |  | 1.86561 ± 0.011363 (W 0.0152351) | 8.69463 ± 0.0261401 (W 0.0115614) | 🔵 faer-fork 4.66× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 12.9769 ± 0.0502276 (W 0.0344441) | - | - | `*` one row has no measurement here | 3.8171 ± 0.0171633 (W 0.00944284) | - | - | `*` one row has no measurement here | 2.27791 ± 0.0122223 (W 0.00659314) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.30702 ± 0.00194529 (W 0.00149727) | 0.26164 ± 0.0019961 (W 0.0019113) | 🔴 faer-fork 1.17× slower than `lapack-aocl` |  | 0.09708 ± 0.00070806 (W 0.000434613) | 0.115583 ± 0.00164896 (W 0.00120777) | 🔵 faer-fork 1.19× faster than `lapack-aocl` |  | 0.062477 ± 0.000360114 (W 0.00032336) | 0.114943 ± 0.000701511 (W 0.00058059) | 🔵 faer-fork 1.84× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.320497 ± 0.00204602 (W 0.00210265) | - | - | `*` one row has no measurement here | 0.116546 ± 0.00089034 (W 0.000445427) | - | - | `*` one row has no measurement here | 0.0870115 ± 0.000537483 (W 0.000376967) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0105195 ± 0.000219231 (W 0.000653905) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011677 ± 9.84595e-05 (W 5.02622e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011497 ± 9.27556e-05 (W 5.21558e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0120175 ± 0.000117005 (W 6.69773e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0131345 ± 0.000379608 (W 0.00010541) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0131645 ± 9.63743e-05 (W 0.000106511) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.0492595 ± 0.000598341 (W 0.000173871) | - | - | `*` one row has no measurement here | 0.0524065 ± 0.000512515 (W 0.000171073) | - | - | `*` one row has no measurement here | 0.0509445 ± 0.000316975 (W 0.000154737) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.052784 ± 0.00665607 (W 0.000163096) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0545455 ± 0.00054489 (W 0.000762387) | - | - | `*` one row has no measurement here | 0.054266 ± 0.000487793 (W 0.000230884) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.137036 ± 0.000455611 (W 0.00126701) | - | - | `*` one row has no measurement here | 0.14888 ± 0.00144272 (W 0.000524586) | - | - | `*` one row has no measurement here | 0.152222 ± 0.00115366 (W 0.00125762) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.151935 ± 0.0161772 (W 0.00231562) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.157409 ± 0.00176887 (W 0.00238397) | - | - | `*` one row has no measurement here | 0.168146 ± 0.00100514 (W 0.0019596) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.324064 ± 0.00108489 (W 0.00177378) | - | - | `*` one row has no measurement here | 0.324064 ± 0.00269979 (W 0.00273988) | - | - | `*` one row has no measurement here | 0.3287 ± 0.00169258 (W 0.00314916) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.316224 ± 0.00183788 (W 0.00190175) | - | - | `*` one row has no measurement here | 0.32479 ± 0.00316395 (W 0.00375226) | - | - | `*` one row has no measurement here | 0.331231 ± 0.00299452 (W 0.0035972) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.87158 ± 0.0135184 (W 0.00585204) | - | - | `*` one row has no measurement here | 1.9832 ± 0.0232849 (W 0.00699135) | - | - | `*` one row has no measurement here | 1.87785 ± 0.00596921 (W 0.00708168) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 2.95867 ± 0.0131093 (W 0.00953404) | - | - | `*` one row has no measurement here | 2.18075 ± 0.00537508 (W 0.0100919) | - | - | `*` one row has no measurement here | 2.10407 ± 0.00749886 (W 0.00876372) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 22.2317 ± 0.150496 (W 0.0243045) | - | - | `*` one row has no measurement here | 11.6609 ± 0.0442661 (W 0.0201477) | - | - | `*` one row has no measurement here | 10.2066 ± 0.0441121 (W 0.0217805) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 21.8077 ± 0.134297 (W 0.0509817) | - | - | `*` one row has no measurement here | 12.6101 ± 0.0708659 (W 0.0228578) | - | - | `*` one row has no measurement here | 11.3756 ± 0.0471468 (W 0.0181837) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.804619 ± 0.0104409 (W 0.0029553) | - | - | `*` one row has no measurement here | 0.49283 ± 0.00400875 (W 0.0030495) | - | - | `*` one row has no measurement here | 0.461778 ± 0.003291 (W 0.00324614) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.7389 ± 0.00772056 (W 0.00906473) | - | - | `*` one row has no measurement here | 0.5089 ± 0.00339508 (W 0.0032286) | - | - | `*` one row has no measurement here | 0.492329 ± 0.00161675 (W 0.0042179) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 51.7854 ± 0.42493 (W 0.255498) | - | - | `*` one row has no measurement here | 15.2557 ± 0.0931516 (W 0.026683) | - | - | `*` one row has no measurement here | 9.89024 ± 0.0516086 (W 0.0264576) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 47.0836 ± 0.518093 (W 0.108294) | - | - | `*` one row has no measurement here | 14.4326 ± 0.0231857 (W 0.0193557) | - | - | `*` one row has no measurement here | 9.56921 ± 0.0378025 (W 0.015161) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 87.2639 ± 0.811972 (W 0.867966) | - | - | `*` one row has no measurement here | 33.2425 ± 0.342304 (W 0.0574155) | - | - | `*` one row has no measurement here | 25.9534 ± 0.112102 (W 0.0488738) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 75.4842 ± 3.58464 (W 0.536323) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 30.9628 ± 0.136373 (W 0.0691887) | - | - | `*` one row has no measurement here | 25.1512 ± 0.04995 (W 0.0557437) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.21193 ± 0.00618746 (W 0.00476912) | - | - | `*` one row has no measurement here | 0.659857 ± 0.00472086 (W 0.00258039) | - | - | `*` one row has no measurement here | 0.603081 ± 0.00354085 (W 0.00229491) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.1673 ± 0.00219974 (W 0.00385234) | - | - | `*` one row has no measurement here | 0.671119 ± 0.00253804 (W 0.00252272) | - | - | `*` one row has no measurement here | 0.630818 ± 0.0078879 (W 0.00165818) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0027955 ± 0.000276763 (W 3.22447e-05) | 0.0025245 ± 7.66568e-05 (W 6.17537e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.002685 ± 0.000273568 (W 3.03472e-05) | 0.0024945 ± 3.20026e-05 (W 3.68645e-05) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) | 0.002454 ± 0.000165922 (W 1.92343e-05) | 0.0024795 ± 2.75735e-05 (W 4.06418e-05) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003422 ± 0.000140807 (W 5.55072e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.003206 ± 0.000110491 (W 5.98627e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0031355 ± 0.000130284 (W 5.14414e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009898 ± 0.000323144 (W 3.80874e-05) | 0.013681 ± 7.18927e-05 (W 4.87371e-05) | 🔵 faer-fork 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0107105 ± 0.000326879 (W 4.93063e-05) | 0.013615 ± 0.00011384 (W 0.000853935) | 🔵 faer-fork 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.010119 ± 0.000407661 (W 3.52847e-05) | 0.0136705 ± 0.000108528 (W 6.16557e-05) | 🔵 faer-fork 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.011662 ± 0.000337186 (W 6.92268e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.012523 ± 0.000332704 (W 0.000104562) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0121125 ± 0.000416849 (W 7.53933e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0241315 ± 0.000632068 (W 0.00108296) | 0.0266305 ± 0.000323505 (W 0.000130267) | 🔵 faer-fork 1.10× faster than `lapack-aocl` | `!` between-start range over 5% | 0.0248175 ± 0.000470298 (W 7.3815e-05) | 0.026896 ± 0.000356525 (W 0.000235764) | 🔵 faer-fork 1.08× faster than `lapack-aocl` |  | 0.0245815 ± 0.00083414 (W 9.88805e-05) | 0.026549 ± 0.000216052 (W 0.000165738) | · | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.027683 ± 0.000679942 (W 0.000114781) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0282775 ± 0.000493211 (W 6.99291e-05) | - | - | `*` one row has no measurement here | 0.028192 ± 0.000541728 (W 8.54019e-05) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0488815 ± 0.000736521 (W 9.83701e-05) | 0.051593 ± 0.000854067 (W 0.000252286) | 🔵 faer-fork 1.06× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) |  | 0.043642 ± 0.00105638 (W 0.000402254) | 0.046262 ± 0.000556671 (W 0.000443015) | · | `!` between-start range over 5% | 0.043997 ± 0.000499919 (W 0.000249181) | 0.044798 ± 0.000520746 (W 0.000675541) | · |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.0545775 ± 0.000708722 (W 0.000156922) | - | - | `*` one row has no measurement here | 0.0518515 ± 0.000547127 (W 0.000313328) | - | - | `*` one row has no measurement here | 0.0510925 ± 0.00105254 (W 0.000443677) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.28154 ± 0.00233176 (W 0.00221603) | 0.262307 ± 0.00105286 (W 0.00131082) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  | 0.154234 ± 0.00256305 (W 0.00116843) | 0.148513 ± 0.00229989 (W 0.00116917) | · |  | 0.14226 ± 0.00175289 (W 0.00152133) | 0.151423 ± 0.000806782 (W 0.00194949) | 🔵 faer-fork 1.06× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.308069 ± 0.00250115 (W 0.00198881) | - | - | `*` one row has no measurement here | 0.189619 ± 0.00130131 (W 0.00156447) | - | - | `*` one row has no measurement here | 0.173581 ± 0.00141979 (W 0.00167042) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.96347 ± 0.0126738 (W 0.0020295) | 1.74973 ± 0.00972015 (W 0.00459283) | 🔴 faer-fork 1.12× slower than `lapack-aocl` |  | 0.688272 ± 0.00329851 (W 0.00216745) | 0.566707 ± 0.00420414 (W 0.0106667) | 🔴 faer-fork 1.21× slower than `lapack-aocl` |  | 0.539046 ± 0.00212676 (W 0.00278978) | 0.382755 ± 0.00242349 (W 0.00639786) | 🔴 faer-fork 1.41× slower than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 2.01173 ± 0.0160258 (W 0.0037016) | - | - | `*` one row has no measurement here | 0.836557 ± 0.00361074 (W 0.002694) | - | - | `*` one row has no measurement here | 0.673752 ± 0.00364073 (W 0.00242383) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000821 ± 7.75672e-06 (W 3.31739e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000987 ± 1.87083e-05 (W 2.79462e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001017 ± 1.94079e-05 (W 2.75864e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001808 ± 1.99039e-05 (W 5.08194e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002344 ± 1.84797e-05 (W 4.27777e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002194 ± 3.18852e-05 (W 3.58712e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002971 ± 2.09762e-05 (W 5.53466e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004008 ± 5.04645e-05 (W 3.01034e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003622 ± 3.81663e-05 (W 6.63797e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0046385 ± 5.10255e-05 (W 7.30282e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005841 ± 9.15869e-05 (W 6.06688e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005445 ± 3.38625e-05 (W 4.49197e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.012739 ± 8.01873e-05 (W 0.000101844) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015714 ± 0.000346722 (W 0.000241872) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.014777 ± 6.04144e-05 (W 0.000205321) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.043737 ± 0.00109912 (W 0.000227309) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.040015 ± 0.000282791 (W 0.000437591) | - | - | `*` one row has no measurement here | 0.036263 ± 0.000307495 (W 0.000432418) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.005936 ± 6.38749e-05 (W 4.84709e-05) | 0.0049645 ± 0.000133413 (W 0.000107526) | 🔴 faer-fork 1.20× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.006572 ± 4.6843e-05 (W 6.39691e-05) | 0.0048445 ± 3.82818e-05 (W 5.65737e-05) | 🔴 faer-fork 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.006613 ± 0.000579615 (W 7.4471e-05) | 0.004859 ± 6.59293e-05 (W 6.55929e-05) | 🔴 faer-fork 1.36× slower than `lapack-aocl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007665 ± 0.000163165 (W 4.28886e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00812 ± 3.88158e-05 (W 5.91869e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0081605 ± 6.65244e-05 (W 4.90211e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0213505 ± 0.000177543 (W 7.99199e-05) | 0.0267545 ± 0.000709287 (W 5.71475e-05) | 🔵 faer-fork 1.25× faster than `lapack-aocl` | `!` between-start range over 5% | 0.022874 ± 6.91474e-05 (W 0.000190122) | 0.025648 ± 0.000632282 (W 7.29297e-05) | 🔵 faer-fork 1.12× faster than `lapack-aocl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5% | 0.023759 ± 0.000173959 (W 0.000168878) | 0.0270255 ± 0.000542073 (W 6.34436e-05) | 🔵 faer-fork 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.0242955 ± 0.000171423 (W 7.75518e-05) | - | - | `*` one row has no measurement here | 0.025833 ± 0.000157835 (W 0.000180021) | - | - | `*` one row has no measurement here | 0.025929 ± 0.000269452 (W 0.000118753) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050148 ± 0.00022515 (W 8.52089e-05) | 0.070841 ± 0.000205496 (W 0.000156483) | 🔵 faer-fork 1.41× faster than `lapack-aocl` |  | 0.0470275 ± 0.000231565 (W 0.000267961) | 0.0659845 ± 0.000267172 (W 0.000930923) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  | 0.047835 ± 0.000346199 (W 0.00033985) | 0.0669695 ± 0.000537171 (W 0.000234987) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.063108 ± 0.000248497 (W 0.00255611) | - | - | `*` one row has no measurement here | 0.0642715 ± 0.000366102 (W 0.00230701) | - | - | `*` one row has no measurement here | 0.066503 ± 0.000601161 (W 0.00251851) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096241 ± 0.000475885 (W 0.000210616) | 0.126504 ± 0.00171645 (W 0.00131706) | 🔵 faer-fork 1.31× faster than `lapack-aocl` |  | 0.081454 ± 0.000727002 (W 0.000818664) | 0.11237 ± 0.000979271 (W 0.00112597) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  | 0.0813955 ± 0.000910907 (W 0.00066275) | 0.112247 ± 0.00105133 (W 0.000975899) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.102609 ± 0.000429604 (W 0.000741811) | - | - | `*` one row has no measurement here | 0.0955295 ± 0.000412818 (W 0.000772791) | - | - | `*` one row has no measurement here | 0.094442 ± 0.00106327 (W 0.000493707) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.559368 ± 0.00285307 (W 0.00210619) | 0.557287 ± 0.00253236 (W 0.0020164) | · |  | 0.312487 ± 0.00186182 (W 0.00222805) | 0.31952 ± 0.00304762 (W 0.00345119) | · |  | 0.287714 ± 0.00151268 (W 0.00206868) | 0.28711 ± 0.00393653 (W 0.00383133) | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.591324 ± 0.004038 (W 0.00206628) | - | - | `*` one row has no measurement here | 0.624421 ± 0.00371208 (W 0.00422755) | - | - | `*` one row has no measurement here | 0.593336 ± 0.00414584 (W 0.00345069) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 3.66621 ± 0.0154847 (W 0.00901102) | 3.47783 ± 0.0152992 (W 0.00510469) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 1.43014 ± 0.00606698 (W 0.00483241) | 1.37715 ± 0.00725175 (W 0.00395757) | · |  | 1.13454 ± 0.00215121 (W 0.00289336) | 1.30527 ± 0.00709703 (W 0.00471551) | 🔵 faer-fork 1.15× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.81428 ± 0.0161409 (W 0.00458548) | - | - | `*` one row has no measurement here | 2.91845 ± 0.0214888 (W 0.00896492) | - | - | `*` one row has no measurement here | 2.59312 ± 0.00803159 (W 0.00848595) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0163855 ± 0.000115969 (W 0.00013841) | 0.007434 ± 0.000100265 (W 4.19983e-05) | 🔴 faer-fork 2.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.017247 ± 9.87146e-05 (W 0.000121829) | 0.0073885 ± 4.73779e-05 (W 4.03249e-05) | 🔴 faer-fork 2.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0173475 ± 8.80244e-05 (W 0.000105123) | 0.0073035 ± 5.79621e-05 (W 4.94641e-05) | 🔴 faer-fork 2.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.067639 ± 0.000340216 (W 0.000184938) | 0.0407935 ± 0.000626783 (W 0.00014944) | 🔴 faer-fork 1.66× slower than `lapack-aocl` |  | 0.0668345 ± 0.000350225 (W 0.000336735) | 0.0410575 ± 0.000468251 (W 0.000151673) | 🔴 faer-fork 1.63× slower than `lapack-aocl` |  | 0.0670445 ± 0.000366901 (W 0.00070562) | 0.041113 ± 0.00055185 (W 8.4251e-05) | 🔴 faer-fork 1.63× slower than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.145761 ± 0.000810063 (W 0.000479379) | 0.135879 ± 0.000670568 (W 0.00152265) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  | 0.130193 ± 0.00128239 (W 0.000652758) | 0.136594 ± 0.000771723 (W 0.000635388) | · |  | 0.129457 ± 0.000381932 (W 0.000491835) | 0.135346 ± 0.000625237 (W 0.000403914) | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.251448 ± 0.00234348 (W 0.00106163) | 0.619547 ± 0.00387565 (W 0.00214222) | 🔵 faer-fork 2.46× faster than `lapack-aocl` |  | 0.200852 ± 0.000739371 (W 0.00160431) | 0.271998 ± 0.00217239 (W 0.00322661) | 🔵 faer-fork 1.35× faster than `lapack-aocl` |  | 0.194806 ± 0.000647315 (W 0.00128897) | 0.253662 ± 0.00390101 (W 0.00315591) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 1.27399 ± 0.00576212 (W 0.00238029) | 2.94744 ± 0.0320122 (W 0.00311544) | 🔵 faer-fork 2.31× faster than `lapack-aocl` |  | 0.58411 ± 0.00266547 (W 0.00247727) | 1.02057 ± 0.0113414 (W 0.00550794) | 🔵 faer-fork 1.75× faster than `lapack-aocl` |  | 0.568243 ± 0.00228838 (W 0.00198102) | 0.782566 ± 0.0111007 (W 0.0114049) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 7.64921 ± 0.0540524 (W 0.0088111) | 16.1186 ± 0.0518011 (W 0.0186275) | 🔵 faer-fork 2.11× faster than `lapack-aocl` |  | 2.93634 ± 0.00805707 (W 0.00544967) | 4.87178 ± 0.0309531 (W 0.0104308) | 🔵 faer-fork 1.66× faster than `lapack-aocl` |  | 1.76392 ± 0.00520852 (W 0.00367463) | 3.09821 ± 0.0123397 (W 0.0174343) | 🔵 faer-fork 1.76× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.662731 ± 0.0034289 (W 0.00267884) | 0.937739 ± 0.00198873 (W 0.00440857) | 🔵 faer-fork 1.41× faster than `lapack-aocl` |  | 0.510997 ± 0.00216366 (W 0.00183915) | 0.939803 ± 0.00635711 (W 0.00247543) | 🔵 faer-fork 1.84× faster than `lapack-aocl` |  | 0.491202 ± 0.00186051 (W 0.00208979) | 0.935209 ± 0.00358873 (W 0.00298135) | 🔵 faer-fork 1.90× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 24.7638 ± 0.113208 (W 0.0452659) | 27.7997 ± 0.120562 (W 0.0409381) | 🔵 faer-fork 1.12× faster than `lapack-aocl` |  | 10.8354 ± 0.0297754 (W 0.0209329) | 9.46228 ± 0.0251696 (W 0.0104313) | 🔴 faer-fork 1.15× slower than `lapack-aocl` |  | 8.42877 ± 0.0125116 (W 0.0233047) | 7.95974 ± 0.0315999 (W 0.0142399) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 25.2659 ± 0.356567 (W 0.0906267) | 83.6738 ± 0.109828 (W 0.0841851) | 🔵 faer-fork 3.31× faster than `lapack-aocl` |  | 6.54968 ± 0.0419474 (W 0.0137185) | 24.5414 ± 0.215647 (W 0.0432458) | 🔵 faer-fork 3.75× faster than `lapack-aocl` |  | 3.56827 ± 0.00973929 (W 0.0057031) | 15.9613 ± 0.0288179 (W 0.0399212) | 🔵 faer-fork 4.47× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.564062 ± 0.00400617 (W 0.00192648) | 0.960148 ± 0.0070675 (W 0.0016956) | 🔵 faer-fork 1.70× faster than `lapack-aocl` |  | 0.199223 ± 0.000688523 (W 0.00121739) | 0.917265 ± 0.00374395 (W 0.00212153) | 🔵 faer-fork 4.60× faster than `lapack-aocl` |  | 0.147646 ± 0.00068221 (W 0.00116192) | 0.958844 ± 0.00146502 (W 0.00196765) | 🔵 faer-fork 6.49× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.027793 ± 0.000316959 (W 0.000151355) | 0.0162955 ± 7.17821e-05 (W 7.64999e-05) | 🔴 faer-fork 1.71× slower than `lapack-aocl` |  | 0.029109 ± 0.000175734 (W 0.000196963) | 0.016045 ± 0.000141792 (W 5.82247e-05) | 🔴 faer-fork 1.81× slower than `lapack-aocl` |  | 0.028969 ± 0.000183737 (W 0.000134295) | 0.015929 ± 0.000128712 (W 7.4067e-05) | 🔴 faer-fork 1.82× slower than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.030065 ± 0.000117795 (W 0.000205936) | - | - | `*` one row has no measurement here | 0.031474 ± 0.000231302 (W 0.000171781) | - | - | `*` one row has no measurement here | 0.031674 ± 0.000129321 (W 0.00014775) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.102685 ± 0.000871532 (W 0.000349985) | 0.098627 ± 0.000260982 (W 0.000704764) | · |  | 0.0952405 ± 0.00083145 (W 0.000346552) | 0.098131 ± 0.000728594 (W 0.000714754) | · |  | 0.095136 ± 0.000970107 (W 0.000352547) | 0.0970485 ± 0.000525749 (W 0.000192416) | · |  |
| `qr/n64/b1 [api-inclusive]` | 0.107906 ± 0.000530536 (W 0.00128281) | - | - | `*` one row has no measurement here | 0.101699 ± 0.000663711 (W 0.000450354) | - | - | `*` one row has no measurement here | 0.101743 ± 0.000384577 (W 0.00054055) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.239353 ± 0.000988926 (W 0.00161932) | 0.341058 ± 0.00196077 (W 0.00148294) | 🔵 faer-fork 1.42× faster than `lapack-aocl` |  | 0.183091 ± 0.00130938 (W 0.00135992) | 0.339166 ± 0.00145381 (W 0.00178366) | 🔵 faer-fork 1.85× faster than `lapack-aocl` |  | 0.178561 ± 0.000929758 (W 0.00139622) | 0.339007 ± 0.00107841 (W 0.00186705) | 🔵 faer-fork 1.90× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.277797 ± 0.00151084 (W 0.00213667) | - | - | `*` one row has no measurement here | 0.228612 ± 0.000731408 (W 0.00233831) | - | - | `*` one row has no measurement here | 0.226761 ± 0.00219854 (W 0.00136662) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.452256 ± 0.00552369 (W 0.00255457) | 1.10576 ± 0.00544276 (W 0.0058943) | 🔵 faer-fork 2.44× faster than `lapack-aocl` |  | 0.301104 ± 0.00233623 (W 0.00154573) | 0.49607 ± 0.00326791 (W 0.00414005) | 🔵 faer-fork 1.65× faster than `lapack-aocl` |  | 0.272114 ± 0.00202338 (W 0.00125179) | 0.473652 ± 0.00774756 (W 0.0102931) | 🔵 faer-fork 1.74× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.532299 ± 0.00274782 (W 0.00282621) | - | - | `*` one row has no measurement here | 0.395262 ± 0.00237925 (W 0.00253867) | - | - | `*` one row has no measurement here | 0.379498 ± 0.0022984 (W 0.00264429) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.62203 ± 0.0103216 (W 0.00433986) | 5.67063 ± 0.0302815 (W 0.00857697) | 🔵 faer-fork 2.16× faster than `lapack-aocl` |  | 0.978378 ± 0.00305987 (W 0.00184354) | 1.99667 ± 0.00586031 (W 0.00686734) | 🔵 faer-fork 2.04× faster than `lapack-aocl` |  | 0.802808 ± 0.00354231 (W 0.00224323) | 1.44363 ± 0.00761409 (W 0.0118184) | 🔵 faer-fork 1.80× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 3.07521 ± 0.0151984 (W 0.00611804) | - | - | `*` one row has no measurement here | 1.46198 ± 0.00986626 (W 0.00608868) | - | - | `*` one row has no measurement here | 1.29462 ± 0.0069837 (W 0.00660915) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 17.4763 ± 0.105575 (W 0.0225959) | 35.0285 ± 0.181973 (W 0.0335799) | 🔵 faer-fork 2.00× faster than `lapack-aocl` |  | 5.55629 ± 0.0144203 (W 0.00530828) | 10.3748 ± 0.0609986 (W 0.0149857) | 🔵 faer-fork 1.87× faster than `lapack-aocl` |  | 3.20436 ± 0.00772563 (W 0.00703364) | 6.52137 ± 0.0344653 (W 0.0241266) | 🔵 faer-fork 2.04× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 19.5466 ± 0.0698451 (W 0.0459428) | - | - | `*` one row has no measurement here | 7.71274 ± 0.0232239 (W 0.0207348) | - | - | `*` one row has no measurement here | 5.46395 ± 0.0129732 (W 0.0213063) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.24549 ± 0.0051876 (W 0.0034057) | 2.83777 ± 0.00827159 (W 0.00542911) | 🔵 faer-fork 2.28× faster than `lapack-aocl` |  | 0.693775 ± 0.00237778 (W 0.00288466) | 2.82635 ± 0.00952362 (W 0.00462208) | 🔵 faer-fork 4.07× faster than `lapack-aocl` |  | 0.600231 ± 0.00292391 (W 0.00239117) | 2.81142 ± 0.00636313 (W 0.00266152) | 🔵 faer-fork 4.68× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.57309 ± 0.00365061 (W 0.0049198) | - | - | `*` one row has no measurement here | 0.972705 ± 0.00372167 (W 0.00609997) | - | - | `*` one row has no measurement here | 0.888725 ± 0.00518812 (W 0.00627763) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 60.9988 ± 0.16377 (W 0.0782443) | 76.2036 ± 0.261503 (W 0.120465) | 🔵 faer-fork 1.25× faster than `lapack-aocl` |  | 21.5951 ± 0.0805478 (W 0.0406769) | 24.4426 ± 0.152078 (W 0.0366302) | 🔵 faer-fork 1.13× faster than `lapack-aocl` |  | 15.8574 ± 0.0458379 (W 0.0327942) | 16.8704 ± 0.0516052 (W 0.0232466) | 🔵 faer-fork 1.06× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 69.0164 ± 0.106588 (W 0.135737) | - | - | `*` one row has no measurement here | 28.347 ± 0.139783 (W 0.0639503) | - | - | `*` one row has no measurement here | 22.4381 ± 0.0909976 (W 0.0582356) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 26.6622 ± 0.134745 (W 0.0840953) | 86.3664 ± 0.405888 (W 0.184922) | 🔵 faer-fork 3.24× faster than `lapack-aocl` |  | 7.00622 ± 0.0470642 (W 0.0210149) | 25.2646 ± 0.0450165 (W 0.0338229) | 🔵 faer-fork 3.61× faster than `lapack-aocl` |  | 3.83221 ± 0.0164141 (W 0.0113913) | 16.6402 ± 0.16695 (W 0.0729254) | 🔵 faer-fork 4.34× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 27.8526 ± 0.350256 (W 0.14515) | - | - | `*` one row has no measurement here | 7.56004 ± 0.0256439 (W 0.0210552) | - | - | `*` one row has no measurement here | 4.30769 ± 0.0129468 (W 0.0113543) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.601849 ± 0.00382864 (W 0.00239798) | 1.02117 ± 0.00605406 (W 0.00165103) | 🔵 faer-fork 1.70× faster than `lapack-aocl` |  | 0.220127 ± 0.00086345 (W 0.00170356) | 0.979635 ± 0.00534043 (W 0.00277353) | 🔵 faer-fork 4.45× faster than `lapack-aocl` |  | 0.166229 ± 0.00160716 (W 0.00129063) | 1.00651 ± 0.00371898 (W 0.00297734) | 🔵 faer-fork 6.05× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.623513 ± 0.000993867 (W 0.00191596) | - | - | `*` one row has no measurement here | 0.25136 ± 0.00112433 (W 0.00152335) | - | - | `*` one row has no measurement here | 0.200651 ± 0.00155665 (W 0.00195772) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.057329 ± 0.000191949 (W 0.000132465) | 0.120144 ± 0.000506443 (W 0.000139166) | 🔵 faer-fork 2.10× faster than `lapack-aocl` |  | 0.0581275 ± 0.000170429 (W 0.000152688) | 0.119256 ± 0.000498847 (W 0.00187751) | 🔵 faer-fork 2.05× faster than `lapack-aocl` |  | 0.0580125 ± 0.000309403 (W 0.000189356) | 0.11929 ± 0.000444239 (W 0.000639081) | 🔵 faer-fork 2.06× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.0576725 ± 0.000313805 (W 0.000122251) | - | - | `*` one row has no measurement here | 0.058876 ± 0.000349658 (W 0.000166506) | - | - | `*` one row has no measurement here | 0.0588845 ± 0.000272976 (W 0.000123685) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.209686 ± 0.000959535 (W 0.00146964) | 0.241554 ± 0.00273335 (W 0.00141253) | 🔵 faer-fork 1.15× faster than `lapack-aocl` |  | 0.215817 ± 0.000536202 (W 0.00120494) | 0.243144 ± 0.00188569 (W 0.00154712) | 🔵 faer-fork 1.13× faster than `lapack-aocl` |  | 0.215936 ± 0.00100172 (W 0.00148667) | 0.240673 ± 0.00170013 (W 0.00158031) | 🔵 faer-fork 1.11× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.209923 ± 0.00123469 (W 0.00146009) | - | - | `*` one row has no measurement here | 0.219072 ± 0.00128887 (W 0.00115704) | - | - | `*` one row has no measurement here | 0.217379 ± 0.00149302 (W 0.00135355) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.487082 ± 0.00212258 (W 0.0019712) | 0.598642 ± 0.00315708 (W 0.00222782) | 🔵 faer-fork 1.23× faster than `lapack-aocl` |  | 0.522037 ± 0.00129919 (W 0.00216772) | 0.598383 ± 0.00336648 (W 0.00178426) | 🔵 faer-fork 1.15× faster than `lapack-aocl` |  | 0.540407 ± 0.00294281 (W 0.00214764) | 0.597936 ± 0.00131849 (W 0.00237118) | 🔵 faer-fork 1.11× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.486462 ± 0.0019277 (W 0.00206272) | - | - | `*` one row has no measurement here | 0.523987 ± 0.00166859 (W 0.00155599) | - | - | `*` one row has no measurement here | 0.550156 ± 0.00197071 (W 0.00206466) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.897431 ± 0.00360065 (W 0.00144146) | 1.19565 ± 0.00390558 (W 0.00215189) | 🔵 faer-fork 1.33× faster than `lapack-aocl` |  | 0.938354 ± 0.00278484 (W 0.00404446) | 1.19039 ± 0.00428104 (W 0.0029757) | 🔵 faer-fork 1.27× faster than `lapack-aocl` |  | 0.975742 ± 0.00479307 (W 0.001911) | 1.21069 ± 0.00464447 (W 0.0035241) | 🔵 faer-fork 1.24× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.900994 ± 0.00236891 (W 0.0027091) | - | - | `*` one row has no measurement here | 0.940028 ± 0.00474994 (W 0.00311209) | - | - | `*` one row has no measurement here | 0.979456 ± 0.00250171 (W 0.00222437) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.30984 ± 0.026272 (W 0.00997889) | 6.88966 ± 0.0676503 (W 0.00968673) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  | 4.00013 ± 0.0177783 (W 0.00840586) | 7.69836 ± 0.0403239 (W 0.0266745) | 🔵 faer-fork 1.92× faster than `lapack-aocl` |  | 3.89794 ± 0.00876386 (W 0.00633558) | 10.3914 ± 0.0263275 (W 0.0598253) | 🔵 faer-fork 2.67× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 5.32616 ± 0.0190313 (W 0.00733563) | - | - | `*` one row has no measurement here | 3.99978 ± 0.0221938 (W 0.005326) | - | - | `*` one row has no measurement here | 3.88058 ± 0.0217614 (W 0.00472013) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 36.1223 ± 0.1462 (W 0.0487507) | 48.7622 ± 0.571692 (W 0.0577503) | 🔵 faer-fork 1.35× faster than `lapack-aocl` |  | 17.4594 ± 0.0306839 (W 0.0255773) | 34.9431 ± 0.145801 (W 0.0419169) | 🔵 faer-fork 2.00× faster than `lapack-aocl` |  | 15.4043 ± 0.0419975 (W 0.0183138) | 36.5509 ± 0.192795 (W 0.107218) | 🔵 faer-fork 2.37× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 36.0814 ± 0.160769 (W 0.0291798) | - | - | `*` one row has no measurement here | 17.5032 ± 0.048999 (W 0.0220771) | - | - | `*` one row has no measurement here | 15.398 ± 0.0226944 (W 0.0271448) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.927055 ± 0.00263043 (W 0.00247194) | 1.27282 ± 0.00205787 (W 0.00280381) | 🔵 faer-fork 1.37× faster than `lapack-aocl` |  | 0.784919 ± 0.00308658 (W 0.00244129) | 1.26277 ± 0.00550615 (W 0.00265814) | 🔵 faer-fork 1.61× faster than `lapack-aocl` |  | 0.762261 ± 0.00344617 (W 0.00188415) | 1.26837 ± 0.00562854 (W 0.00327795) | 🔵 faer-fork 1.66× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.928959 ± 0.00267038 (W 0.0018424) | - | - | `*` one row has no measurement here | 0.789386 ± 0.00307228 (W 0.00337019) | - | - | `*` one row has no measurement here | 0.763574 ± 0.00396811 (W 0.00261249) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 31.4711 ± 0.0462136 (W 0.0599855) | 37.5824 ± 0.214015 (W 0.0810333) | 🔵 faer-fork 1.19× faster than `lapack-aocl` |  | 16.1191 ± 0.0565155 (W 0.0228758) | 19.3535 ± 0.0381199 (W 0.0577155) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  | 13.6879 ± 0.0313628 (W 0.129874) | 20.4284 ± 0.0733243 (W 0.0983264) | 🔵 faer-fork 1.49× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 31.4693 ± 0.148868 (W 0.0714362) | - | - | `*` one row has no measurement here | 16.1926 ± 0.0518369 (W 0.0592517) | - | - | `*` one row has no measurement here | 13.6614 ± 0.044197 (W 0.0286583) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 37.3507 ± 0.0506039 (W 0.0288627) | 75.0503 ± 0.190879 (W 0.0708211) | 🔵 faer-fork 2.01× faster than `lapack-aocl` |  | 21.8465 ± 0.0422969 (W 0.0323489) | 73.5148 ± 0.517514 (W 0.434521) | 🔵 faer-fork 3.37× faster than `lapack-aocl` |  | 19.4623 ± 0.0565873 (W 0.0348886) | 72.7724 ± 0.877855 (W 1.49383) | 🔵 faer-fork 3.74× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 37.3012 ± 0.0622682 (W 0.0416508) | - | - | `*` one row has no measurement here | 21.9094 ± 0.0524616 (W 0.0327453) | - | - | `*` one row has no measurement here | 19.4205 ± 0.0546265 (W 0.0282793) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.00302 ± 0.0111795 (W 0.0034256) | 2.3892 ± 0.00962842 (W 0.0110351) | 🔵 faer-fork 2.38× faster than `lapack-aocl` |  | 0.852711 ± 0.00432495 (W 0.00392644) | 2.38469 ± 0.0126246 (W 0.00674548) | 🔵 faer-fork 2.80× faster than `lapack-aocl` |  | 0.832798 ± 0.00576919 (W 0.00497822) | 2.37547 ± 0.0114959 (W 0.00788804) | 🔵 faer-fork 2.85× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.00487 ± 0.00301236 (W 0.00337548) | - | - | `*` one row has no measurement here | 0.861387 ± 0.00660072 (W 0.00559268) | - | - | `*` one row has no measurement here | 0.841106 ± 0.00815611 (W 0.00276931) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.169435 ± 0.000895242 (W 0.0012979) | 0.168314 ± 0.00109953 (W 0.00134901) | · |  | 0.17144 ± 0.000596655 (W 0.000818177) | 0.167943 ± 0.00093665 (W 0.00128906) | · |  | 0.171374 ± 0.00158245 (W 0.000781142) | 0.167195 ± 0.000851716 (W 0.00161066) | · |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.170147 ± 0.00280014 (W 0.00138739) | - | - | `*` one row has no measurement here | 0.174736 ± 0.000668047 (W 0.00126734) | - | - | `*` one row has no measurement here | 0.172685 ± 0.000863996 (W 0.00164417) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.686921 ± 0.00373199 (W 0.00222573) | 0.628624 ± 0.0031494 (W 0.00184177) | 🔴 faer-fork 1.09× slower than `lapack-aocl` |  | 0.556095 ± 0.0030894 (W 0.00179414) | 0.634237 ± 0.00348771 (W 0.00278389) | 🔵 faer-fork 1.14× faster than `lapack-aocl` |  | 0.553241 ± 0.00291352 (W 0.00207861) | 0.630395 ± 0.00383984 (W 0.00332985) | 🔵 faer-fork 1.14× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.693549 ± 0.00361218 (W 0.0020114) | - | - | `*` one row has no measurement here | 0.56243 ± 0.00347844 (W 0.00183913) | - | - | `*` one row has no measurement here | 0.554451 ± 0.00234736 (W 0.00194334) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.57147 ± 0.00916022 (W 0.00303301) | 1.49862 ± 0.00446062 (W 0.0025882) | · |  | 1.14487 ± 0.00547067 (W 0.00201784) | 1.46848 ± 0.00988557 (W 0.00434725) | 🔵 faer-fork 1.28× faster than `lapack-aocl` |  | 1.14917 ± 0.00295753 (W 0.00261657) | 1.49195 ± 0.0078427 (W 0.00752973) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.57653 ± 0.00736721 (W 0.00299072) | - | - | `*` one row has no measurement here | 1.15042 ± 0.00220679 (W 0.00256883) | - | - | `*` one row has no measurement here | 1.15576 ± 0.00667717 (W 0.00254069) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.84515 ± 0.0126993 (W 0.00517087) | 2.95264 ± 0.0125989 (W 0.00655686) | · |  | 1.98233 ± 0.00889287 (W 0.00513474) | 2.54458 ± 0.00934329 (W 0.00776839) | 🔵 faer-fork 1.28× faster than `lapack-aocl` |  | 1.96659 ± 0.00606003 (W 0.00314406) | 2.53266 ± 0.00707246 (W 0.01382) | 🔵 faer-fork 1.29× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.85189 ± 0.016677 (W 0.00514119) | - | - | `*` one row has no measurement here | 1.98299 ± 0.00918638 (W 0.00404209) | - | - | `*` one row has no measurement here | 1.96806 ± 0.00631011 (W 0.0053788) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.4046 ± 0.0716464 (W 0.0160247) | 15.8184 ± 0.0434372 (W 0.0269468) | 🔵 faer-fork 1.10× faster than `lapack-aocl` |  | 7.98806 ± 0.0263624 (W 0.0142994) | 13.1875 ± 0.0518733 (W 0.0425086) | 🔵 faer-fork 1.65× faster than `lapack-aocl` |  | 7.27171 ± 0.0240837 (W 0.0105828) | 15.3246 ± 0.100317 (W 0.0715875) | 🔵 faer-fork 2.11× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 14.4332 ± 0.110141 (W 0.0137887) | - | - | `*` one row has no measurement here | 8.00707 ± 0.0259428 (W 0.0119671) | - | - | `*` one row has no measurement here | 7.29094 ± 0.0278218 (W 0.0152238) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 85.3994 ± 0.333114 (W 0.388419) | 104.885 ± 0.67897 (W 0.359813) | 🔵 faer-fork 1.23× faster than `lapack-aocl` |  | 35.7568 ± 0.0504023 (W 0.0414079) | 64.5619 ± 1.16618 (W 0.118669) | 🔵 faer-fork 1.81× faster than `lapack-aocl` |  | 29.4151 ± 0.0871692 (W 0.0214537) | 60.6269 ± 0.242112 (W 0.248866) | 🔵 faer-fork 2.06× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 85.6051 ± 0.377016 (W 0.138286) | - | - | `*` one row has no measurement here | 35.9471 ± 0.0768646 (W 0.0430998) | - | - | `*` one row has no measurement here | 29.5349 ± 0.0621582 (W 0.0604423) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.97954 ± 0.00858629 (W 0.00427129) | 2.7419 ± 0.0149819 (W 0.00665729) | 🔵 faer-fork 1.39× faster than `lapack-aocl` |  | 1.29387 ± 0.00416988 (W 0.00331579) | 2.52809 ± 0.00966215 (W 0.0049182) | 🔵 faer-fork 1.95× faster than `lapack-aocl` |  | 1.20257 ± 0.0225899 (W 0.00434153) | 2.55499 ± 0.010672 (W 0.00929216) | 🔵 faer-fork 2.12× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.99328 ± 0.00207073 (W 0.00317247) | - | - | `*` one row has no measurement here | 1.31169 ± 0.0066655 (W 0.00340384) | - | - | `*` one row has no measurement here | 1.22145 ± 0.00875299 (W 0.00356688) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 77.634 ± 0.0864357 (W 0.182527) | 100.558 ± 0.348189 (W 0.280429) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  | 31.3408 ± 0.10005 (W 0.0581445) | 45.5958 ± 0.129708 (W 0.0819419) | 🔵 faer-fork 1.45× faster than `lapack-aocl` |  | 25.0447 ± 0.0890602 (W 0.0817854) | 40.5901 ± 0.186872 (W 0.0873089) | 🔵 faer-fork 1.62× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 77.8518 ± 0.127915 (W 0.124092) | - | - | `*` one row has no measurement here | 31.5925 ± 0.0709722 (W 0.0758682) | - | - | `*` one row has no measurement here | 25.2257 ± 0.0894478 (W 0.0406375) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 82.9054 ± 0.452638 (W 0.41584) | 183.707 ± 0.645949 (W 0.387583) | 🔵 faer-fork 2.22× faster than `lapack-aocl` |  | 36.6482 ± 0.0766085 (W 0.136713) | 142.906 ± 1.23318 (W 0.617666) | 🔵 faer-fork 3.90× faster than `lapack-aocl` |  | 30.559 ± 0.157979 (W 0.0711297) | 134.85 ± 1.50394 (W 1.56322) | 🔵 faer-fork 4.41× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 83.231 ± 0.11138 (W 0.131479) | - | - | `*` one row has no measurement here | 36.9062 ± 0.0847921 (W 0.0618096) | - | - | `*` one row has no measurement here | 30.6896 ± 0.116273 (W 0.0972965) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.02515 ± 0.00904903 (W 0.00253421) | 4.48285 ± 0.0203878 (W 0.00899957) | 🔵 faer-fork 2.21× faster than `lapack-aocl` |  | 1.32271 ± 0.00770351 (W 0.00486591) | 4.92489 ± 0.0481565 (W 0.0419796) | 🔵 faer-fork 3.72× faster than `lapack-aocl` |  | 1.25116 ± 0.00679168 (W 0.00350887) | 4.83429 ± 0.114569 (W 0.0748953) | 🔵 faer-fork 3.86× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.03213 ± 0.00389776 (W 0.00287407) | - | - | `*` one row has no measurement here | 1.34008 ± 0.00681204 (W 0.00373732) | - | - | `*` one row has no measurement here | 1.27235 ± 0.0108028 (W 0.00303928) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.111256 ± 0.000570074 (W 0.000167141) | 0.106118 ± 0.000464562 (W 0.00120048) | · |  | 0.0762665 ± 0.000343558 (W 0.000314321) | 0.106427 ± 0.000315199 (W 0.000408426) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  | 0.0714045 ± 0.000339599 (W 0.000302679) | 0.106449 ± 0.000377008 (W 0.0007643) | 🔵 faer-fork 1.49× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.112256 ± 0.00128976 (W 0.000254358) | - | - | `*` one row has no measurement here | 0.076231 ± 0.00040242 (W 0.000276622) | - | - | `*` one row has no measurement here | 0.0720915 ± 0.00066784 (W 0.000235992) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.572092 ± 0.00352366 (W 0.00162166) | 0.405998 ± 0.00186319 (W 0.00172781) | 🔴 faer-fork 1.41× slower than `lapack-aocl` |  | 0.314919 ± 0.00151168 (W 0.00141108) | 0.40989 ± 0.00171799 (W 0.00177688) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  | 0.233955 ± 0.00138509 (W 0.0015347) | 0.409187 ± 0.000817753 (W 0.00185691) | 🔵 faer-fork 1.75× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.574268 ± 0.00245721 (W 0.00185604) | - | - | `*` one row has no measurement here | 0.324322 ± 0.000757254 (W 0.00145335) | - | - | `*` one row has no measurement here | 0.246356 ± 0.00145082 (W 0.00255821) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.33739 ± 0.00630614 (W 0.00261533) | 0.961045 ± 0.0045528 (W 0.00192989) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  | 0.770512 ± 0.00422288 (W 0.00249368) | 0.966198 ± 0.00338113 (W 0.00159374) | 🔵 faer-fork 1.25× faster than `lapack-aocl` |  | 0.498835 ± 0.00265798 (W 0.00233037) | 0.963653 ± 0.00197296 (W 0.00163199) | 🔵 faer-fork 1.93× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 1.36155 ± 0.00348777 (W 0.00449044) | - | - | `*` one row has no measurement here | 0.769289 ± 0.00233443 (W 0.00220732) | - | - | `*` one row has no measurement here | 0.500693 ± 0.00222869 (W 0.00179073) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.56453 ± 0.00951217 (W 0.00568543) | 1.80848 ± 0.0256352 (W 0.00786047) | 🔴 faer-fork 1.42× slower than `lapack-aocl` |  | 1.44351 ± 0.0078966 (W 0.00374826) | 1.48222 ± 0.00474121 (W 0.0048108) | · |  | 0.940035 ± 0.00420275 (W 0.00196457) | 1.49272 ± 0.00436755 (W 0.0114917) | 🔵 faer-fork 1.59× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 2.55312 ± 0.0140815 (W 0.00338001) | - | - | `*` one row has no measurement here | 1.44576 ± 0.00864032 (W 0.00239922) | - | - | `*` one row has no measurement here | 0.941064 ± 0.00316005 (W 0.0026011) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.6016 ± 0.028514 (W 0.0103505) | 8.53903 ± 0.0391672 (W 0.0171042) | 🔴 faer-fork 1.24× slower than `lapack-aocl` |  | 5.67292 ± 0.0349868 (W 0.0089714) | 6.03982 ± 0.0178727 (W 0.00896481) | 🔵 faer-fork 1.06× faster than `lapack-aocl` |  | 3.96381 ± 0.00650668 (W 0.00593978) | 5.64071 ± 0.0199496 (W 0.0171984) | 🔵 faer-fork 1.42× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 10.6293 ± 0.0638723 (W 0.0164823) | - | - | `*` one row has no measurement here | 5.63295 ± 0.0179392 (W 0.0108345) | - | - | `*` one row has no measurement here | 3.9485 ± 0.0294596 (W 0.0111118) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 50.9105 ± 0.387442 (W 0.392037) | 47.8678 ± 0.211468 (W 0.0782006) | 🔴 faer-fork 1.06× slower than `lapack-aocl` |  | 24.8074 ± 0.038411 (W 0.0234766) | 27.7338 ± 0.0759191 (W 0.0591311) | 🔵 faer-fork 1.12× faster than `lapack-aocl` |  | 16.4782 ± 0.0423679 (W 0.0196785) | 24.7168 ± 0.119198 (W 0.0575498) | 🔵 faer-fork 1.50× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 50.5877 ± 0.31288 (W 0.0736762) | - | - | `*` one row has no measurement here | 24.5878 ± 0.0370419 (W 0.0323355) | - | - | `*` one row has no measurement here | 16.4037 ± 0.0151167 (W 0.0178057) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0084205 ± 4.736e-05 (W 6.51226e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006568 ± 8.74871e-05 (W 0.000119932) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0059165 ± 6.35308e-05 (W 8.43741e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0085005 ± 3.07338e-05 (W 5.49344e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0065675 ± 0.000124582 (W 0.000122878) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.006046 ± 6.08002e-05 (W 0.000127033) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040548 ± 5.14694e-05 (W 0.000117333) | - | - | `*` one row has no measurement here | 0.0197115 ± 0.000128099 (W 0.000186298) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0151185 ± 0.000150853 (W 0.000253804) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.04059 ± 0.000171351 (W 6.37051e-05) | - | - | `*` one row has no measurement here | 0.0198925 ± 0.000114828 (W 0.000182072) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015324 ± 0.000149105 (W 0.000218487) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.124136 ± 0.000962042 (W 0.000204739) | - | - | `*` one row has no measurement here | 0.0441585 ± 0.000328884 (W 0.000249368) | - | - | `*` one row has no measurement here | 0.0302215 ± 0.000347088 (W 0.000380944) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.123433 ± 0.00061027 (W 0.00117977) | - | - | `*` one row has no measurement here | 0.044259 ± 0.000222693 (W 0.000415696) | - | - | `*` one row has no measurement here | 0.0304065 ± 0.000261047 (W 0.000334347) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.255885 ± 0.00130203 (W 0.00174059) | - | - | `*` one row has no measurement here | 0.0835755 ± 0.00063125 (W 0.00119664) | - | - | `*` one row has no measurement here | 0.058911 ± 0.000842478 (W 0.000677016) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.25525 ± 0.001335 (W 0.00181169) | - | - | `*` one row has no measurement here | 0.0833635 ± 0.000480523 (W 0.000532881) | - | - | `*` one row has no measurement here | 0.0582385 ± 0.000489977 (W 0.000400821) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.87107 ± 0.00789465 (W 0.0030385) | - | - | `*` one row has no measurement here | 0.521146 ± 0.0235627 (W 0.00168966) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.291039 ± 0.0131865 (W 0.00178121) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.87499 ± 0.010407 (W 0.00609545) | - | - | `*` one row has no measurement here | 0.522568 ± 0.023787 (W 0.00230092) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.29121 ± 0.0120654 (W 0.00181874) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 15.7904 ± 1.36677 (W 0.0339241) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.20531 ± 0.309522 (W 0.0126771) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.32197 ± 0.350896 (W 0.0147291) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 15.87 ± 1.31625 (W 0.0384237) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.19268 ± 0.309597 (W 0.0175699) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.33315 ± 0.304047 (W 0.010915) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.59498 ± 0.0409969 (W 0.00253627) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.20196 ± 0.00190757 (W 0.000953531) | - | - | `*` one row has no measurement here | 0.128756 ± 0.00231728 (W 0.00187931) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.598542 ± 0.0371677 (W 0.00363421) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.199044 ± 0.00219095 (W 0.00112192) | - | - | `*` one row has no measurement here | 0.128802 ± 0.0011109 (W 0.00149233) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 35.8588 ± 0.0790938 (W 0.0588554) | - | - | `*` one row has no measurement here | 11.1294 ± 0.0414439 (W 0.0191834) | - | - | `*` one row has no measurement here | 8.79325 ± 0.0342756 (W 0.0390147) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 35.854 ± 0.0489781 (W 0.0458855) | - | - | `*` one row has no measurement here | 11.1304 ± 0.013423 (W 0.0138548) | - | - | `*` one row has no measurement here | 8.81646 ± 0.0194736 (W 0.019743) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.012594 ± 7.31209e-05 (W 8.85162e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0128685 ± 0.000129246 (W 8.59448e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012884 ± 0.00013218 (W 5.01854e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.015203 ± 0.000165102 (W 0.000114062) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0155645 ± 0.000102457 (W 0.000165569) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0153735 ± 0.000179704 (W 0.000153597) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0541085 ± 0.000300064 (W 0.000118393) | - | - | `*` one row has no measurement here | 0.0612615 ± 0.000540631 (W 0.000784984) | - | - | `*` one row has no measurement here | 0.0620215 ± 0.000697756 (W 0.000578176) | - | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.0636965 ± 0.000382566 (W 0.000278792) | - | - | `*` one row has no measurement here | 0.0637385 ± 0.000764835 (W 0.00118369) | - | - | `*` one row has no measurement here | 0.063267 ± 0.000276555 (W 0.000242941) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.142736 ± 0.000490808 (W 0.00132704) | - | - | `*` one row has no measurement here | 0.139418 ± 0.000759421 (W 0.000825497) | - | - | `*` one row has no measurement here | 0.146611 ± 0.00110651 (W 0.00103337) | - | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.2114 ± 0.000438611 (W 0.00198466) | - | - | `*` one row has no measurement here | 0.194031 ± 0.00115392 (W 0.00277252) | - | - | `*` one row has no measurement here | 0.191101 ± 0.00133746 (W 0.0018508) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.29195 ± 0.00137123 (W 0.00142444) | - | - | `*` one row has no measurement here | 0.235141 ± 0.00162404 (W 0.00183533) | - | - | `*` one row has no measurement here | 0.23629 ± 0.00111955 (W 0.00170692) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.445187 ± 0.0410316 (W 0.00373338) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.372563 ± 0.0345116 (W 0.00203299) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.356776 ± 0.030776 (W 0.00350859) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.92338 ± 0.0580238 (W 0.00404548) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.02614 ± 0.0400021 (W 0.0077259) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.797549 ± 0.0138979 (W 0.00191662) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 2.69143 ± 0.302933 (W 0.00910873) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.75608 ± 0.220099 (W 0.00659468) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.58602 ± 0.182767 (W 0.00673507) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 13.4639 ± 0.0667167 (W 0.0186153) | - | - | `*` one row has no measurement here | 5.13857 ± 0.0357792 (W 0.0449123) | - | - | `*` one row has no measurement here | 3.48412 ± 0.179514 (W 0.00618448) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 17.9918 ± 0.0632363 (W 0.0490898) | - | - | `*` one row has no measurement here | 9.41423 ± 0.0349742 (W 0.0592429) | - | - | `*` one row has no measurement here | 7.93248 ± 0.362215 (W 0.0427069) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.945142 ± 0.00396102 (W 0.00169191) | - | - | `*` one row has no measurement here | 0.634866 ± 0.00205992 (W 0.00321719) | - | - | `*` one row has no measurement here | 0.553776 ± 0.00225398 (W 0.00357948) | - | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.994578 ± 0.00295573 (W 0.00280705) | - | - | `*` one row has no measurement here | 0.711743 ± 0.00436555 (W 0.00329588) | - | - | `*` one row has no measurement here | 0.650467 ± 0.00240594 (W 0.00233784) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 44.5839 ± 0.0854784 (W 0.0557249) | - | - | `*` one row has no measurement here | 18.4934 ± 0.0735066 (W 0.0715996) | - | - | `*` one row has no measurement here | 13.5745 ± 0.0989463 (W 0.0506583) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 46.2837 ± 0.265348 (W 0.15556) | - | - | `*` one row has no measurement here | 20.9893 ± 0.0620569 (W 0.104766) | - | - | `*` one row has no measurement here | 17.0879 ± 0.124628 (W 0.0916443) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 40.7536 ± 0.0423092 (W 0.0320214) | - | - | `*` one row has no measurement here | 11.4417 ± 0.0254176 (W 0.0284124) | - | - | `*` one row has no measurement here | 6.39234 ± 0.031421 (W 0.0303648) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 47.6518 ± 0.0882639 (W 0.0875179) | - | - | `*` one row has no measurement here | 16.772 ± 0.462061 (W 0.484453) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 11.8462 ± 0.122992 (W 0.0905774) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.871719 ± 0.00338198 (W 0.00169803) | - | - | `*` one row has no measurement here | 0.294466 ± 0.00193421 (W 0.00209575) | - | - | `*` one row has no measurement here | 0.200476 ± 0.00100066 (W 0.00163726) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 1.00835 ± 0.00528588 (W 0.00338484) | - | - | `*` one row has no measurement here | 0.494179 ± 0.00209268 (W 0.00213283) | - | - | `*` one row has no measurement here | 0.368341 ± 0.00286923 (W 0.00204513) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0167255 ± 0.000133548 (W 8.4859e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0181085 ± 0.00010496 (W 6.41851e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0178385 ± 0.000155624 (W 6.42877e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0206795 ± 0.00011 (W 0.000162261) | - | - | `*` one row has no measurement here | 0.0219315 ± 0.000134136 (W 0.000136198) | - | - | `*` one row has no measurement here | 0.021855 ± 0.000142183 (W 6.73795e-05) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.0961945 ± 0.000494635 (W 0.00117093) | - | - | `*` one row has no measurement here | 0.0984225 ± 0.000899409 (W 0.000638107) | - | - | `*` one row has no measurement here | 0.100316 ± 0.000849016 (W 0.000463409) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.108661 ± 0.000701659 (W 0.000751341) | - | - | `*` one row has no measurement here | 0.109513 ± 0.00420143 (W 0.000656912) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.114566 ± 0.00137096 (W 0.000931722) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.284804 ± 0.00116276 (W 0.00152383) | - | - | `*` one row has no measurement here | 0.230256 ± 0.00162266 (W 0.00134679) | - | - | `*` one row has no measurement here | 0.231246 ± 0.00199642 (W 0.00150454) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.352565 ± 0.00240503 (W 0.00230071) | - | - | `*` one row has no measurement here | 0.30709 ± 0.00214365 (W 0.00195767) | - | - | `*` one row has no measurement here | 0.31037 ± 0.00267095 (W 0.00293777) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.845336 ± 0.0105289 (W 0.00521635) | - | - | `*` one row has no measurement here | 0.608341 ± 0.00398974 (W 0.00481544) | - | - | `*` one row has no measurement here | 0.584686 ± 0.00644339 (W 0.00482437) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.939405 ± 0.00891525 (W 0.00463171) | - | - | `*` one row has no measurement here | 0.730271 ± 0.00388957 (W 0.00423743) | - | - | `*` one row has no measurement here | 0.72224 ± 0.0185866 (W 0.00559912) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 6.08526 ± 0.0227954 (W 0.0158454) | - | - | `*` one row has no measurement here | 3.3737 ± 0.0118561 (W 0.0118445) | - | - | `*` one row has no measurement here | 3.01337 ± 0.0184054 (W 0.0101545) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 6.62219 ± 0.0210617 (W 0.0114195) | - | - | `*` one row has no measurement here | 4.09637 ± 0.0139734 (W 0.0128321) | - | - | `*` one row has no measurement here | 3.7738 ± 0.212414 (W 0.00886881) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 41.0168 ± 0.145654 (W 0.0694166) | - | - | `*` one row has no measurement here | 16.8391 ± 0.0621887 (W 0.0556603) | - | - | `*` one row has no measurement here | 12.9141 ± 0.954983 (W 0.0218808) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 44.3282 ± 0.284997 (W 0.185085) | - | - | `*` one row has no measurement here | 20.8487 ± 0.0966162 (W 0.0570882) | - | - | `*` one row has no measurement here | 17.2462 ± 1.25877 (W 0.0252344) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.94704 ± 0.00895166 (W 0.00274513) | - | - | `*` one row has no measurement here | 0.883694 ± 0.00611191 (W 0.00386549) | - | - | `*` one row has no measurement here | 0.753716 ± 0.00944282 (W 0.00482097) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.82012 ± 0.00834469 (W 0.00305598) | - | - | `*` one row has no measurement here | 0.971136 ± 0.00554462 (W 0.00275741) | - | - | `*` one row has no measurement here | 0.855647 ± 0.00758846 (W 0.00312474) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 153.249 ± 0.798326 (W 0.551805) | - | - | `*` one row has no measurement here | 50.1287 ± 0.0592484 (W 0.269924) | - | - | `*` one row has no measurement here | 26.2062 ± 0.117683 (W 0.121368) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 148.887 ± 0.516968 (W 1.04645) | - | - | `*` one row has no measurement here | 52.123 ± 0.286065 (W 0.245317) | - | - | `*` one row has no measurement here | 29.1342 ± 0.0874712 (W 0.133678) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 149.824 ± 0.834101 (W 0.963647) | - | - | `*` one row has no measurement here | 46.6823 ± 0.133414 (W 0.107829) | - | - | `*` one row has no measurement here | 22.9018 ± 0.207908 (W 0.054369) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 237.506 ± 0.762214 (W 0.699047) | - | - | `*` one row has no measurement here | 84.4707 ± 0.433876 (W 0.851796) | - | - | `*` one row has no measurement here | 55.8399 ± 0.312427 (W 0.223563) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.66097 ± 0.00825266 (W 0.0035623) | - | - | `*` one row has no measurement here | 0.726915 ± 0.00497515 (W 0.00301597) | - | - | `*` one row has no measurement here | 0.593692 ± 0.00532077 (W 0.00323035) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 2.60866 ± 0.0466806 (W 0.00928955) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.39498 ± 0.00418725 (W 0.00500142) | - | - | `*` one row has no measurement here | 1.24445 ± 0.0042292 (W 0.0108521) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.006377 ± 0.000211178 (W 3.60671e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0063265 ± 0.000192192 (W 3.83125e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.006207 ± 0.000193778 (W 4.79129e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0053205 ± 4.44691e-05 (W 5.89575e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005365 ± 4.19524e-05 (W 5.00744e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00532 ± 2.15035e-05 (W 6.8384e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.033574 ± 0.00021623 (W 0.000142799) | - | - | `*` one row has no measurement here | 0.031188 ± 0.00130486 (W 0.00012134) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.031635 ± 0.000500767 (W 0.000144394) | - | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.0312995 ± 8.61503e-05 (W 0.000153166) | - | - | `*` one row has no measurement here | 0.0300905 ± 0.000156647 (W 0.000176953) | - | - | `*` one row has no measurement here | 0.0301265 ± 0.000219369 (W 0.000159553) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.089725 ± 0.000615413 (W 0.0012154) | - | - | `*` one row has no measurement here | 0.083378 ± 0.000688482 (W 0.000283486) | - | - | `*` one row has no measurement here | 0.085024 ± 0.000467911 (W 0.000351508) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.086605 ± 0.000396902 (W 0.000788806) | - | - | `*` one row has no measurement here | 0.082723 ± 0.000295539 (W 0.000255672) | - | - | `*` one row has no measurement here | 0.0826635 ± 0.000274306 (W 0.000269453) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.183769 ± 0.000961431 (W 0.00166608) | - | - | `*` one row has no measurement here | 0.139319 ± 0.00365236 (W 0.00147017) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.140099 ± 0.0014246 (W 0.00131537) | - | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.189918 ± 0.000834467 (W 0.00151255) | - | - | `*` one row has no measurement here | 0.158083 ± 0.00198678 (W 0.00207652) | - | - | `*` one row has no measurement here | 0.156929 ± 0.00101219 (W 0.00107657) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 1.14676 ± 0.00515913 (W 0.00163034) | - | - | `*` one row has no measurement here | 0.531163 ± 0.0032801 (W 0.00226682) | - | - | `*` one row has no measurement here | 0.457961 ± 0.00584845 (W 0.0030606) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 1.16581 ± 0.00644896 (W 0.00293105) | - | - | `*` one row has no measurement here | 0.615034 ± 0.00537203 (W 0.00282317) | - | - | `*` one row has no measurement here | 0.553381 ± 0.0615319 (W 0.00244466) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 7.55783 ± 0.0238432 (W 0.0134038) | - | - | `*` one row has no measurement here | 2.38041 ± 0.0060242 (W 0.00333155) | - | - | `*` one row has no measurement here | 1.64699 ± 0.0283582 (W 0.00307625) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 7.69611 ± 0.0274831 (W 0.012231) | - | - | `*` one row has no measurement here | 2.79578 ± 0.00993873 (W 0.00663339) | - | - | `*` one row has no measurement here | 2.12812 ± 0.169274 (W 0.0105139) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001182 ± 1.64317e-05 (W 6.05249e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0014225 ± 2.51449e-05 (W 3.62369e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0014125 ± 1.66223e-05 (W 3.30457e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0028855 ± 1.81925e-05 (W 4.09585e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0034365 ± 4.3592e-05 (W 3.7582e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0034065 ± 3.3451e-05 (W 4.30157e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.005285 ± 1.94079e-05 (W 3.97043e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0060815 ± 3.80039e-05 (W 5.5111e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006111 ± 3.32606e-05 (W 4.44472e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.007975 ± 4.72342e-05 (W 5.85952e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0091165 ± 5.25649e-05 (W 6.56577e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009042 ± 4.36654e-05 (W 5.01929e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.024396 ± 0.00257997 (W 8.2952e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0217705 ± 8.42577e-05 (W 7.91527e-05) | - | - | `*` one row has no measurement here | 0.0211135 ± 9.12381e-05 (W 0.000121632) | - | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.08917 ± 0.000288703 (W 0.00109229) | - | - | `*` one row has no measurement here | 0.0562535 ± 0.000510318 (W 0.000417008) | - | - | `*` one row has no measurement here | 0.050416 ± 0.0113775 (W 0.000288287) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.012744 ± 9.9484e-05 (W 6.96295e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01341 ± 7.78939e-05 (W 7.54881e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01341 ± 9.06458e-05 (W 5.67995e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.016426 ± 7.27095e-05 (W 7.96088e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017328 ± 0.000115129 (W 6.83588e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017332 ± 0.000108831 (W 0.00010544) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0520715 ± 0.00021456 (W 0.000108067) | - | - | `*` one row has no measurement here | 0.055899 ± 0.000475468 (W 0.000441094) | - | - | `*` one row has no measurement here | 0.0574565 ± 0.000541809 (W 0.000482862) | - | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.066271 ± 0.000692114 (W 0.000873165) | - | - | `*` one row has no measurement here | 0.0667045 ± 0.00142219 (W 0.000977591) | - | - | `*` one row has no measurement here | 0.067427 ± 0.000282568 (W 0.000335382) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.137884 ± 0.000790166 (W 0.00114073) | - | - | `*` one row has no measurement here | 0.113659 ± 0.000635105 (W 0.000446831) | - | - | `*` one row has no measurement here | 0.120844 ± 0.000527214 (W 0.0006739) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.215294 ± 0.00172871 (W 0.00317617) | - | - | `*` one row has no measurement here | 0.195155 ± 0.00120218 (W 0.00259356) | - | - | `*` one row has no measurement here | 0.194725 ± 0.00203201 (W 0.00252116) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.283602 ± 0.00117827 (W 0.00127564) | - | - | `*` one row has no measurement here | 0.196182 ± 0.000965935 (W 0.00170895) | - | - | `*` one row has no measurement here | 0.203809 ± 0.00169528 (W 0.00164855) | - | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.455829 ± 0.00194887 (W 0.00233387) | - | - | `*` one row has no measurement here | 0.375353 ± 0.00402571 (W 0.00582541) | - | - | `*` one row has no measurement here | 0.36492 ± 0.0277097 (W 0.00300106) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 1.89443 ± 0.00878567 (W 0.00436102) | - | - | `*` one row has no measurement here | 0.984114 ± 0.00655067 (W 0.00341176) | - | - | `*` one row has no measurement here | 0.792536 ± 0.0255369 (W 0.0028599) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 2.11558 ± 0.00915092 (W 0.00410597) | - | - | `*` one row has no measurement here | 1.74219 ± 0.0102105 (W 0.0094301) | - | - | `*` one row has no measurement here | 1.59422 ± 0.191881 (W 0.00553119) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 13.3589 ± 0.052341 (W 0.0248136) | - | - | `*` one row has no measurement here | 5.13232 ± 0.0255264 (W 0.0264468) | - | - | `*` one row has no measurement here | 3.39026 ± 0.186676 (W 0.0103154) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 14.8471 ± 0.0801149 (W 0.0403441) | - | - | `*` one row has no measurement here | 9.46354 ± 0.0401941 (W 0.0407442) | - | - | `*` one row has no measurement here | 7.90328 ± 0.36259 (W 0.0186311) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.041609 ± 0.000335642 (W 0.000221285) | - | - | `*` one row has no measurement here | 0.042504 ± 0.000243281 (W 0.000384381) | - | - | `*` one row has no measurement here | 0.0443685 ± 0.000228363 (W 0.000794543) | - | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.145665 ± 0.000510832 (W 0.00127739) | - | - | `*` one row has no measurement here | 0.126084 ± 0.000427304 (W 0.00108715) | - | - | `*` one row has no measurement here | 0.121228 ± 0.00032887 (W 0.000539719) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.346721 ± 0.00230277 (W 0.00181532) | - | - | `*` one row has no measurement here | 0.266803 ± 0.00103607 (W 0.0016252) | - | - | `*` one row has no measurement here | 0.243678 ± 0.000918436 (W 0.00168965) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.679997 ± 0.00314765 (W 0.00191669) | - | - | `*` one row has no measurement here | 0.444178 ± 0.00152357 (W 0.00210958) | - | - | `*` one row has no measurement here | 0.386831 ± 0.00341481 (W 0.00169472) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 4.5633 ± 0.0173332 (W 0.00720106) | - | - | `*` one row has no measurement here | 1.64368 ± 0.00739838 (W 0.0030525) | - | - | `*` one row has no measurement here | 1.31489 ± 0.113115 (W 0.00444115) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 29.5594 ± 0.114969 (W 0.0397878) | - | - | `*` one row has no measurement here | 9.39532 ± 0.027629 (W 0.0219618) | - | - | `*` one row has no measurement here | 5.10619 ± 0.249716 (W 0.0104837) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.31624 ± 0.00412871 (W 0.00387443) | - | - | `*` one row has no measurement here | 1.24124 ± 0.00453587 (W 0.00344071) | - | - | `*` one row has no measurement here | 1.12176 ± 0.00296373 (W 0.00419953) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 97.2374 ± 0.0820449 (W 0.226535) | - | - | `*` one row has no measurement here | 36.2844 ± 0.586289 (W 0.204274) | - | - | `*` one row has no measurement here | 26.6338 ± 0.0976021 (W 0.0679476) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 96.9367 ± 0.23625 (W 0.160749) | - | - | `*` one row has no measurement here | 27.7402 ± 0.216102 (W 0.0389123) | - | - | `*` one row has no measurement here | 16.2044 ± 0.150291 (W 0.220415) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 2.59019 ± 0.00943414 (W 0.0076643) | - | - | `*` one row has no measurement here | 0.983823 ± 0.00378698 (W 0.00499059) | - | - | `*` one row has no measurement here | 0.721949 ± 0.00192864 (W 0.00343011) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.074208 ± 0.000386228 (W 0.000357593) | - | - | `*` one row has no measurement here | 0.070305 ± 0.000500612 (W 0.000753474) | - | - | `*` one row has no measurement here | 0.0733165 ± 0.000592373 (W 0.000869581) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.068697 ± 0.000228443 (W 0.000526294) | - | - | `*` one row has no measurement here | 0.0634235 ± 0.000436295 (W 0.000355065) | - | - | `*` one row has no measurement here | 0.0631325 ± 0.000493935 (W 0.000293662) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.292299 ± 0.00119311 (W 0.00159914) | - | - | `*` one row has no measurement here | 0.188991 ± 0.000689535 (W 0.00147585) | - | - | `*` one row has no measurement here | 0.178502 ± 0.00240564 (W 0.00157679) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.333426 ± 0.00157488 (W 0.0030414) | - | - | `*` one row has no measurement here | 0.224305 ± 0.00142565 (W 0.00229981) | - | - | `*` one row has no measurement here | 0.20949 ± 0.00195147 (W 0.00210218) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.713885 ± 0.00320118 (W 0.00168873) | - | - | `*` one row has no measurement here | 0.414285 ± 0.00120569 (W 0.00235455) | - | - | `*` one row has no measurement here | 0.3509 ± 0.00220112 (W 0.0021898) | - | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.846018 ± 0.00401981 (W 0.00304679) | - | - | `*` one row has no measurement here | 0.516999 ± 0.00135322 (W 0.00296407) | - | - | `*` one row has no measurement here | 0.475219 ± 0.0017883 (W 0.00503035) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.4725 ± 0.00648209 (W 0.00397128) | - | - | `*` one row has no measurement here | 0.732371 ± 0.00289003 (W 0.00186167) | - | - | `*` one row has no measurement here | 0.571008 ± 0.00802602 (W 0.00206709) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 1.70923 ± 0.00398755 (W 0.00473255) | - | - | `*` one row has no measurement here | 0.935037 ± 0.00447328 (W 0.00406764) | - | - | `*` one row has no measurement here | 0.812264 ± 0.0581344 (W 0.00375685) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 10.0923 ± 0.0225069 (W 0.0173657) | - | - | `*` one row has no measurement here | 3.12444 ± 0.0105212 (W 0.00335725) | - | - | `*` one row has no measurement here | 2.11077 ± 0.0861207 (W 0.00595278) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 10.968 ± 0.0335181 (W 0.0187012) | - | - | `*` one row has no measurement here | 4.21602 ± 0.0224847 (W 0.00973626) | - | - | `*` one row has no measurement here | 3.29568 ± 0.2663 (W 0.0108481) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 69.5942 ± 0.16667 (W 0.242835) | - | - | `*` one row has no measurement here | 19.9034 ± 0.114975 (W 0.0193611) | - | - | `*` one row has no measurement here | 10.6862 ± 0.71128 (W 0.0152027) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 73.8672 ± 0.222215 (W 0.0762293) | - | - | `*` one row has no measurement here | 25.36 ± 0.127076 (W 0.0452709) | - | - | `*` one row has no measurement here | 16.507 ± 0.795887 (W 0.0385074) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.54391 ± 0.0126149 (W 0.00530565) | - | - | `*` one row has no measurement here | 1.80527 ± 0.00578411 (W 0.00395608) | - | - | `*` one row has no measurement here | 1.44981 ± 0.00350523 (W 0.00450871) | - | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 5.11712 ± 0.00796146 (W 0.00881108) | - | - | `*` one row has no measurement here | 2.59351 ± 0.00554595 (W 0.00640291) | - | - | `*` one row has no measurement here | 2.25664 ± 0.0332337 (W 0.0110364) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 238.133 ± 0.345835 (W 0.493013) | - | - | `*` one row has no measurement here | 77.0058 ± 0.268418 (W 0.388748) | - | - | `*` one row has no measurement here | 48.2923 ± 0.204897 (W 0.14114) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 249.025 ± 0.436167 (W 1.03182) | - | - | `*` one row has no measurement here | 91.0022 ± 0.22126 (W 0.214966) | - | - | `*` one row has no measurement here | 67.9029 ± 0.508059 (W 0.23021) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 102.978 ± 0.362252 (W 0.300635) | - | - | `*` one row has no measurement here | 29.5588 ± 0.156387 (W 0.0415853) | - | - | `*` one row has no measurement here | 17.1787 ± 0.0790799 (W 0.0627119) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 106.037 ± 0.457053 (W 0.388319) | - | - | `*` one row has no measurement here | 31.9231 ± 0.109023 (W 0.060587) | - | - | `*` one row has no measurement here | 19.3403 ± 0.117356 (W 0.107203) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 2.73494 ± 0.010262 (W 0.00610589) | - | - | `*` one row has no measurement here | 1.0476 ± 0.0118646 (W 0.00472852) | - | - | `*` one row has no measurement here | 0.761051 ± 0.00179381 (W 0.00337) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 2.50902 ± 0.0113479 (W 0.00456218) | - | - | `*` one row has no measurement here | 0.882691 ± 0.00315915 (W 0.00169888) | - | - | `*` one row has no measurement here | 0.618904 ± 0.00447088 (W 0.00355196) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0737775 ± 0.000495708 (W 0.000578935) | - | - | `*` one row has no measurement here | 0.0753675 ± 0.000426961 (W 9.51723e-05) | - | - | `*` one row has no measurement here | 0.0754705 ± 0.000324985 (W 0.000135624) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.074426 ± 0.000271946 (W 0.00016686) | - | - | `*` one row has no measurement here | 0.0758815 ± 0.000386266 (W 0.000220914) | - | - | `*` one row has no measurement here | 0.075826 ± 0.00042004 (W 0.00019778) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.315713 ± 0.00106404 (W 0.00153874) | - | - | `*` one row has no measurement here | 0.320258 ± 0.00186445 (W 0.00135204) | - | - | `*` one row has no measurement here | 0.328227 ± 0.000699784 (W 0.00137074) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.316117 ± 0.00100901 (W 0.00238866) | - | - | `*` one row has no measurement here | 0.320439 ± 0.00187578 (W 0.00121772) | - | - | `*` one row has no measurement here | 0.329026 ± 0.00263 (W 0.0013797) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.815474 ± 0.00434763 (W 0.00188099) | - | - | `*` one row has no measurement here | 0.721952 ± 0.00362619 (W 0.0026219) | - | - | `*` one row has no measurement here | 0.742657 ± 0.00466349 (W 0.00252157) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.814422 ± 0.00427815 (W 0.00262655) | - | - | `*` one row has no measurement here | 0.723037 ± 0.00379672 (W 0.00183292) | - | - | `*` one row has no measurement here | 0.741737 ± 0.00338142 (W 0.00242878) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.69884 ± 0.00618835 (W 0.00351712) | - | - | `*` one row has no measurement here | 1.28653 ± 0.00702944 (W 0.0049758) | - | - | `*` one row has no measurement here | 1.28307 ± 0.00444406 (W 0.00311783) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.70261 ± 0.00559883 (W 0.00465061) | - | - | `*` one row has no measurement here | 1.29079 ± 0.00831817 (W 0.00519927) | - | - | `*` one row has no measurement here | 1.28836 ± 0.00475176 (W 0.0040429) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 12.0494 ± 0.0781872 (W 0.0219047) | - | - | `*` one row has no measurement here | 6.58714 ± 0.0278125 (W 0.0125392) | - | - | `*` one row has no measurement here | 5.9432 ± 0.0558006 (W 0.00658074) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 12.0629 ± 0.047186 (W 0.0173199) | - | - | `*` one row has no measurement here | 6.58267 ± 0.0241894 (W 0.0116012) | - | - | `*` one row has no measurement here | 5.95978 ± 0.0485251 (W 0.0133432) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 86.6932 ± 0.495204 (W 0.0758603) | - | - | `*` one row has no measurement here | 35.2241 ± 0.114629 (W 0.0311027) | - | - | `*` one row has no measurement here | 27.1752 ± 1.94244 (W 0.0371194) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 86.7311 ± 0.527045 (W 0.0749952) | - | - | `*` one row has no measurement here | 35.3726 ± 0.0296308 (W 0.0560836) | - | - | `*` one row has no measurement here | 27.1941 ± 1.90466 (W 0.0369049) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.51037 ± 0.0102855 (W 0.00445774) | - | - | `*` one row has no measurement here | 1.65788 ± 0.0150574 (W 0.00362594) | - | - | `*` one row has no measurement here | 1.55211 ± 0.0124392 (W 0.005192) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 2.51335 ± 0.00709307 (W 0.00391852) | - | - | `*` one row has no measurement here | 1.65024 ± 0.0240773 (W 0.00328711) | - | - | `*` one row has no measurement here | 1.56078 ± 0.0314618 (W 0.00545328) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 113.058 ± 0.72302 (W 0.246559) | - | - | `*` one row has no measurement here | 52.368 ± 0.135376 (W 0.0445644) | - | - | `*` one row has no measurement here | 43.26 ± 0.669006 (W 0.0652478) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 113.492 ± 1.1856 (W 0.410439) | - | - | `*` one row has no measurement here | 52.4811 ± 0.123119 (W 0.102044) | - | - | `*` one row has no measurement here | 43.293 ± 1.05155 (W 0.0567833) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 101.083 ± 0.228059 (W 0.277495) | - | - | `*` one row has no measurement here | 40.4589 ± 0.0766927 (W 0.0574982) | - | - | `*` one row has no measurement here | 31.442 ± 0.0987813 (W 0.0565223) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 101.054 ± 0.103768 (W 0.195847) | - | - | `*` one row has no measurement here | 40.4288 ± 0.102184 (W 0.0789185) | - | - | `*` one row has no measurement here | 31.4789 ± 0.106098 (W 0.093316) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.37439 ± 0.00961923 (W 0.00365149) | - | - | `*` one row has no measurement here | 1.55798 ± 0.00487496 (W 0.00438914) | - | - | `*` one row has no measurement here | 1.45933 ± 0.00543462 (W 0.00480735) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 2.37548 ± 0.00588195 (W 0.00470124) | - | - | `*` one row has no measurement here | 1.55326 ± 0.0045794 (W 0.00337304) | - | - | `*` one row has no measurement here | 1.46197 ± 0.00497921 (W 0.00548815) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.220232 ± 0.00191285 (W 0.00136737) | - | - | `*` one row has no measurement here | 0.215618 ± 0.00695157 (W 0.00160825) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.216186 ± 0.00332413 (W 0.00117698) | - | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.221643 ± 0.00129953 (W 0.0015184) | - | - | `*` one row has no measurement here | 0.21883 ± 0.00695178 (W 0.001448) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.216473 ± 0.000441598 (W 0.00139839) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 1.01687 ± 0.00346956 (W 0.00136827) | - | - | `*` one row has no measurement here | 0.742516 ± 0.00163023 (W 0.00189121) | - | - | `*` one row has no measurement here | 0.730452 ± 0.0121701 (W 0.00360946) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 1.0238 ± 0.0044314 (W 0.000929024) | - | - | `*` one row has no measurement here | 0.746155 ± 0.00202486 (W 0.00184538) | - | - | `*` one row has no measurement here | 0.735411 ± 0.00435918 (W 0.00246111) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.47069 ± 0.00514502 (W 0.0028) | - | - | `*` one row has no measurement here | 1.55803 ± 0.00972666 (W 0.00523225) | - | - | `*` one row has no measurement here | 1.49508 ± 0.00673011 (W 0.005135) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 2.47484 ± 0.00969031 (W 0.00407318) | - | - | `*` one row has no measurement here | 1.56428 ± 0.00764526 (W 0.00307307) | - | - | `*` one row has no measurement here | 1.50688 ± 0.0026258 (W 0.0057587) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 4.87339 ± 0.0231794 (W 0.00500012) | - | - | `*` one row has no measurement here | 2.74247 ± 0.0236176 (W 0.0054444) | - | - | `*` one row has no measurement here | 2.54951 ± 0.0363875 (W 0.00768348) | - | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 4.87665 ± 0.0193781 (W 0.00771057) | - | - | `*` one row has no measurement here | 2.76691 ± 0.0157784 (W 0.00354371) | - | - | `*` one row has no measurement here | 2.56347 ± 0.0281173 (W 0.00508268) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 30.0491 ± 0.128622 (W 0.025226) | - | - | `*` one row has no measurement here | 13.1071 ± 0.046993 (W 0.0294458) | - | - | `*` one row has no measurement here | 10.935 ± 0.137058 (W 0.0154237) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 30.0518 ± 0.140924 (W 0.0380873) | - | - | `*` one row has no measurement here | 13.183 ± 0.0365728 (W 0.0235699) | - | - | `*` one row has no measurement here | 10.9704 ± 0.154306 (W 0.0210192) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 197.707 ± 0.666171 (W 0.451421) | - | - | `*` one row has no measurement here | 70.1466 ± 0.170829 (W 0.0887501) | - | - | `*` one row has no measurement here | 50.2731 ± 2.21556 (W 0.0729848) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 198.093 ± 0.702 (W 0.315219) | - | - | `*` one row has no measurement here | 70.434 ± 0.0835169 (W 0.0912332) | - | - | `*` one row has no measurement here | 50.491 ± 2.36128 (W 0.0749172) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.43098 ± 0.0142207 (W 0.00630054) | - | - | `*` one row has no measurement here | 2.6668 ± 0.0111225 (W 0.0050208) | - | - | `*` one row has no measurement here | 2.28837 ± 0.0247824 (W 0.00599526) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 5.45487 ± 0.0148308 (W 0.0121924) | - | - | `*` one row has no measurement here | 2.69258 ± 0.0101805 (W 0.00415831) | - | - | `*` one row has no measurement here | 2.31233 ± 0.0131844 (W 0.00371269) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 272.986 ± 0.526349 (W 0.420088) | - | - | `*` one row has no measurement here | 98.8251 ± 0.124362 (W 0.0902469) | - | - | `*` one row has no measurement here | 73.8407 ± 0.0328849 (W 0.0658483) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 273.566 ± 0.687115 (W 5.56647) | - | - | `*` one row has no measurement here | 99.59 ± 0.147525 (W 0.100016) | - | - | `*` one row has no measurement here | 74.5201 ± 0.213435 (W 0.0722016) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 261.348 ± 0.914404 (W 0.614193) | - | - | `*` one row has no measurement here | 87.3638 ± 0.114941 (W 0.0619456) | - | - | `*` one row has no measurement here | 62.048 ± 0.194986 (W 0.0908198) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 261.966 ± 0.845379 (W 6.50865) | - | - | `*` one row has no measurement here | 88.0359 ± 0.0919954 (W 0.1127) | - | - | `*` one row has no measurement here | 62.636 ± 0.187154 (W 0.0529372) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 5.36451 ± 0.0176365 (W 0.0109735) | - | - | `*` one row has no measurement here | 2.61388 ± 0.0100919 (W 0.00529071) | - | - | `*` one row has no measurement here | 2.22254 ± 0.0168767 (W 0.00409894) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 5.38122 ± 0.0219104 (W 0.00566911) | - | - | `*` one row has no measurement here | 2.62722 ± 0.0293292 (W 0.0061891) | - | - | `*` one row has no measurement here | 2.24321 ± 0.0082928 (W 0.00380266) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.140196 ± 0.00055833 (W 0.00118486) | - | - | `*` one row has no measurement here | 0.102248 ± 0.000531369 (W 0.000279436) | - | - | `*` one row has no measurement here | 0.097626 ± 0.000260954 (W 0.000336866) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.141199 ± 0.000511299 (W 0.00127138) | - | - | `*` one row has no measurement here | 0.103375 ± 0.00115782 (W 0.00023505) | - | - | `*` one row has no measurement here | 0.0984145 ± 0.000586621 (W 0.000379625) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.735237 ± 0.00281448 (W 0.00264585) | - | - | `*` one row has no measurement here | 0.431558 ± 0.000758419 (W 0.00200378) | - | - | `*` one row has no measurement here | 0.316607 ± 0.00557666 (W 0.00660639) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.738742 ± 0.00326285 (W 0.00222157) | - | - | `*` one row has no measurement here | 0.433606 ± 0.00104047 (W 0.00170136) | - | - | `*` one row has no measurement here | 0.318038 ± 0.0053019 (W 0.00686773) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.78975 ± 0.0063165 (W 0.00454844) | - | - | `*` one row has no measurement here | 0.921289 ± 0.00473989 (W 0.00240243) | - | - | `*` one row has no measurement here | 0.683086 ± 0.0143847 (W 0.00501415) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1 [api-inclusive]` | 1.79845 ± 0.0071229 (W 0.00354188) | - | - | `*` one row has no measurement here | 0.927949 ± 0.00424415 (W 0.00241938) | - | - | `*` one row has no measurement here | 0.687223 ± 0.012196 (W 0.00230878) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.55881 ± 0.00865394 (W 0.00389578) | - | - | `*` one row has no measurement here | 1.94272 ± 0.00591466 (W 0.0034038) | - | - | `*` one row has no measurement here | 1.31959 ± 0.014677 (W 0.00332418) | - | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 3.5539 ± 0.0108204 (W 0.00501351) | - | - | `*` one row has no measurement here | 1.95099 ± 0.00474462 (W 0.00374845) | - | - | `*` one row has no measurement here | 1.32303 ± 0.0125713 (W 0.00299577) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 18.0577 ± 0.0724936 (W 0.0185763) | - | - | `*` one row has no measurement here | 7.91465 ± 0.0256136 (W 0.00993819) | - | - | `*` one row has no measurement here | 5.43103 ± 0.0776447 (W 0.00990445) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 18.0869 ± 0.040747 (W 0.0192148) | - | - | `*` one row has no measurement here | 7.93397 ± 0.0286908 (W 0.0130759) | - | - | `*` one row has no measurement here | 5.4222 ± 0.0835762 (W 0.00809532) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 106.818 ± 0.356599 (W 0.262572) | - | - | `*` one row has no measurement here | 39.9141 ± 0.0766891 (W 0.033049) | - | - | `*` one row has no measurement here | 25.1939 ± 0.410099 (W 0.0495712) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 106.866 ± 0.259359 (W 0.16936) | - | - | `*` one row has no measurement here | 39.9929 ± 0.0891689 (W 0.0373177) | - | - | `*` one row has no measurement here | 25.332 ± 0.325674 (W 0.0364731) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028638 ± 0.000102342 (W 0.000126391) | - | - | `*` one row has no measurement here | 0.014907 ± 0.000131258 (W 0.000323386) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011386 ± 0.000911058 (W 0.000159972) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0283525 ± 6.32065e-05 (W 6.81864e-05) | - | - | `*` one row has no measurement here | 0.014597 ± 0.000149667 (W 0.000150885) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010579 ± 9.62511e-05 (W 0.000211229) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.160107 ± 0.000538122 (W 0.00142122) | - | - | `*` one row has no measurement here | 0.0618225 ± 0.000209608 (W 0.000523769) | - | - | `*` one row has no measurement here | 0.0376345 ± 0.000410623 (W 0.000401509) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.160327 ± 0.00053927 (W 0.000984341) | - | - | `*` one row has no measurement here | 0.061577 ± 0.00023373 (W 0.000337493) | - | - | `*` one row has no measurement here | 0.0375165 ± 0.000285723 (W 0.000517594) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.470701 ± 0.00236319 (W 0.000907547) | - | - | `*` one row has no measurement here | 0.15283 ± 0.00094847 (W 0.000592207) | - | - | `*` one row has no measurement here | 0.0872075 ± 0.000231068 (W 0.00112251) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.470864 ± 0.00194418 (W 0.000775664) | - | - | `*` one row has no measurement here | 0.1534 ± 0.000535566 (W 0.00131516) | - | - | `*` one row has no measurement here | 0.0873225 ± 0.000432206 (W 0.00107963) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.04992 ± 0.00359971 (W 0.00236929) | - | - | `*` one row has no measurement here | 0.285811 ± 0.00133658 (W 0.00169248) | - | - | `*` one row has no measurement here | 0.180064 ± 0.00492291 (W 0.00130699) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.04803 ± 0.00298502 (W 0.0032621) | - | - | `*` one row has no measurement here | 0.285813 ± 0.00105656 (W 0.00120773) | - | - | `*` one row has no measurement here | 0.181101 ± 0.00539732 (W 0.00106673) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.49604 ± 0.0201097 (W 0.0111337) | - | - | `*` one row has no measurement here | 1.93991 ± 0.00664304 (W 0.00304644) | - | - | `*` one row has no measurement here | 1.01225 ± 0.0493705 (W 0.00372628) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.51329 ± 0.0252872 (W 0.0110251) | - | - | `*` one row has no measurement here | 1.93743 ± 0.00971152 (W 0.00534885) | - | - | `*` one row has no measurement here | 1.0136 ± 0.0441111 (W 0.0037756) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.5621 ± 0.164327 (W 0.092662) | - | - | `*` one row has no measurement here | 14.6366 ± 0.0337415 (W 0.0187905) | - | - | `*` one row has no measurement here | 8.02319 ± 0.472647 (W 0.0576747) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.7064 ± 0.132258 (W 0.198279) | - | - | `*` one row has no measurement here | 14.6437 ± 0.0237214 (W 0.0266334) | - | - | `*` one row has no measurement here | 7.91555 ± 0.45964 (W 0.0788457) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.19726 ± 0.00773944 (W 0.00403658) | - | - | `*` one row has no measurement here | 0.589987 ± 0.00626446 (W 0.00341021) | - | - | `*` one row has no measurement here | 0.315596 ± 0.00395219 (W 0.00495647) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.19749 ± 0.00580092 (W 0.00329908) | - | - | `*` one row has no measurement here | 0.590502 ± 0.00204809 (W 0.00313866) | - | - | `*` one row has no measurement here | 0.319585 ± 0.00588039 (W 0.00780807) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 137.197 ± 0.393611 (W 0.15837) | - | - | `*` one row has no measurement here | 36.778 ± 0.158595 (W 0.190432) | - | - | `*` one row has no measurement here | 24.0734 ± 0.0711759 (W 0.165954) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 137.344 ± 0.407023 (W 0.201856) | - | - | `*` one row has no measurement here | 36.8684 ± 0.198585 (W 0.178646) | - | - | `*` one row has no measurement here | 24.0553 ± 0.0905517 (W 0.413205) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.011527 ± 0.000171359 (W 0.000120296) | 0.0077645 ± 0.00061244 (W 9.48826e-05) | 🔴 faer-fork 1.48× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0117875 ± 7.4861e-05 (W 6.75561e-05) | 0.007088 ± 0.000130109 (W 4.59719e-05) | 🔴 faer-fork 1.66× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011812 ± 0.000195026 (W 7.60181e-05) | 0.007299 ± 1.64975e-05 (W 5.69652e-05) | 🔴 faer-fork 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01331 ± 0.000189379 (W 0.000161557) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013565 ± 0.000108543 (W 0.000134089) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01356 ± 6.32469e-05 (W 0.000133124) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.050153 ± 0.000516759 (W 0.000156767) | 0.038892 ± 0.000684596 (W 0.000183765) | 🔴 faer-fork 1.29× slower than `lapack-aocl` |  | 0.049316 ± 0.000597684 (W 0.000278415) | 0.0346945 ± 0.00104926 (W 0.000445844) | 🔴 faer-fork 1.42× slower than `lapack-aocl` | `!` between-start range over 5% | 0.0497595 ± 0.000403116 (W 0.00023398) | 0.0366685 ± 0.000320019 (W 0.000288453) | 🔴 faer-fork 1.36× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.0559035 ± 0.000485004 (W 0.000358511) | - | - | `*` one row has no measurement here | 0.0556785 ± 0.000798548 (W 0.000827447) | - | - | `*` one row has no measurement here | 0.0561645 ± 0.000282351 (W 0.000313162) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.136914 ± 0.000884001 (W 0.00154936) | 0.104939 ± 0.000819723 (W 0.000522704) | 🔴 faer-fork 1.30× slower than `lapack-aocl` |  | 0.113301 ± 0.00098127 (W 0.00120649) | 0.082596 ± 0.000483407 (W 0.00049903) | 🔴 faer-fork 1.37× slower than `lapack-aocl` |  | 0.109682 ± 0.000434952 (W 0.000468442) | 0.125032 ± 0.00656237 (W 0.00617313) | · | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.195807 ± 0.00146649 (W 0.00157468) | - | - | `*` one row has no measurement here | 0.178181 ± 0.00179845 (W 0.001943) | - | - | `*` one row has no measurement here | 0.17513 ± 0.0014366 (W 0.00163027) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.286494 ± 0.000745849 (W 0.00176447) | 0.347579 ± 0.002002 (W 0.00307272) | 🔵 faer-fork 1.21× faster than `lapack-aocl` |  | 0.203553 ± 0.00376485 (W 0.00242464) | 0.125043 ± 0.00122404 (W 0.00118615) | 🔴 faer-fork 1.63× slower than `lapack-aocl` | `!` between-start range over 5% | 0.192582 ± 0.00116157 (W 0.00147443) | 0.120801 ± 0.000903544 (W 0.00192123) | 🔴 faer-fork 1.59× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.415377 ± 0.0258906 (W 0.00476533) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.343049 ± 0.0157397 (W 0.00297068) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.327767 ± 0.0154065 (W 0.00356495) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.88337 ± 0.0101803 (W 0.00375707) | 3.39778 ± 0.0307033 (W 0.0105762) | 🔵 faer-fork 1.80× faster than `lapack-aocl` |  | 0.915073 ± 0.00243146 (W 0.0070687) | 0.94882 ± 0.00319607 (W 0.00249546) | · |  | 0.757216 ± 0.0094658 (W 0.00247455) | 0.664919 ± 0.004305 (W 0.00449156) | 🔴 faer-fork 1.14× slower than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 2.53461 ± 0.0126188 (W 0.00559137) | - | - | `*` one row has no measurement here | 1.59775 ± 0.00882712 (W 0.00626663) | - | - | `*` one row has no measurement here | 1.42295 ± 0.139045 (W 0.00443419) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 13.2786 ± 0.0523935 (W 0.025759) | 18.5802 ± 0.105105 (W 0.0275839) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  | 4.73256 ± 0.0412324 (W 0.0409305) | 5.81909 ± 0.0180413 (W 0.0106924) | 🔵 faer-fork 1.23× faster than `lapack-aocl` |  | 3.2028 ± 0.0992819 (W 0.00972536) | 2.94795 ± 0.0656124 (W 0.00960606) | · | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 16.7969 ± 0.0706761 (W 0.0425814) | - | - | `*` one row has no measurement here | 8.28067 ± 0.0916474 (W 0.0446779) | - | - | `*` one row has no measurement here | 6.75816 ± 0.340647 (W 0.0276783) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.844949 ± 0.0013836 (W 0.00212018) | 0.781359 ± 0.00188875 (W 0.00242039) | 🔴 faer-fork 1.08× slower than `lapack-aocl` |  | 0.534531 ± 0.00189313 (W 0.0019101) | 0.516254 ± 0.00371347 (W 0.00212923) | · |  | 0.472008 ± 0.00180623 (W 0.00177865) | 0.567689 ± 0.00224207 (W 0.00380077) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.868905 ± 0.000789105 (W 0.00107766) | - | - | `*` one row has no measurement here | 0.594111 ± 0.00219398 (W 0.00160652) | - | - | `*` one row has no measurement here | 0.534704 ± 0.00230229 (W 0.00292323) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 40.4593 ± 0.0709454 (W 0.0312646) | 40.7672 ± 0.10438 (W 0.0196788) | · |  | 14.8401 ± 0.0486427 (W 0.047024) | 14.1936 ± 0.0535522 (W 0.0295281) | · |  | 10.7349 ± 0.0427142 (W 0.0318134) | 9.98996 ± 0.0275736 (W 0.0261224) | 🔴 faer-fork 1.07× slower than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 41.3586 ± 0.0486043 (W 0.053095) | - | - | `*` one row has no measurement here | 15.9847 ± 0.0301002 (W 0.0391632) | - | - | `*` one row has no measurement here | 11.7675 ± 0.00878978 (W 0.0325813) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 42.3728 ± 0.0916927 (W 0.0297102) | 65.3962 ± 0.110444 (W 0.080172) | 🔵 faer-fork 1.54× faster than `lapack-aocl` |  | 11.3785 ± 0.421191 (W 0.0187206) | 22.8149 ± 0.0550072 (W 0.0430953) | 🔵 faer-fork 2.01× faster than `lapack-aocl` | `!` between-start range over 5% | 6.62267 ± 0.0118566 (W 0.0174415) | 9.7918 ± 0.037065 (W 0.0306173) | 🔵 faer-fork 1.48× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 43.4722 ± 0.0801443 (W 0.0925131) | - | - | `*` one row has no measurement here | 12.5458 ± 0.516547 (W 0.469233) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.55404 ± 0.0154441 (W 0.0199957) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.866192 ± 0.00298811 (W 0.00438515) | 0.715847 ± 0.00681679 (W 0.00707255) | 🔴 faer-fork 1.21× slower than `lapack-aocl` |  | 0.335536 ± 0.0403814 (W 0.0395028) | 0.263199 ± 0.000978278 (W 0.00140644) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.194662 ± 0.00075347 (W 0.00169382) | 0.264669 ± 0.00121029 (W 0.00143225) | 🔵 faer-fork 1.36× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.901123 ± 0.00481248 (W 0.00631317) | - | - | `*` one row has no measurement here | 0.381686 ± 0.00152518 (W 0.0351033) | - | - | `*` one row has no measurement here | 0.24582 ± 0.000631369 (W 0.0016149) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.016671 ± 0.00127758 (W 8.98495e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0181235 ± 0.000209052 (W 7.58618e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0178585 ± 9.52449e-05 (W 4.84882e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0186745 ± 0.000120871 (W 0.000129145) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0198325 ± 0.000145493 (W 0.000111248) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0198575 ± 0.00149731 (W 8.27959e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.0955705 ± 0.000586095 (W 0.000386676) | - | - | `*` one row has no measurement here | 0.098073 ± 0.00150437 (W 0.000525019) | - | - | `*` one row has no measurement here | 0.099154 ± 0.000940182 (W 0.000537383) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.101066 ± 0.000330587 (W 0.00125483) | - | - | `*` one row has no measurement here | 0.101939 ± 0.000656694 (W 0.000590829) | - | - | `*` one row has no measurement here | 0.10557 ± 0.00189611 (W 0.000805419) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.289916 ± 0.00440494 (W 0.00159371) | - | - | `*` one row has no measurement here | 0.230672 ± 0.00107504 (W 0.00177544) | - | - | `*` one row has no measurement here | 0.230409 ± 0.0014375 (W 0.00124065) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.33544 ± 0.00200722 (W 0.00200787) | - | - | `*` one row has no measurement here | 0.288805 ± 0.00314373 (W 0.00282513) | - | - | `*` one row has no measurement here | 0.293128 ± 0.00189634 (W 0.00224255) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.8014 ± 0.00912919 (W 0.00595124) | - | - | `*` one row has no measurement here | 0.594091 ± 0.00701625 (W 0.0048235) | - | - | `*` one row has no measurement here | 0.568634 ± 0.00827137 (W 0.00471565) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.90735 ± 0.00586303 (W 0.00491858) | - | - | `*` one row has no measurement here | 0.702671 ± 0.00313695 (W 0.00425124) | - | - | `*` one row has no measurement here | 0.693211 ± 0.0149323 (W 0.00392818) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 5.97875 ± 0.138062 (W 0.012335) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 3.39071 ± 0.0145259 (W 0.00584773) | - | - | `*` one row has no measurement here | 2.9622 ± 0.0292559 (W 0.00825489) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 6.44008 ± 0.037137 (W 0.0187405) | - | - | `*` one row has no measurement here | 3.9074 ± 0.0160241 (W 0.0121141) | - | - | `*` one row has no measurement here | 3.59268 ± 0.149078 (W 0.0104845) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 42.8226 ± 0.167178 (W 0.0505333) | - | - | `*` one row has no measurement here | 17.3992 ± 0.0284166 (W 0.0252564) | - | - | `*` one row has no measurement here | 13.2723 ± 0.942667 (W 0.0201237) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 43.0244 ± 0.173957 (W 0.0847392) | - | - | `*` one row has no measurement here | 19.6872 ± 0.0718478 (W 0.035595) | - | - | `*` one row has no measurement here | 16.076 ± 1.18008 (W 0.0438708) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.74158 ± 0.0147497 (W 0.00276036) | - | - | `*` one row has no measurement here | 0.811448 ± 0.00752136 (W 0.00226677) | - | - | `*` one row has no measurement here | 0.670824 ± 0.0040888 (W 0.00355233) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.70281 ± 0.00806174 (W 0.00331552) | - | - | `*` one row has no measurement here | 0.852915 ± 0.00705678 (W 0.00194972) | - | - | `*` one row has no measurement here | 0.739351 ± 0.00907348 (W 0.00247977) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 150.625 ± 0.880645 (W 0.54979) | - | - | `*` one row has no measurement here | 47.7495 ± 0.154093 (W 0.31191) | - | - | `*` one row has no measurement here | 23.826 ± 0.216439 (W 0.0614229) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 143.428 ± 0.838516 (W 0.579905) | - | - | `*` one row has no measurement here | 47.1017 ± 0.425548 (W 0.174389) | - | - | `*` one row has no measurement here | 24.2263 ± 0.111996 (W 0.114841) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 253.668 ± 0.910983 (W 0.87585) | - | - | `*` one row has no measurement here | 91.941 ± 0.486613 (W 0.259869) | - | - | `*` one row has no measurement here | 53.6822 ± 0.256399 (W 0.144652) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 233.171 ± 0.659735 (W 0.640389) | - | - | `*` one row has no measurement here | 80.7066 ± 0.272094 (W 0.314222) | - | - | `*` one row has no measurement here | 51.2776 ± 0.265628 (W 0.232205) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.55223 ± 0.0273719 (W 0.0108062) | - | - | `*` one row has no measurement here | 1.25637 ± 0.00417112 (W 0.00349523) | - | - | `*` one row has no measurement here | 1.03339 ± 0.0085573 (W 0.00338206) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 2.47754 ± 0.0165901 (W 0.00911018) | - | - | `*` one row has no measurement here | 1.24411 ± 0.00271021 (W 0.00317987) | - | - | `*` one row has no measurement here | 1.08361 ± 0.00547515 (W 0.00519956) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0044835 ± 2.7377e-05 (W 2.5974e-05) | 0.0501435 ± 0.000415792 (W 0.00034756) | 🔵 faer-fork 11.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.004454 ± 7.60544e-05 (W 3.66206e-05) | 0.050095 ± 0.000359133 (W 0.000313938) | 🔵 faer-fork 11.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.004423 ± 4.38208e-05 (W 2.86838e-05) | 0.050059 ± 0.000310113 (W 0.000377767) | 🔵 faer-fork 11.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0053045 ± 6.22447e-05 (W 5.51318e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005385 ± 4.14427e-05 (W 4.64223e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0053145 ± 2.46691e-05 (W 4.76598e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0276965 ± 0.00013685 (W 6.30084e-05) | 0.09757 ± 0.000688804 (W 0.000557572) | 🔵 faer-fork 3.52× faster than `lapack-aocl` |  | 0.0265445 ± 0.000221606 (W 0.000188472) | 0.106824 ± 0.00111371 (W 0.00238191) | 🔵 faer-fork 4.02× faster than `lapack-aocl` |  | 0.026314 ± 0.000154561 (W 0.000101262) | 0.118047 ± 0.00148475 (W 0.00258548) | 🔵 faer-fork 4.49× faster than `lapack-aocl` |  |
| `cholesky/n64/b1 [api-inclusive]` | 0.0308525 ± 9.73851e-05 (W 0.00012117) | - | - | `*` one row has no measurement here | 0.029736 ± 0.000195519 (W 0.000117015) | - | - | `*` one row has no measurement here | 0.0298965 ± 0.000178834 (W 0.000167537) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.0791775 ± 0.000240431 (W 0.000158633) | 0.175458 ± 0.00143976 (W 0.00160798) | 🔵 faer-fork 2.22× faster than `lapack-aocl` |  | 0.073957 ± 0.000227023 (W 0.000213409) | 0.166592 ± 0.00243141 (W 0.00337564) | 🔵 faer-fork 2.25× faster than `lapack-aocl` |  | 0.074175 ± 0.000460244 (W 0.000210822) | 0.186441 ± 0.00223343 (W 0.00586261) | 🔵 faer-fork 2.51× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.085654 ± 0.000355547 (W 0.00136436) | - | - | `*` one row has no measurement here | 0.0819215 ± 0.000212401 (W 0.00115312) | - | - | `*` one row has no measurement here | 0.081827 ± 0.000417257 (W 0.000168561) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.166475 ± 0.000593648 (W 0.00139599) | 0.280586 ± 0.0053404 (W 0.00167519) | 🔵 faer-fork 1.69× faster than `lapack-aocl` | `!` between-start range over 5% | 0.128656 ± 0.00239594 (W 0.00194898) | 0.239937 ± 0.00274808 (W 0.0040085) | 🔵 faer-fork 1.86× faster than `lapack-aocl` |  | 0.13318 ± 0.00102915 (W 0.00125936) | 0.266849 ± 0.0254155 (W 0.00349264) | 🔵 faer-fork 2.00× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.177862 ± 0.000834594 (W 0.00144812) | - | - | `*` one row has no measurement here | 0.146489 ± 0.00177267 (W 0.00200975) | - | - | `*` one row has no measurement here | 0.145547 ± 0.00117867 (W 0.00144099) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 1.08312 ± 0.00315243 (W 0.00138922) | 1.27166 ± 0.00554939 (W 0.00346944) | 🔵 faer-fork 1.17× faster than `lapack-aocl` |  | 0.495789 ± 0.00167576 (W 0.00237882) | 0.71778 ± 0.0048472 (W 0.00527635) | 🔵 faer-fork 1.45× faster than `lapack-aocl` |  | 0.441149 ± 0.00616289 (W 0.00341076) | 0.702924 ± 0.0418354 (W 0.00739469) | 🔵 faer-fork 1.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 1.11723 ± 0.00358424 (W 0.00197277) | - | - | `*` one row has no measurement here | 0.56987 ± 0.00293011 (W 0.00267387) | - | - | `*` one row has no measurement here | 0.502938 ± 0.029474 (W 0.00299375) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 7.35385 ± 0.0301392 (W 0.0163392) | 7.42682 ± 0.0526327 (W 0.00840283) | · |  | 2.26688 ± 0.00561052 (W 0.00282258) | 2.7566 ± 0.00801161 (W 0.0077015) | 🔵 faer-fork 1.22× faster than `lapack-aocl` |  | 1.60243 ± 0.0415628 (W 0.00564996) | 2.16844 ± 0.115808 (W 0.0131275) | 🔵 faer-fork 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 7.49002 ± 0.02591 (W 0.0128759) | - | - | `*` one row has no measurement here | 2.58906 ± 0.00830559 (W 0.00458046) | - | - | `*` one row has no measurement here | 1.91267 ± 0.10524 (W 0.00619402) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001162 ± 2.62583e-05 (W 3.43357e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001458 ± 9.83192e-06 (W 3.87258e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001413 ± 1.49755e-05 (W 2.51048e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002886 ± 2.05977e-05 (W 5.43983e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0035165 ± 2.10618e-05 (W 3.30206e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0033865 ± 2.95347e-05 (W 3.69079e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00518 ± 4.17632e-05 (W 4.65588e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0064025 ± 6.50569e-05 (W 5.21617e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0059415 ± 3.45292e-05 (W 5.20398e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00797 ± 6.58058e-05 (W 5.66797e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009287 ± 6.8313e-05 (W 6.30415e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0090465 ± 8.86175e-05 (W 6.29484e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.024736 ± 0.00320103 (W 0.000134334) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.023282 ± 0.000200354 (W 0.000146129) | - | - | `*` one row has no measurement here | 0.0229415 ± 0.00044331 (W 0.000206927) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n512/b1` | 0.0883355 ± 0.000725392 (W 0.000672089) | - | - | `*` one row has no measurement here | 0.0598965 ± 0.000448461 (W 0.000626139) | - | - | `*` one row has no measurement here | 0.05684 ± 0.0104518 (W 0.000403514) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0121725 ± 9.18753e-05 (W 5.48677e-05) | 0.0082455 ± 0.000396273 (W 9.24184e-05) | 🔴 faer-fork 1.48× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013009 ± 4.31451e-05 (W 7.95434e-05) | 0.00774 ± 0.000127975 (W 7.92622e-05) | 🔴 faer-fork 1.68× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0130395 ± 0.000104795 (W 6.56397e-05) | 0.0081355 ± 0.000207124 (W 0.000130198) | 🔴 faer-fork 1.60× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.014257 ± 6.48118e-05 (W 9.06973e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0150735 ± 0.000126866 (W 6.5358e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015168 ± 7.22265e-05 (W 7.69878e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.053595 ± 0.000456488 (W 0.000260667) | 0.0385075 ± 0.000238236 (W 0.000146824) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  | 0.052594 ± 0.000965658 (W 0.000325498) | 0.0327805 ± 0.000658809 (W 0.000227286) | 🔴 faer-fork 1.60× slower than `lapack-aocl` | `!` between-start range over 5% | 0.0534345 ± 0.000333996 (W 0.000219823) | 0.034649 ± 0.000394976 (W 0.000353426) | 🔴 faer-fork 1.54× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.059059 ± 0.000743645 (W 0.000700138) | - | - | `*` one row has no measurement here | 0.0603065 ± 0.00131569 (W 0.0010715) | - | - | `*` one row has no measurement here | 0.059903 ± 0.000247146 (W 0.000284411) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.141473 ± 0.000783938 (W 0.00153548) | 0.10238 ± 0.000475298 (W 0.000599624) | 🔴 faer-fork 1.38× slower than `lapack-aocl` |  | 0.115249 ± 0.000542745 (W 0.000551831) | 0.0709135 ± 0.000457382 (W 0.000433403) | 🔴 faer-fork 1.63× slower than `lapack-aocl` |  | 0.113049 ± 0.00129062 (W 0.000417911) | 0.113791 ± 0.00997723 (W 0.00966142) | · | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.199507 ± 0.00137808 (W 0.00282094) | - | - | `*` one row has no measurement here | 0.180607 ± 0.00216224 (W 0.00277409) | - | - | `*` one row has no measurement here | 0.181313 ± 0.00186442 (W 0.00268574) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.300802 ± 0.00115764 (W 0.00145831) | 0.253802 ± 0.0017756 (W 0.00164588) | 🔴 faer-fork 1.19× slower than `lapack-aocl` |  | 0.205935 ± 0.00335884 (W 0.00172731) | 0.111497 ± 0.00104611 (W 0.000929973) | 🔴 faer-fork 1.85× slower than `lapack-aocl` |  | 0.197093 ± 0.000639693 (W 0.00138611) | 0.115977 ± 0.00150364 (W 0.0016223) | 🔴 faer-fork 1.70× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.426772 ± 0.0025674 (W 0.00290226) | - | - | `*` one row has no measurement here | 0.345015 ± 0.0023403 (W 0.00442161) | - | - | `*` one row has no measurement here | 0.332627 ± 0.0143674 (W 0.00257627) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 1.9197 ± 0.00703605 (W 0.00249439) | 2.01701 ± 0.00611866 (W 0.00570648) | · |  | 0.884418 ± 0.0112537 (W 0.00749229) | 0.652686 ± 0.0013091 (W 0.00193012) | 🔴 faer-fork 1.36× slower than `lapack-aocl` |  | 0.750962 ± 0.00780057 (W 0.00330912) | 0.524722 ± 0.0114807 (W 0.00289623) | 🔴 faer-fork 1.43× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 1.98507 ± 0.00950593 (W 0.00321982) | - | - | `*` one row has no measurement here | 1.58507 ± 0.0134481 (W 0.0127382) | - | - | `*` one row has no measurement here | 1.43282 ± 0.145446 (W 0.00643108) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 13.37 ± 0.0449703 (W 0.0215818) | 13.1786 ± 0.172514 (W 0.0273976) | · |  | 4.63671 ± 0.0450674 (W 0.0493351) | 4.39723 ± 0.0214691 (W 0.0098996) | 🔴 faer-fork 1.05× slower than `lapack-aocl` |  | 3.19097 ± 0.117767 (W 0.00673265) | 2.356 ± 0.0869605 (W 0.0131397) | 🔴 faer-fork 1.35× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 14.0083 ± 0.0480144 (W 0.0246349) | - | - | `*` one row has no measurement here | 8.31443 ± 0.0553918 (W 0.0195671) | - | - | `*` one row has no measurement here | 6.74174 ± 0.392973 (W 0.0224735) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.032525 ± 9.38161e-05 (W 0.000314375) | 0.020528 ± 0.000139915 (W 0.0001328) | 🔴 faer-fork 1.58× slower than `lapack-aocl` |  | 0.030843 ± 0.000124993 (W 0.000271886) | 0.0202075 ± 0.000208757 (W 0.00017685) | 🔴 faer-fork 1.53× slower than `lapack-aocl` |  | 0.0311025 ± 0.000185395 (W 0.000242449) | 0.020258 ± 6.62953e-05 (W 7.99988e-05) | 🔴 faer-fork 1.54× slower than `lapack-aocl` |  |
| `qr_factor/n64/b1` | 0.153537 ± 0.000350974 (W 0.0013551) | 0.121749 ± 0.000814887 (W 0.00128399) | 🔴 faer-fork 1.26× slower than `lapack-aocl` |  | 0.115519 ± 0.00069396 (W 0.000381552) | 0.121244 ± 0.00111809 (W 0.000822007) | · |  | 0.111232 ± 0.000480721 (W 0.000614406) | 0.121564 ± 0.000954257 (W 0.00143153) | 🔵 faer-fork 1.09× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.373018 ± 0.00244831 (W 0.00232394) | 0.356568 ± 0.00248594 (W 0.00185682) | · |  | 0.24415 ± 0.00123975 (W 0.00148925) | 0.379135 ± 0.00588104 (W 0.00189313) | 🔵 faer-fork 1.55× faster than `lapack-aocl` |  | 0.227681 ± 0.00122337 (W 0.00133372) | 0.383655 ± 0.00962158 (W 0.00193257) | 🔵 faer-fork 1.69× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.710662 ± 0.00208907 (W 0.00142648) | 0.767312 ± 0.00318791 (W 0.00161907) | 🔵 faer-fork 1.08× faster than `lapack-aocl` |  | 0.415007 ± 0.00235544 (W 0.00204282) | 0.476233 ± 0.00336068 (W 0.00274391) | 🔵 faer-fork 1.15× faster than `lapack-aocl` |  | 0.365054 ± 0.00226736 (W 0.00209938) | 0.4518 ± 0.00195942 (W 0.00464575) | 🔵 faer-fork 1.24× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 4.36878 ± 0.0168696 (W 0.00622472) | 5.19968 ± 0.0288657 (W 0.00614637) | 🔵 faer-fork 1.19× faster than `lapack-aocl` |  | 1.55341 ± 0.00572872 (W 0.00309319) | 2.03151 ± 0.00558693 (W 0.00382239) | 🔵 faer-fork 1.31× faster than `lapack-aocl` |  | 1.26591 ± 0.0223991 (W 0.00433962) | 1.51625 ± 0.015704 (W 0.0104911) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 28.2332 ± 0.0939209 (W 0.0486028) | 33.9659 ± 0.0885627 (W 0.0431973) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  | 8.91231 ± 0.0253861 (W 0.00962332) | 14.398 ± 0.0286133 (W 0.0212012) | 🔵 faer-fork 1.62× faster than `lapack-aocl` |  | 4.79641 ± 0.14391 (W 0.0108759) | 8.46953 ± 0.356344 (W 0.0174326) | 🔵 faer-fork 1.77× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 2.05786 ± 0.00504813 (W 0.00449584) | 1.74959 ± 0.00691195 (W 0.00281161) | 🔴 faer-fork 1.18× slower than `lapack-aocl` |  | 1.14421 ± 0.00642441 (W 0.00303523) | 2.21899 ± 0.011756 (W 0.00576859) | 🔵 faer-fork 1.94× faster than `lapack-aocl` |  | 1.03025 ± 0.00181105 (W 0.00395885) | 2.40801 ± 0.00772166 (W 0.00570974) | 🔵 faer-fork 2.34× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 87.572 ± 0.146641 (W 0.0446395) | 104.449 ± 1.72336 (W 0.606689) | 🔵 faer-fork 1.19× faster than `lapack-aocl` |  | 32.2327 ± 0.104268 (W 0.0714692) | 44.1228 ± 0.142621 (W 0.172205) | 🔵 faer-fork 1.37× faster than `lapack-aocl` |  | 23.7467 ± 0.0623775 (W 0.0522323) | 30.5674 ± 0.15528 (W 0.0641689) | 🔵 faer-fork 1.29× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 95.7074 ± 0.230602 (W 0.437948) | 160.548 ± 0.670569 (W 0.545009) | 🔵 faer-fork 1.68× faster than `lapack-aocl` |  | 24.5268 ± 0.113545 (W 0.0389327) | 68.6052 ± 0.336984 (W 0.155591) | 🔵 faer-fork 2.80× faster than `lapack-aocl` |  | 12.9442 ± 0.024816 (W 0.0185029) | 52.9276 ± 0.294487 (W 0.0902044) | 🔵 faer-fork 4.09× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 2.22631 ± 0.0101535 (W 0.0052463) | 3.0753 ± 0.0340281 (W 0.00343786) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  | 0.651691 ± 0.000821515 (W 0.00163395) | 3.47822 ± 0.0213512 (W 0.00898739) | 🔵 faer-fork 5.34× faster than `lapack-aocl` |  | 0.393209 ± 0.00237041 (W 0.00158704) | 3.78211 ± 0.0274669 (W 0.0101581) | 🔵 faer-fork 9.62× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0641665 ± 0.000195435 (W 0.0013062) | 0.0416375 ± 0.000291907 (W 0.00016896) | 🔴 faer-fork 1.54× slower than `lapack-aocl` |  | 0.0584105 ± 0.000462867 (W 0.000298128) | 0.0412475 ± 0.00029404 (W 0.000667332) | 🔴 faer-fork 1.42× slower than `lapack-aocl` |  | 0.05772 ± 0.000406612 (W 0.000338992) | 0.0415785 ± 0.000687679 (W 0.000138886) | 🔴 faer-fork 1.39× slower than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.0665465 ± 0.000375075 (W 0.000332366) | - | - | `*` one row has no measurement here | 0.061454 ± 0.000338261 (W 0.000521485) | - | - | `*` one row has no measurement here | 0.060539 ± 0.000380191 (W 0.000469413) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.296945 ± 0.00132518 (W 0.00166539) | 0.372329 ± 0.00284452 (W 0.0018618) | 🔵 faer-fork 1.25× faster than `lapack-aocl` |  | 0.177138 ± 0.00148869 (W 0.00155666) | 0.272717 ± 0.00147933 (W 0.00228259) | 🔵 faer-fork 1.54× faster than `lapack-aocl` |  | 0.162581 ± 0.00132831 (W 0.00144471) | 0.270121 ± 0.00247479 (W 0.00326026) | 🔵 faer-fork 1.66× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.326733 ± 0.00171795 (W 0.00296615) | - | - | `*` one row has no measurement here | 0.218021 ± 0.00126921 (W 0.00207306) | - | - | `*` one row has no measurement here | 0.20196 ± 0.00187967 (W 0.0027765) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.732857 ± 0.00339124 (W 0.0025487) | 0.892829 ± 0.00421011 (W 0.00168805) | 🔵 faer-fork 1.22× faster than `lapack-aocl` |  | 0.383355 ± 0.00180217 (W 0.00176239) | 0.64288 ± 0.00402924 (W 0.00334262) | 🔵 faer-fork 1.68× faster than `lapack-aocl` |  | 0.325322 ± 0.00124782 (W 0.00179424) | 0.677274 ± 0.013719 (W 0.688449) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.83165 ± 0.00332922 (W 0.00235557) | - | - | `*` one row has no measurement here | 0.499807 ± 0.00451794 (W 0.00374316) | - | - | `*` one row has no measurement here | 0.457583 ± 0.00328333 (W 0.00258422) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 1.49763 ± 0.0091297 (W 0.00361796) | 2.0713 ± 0.0103623 (W 0.00534647) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  | 0.688236 ± 0.00321158 (W 0.00179881) | 0.949183 ± 0.00552994 (W 0.00315444) | 🔵 faer-fork 1.38× faster than `lapack-aocl` |  | 0.540387 ± 0.00447418 (W 0.00212962) | 0.837444 ± 0.00810022 (W 0.00699589) | 🔵 faer-fork 1.55× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 1.68088 ± 0.00605549 (W 0.00412601) | - | - | `*` one row has no measurement here | 0.911955 ± 0.00327607 (W 0.00452212) | - | - | `*` one row has no measurement here | 0.779821 ± 0.0333887 (W 0.0059337) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 9.86737 ± 0.0445221 (W 0.0136651) | 13.5055 ± 0.0577759 (W 0.0185334) | 🔵 faer-fork 1.37× faster than `lapack-aocl` |  | 3.02242 ± 0.00546651 (W 0.0021803) | 4.61577 ± 0.0197482 (W 0.0105234) | 🔵 faer-fork 1.53× faster than `lapack-aocl` |  | 2.05358 ± 0.0473234 (W 0.00437455) | 3.08329 ± 0.05562 (W 0.0129559) | 🔵 faer-fork 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 10.7945 ± 0.0430356 (W 0.0147925) | - | - | `*` one row has no measurement here | 4.05608 ± 0.0198873 (W 0.00867116) | - | - | `*` one row has no measurement here | 3.12667 ± 0.206099 (W 0.00818221) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 67.9002 ± 0.222291 (W 0.200015) | 86.3869 ± 0.256417 (W 0.144924) | 🔵 faer-fork 1.27× faster than `lapack-aocl` |  | 19.1163 ± 0.0455115 (W 0.0140528) | 29.2931 ± 0.0855872 (W 0.0307777) | 🔵 faer-fork 1.53× faster than `lapack-aocl` |  | 10.0832 ± 0.306705 (W 0.0220394) | 17.1668 ± 1.1164 (W 0.0307117) | 🔵 faer-fork 1.70× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 72.8157 ± 0.143507 (W 0.138246) | - | - | `*` one row has no measurement here | 24.2791 ± 0.106893 (W 0.0325785) | - | - | `*` one row has no measurement here | 15.4177 ± 0.672237 (W 0.035919) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 4.29314 ± 0.0126698 (W 0.00500135) | 4.99672 ± 0.0321192 (W 0.0107769) | 🔵 faer-fork 1.16× faster than `lapack-aocl` |  | 1.78832 ± 0.00469473 (W 0.00301698) | 3.53198 ± 0.00576991 (W 0.00823971) | 🔵 faer-fork 1.98× faster than `lapack-aocl` |  | 1.39533 ± 0.00921798 (W 0.0044496) | 3.3453 ± 0.00599728 (W 0.00598545) | 🔵 faer-fork 2.40× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 4.93365 ± 0.0206079 (W 0.00795579) | - | - | `*` one row has no measurement here | 2.41109 ± 0.0140294 (W 0.00622029) | - | - | `*` one row has no measurement here | 2.05542 ± 0.0155709 (W 0.00479713) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 229.559 ± 0.481411 (W 0.497035) | 269.862 ± 2.10393 (W 1.07184) | 🔵 faer-fork 1.18× faster than `lapack-aocl` |  | 71.6864 ± 0.142594 (W 0.0654806) | 98.3703 ± 0.176004 (W 0.147255) | 🔵 faer-fork 1.37× faster than `lapack-aocl` |  | 48.5368 ± 0.0449604 (W 0.0536383) | 66.169 ± 0.16814 (W 0.185823) | 🔵 faer-fork 1.36× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 243.41 ± 0.375728 (W 0.918851) | - | - | `*` one row has no measurement here | 85.1254 ± 0.484137 (W 0.18648) | - | - | `*` one row has no measurement here | 61.9393 ± 0.338154 (W 0.105461) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 101.401 ± 0.435044 (W 0.24007) | 168.682 ± 0.817129 (W 0.590076) | 🔵 faer-fork 1.66× faster than `lapack-aocl` |  | 26.1091 ± 0.0393554 (W 0.025647) | 70.9594 ± 0.582643 (W 0.116619) | 🔵 faer-fork 2.72× faster than `lapack-aocl` |  | 13.8396 ± 0.0314881 (W 0.0220979) | 54.3031 ± 0.618867 (W 0.438891) | 🔵 faer-fork 3.92× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 101.983 ± 0.291207 (W 0.433952) | - | - | `*` one row has no measurement here | 27.7231 ± 0.0495521 (W 0.0338976) | - | - | `*` one row has no measurement here | 15.2626 ± 0.0511653 (W 0.0233962) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 2.36895 ± 0.0044225 (W 0.00264309) | 3.36502 ± 0.0312421 (W 0.00636304) | 🔵 faer-fork 1.42× faster than `lapack-aocl` |  | 0.710504 ± 0.00337201 (W 0.00189999) | 3.62479 ± 0.0202994 (W 0.00902156) | 🔵 faer-fork 5.10× faster than `lapack-aocl` |  | 0.431046 ± 0.00223567 (W 0.00283984) | 3.98195 ± 0.0149401 (W 0.0117831) | 🔵 faer-fork 9.24× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 2.41142 ± 0.00692189 (W 0.00430038) | - | - | `*` one row has no measurement here | 0.767956 ± 0.00188948 (W 0.00160673) | - | - | `*` one row has no measurement here | 0.501262 ± 0.00231708 (W 0.00315155) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.0748435 ± 0.000769952 (W 0.000638301) | 0.109058 ± 0.00121552 (W 0.00127699) | 🔵 faer-fork 1.46× faster than `lapack-aocl` |  | 0.076287 ± 0.00046092 (W 0.000160047) | 0.108822 ± 0.000828495 (W 0.00148819) | 🔵 faer-fork 1.43× faster than `lapack-aocl` |  | 0.0763175 ± 0.000554477 (W 0.000123243) | 0.109122 ± 0.00129719 (W 0.000218193) | 🔵 faer-fork 1.43× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.075589 ± 0.000652426 (W 0.00014785) | - | - | `*` one row has no measurement here | 0.076846 ± 0.000373048 (W 0.000144343) | - | - | `*` one row has no measurement here | 0.076682 ± 0.000515479 (W 0.000131269) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.312513 ± 0.00128837 (W 0.00167932) | 0.423762 ± 0.0025429 (W 0.00285301) | 🔵 faer-fork 1.36× faster than `lapack-aocl` |  | 0.318431 ± 0.00205781 (W 0.00116511) | 0.42233 ± 0.00215874 (W 0.00202992) | 🔵 faer-fork 1.33× faster than `lapack-aocl` |  | 0.327033 ± 0.000964784 (W 0.00148663) | 0.426501 ± 0.00339903 (W 0.00212833) | 🔵 faer-fork 1.30× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.311435 ± 0.00178729 (W 0.00215907) | - | - | `*` one row has no measurement here | 0.318356 ± 0.00101141 (W 0.00112421) | - | - | `*` one row has no measurement here | 0.326228 ± 0.00186646 (W 0.00149164) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.811257 ± 0.00367718 (W 0.00179511) | 1.04314 ± 0.00559686 (W 0.00131259) | 🔵 faer-fork 1.29× faster than `lapack-aocl` |  | 0.72288 ± 0.00407041 (W 0.00202932) | 1.0477 ± 0.00497599 (W 0.00102096) | 🔵 faer-fork 1.45× faster than `lapack-aocl` |  | 0.740919 ± 0.00266446 (W 0.00138249) | 1.07342 ± 0.0048627 (W 0.00163506) | 🔵 faer-fork 1.45× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.813101 ± 0.00337772 (W 0.00190329) | - | - | `*` one row has no measurement here | 0.723173 ± 0.00194059 (W 0.00177375) | - | - | `*` one row has no measurement here | 0.74097 ± 0.00379326 (W 0.00202683) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.67157 ± 0.00819014 (W 0.00320276) | 2.13422 ± 0.0075469 (W 0.00491718) | 🔵 faer-fork 1.28× faster than `lapack-aocl` |  | 1.26603 ± 0.00529123 (W 0.00288979) | 3.23916 ± 0.0305454 (W 0.0731435) | 🔵 faer-fork 2.56× faster than `lapack-aocl` |  | 1.26447 ± 0.00595505 (W 0.00174693) | 4.94919 ± 2.35 (W 6.46353) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n128/b1 [api-inclusive]` | 1.67224 ± 0.00717468 (W 0.00222965) | - | - | `*` one row has no measurement here | 1.27385 ± 0.00678919 (W 0.00402049) | - | - | `*` one row has no measurement here | 1.26527 ± 0.00353505 (W 0.00265005) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 11.847 ± 0.0596368 (W 0.0181719) | 15.7611 ± 0.248338 (W 0.0241986) | 🔵 faer-fork 1.33× faster than `lapack-aocl` |  | 6.40523 ± 0.0350887 (W 0.00997083) | 12.8678 ± 0.0551811 (W 0.0510852) | 🔵 faer-fork 2.01× faster than `lapack-aocl` |  | 5.77031 ± 0.0650546 (W 0.00984455) | 14.3 ± 4.79291 (W 7.29607) | · | `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 11.8093 ± 0.0549614 (W 0.0161547) | - | - | `*` one row has no measurement here | 6.42108 ± 0.0369223 (W 0.0100817) | - | - | `*` one row has no measurement here | 5.76893 ± 0.0572305 (W 0.0093674) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 85.9203 ± 0.405034 (W 0.0745732) | 94.0596 ± 0.302949 (W 0.173155) | 🔵 faer-fork 1.09× faster than `lapack-aocl` |  | 34.4453 ± 0.133434 (W 0.040302) | 58.3143 ± 0.464612 (W 0.243306) | 🔵 faer-fork 1.69× faster than `lapack-aocl` |  | 26.2784 ± 1.81609 (W 0.0257396) | 53.1392 ± 4.44706 (W 0.130394) | 🔵 faer-fork 2.02× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 85.8384 ± 0.450087 (W 0.25848) | - | - | `*` one row has no measurement here | 34.4874 ± 0.0862248 (W 0.0403701) | - | - | `*` one row has no measurement here | 26.2918 ± 1.96311 (W 0.0439189) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 2.39063 ± 0.00575783 (W 0.00424385) | 2.29553 ± 0.00806567 (W 0.00302583) | · |  | 1.56363 ± 0.0066224 (W 0.00520159) | 2.754 ± 0.0116749 (W 0.00319298) | 🔵 faer-fork 1.76× faster than `lapack-aocl` |  | 1.47221 ± 0.00609568 (W 0.00435919) | 2.94852 ± 0.0129815 (W 0.00455235) | 🔵 faer-fork 2.00× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 2.39451 ± 0.00517055 (W 0.00486183) | - | - | `*` one row has no measurement here | 1.56554 ± 0.00491531 (W 0.00566123) | - | - | `*` one row has no measurement here | 1.47309 ± 0.00593122 (W 0.00515284) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 101.125 ± 0.142266 (W 0.310644) | 122.294 ± 1.31798 (W 0.733152) | 🔵 faer-fork 1.21× faster than `lapack-aocl` |  | 40.3511 ± 0.118956 (W 0.0516749) | 59.4386 ± 0.133628 (W 0.137875) | 🔵 faer-fork 1.47× faster than `lapack-aocl` |  | 31.4199 ± 0.101905 (W 0.0510528) | 47.3922 ± 0.144366 (W 0.31754) | 🔵 faer-fork 1.51× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 100.993 ± 0.27713 (W 0.124372) | - | - | `*` one row has no measurement here | 40.4258 ± 0.0928032 (W 0.0983257) | - | - | `*` one row has no measurement here | 31.4422 ± 0.0522906 (W 0.0489607) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 113.441 ± 1.02445 (W 0.416385) | 248.25 ± 0.56137 (W 0.82109) | 🔵 faer-fork 2.19× faster than `lapack-aocl` |  | 52.4392 ± 0.184291 (W 0.0898669) | 179.035 ± 0.556944 (W 0.507113) | 🔵 faer-fork 3.41× faster than `lapack-aocl` |  | 43.3123 ± 0.984914 (W 0.0838796) | 197.613 ± 7.46038 (W 11.9128) | 🔵 faer-fork 4.56× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 113.195 ± 0.958724 (W 0.283188) | - | - | `*` one row has no measurement here | 52.448 ± 0.136219 (W 0.0867691) | - | - | `*` one row has no measurement here | 43.2528 ± 0.0865436 (W 0.0729069) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.50458 ± 0.0165875 (W 0.00563396) | 4.40081 ± 0.114249 (W 0.0105229) | 🔵 faer-fork 1.76× faster than `lapack-aocl` | `!` between-start range over 5% | 1.6521 ± 0.00618085 (W 0.00471416) | 4.71975 ± 0.0357464 (W 0.00963112) | 🔵 faer-fork 2.86× faster than `lapack-aocl` |  | 1.55236 ± 0.00493215 (W 0.00387503) | 5.06759 ± 0.0669353 (W 0.0104258) | 🔵 faer-fork 3.26× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 2.50833 ± 0.0074006 (W 0.00362709) | - | - | `*` one row has no measurement here | 1.64491 ± 0.00772865 (W 0.00396324) | - | - | `*` one row has no measurement here | 1.55732 ± 0.017348 (W 0.00522451) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.217013 ± 0.000989149 (W 0.00131914) | 0.233586 ± 0.00116642 (W 0.00151462) | 🔵 faer-fork 1.08× faster than `lapack-aocl` |  | 0.212702 ± 0.000728068 (W 0.00132577) | 0.23248 ± 0.001646 (W 0.00166108) | 🔵 faer-fork 1.09× faster than `lapack-aocl` |  | 0.212485 ± 0.0032408 (W 0.00140623) | 0.233986 ± 0.00192055 (W 0.00208649) | 🔵 faer-fork 1.10× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.220075 ± 0.00202123 (W 0.00150045) | - | - | `*` one row has no measurement here | 0.214811 ± 0.00127126 (W 0.00155121) | - | - | `*` one row has no measurement here | 0.213635 ± 0.000963978 (W 0.00100755) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 1.00725 ± 0.00416366 (W 0.00135488) | 0.96124 ± 0.00421796 (W 0.00115734) | · |  | 0.730635 ± 0.00528037 (W 0.00236454) | 0.973145 ± 0.00446462 (W 0.00123047) | 🔵 faer-fork 1.33× faster than `lapack-aocl` |  | 0.719453 ± 0.00313367 (W 0.00323049) | 0.968458 ± 0.00833874 (W 0.0016834) | 🔵 faer-fork 1.35× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 1.0082 ± 0.00638807 (W 0.00214257) | - | - | `*` one row has no measurement here | 0.734436 ± 0.00235391 (W 0.002512) | - | - | `*` one row has no measurement here | 0.721525 ± 0.00273546 (W 0.00319153) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.4707 ± 0.010594 (W 0.00381378) | 2.60294 ± 0.00816324 (W 0.00406151) | 🔵 faer-fork 1.05× faster than `lapack-aocl` |  | 1.55891 ± 0.0049696 (W 0.00372641) | 2.18078 ± 0.00767804 (W 0.00759173) | 🔵 faer-fork 1.40× faster than `lapack-aocl` |  | 1.49288 ± 0.00530772 (W 0.00332735) | 2.2405 ± 0.00592217 (W 0.00952127) | 🔵 faer-fork 1.50× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 2.46506 ± 0.00942663 (W 0.00455972) | - | - | `*` one row has no measurement here | 1.56918 ± 0.0080341 (W 0.00421106) | - | - | `*` one row has no measurement here | 1.49993 ± 0.00254622 (W 0.00247229) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 4.84659 ± 0.0144883 (W 0.00675788) | 5.44753 ± 0.0155188 (W 0.00834303) | 🔵 faer-fork 1.12× faster than `lapack-aocl` |  | 2.71678 ± 0.00921661 (W 0.00917282) | 5.18594 ± 0.0583546 (W 2.22039) | 🔵 faer-fork 1.91× faster than `lapack-aocl` (marginal: spread 0.90 of the difference) |  | 2.5202 ± 0.0296454 (W 0.00495237) | 6.82116 ± 0.462603 (W 4.19466) | 🔵 faer-fork 2.71× faster than `lapack-aocl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 4.84679 ± 0.0152013 (W 0.00429634) | - | - | `*` one row has no measurement here | 2.73564 ± 0.0102657 (W 0.00421921) | - | - | `*` one row has no measurement here | 2.52434 ± 0.0353856 (W 0.00597683) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 29.7971 ± 0.105482 (W 0.0422466) | 35.6335 ± 0.181495 (W 0.0449098) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  | 12.9115 ± 0.0564708 (W 0.02607) | 22.0676 ± 0.126405 (W 2.13726) | 🔵 faer-fork 1.71× faster than `lapack-aocl` |  | 10.6797 ± 0.14169 (W 0.0160659) | 21.779 ± 3.18477 (W 4.11517) | 🔵 faer-fork 2.04× faster than `lapack-aocl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 29.847 ± 0.114437 (W 0.0321552) | - | - | `*` one row has no measurement here | 12.9959 ± 0.0695941 (W 0.0199746) | - | - | `*` one row has no measurement here | 10.7346 ± 0.163904 (W 0.0202166) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 196.58 ± 0.345467 (W 0.553757) | 222.391 ± 4.00596 (W 0.735823) | 🔵 faer-fork 1.13× faster than `lapack-aocl` |  | 69.1307 ± 0.219454 (W 0.0510626) | 109.356 ± 0.486524 (W 0.420693) | 🔵 faer-fork 1.58× faster than `lapack-aocl` |  | 49.3796 ± 2.08575 (W 0.0494399) | 90.3506 ± 7.80295 (W 0.155617) | 🔵 faer-fork 1.83× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 197.221 ± 0.853608 (W 0.307785) | - | - | `*` one row has no measurement here | 69.4772 ± 0.19691 (W 0.0735641) | - | - | `*` one row has no measurement here | 49.5445 ± 2.28513 (W 0.0709867) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 5.33144 ± 0.0171499 (W 0.00424939) | 5.57021 ± 0.0326045 (W 0.00897488) | · |  | 2.57112 ± 0.00984559 (W 0.00558823) | 5.70875 ± 0.0321328 (W 0.0108596) | 🔵 faer-fork 2.22× faster than `lapack-aocl` |  | 2.18316 ± 0.0063145 (W 0.00425262) | 5.91924 ± 0.0182766 (W 0.00863987) | 🔵 faer-fork 2.71× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 5.35724 ± 0.0134404 (W 0.00796399) | - | - | `*` one row has no measurement here | 2.59727 ± 0.0128511 (W 0.00646148) | - | - | `*` one row has no measurement here | 2.20888 ± 0.0512586 (W 0.00406982) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 260.967 ± 0.696243 (W 0.377535) | 314.123 ± 4.05939 (W 1.19343) | 🔵 faer-fork 1.20× faster than `lapack-aocl` |  | 86.7745 ± 0.188651 (W 0.0856472) | 133.138 ± 3.3689 (W 3.95975) | 🔵 faer-fork 1.53× faster than `lapack-aocl` | `!` between-start range over 5% | 61.3677 ± 0.0841342 (W 0.0625882) | 128.753 ± 7.10313 (W 16.7428) | 🔵 faer-fork 2.10× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 261.51 ± 0.765453 (W 6.45242) | - | - | `*` one row has no measurement here | 87.4301 ± 0.0898229 (W 0.24143) | - | - | `*` one row has no measurement here | 62.1124 ± 0.15703 (W 0.135456) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 273.191 ± 0.763111 (W 0.56989) | 591.185 ± 1.59868 (W 0.960786) | 🔵 faer-fork 2.16× faster than `lapack-aocl` |  | 99.5645 ± 0.192903 (W 0.100111) | 363.511 ± 0.78157 (W 0.743969) | 🔵 faer-fork 3.65× faster than `lapack-aocl` |  | 74.4463 ± 0.0771656 (W 0.0740524) | 363.973 ± 6.58449 (W 19.0224) | 🔵 faer-fork 4.89× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 273.565 ± 0.715941 (W 5.8725) | - | - | `*` one row has no measurement here | 100.147 ± 0.135891 (W 0.221235) | - | - | `*` one row has no measurement here | 75.0406 ± 0.194933 (W 0.0915134) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 5.45098 ± 0.0178297 (W 0.00841698) | 9.73571 ± 0.158306 (W 0.0157925) | 🔵 faer-fork 1.79× faster than `lapack-aocl` |  | 2.70917 ± 0.0295526 (W 0.00532863) | 9.58494 ± 0.116513 (W 0.0180534) | 🔵 faer-fork 3.54× faster than `lapack-aocl` |  | 2.3252 ± 0.0170987 (W 0.00702818) | 10.0269 ± 0.0948387 (W 0.0250107) | 🔵 faer-fork 4.31× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 5.47364 ± 0.0211741 (W 0.00502797) | - | - | `*` one row has no measurement here | 2.72169 ± 0.0110707 (W 0.00518106) | - | - | `*` one row has no measurement here | 2.35143 ± 0.0102633 (W 0.00627316) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.141158 ± 0.000982117 (W 0.00103159) | 0.154744 ± 0.0017375 (W 0.00115988) | 🔵 faer-fork 1.10× faster than `lapack-aocl` |  | 0.102253 ± 0.000442775 (W 0.000325811) | 0.155031 ± 0.000594482 (W 0.00149074) | 🔵 faer-fork 1.52× faster than `lapack-aocl` |  | 0.097094 ± 0.000389172 (W 0.000268859) | 0.154714 ± 0.00176229 (W 0.000918187) | 🔵 faer-fork 1.59× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.142207 ± 0.00763209 (W 0.00134534) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.102588 ± 0.000474824 (W 0.000294805) | - | - | `*` one row has no measurement here | 0.0988005 ± 0.000785842 (W 0.000420618) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.733147 ± 0.00304604 (W 0.00166805) | 0.712703 ± 0.0042068 (W 0.00210883) | · |  | 0.43199 ± 0.00176492 (W 0.00187822) | 0.725554 ± 0.00425223 (W 0.00330518) | 🔵 faer-fork 1.68× faster than `lapack-aocl` |  | 0.321843 ± 0.0058837 (W 0.00823254) | 0.728878 ± 0.00234208 (W 0.0066834) | 🔵 faer-fork 2.26× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.738252 ± 0.00263026 (W 0.00181069) | - | - | `*` one row has no measurement here | 0.433184 ± 0.00138187 (W 0.00234948) | - | - | `*` one row has no measurement here | 0.323538 ± 0.00804954 (W 0.00416545) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 1.79055 ± 0.00646569 (W 0.00305961) | 1.8053 ± 0.0107908 (W 0.00275269) | · |  | 0.917914 ± 0.00427779 (W 0.00352777) | 1.82485 ± 0.0182813 (W 0.00562339) | 🔵 faer-fork 1.99× faster than `lapack-aocl` |  | 0.681741 ± 0.00378153 (W 0.0026369) | 1.8947 ± 0.00855114 (W 0.00921695) | 🔵 faer-fork 2.78× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 1.79707 ± 0.00547001 (W 0.00208176) | - | - | `*` one row has no measurement here | 0.921299 ± 0.00428138 (W 0.00310178) | - | - | `*` one row has no measurement here | 0.685393 ± 0.00312448 (W 0.015242) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 3.55348 ± 0.00959372 (W 0.00639765) | 3.55728 ± 0.0124488 (W 0.00344406) | · |  | 1.93328 ± 0.00740845 (W 0.00330077) | 3.81573 ± 0.0197571 (W 0.00541733) | 🔵 faer-fork 1.97× faster than `lapack-aocl` |  | 1.30772 ± 0.0116141 (W 0.00338619) | 4.04833 ± 0.0860112 (W 0.00901464) | 🔵 faer-fork 3.10× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 3.54608 ± 0.00998178 (W 0.00664007) | - | - | `*` one row has no measurement here | 1.93321 ± 0.00657236 (W 0.00221374) | - | - | `*` one row has no measurement here | 1.30643 ± 0.0144943 (W 0.00247802) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 18.0765 ± 0.082179 (W 0.0361159) | 20.2247 ± 0.11813 (W 0.0268323) | 🔵 faer-fork 1.12× faster than `lapack-aocl` |  | 7.85576 ± 0.0219952 (W 0.00687225) | 21.6209 ± 0.698375 (W 0.0231876) | 🔵 faer-fork 2.75× faster than `lapack-aocl` | `!` between-start range over 5% | 5.35403 ± 0.0671033 (W 0.00781279) | 22.5694 ± 0.635361 (W 0.0410807) | 🔵 faer-fork 4.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 18.072 ± 0.0527972 (W 0.020853) | - | - | `*` one row has no measurement here | 7.89445 ± 0.0220881 (W 0.00794263) | - | - | `*` one row has no measurement here | 5.36044 ± 0.0739861 (W 0.00723869) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 106.537 ± 0.278295 (W 0.191257) | 139.087 ± 1.68111 (W 0.313439) | 🔵 faer-fork 1.31× faster than `lapack-aocl` |  | 39.63 ± 0.0717939 (W 0.0325521) | 81.4426 ± 0.180466 (W 0.116345) | 🔵 faer-fork 2.06× faster than `lapack-aocl` |  | 24.9541 ± 0.269234 (W 0.0238631) | 73.5607 ± 7.75379 (W 0.0771278) | 🔵 faer-fork 2.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 106.701 ± 0.228632 (W 0.168706) | - | - | `*` one row has no measurement here | 39.7295 ± 0.0921634 (W 0.035564) | - | - | `*` one row has no measurement here | 25.0163 ± 0.307667 (W 0.0274963) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.028307 ± 7.88188e-05 (W 8.08394e-05) | - | - | `*` one row has no measurement here | 0.0152235 ± 0.000167592 (W 0.000192593) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011246 ± 0.000120217 (W 0.000192477) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0282675 ± 0.000163075 (W 7.91733e-05) | - | - | `*` one row has no measurement here | 0.015163 ± 0.000169878 (W 0.000196734) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011151 ± 7.06333e-05 (W 8.71104e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.158595 ± 0.000832158 (W 0.000975337) | - | - | `*` one row has no measurement here | 0.061061 ± 0.000306485 (W 0.000173445) | - | - | `*` one row has no measurement here | 0.0376845 ± 0.000237969 (W 0.000394704) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.158253 ± 0.000731294 (W 0.00103007) | - | - | `*` one row has no measurement here | 0.0611005 ± 0.000352261 (W 0.000352987) | - | - | `*` one row has no measurement here | 0.0376195 ± 0.000383976 (W 0.000379033) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.464003 ± 0.00256084 (W 0.0017332) | - | - | `*` one row has no measurement here | 0.150815 ± 0.000527992 (W 0.000921117) | - | - | `*` one row has no measurement here | 0.08614 ± 0.000628485 (W 0.000764206) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.464327 ± 0.00186495 (W 0.00230142) | - | - | `*` one row has no measurement here | 0.15085 ± 0.000406593 (W 0.000896204) | - | - | `*` one row has no measurement here | 0.086722 ± 0.000376995 (W 0.00126368) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 1.03443 ± 0.00506332 (W 0.00403464) | - | - | `*` one row has no measurement here | 0.285262 ± 0.0006382 (W 0.00125231) | - | - | `*` one row has no measurement here | 0.182056 ± 0.001487 (W 0.00107145) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 1.03606 ± 0.00308336 (W 0.00246938) | - | - | `*` one row has no measurement here | 0.285052 ± 0.00153667 (W 0.00133105) | - | - | `*` one row has no measurement here | 0.181561 ± 0.00148683 (W 0.00108718) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 7.42309 ± 0.0206152 (W 0.0097968) | - | - | `*` one row has no measurement here | 1.93887 ± 0.00248406 (W 0.00450948) | - | - | `*` one row has no measurement here | 1.02068 ± 0.0577968 (W 0.00299988) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 7.43266 ± 0.0187782 (W 0.0122256) | - | - | `*` one row has no measurement here | 1.93769 ± 0.00568749 (W 0.0031668) | - | - | `*` one row has no measurement here | 1.023 ± 0.049522 (W 0.00257303) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 56.3498 ± 0.127526 (W 0.342041) | - | - | `*` one row has no measurement here | 14.6418 ± 0.0303 (W 0.0194427) | - | - | `*` one row has no measurement here | 8.07943 ± 0.449593 (W 0.0691323) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 56.5044 ± 0.139431 (W 0.131738) | - | - | `*` one row has no measurement here | 14.6555 ± 0.0315589 (W 0.0289749) | - | - | `*` one row has no measurement here | 8.04889 ± 0.524418 (W 0.0924399) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 2.25673 ± 0.0103217 (W 0.00271977) | - | - | `*` one row has no measurement here | 0.643395 ± 0.00217428 (W 0.00355634) | - | - | `*` one row has no measurement here | 0.373617 ± 0.00186609 (W 0.00426474) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 2.25697 ± 0.00696029 (W 0.00574625) | - | - | `*` one row has no measurement here | 0.641796 ± 0.00315095 (W 0.00240676) | - | - | `*` one row has no measurement here | 0.375088 ± 0.00306848 (W 0.0035727) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 138.31 ± 0.353 (W 0.190713) | - | - | `*` one row has no measurement here | 39.1431 ± 0.0614375 (W 0.0808116) | - | - | `*` one row has no measurement here | 25.993 ± 0.898922 (W 1.05753) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 138.494 ± 0.407869 (W 0.129157) | - | - | `*` one row has no measurement here | 39.1276 ± 0.0569335 (W 0.0449884) | - | - | `*` one row has no measurement here | 25.8369 ± 0.604623 (W 1.04719) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0062465 ± 5.10516e-05 (W 6.95587e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006377 ± 8.05492e-05 (W 4.66258e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006337 ± 5.76903e-05 (W 6.27378e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00814 ± 0.000114174 (W 0.000140225) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008235 ± 7.78471e-05 (W 9.50555e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0082955 ± 6.15326e-05 (W 0.000111565) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.019982 ± 0.000135145 (W 8.62123e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.020423 ± 0.000160264 (W 0.00013899) | - | - | `*` one row has no measurement here | 0.020403 ± 0.000225635 (W 9.96212e-05) | - | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.0260835 ± 8.74835e-05 (W 0.000529846) | - | - | `*` one row has no measurement here | 0.0261795 ± 0.000177182 (W 0.000258553) | - | - | `*` one row has no measurement here | 0.02631 ± 0.000121283 (W 0.000175084) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.043757 ± 0.000261036 (W 0.00013243) | - | - | `*` one row has no measurement here | 0.0531245 ± 0.000776798 (W 0.0013882) | - | - | `*` one row has no measurement here | 0.0641815 ± 0.00128417 (W 0.00184427) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.057432 ± 0.000411349 (W 0.000812377) | - | - | `*` one row has no measurement here | 0.055237 ± 0.000571956 (W 0.000525535) | - | - | `*` one row has no measurement here | 0.055448 ± 0.00012605 (W 0.000380882) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075863 ± 0.000456289 (W 0.000193407) | - | - | `*` one row has no measurement here | 0.0973935 ± 0.00179024 (W 0.00152855) | - | - | `*` one row has no measurement here | 0.106522 ± 0.00133091 (W 0.00259139) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099636 ± 0.000736103 (W 0.000425991) | - | - | `*` one row has no measurement here | 0.091292 ± 0.000738143 (W 0.000875728) | - | - | `*` one row has no measurement here | 0.0924855 ± 0.000426167 (W 0.000759574) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.363382 ± 0.00126345 (W 0.00177565) | - | - | `*` one row has no measurement here | 0.304801 ± 0.00242564 (W 0.00245166) | - | - | `*` one row has no measurement here | 0.249942 ± 0.00357302 (W 0.00181549) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.584601 ± 0.00300298 (W 0.00284389) | - | - | `*` one row has no measurement here | 0.463334 ± 0.00124707 (W 0.00275192) | - | - | `*` one row has no measurement here | 0.454774 ± 0.0417593 (W 0.00240372) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.10413 ± 0.00469168 (W 0.00283799) | - | - | `*` one row has no measurement here | 1.27868 ± 0.0116009 (W 0.00421195) | - | - | `*` one row has no measurement here | 0.966266 ± 0.0348246 (W 0.00453037) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.202 ± 0.0122389 (W 0.00630386) | - | - | `*` one row has no measurement here | 2.02288 ± 0.00743332 (W 0.00613915) | - | - | `*` one row has no measurement here | 1.86374 ± 0.290597 (W 0.00801323) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.319097 ± 0.00186257 (W 0.00200792) | - | - | `*` one row has no measurement here | 0.222682 ± 0.00120774 (W 0.00169737) | - | - | `*` one row has no measurement here | 0.196572 ± 0.00099572 (W 0.0023128) | - | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.258988 ± 0.00146593 (W 0.0016648) | - | - | `*` one row has no measurement here | 0.251206 ± 0.000967752 (W 0.00189412) | - | - | `*` one row has no measurement here | 0.24514 ± 0.00103816 (W 0.00109593) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 7.68922 ± 0.0403004 (W 0.0116763) | - | - | `*` one row has no measurement here | 3.96747 ± 0.0176668 (W 0.0243177) | - | - | `*` one row has no measurement here | 2.8954 ± 0.0869854 (W 0.0177784) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 8.54167 ± 0.0974841 (W 0.0970907) | - | - | `*` one row has no measurement here | 5.47349 ± 0.122159 (W 0.111071) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.98653 ± 0.0484171 (W 0.121904) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 6.19866 ± 0.045627 (W 0.00777416) | - | - | `*` one row has no measurement here | 1.98952 ± 0.00833023 (W 0.00606906) | - | - | `*` one row has no measurement here | 1.29351 ± 0.00672715 (W 0.00921319) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.29816 ± 0.0320285 (W 0.0457096) | - | - | `*` one row has no measurement here | 4.13141 ± 0.0318091 (W 0.0473004) | - | - | `*` one row has no measurement here | 3.31397 ± 0.0487662 (W 0.0397218) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.180968 ± 0.00100737 (W 0.00138516) | - | - | `*` one row has no measurement here | 0.0811205 ± 0.000543123 (W 0.000701977) | - | - | `*` one row has no measurement here | 0.0661915 ± 0.000240986 (W 0.000754162) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.360469 ± 0.00234044 (W 0.00198061) | - | - | `*` one row has no measurement here | 0.193347 ± 0.000517627 (W 0.00218332) | - | - | `*` one row has no measurement here | 0.167083 ± 0.00337682 (W 0.0011546) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0099085 ± 0.000112073 (W 2.96165e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011141 ± 0.00011834 (W 6.58236e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0110205 ± 0.000138959 (W 3.83138e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0130395 ± 9.99608e-05 (W 6.94887e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0143165 ± 0.000207722 (W 0.000105256) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.014337 ± 0.00011258 (W 6.86416e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.039815 ± 0.000293639 (W 8.95328e-05) | - | - | `*` one row has no measurement here | 0.043628 ± 0.00123218 (W 0.000119425) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0423295 ± 7.44177e-05 (W 0.00012991) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.048502 ± 0.000456917 (W 0.000119772) | - | - | `*` one row has no measurement here | 0.051526 ± 0.000246167 (W 0.000151931) | - | - | `*` one row has no measurement here | 0.051717 ± 0.000119627 (W 0.00018162) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.0981725 ± 0.00108361 (W 0.00109353) | - | - | `*` one row has no measurement here | 0.107021 ± 0.000854607 (W 0.000688081) | - | - | `*` one row has no measurement here | 0.104345 ± 0.00110365 (W 0.000720785) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.115694 ± 0.000399582 (W 0.00104009) | - | - | `*` one row has no measurement here | 0.121036 ± 0.000383194 (W 0.000598148) | - | - | `*` one row has no measurement here | 0.122109 ± 0.000826216 (W 0.000294795) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.272774 ± 0.00155623 (W 0.00142361) | - | - | `*` one row has no measurement here | 0.23626 ± 0.00155429 (W 0.00125607) | - | - | `*` one row has no measurement here | 0.238085 ± 0.00137995 (W 0.00143289) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.239549 ± 0.00101677 (W 0.00128477) | - | - | `*` one row has no measurement here | 0.246094 ± 0.00246448 (W 0.00137068) | - | - | `*` one row has no measurement here | 0.25563 ± 0.00195563 (W 0.00142327) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.48665 ± 0.00785147 (W 0.00520369) | - | - | `*` one row has no measurement here | 1.1272 ± 0.00626907 (W 0.00505179) | - | - | `*` one row has no measurement here | 1.08061 ± 0.0457625 (W 0.00658626) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.45817 ± 0.00727292 (W 0.00461067) | - | - | `*` one row has no measurement here | 1.27759 ± 0.00224618 (W 0.00609413) | - | - | `*` one row has no measurement here | 1.27172 ± 0.0383638 (W 0.00585638) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 12.2872 ± 0.0934311 (W 0.035076) | - | - | `*` one row has no measurement here | 7.35909 ± 0.019428 (W 0.0199808) | - | - | `*` one row has no measurement here | 6.72938 ± 0.0289301 (W 0.0166505) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 12.2604 ± 0.087861 (W 0.0301242) | - | - | `*` one row has no measurement here | 8.08645 ± 0.0240591 (W 0.0279532) | - | - | `*` one row has no measurement here | 7.61901 ± 0.275559 (W 0.02229) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.702722 ± 0.00241657 (W 0.00227493) | - | - | `*` one row has no measurement here | 0.46034 ± 0.00497683 (W 0.00321503) | - | - | `*` one row has no measurement here | 0.444036 ± 0.00281534 (W 0.00341567) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.564325 ± 0.0129589 (W 0.00254564) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.486645 ± 0.00336136 (W 0.0038683) | - | - | `*` one row has no measurement here | 0.495768 ± 0.0772687 (W 0.00418272) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 26.3027 ± 0.211628 (W 0.0654231) | - | - | `*` one row has no measurement here | 9.6738 ± 0.0457056 (W 0.0275039) | - | - | `*` one row has no measurement here | 7.00248 ± 0.0314419 (W 0.0159285) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 23.9565 ± 0.072927 (W 0.0752489) | - | - | `*` one row has no measurement here | 11.0256 ± 0.0503119 (W 0.0595468) | - | - | `*` one row has no measurement here | 8.92251 ± 0.0595894 (W 0.0499888) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 24.4531 ± 0.0816939 (W 0.0370609) | - | - | `*` one row has no measurement here | 9.09731 ± 0.0283133 (W 0.010814) | - | - | `*` one row has no measurement here | 6.70371 ± 0.0232418 (W 0.0139221) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 37.9284 ± 0.206982 (W 0.0866225) | - | - | `*` one row has no measurement here | 19.335 ± 0.070612 (W 0.0711963) | - | - | `*` one row has no measurement here | 16.1371 ± 0.0965207 (W 0.0408258) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.478627 ± 0.00291875 (W 0.00319235) | - | - | `*` one row has no measurement here | 0.35608 ± 0.00936722 (W 0.00228553) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.360318 ± 0.00300376 (W 0.00278697) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.979316 ± 0.00783692 (W 0.00305103) | - | - | `*` one row has no measurement here | 0.635655 ± 0.00386521 (W 0.00275538) | - | - | `*` one row has no measurement here | 0.650891 ± 0.00376781 (W 0.00629001) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003306 ± 4.14427e-05 (W 3.45586e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003266 ± 5.48103e-05 (W 3.14062e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003286 ± 7.28469e-05 (W 4.61093e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.002585 ± 5.10702e-05 (W 5.1535e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002645 ± 1.60208e-05 (W 3.91515e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0025795 ± 7.17786e-05 (W 4.96113e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.013766 ± 0.000161514 (W 5.972e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01361 ± 0.000836977 (W 6.01801e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013811 ± 0.000803232 (W 2.51442e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.010004 ± 5.86777e-05 (W 6.42541e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0101035 ± 7.43846e-05 (W 4.73017e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010013 ± 4.88085e-05 (W 7.61039e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.026034 ± 0.000522766 (W 0.000123996) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.026008 ± 0.000758419 (W 9.90912e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0267745 ± 0.000888014 (W 6.52773e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.0209885 ± 0.000508724 (W 0.00011265) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.021425 ± 0.000523547 (W 8.7787e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0213345 ± 0.000860258 (W 0.000120601) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.047612 ± 0.00114399 (W 0.000742042) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.04274 ± 0.0016372 (W 0.000217192) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0441515 ± 0.000927297 (W 0.000189633) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.039987 ± 0.0013693 (W 0.000121742) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0364585 ± 0.00138819 (W 0.00037843) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.03789 ± 0.000388875 (W 0.000300533) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.219008 ± 0.000976079 (W 0.00149486) | - | - | `*` one row has no measurement here | 0.147834 ± 0.00176923 (W 0.00111319) | - | - | `*` one row has no measurement here | 0.141132 ± 0.00236295 (W 0.00113111) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.229967 ± 0.00106728 (W 0.00250176) | - | - | `*` one row has no measurement here | 0.168917 ± 0.00100416 (W 0.00241899) | - | - | `*` one row has no measurement here | 0.166948 ± 0.00416945 (W 0.0018697) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.38133 ± 0.0100211 (W 0.00739246) | - | - | `*` one row has no measurement here | 0.664908 ± 0.00816938 (W 0.00409407) | - | - | `*` one row has no measurement here | 0.574246 ± 0.00715789 (W 0.00535285) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.30943 ± 0.00573005 (W 0.00270552) | - | - | `*` one row has no measurement here | 0.696705 ± 0.00321616 (W 0.00327818) | - | - | `*` one row has no measurement here | 0.612105 ± 0.0508011 (W 0.00222076) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000741 ± 1.88724e-05 (W 4.34434e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.000962 ± 2.75681e-05 (W 2.42108e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0009615 ± 1.09621e-05 (W 2.50998e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001553 ± 2.75681e-05 (W 3.73911e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001999 ± 3.41199e-05 (W 4.23458e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0019985 ± 3.73577e-05 (W 3.58076e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0025845 ± 2.32436e-05 (W 4.36243e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003386 ± 3.75433e-05 (W 3.69648e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003316 ± 1.83485e-05 (W 3.55567e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0034215 ± 4.11214e-05 (W 4.74238e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0046385 ± 0.000787384 (W 3.39644e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.004453 ± 5.4037e-05 (W 3.48365e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0089315 ± 5.30685e-05 (W 6.44671e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011386 ± 6.64071e-05 (W 7.49339e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010955 ± 6.1418e-05 (W 6.86481e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.024925 ± 0.000225264 (W 0.000182437) | - | - | `*` one row has no measurement here | 0.0259735 ± 0.000294467 (W 0.000169255) | - | - | `*` one row has no measurement here | 0.0244055 ± 0.000352355 (W 0.000122427) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007003 ± 0.000281393 (W 4.75549e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.007604 ± 7.79241e-05 (W 4.52904e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007509 ± 9.9482e-05 (W 3.37145e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009448 ± 0.000317649 (W 7.98649e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.009979 ± 6.77065e-05 (W 0.000128371) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010129 ± 0.000133612 (W 0.000115555) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0194015 ± 0.000129019 (W 8.24723e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.020744 ± 0.000205246 (W 8.41963e-05) | - | - | `*` one row has no measurement here | 0.0208385 ± 7.69998e-05 (W 9.29621e-05) | - | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.0277125 ± 0.000171204 (W 0.000105403) | - | - | `*` one row has no measurement here | 0.028659 ± 0.000233474 (W 0.000152137) | - | - | `*` one row has no measurement here | 0.028749 ± 0.000232578 (W 9.18425e-05) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.040166 ± 0.000195058 (W 0.000112854) | - | - | `*` one row has no measurement here | 0.045566 ± 0.000772334 (W 0.000836419) | - | - | `*` one row has no measurement here | 0.053431 ± 0.000913318 (W 0.00158482) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056686 ± 0.000208854 (W 0.000149833) | - | - | `*` one row has no measurement here | 0.0577925 ± 0.000398917 (W 0.000604423) | - | - | `*` one row has no measurement here | 0.0579685 ± 0.00036261 (W 0.000589411) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.068105 ± 0.000157022 (W 0.000127736) | - | - | `*` one row has no measurement here | 0.07564 ± 0.000847514 (W 0.00138651) | - | - | `*` one row has no measurement here | 0.082593 ± 0.00167929 (W 0.00201587) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.100998 ± 0.000521741 (W 0.00107393) | - | - | `*` one row has no measurement here | 0.096787 ± 0.0013995 (W 0.000925375) | - | - | `*` one row has no measurement here | 0.0975785 ± 0.00109966 (W 0.000577887) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.329242 ± 0.00165352 (W 0.00158552) | - | - | `*` one row has no measurement here | 0.298528 ± 0.000820197 (W 0.0028436) | - | - | `*` one row has no measurement here | 0.255398 ± 0.00267 (W 0.00228784) | - | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.467466 ± 0.00118243 (W 0.00195036) | - | - | `*` one row has no measurement here | 0.473615 ± 0.00228043 (W 0.00310809) | - | - | `*` one row has no measurement here | 0.462529 ± 0.0423668 (W 0.00236361) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.96251 ± 0.00680785 (W 0.00517481) | - | - | `*` one row has no measurement here | 1.21885 ± 0.00423885 (W 0.00496246) | - | - | `*` one row has no measurement here | 0.915318 ± 0.0324504 (W 0.00344822) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.62142 ± 0.00949374 (W 0.00747539) | - | - | `*` one row has no measurement here | 2.01164 ± 0.0110194 (W 0.00701406) | - | - | `*` one row has no measurement here | 1.85455 ± 0.294869 (W 0.00505775) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02077 ± 0.000124905 (W 0.000116721) | - | - | `*` one row has no measurement here | 0.021661 ± 0.000141511 (W 8.26514e-05) | - | - | `*` one row has no measurement here | 0.0216955 ± 5.73085e-05 (W 7.95211e-05) | - | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.0611475 ± 0.000260017 (W 0.0007096) | - | - | `*` one row has no measurement here | 0.0689535 ± 0.000264138 (W 0.00011853) | - | - | `*` one row has no measurement here | 0.0685175 ± 0.000249828 (W 0.000206435) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.116176 ± 0.000478981 (W 0.000235816) | - | - | `*` one row has no measurement here | 0.133859 ± 0.00102394 (W 0.00117301) | - | - | `*` one row has no measurement here | 0.126449 ± 0.00052305 (W 0.00043784) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.193601 ± 0.0013745 (W 0.00122746) | - | - | `*` one row has no measurement here | 0.1982 ± 0.000792525 (W 0.00131257) | - | - | `*` one row has no measurement here | 0.186217 ± 0.000552249 (W 0.00139116) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.08184 ± 0.00414748 (W 0.00123547) | - | - | `*` one row has no measurement here | 0.542903 ± 0.00332742 (W 0.002219) | - | - | `*` one row has no measurement here | 0.501154 ± 0.00376822 (W 0.00249557) | - | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 5.35255 ± 0.0139471 (W 0.00750714) | - | - | `*` one row has no measurement here | 2.2451 ± 0.00773821 (W 0.00288502) | - | - | `*` one row has no measurement here | 1.46277 ± 0.0339434 (W 0.00550025) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.71043 ± 0.00257373 (W 0.00238711) | - | - | `*` one row has no measurement here | 0.464343 ± 0.00191502 (W 0.0020609) | - | - | `*` one row has no measurement here | 0.438436 ± 0.00128315 (W 0.0021033) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 18.876 ± 0.161883 (W 0.0385911) | - | - | `*` one row has no measurement here | 7.97717 ± 0.0424929 (W 0.0161117) | - | - | `*` one row has no measurement here | 5.87167 ± 0.0561815 (W 0.0220968) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 16.1037 ± 0.133874 (W 0.0172586) | - | - | `*` one row has no measurement here | 6.55343 ± 0.0310172 (W 0.0310527) | - | - | `*` one row has no measurement here | 5.04664 ± 0.061523 (W 0.0233498) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.81515 ± 0.00824659 (W 0.00617836) | - | - | `*` one row has no measurement here | 0.577482 ± 0.00488712 (W 0.0039083) | - | - | `*` one row has no measurement here | 0.534512 ± 0.00363027 (W 0.00539719) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.030348 ± 0.000254839 (W 0.000138971) | - | - | `*` one row has no measurement here | 0.031583 ± 0.000175045 (W 0.000107326) | - | - | `*` one row has no measurement here | 0.0317785 ± 0.000145482 (W 0.00013142) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0276865 ± 0.000162588 (W 0.000109905) | - | - | `*` one row has no measurement here | 0.0291485 ± 0.000101966 (W 0.000168818) | - | - | `*` one row has no measurement here | 0.02917 ± 0.000157618 (W 0.00011478) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.0921665 ± 0.000442326 (W 0.000678846) | - | - | `*` one row has no measurement here | 0.099389 ± 0.000382425 (W 0.000363777) | - | - | `*` one row has no measurement here | 0.102591 ± 0.00122354 (W 0.00123449) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.101454 ± 0.000349095 (W 0.000717653) | - | - | `*` one row has no measurement here | 0.10013 ± 0.000602235 (W 0.000374096) | - | - | `*` one row has no measurement here | 0.099561 ± 0.000568284 (W 0.000222251) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.196904 ± 0.000941203 (W 0.00125585) | - | - | `*` one row has no measurement here | 0.200057 ± 0.00197894 (W 0.00243998) | - | - | `*` one row has no measurement here | 0.193482 ± 0.00449042 (W 0.00226836) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.237818 ± 0.000858181 (W 0.00135643) | - | - | `*` one row has no measurement here | 0.195389 ± 0.00079665 (W 0.00149777) | - | - | `*` one row has no measurement here | 0.192029 ± 0.000771317 (W 0.00141997) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.360003 ± 0.00139117 (W 0.00162779) | - | - | `*` one row has no measurement here | 0.287096 ± 0.000382931 (W 0.00162797) | - | - | `*` one row has no measurement here | 0.30137 ± 0.0026718 (W 0.00197907) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.452348 ± 0.00315515 (W 0.0036568) | - | - | `*` one row has no measurement here | 0.328376 ± 0.00277505 (W 0.00336891) | - | - | `*` one row has no measurement here | 0.317476 ± 0.00167892 (W 0.00275662) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.83338 ± 0.00902131 (W 0.00345954) | - | - | `*` one row has no measurement here | 0.7755 ± 0.00234413 (W 0.00238551) | - | - | `*` one row has no measurement here | 0.65795 ± 0.00931927 (W 0.00256082) | - | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.90718 ± 0.00762663 (W 0.00372043) | - | - | `*` one row has no measurement here | 1.0501 ± 0.00294701 (W 0.00337736) | - | - | `*` one row has no measurement here | 0.978695 ± 0.0587788 (W 0.00417556) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 10.6058 ± 0.0687013 (W 0.0210304) | - | - | `*` one row has no measurement here | 3.65822 ± 0.00855264 (W 0.0085672) | - | - | `*` one row has no measurement here | 2.25383 ± 0.0738524 (W 0.00871992) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.962 ± 0.0379474 (W 0.0130338) | - | - | `*` one row has no measurement here | 4.8293 ± 0.0128048 (W 0.00895733) | - | - | `*` one row has no measurement here | 3.58734 ± 0.304954 (W 0.0107783) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.992085 ± 0.00555557 (W 0.00119891) | - | - | `*` one row has no measurement here | 0.565003 ± 0.00197114 (W 0.00330179) | - | - | `*` one row has no measurement here | 0.530094 ± 0.0117869 (W 0.00594596) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.03541 ± 0.00423228 (W 0.00261245) | - | - | `*` one row has no measurement here | 0.743914 ± 0.003567 (W 0.00334738) | - | - | `*` one row has no measurement here | 0.703634 ± 0.0021016 (W 0.00250195) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 37.035 ± 0.282346 (W 0.135195) | - | - | `*` one row has no measurement here | 12.8051 ± 0.0791356 (W 0.0410058) | - | - | `*` one row has no measurement here | 9.15136 ± 0.0402337 (W 0.0268267) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 37.8311 ± 0.0634248 (W 0.19021) | - | - | `*` one row has no measurement here | 17.1629 ± 0.100763 (W 0.214031) | - | - | `*` one row has no measurement here | 13.9492 ± 0.212409 (W 0.127904) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 17.01 ± 0.204567 (W 0.0287745) | - | - | `*` one row has no measurement here | 6.78946 ± 0.0540946 (W 0.0224259) | - | - | `*` one row has no measurement here | 5.20381 ± 0.0532461 (W 0.0187615) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 17.4354 ± 0.0753248 (W 0.108289) | - | - | `*` one row has no measurement here | 6.48159 ± 0.00908168 (W 0.0440832) | - | - | `*` one row has no measurement here | 4.67061 ± 0.0701626 (W 0.0560115) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.838837 ± 0.00273662 (W 0.00532043) | - | - | `*` one row has no measurement here | 0.592311 ± 0.00143245 (W 0.00534803) | - | - | `*` one row has no measurement here | 0.555663 ± 0.0048562 (W 0.00434351) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.605347 ± 0.00254771 (W 0.00303382) | - | - | `*` one row has no measurement here | 0.357993 ± 0.00232586 (W 0.00641708) | - | - | `*` one row has no measurement here | 0.323623 ± 0.00199817 (W 0.00469199) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.046642 ± 0.000292376 (W 0.000197956) | - | - | `*` one row has no measurement here | 0.0475985 ± 0.000403112 (W 0.000127483) | - | - | `*` one row has no measurement here | 0.0477935 ± 0.000288485 (W 0.000151684) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.046603 ± 0.00016924 (W 0.000135259) | - | - | `*` one row has no measurement here | 0.047944 ± 0.000170582 (W 0.000132963) | - | - | `*` one row has no measurement here | 0.04805 ± 0.00042211 (W 0.000108054) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.167553 ± 0.00107502 (W 0.00148458) | - | - | `*` one row has no measurement here | 0.169179 ± 0.00160876 (W 0.000881167) | - | - | `*` one row has no measurement here | 0.169316 ± 0.00116421 (W 0.00137978) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.167351 ± 0.000610924 (W 0.00136609) | - | - | `*` one row has no measurement here | 0.16957 ± 0.00181432 (W 0.0014378) | - | - | `*` one row has no measurement here | 0.170303 ± 0.0012095 (W 0.00155849) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.366428 ± 0.000677772 (W 0.00172429) | - | - | `*` one row has no measurement here | 0.379582 ± 0.000697952 (W 0.00143034) | - | - | `*` one row has no measurement here | 0.379765 ± 0.000841569 (W 0.00165912) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.366464 ± 0.00114617 (W 0.00203781) | - | - | `*` one row has no measurement here | 0.378588 ± 0.00138701 (W 0.00133739) | - | - | `*` one row has no measurement here | 0.379573 ± 0.00224443 (W 0.00137614) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.657741 ± 0.0034829 (W 0.0021101) | - | - | `*` one row has no measurement here | 0.689877 ± 0.00285845 (W 0.00222467) | - | - | `*` one row has no measurement here | 0.710743 ± 0.00146554 (W 0.00170801) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.658339 ± 0.00270954 (W 0.0024288) | - | - | `*` one row has no measurement here | 0.712207 ± 0.00268063 (W 0.00217162) | - | - | `*` one row has no measurement here | 0.709234 ± 0.000958034 (W 0.00147319) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.32846 ± 0.0186858 (W 0.00801986) | - | - | `*` one row has no measurement here | 2.98426 ± 0.0120605 (W 0.00658854) | - | - | `*` one row has no measurement here | 2.98578 ± 0.0136415 (W 0.00552471) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.33576 ± 0.0313411 (W 0.00803074) | - | - | `*` one row has no measurement here | 2.99829 ± 0.0118684 (W 0.00739623) | - | - | `*` one row has no measurement here | 2.96991 ± 0.0140082 (W 0.00491982) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 20.0156 ± 0.0890851 (W 0.0270071) | - | - | `*` one row has no measurement here | 12.3351 ± 0.0491545 (W 0.0246056) | - | - | `*` one row has no measurement here | 11.3085 ± 0.0823509 (W 0.0177798) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 20.0095 ± 0.113754 (W 0.0197744) | - | - | `*` one row has no measurement here | 12.372 ± 0.0252042 (W 0.0234618) | - | - | `*` one row has no measurement here | 11.2902 ± 0.0747174 (W 0.0181489) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.728306 ± 0.00473817 (W 0.0041432) | - | - | `*` one row has no measurement here | 0.675804 ± 0.00478101 (W 0.00391902) | - | - | `*` one row has no measurement here | 0.661766 ± 0.00493371 (W 0.0051625) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.731969 ± 0.00319758 (W 0.0032031) | - | - | `*` one row has no measurement here | 0.674327 ± 0.00427551 (W 0.00348213) | - | - | `*` one row has no measurement here | 0.665145 ± 0.00472314 (W 0.00419944) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 21.789 ± 0.113906 (W 0.038671) | - | - | `*` one row has no measurement here | 14.3428 ± 0.558803 (W 0.0251361) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 12.7808 ± 0.0388632 (W 0.0164958) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 21.8103 ± 0.108969 (W 0.03244) | - | - | `*` one row has no measurement here | 14.3482 ± 0.0390546 (W 0.0193569) | - | - | `*` one row has no measurement here | 12.8007 ± 0.039029 (W 0.0244266) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.604 ± 0.0750462 (W 0.0292903) | - | - | `*` one row has no measurement here | 10.9649 ± 0.0280776 (W 0.017509) | - | - | `*` one row has no measurement here | 9.39557 ± 0.0195414 (W 0.0225321) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.564 ± 0.0779309 (W 0.0223496) | - | - | `*` one row has no measurement here | 10.998 ± 0.0382981 (W 0.0175202) | - | - | `*` one row has no measurement here | 9.40024 ± 0.0366077 (W 0.0279454) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.685588 ± 0.0033634 (W 0.00222094) | - | - | `*` one row has no measurement here | 0.625341 ± 0.00206795 (W 0.00224781) | - | - | `*` one row has no measurement here | 0.613209 ± 0.00244355 (W 0.00157016) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.683487 ± 0.00327544 (W 0.00225886) | - | - | `*` one row has no measurement here | 0.62497 ± 0.00167877 (W 0.00255925) | - | - | `*` one row has no measurement here | 0.611684 ± 0.00256883 (W 0.00183955) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125539 ± 0.00218392 (W 0.00124582) | - | - | `*` one row has no measurement here | 0.128022 ± 0.00222713 (W 0.000255149) | - | - | `*` one row has no measurement here | 0.127443 ± 0.00208299 (W 0.000179773) | - | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126497 ± 0.00116471 (W 0.00118457) | - | - | `*` one row has no measurement here | 0.128315 ± 0.000894695 (W 0.000784412) | - | - | `*` one row has no measurement here | 0.128794 ± 0.00440104 (W 0.000271526) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.524423 ± 0.00213171 (W 0.00220006) | - | - | `*` one row has no measurement here | 0.439787 ± 0.00804269 (W 0.00199554) | - | - | `*` one row has no measurement here | 0.434588 ± 0.00271076 (W 0.00207871) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.52452 ± 0.00121223 (W 0.00204741) | - | - | `*` one row has no measurement here | 0.452765 ± 0.0018715 (W 0.00402276) | - | - | `*` one row has no measurement here | 0.452335 ± 0.0153708 (W 0.00391112) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 1.1946 ± 0.00508219 (W 0.00305063) | - | - | `*` one row has no measurement here | 0.879431 ± 0.00423436 (W 0.00362829) | - | - | `*` one row has no measurement here | 0.869445 ± 0.00535429 (W 0.00300124) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.19475 ± 0.00338973 (W 0.00306637) | - | - | `*` one row has no measurement here | 0.878373 ± 0.00366033 (W 0.00278878) | - | - | `*` one row has no measurement here | 0.874553 ± 0.00280526 (W 0.00331385) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.1442 ± 0.0360515 (W 0.00450047) | - | - | `*` one row has no measurement here | 1.4985 ± 0.00733058 (W 0.00292499) | - | - | `*` one row has no measurement here | 1.49657 ± 0.107914 (W 0.00237801) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 2.14239 ± 0.0315915 (W 0.00542512) | - | - | `*` one row has no measurement here | 1.50399 ± 0.00798297 (W 0.00442022) | - | - | `*` one row has no measurement here | 1.49526 ± 0.0043299 (W 0.00262307) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 9.10666 ± 0.0343627 (W 0.0168783) | - | - | `*` one row has no measurement here | 5.7586 ± 0.0171254 (W 0.009983) | - | - | `*` one row has no measurement here | 5.40896 ± 0.0452411 (W 0.0138033) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 9.15168 ± 0.0373506 (W 0.0179095) | - | - | `*` one row has no measurement here | 5.79258 ± 0.0261589 (W 0.0133548) | - | - | `*` one row has no measurement here | 5.41236 ± 0.0422103 (W 0.00644882) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 49.5745 ± 0.160186 (W 0.0644629) | - | - | `*` one row has no measurement here | 24.5883 ± 0.0457766 (W 0.0276102) | - | - | `*` one row has no measurement here | 21.2183 ± 0.152317 (W 0.0403108) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 49.8816 ± 0.248214 (W 0.0461808) | - | - | `*` one row has no measurement here | 24.6247 ± 0.0787135 (W 0.0327768) | - | - | `*` one row has no measurement here | 21.2004 ± 0.144762 (W 0.0198492) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.35811 ± 0.00536342 (W 0.0023365) | - | - | `*` one row has no measurement here | 1.00514 ± 0.00341914 (W 0.00216044) | - | - | `*` one row has no measurement here | 0.957106 ± 0.00239379 (W 0.00197587) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.36305 ± 0.00593109 (W 0.00337426) | - | - | `*` one row has no measurement here | 1.01024 ± 0.00213608 (W 0.00137209) | - | - | `*` one row has no measurement here | 0.961997 ± 0.00337184 (W 0.00147769) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 45.6124 ± 0.700195 (W 0.0390323) | - | - | `*` one row has no measurement here | 21.3178 ± 0.0839706 (W 0.0251637) | - | - | `*` one row has no measurement here | 17.582 ± 0.0921933 (W 0.0344629) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 45.5556 ± 0.734476 (W 0.0692722) | - | - | `*` one row has no measurement here | 21.4005 ± 0.107931 (W 0.0278168) | - | - | `*` one row has no measurement here | 17.6257 ± 0.0422313 (W 0.0377112) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 42.0639 ± 0.175649 (W 0.0554654) | - | - | `*` one row has no measurement here | 18.5136 ± 0.063714 (W 0.0154057) | - | - | `*` one row has no measurement here | 14.7767 ± 0.0401018 (W 0.0320957) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 42.1748 ± 0.272028 (W 0.112335) | - | - | `*` one row has no measurement here | 18.6867 ± 0.0818997 (W 0.0228989) | - | - | `*` one row has no measurement here | 14.8669 ± 0.0744211 (W 0.0230273) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.35837 ± 0.00386167 (W 0.00384708) | - | - | `*` one row has no measurement here | 1.0062 ± 0.00319787 (W 0.00181484) | - | - | `*` one row has no measurement here | 0.958306 ± 0.00293281 (W 0.00185063) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.35268 ± 0.0073471 (W 0.00272102) | - | - | `*` one row has no measurement here | 1.01308 ± 0.0051969 (W 0.00325027) | - | - | `*` one row has no measurement here | 0.960716 ± 0.002825 (W 0.00162689) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.0856285 ± 0.00032866 (W 0.00021619) | - | - | `*` one row has no measurement here | 0.0637135 ± 0.000355495 (W 0.000235962) | - | - | `*` one row has no measurement here | 0.0606605 ± 0.000287894 (W 0.000290829) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.086191 ± 0.000372554 (W 0.00059871) | - | - | `*` one row has no measurement here | 0.0642415 ± 0.00035374 (W 0.000304791) | - | - | `*` one row has no measurement here | 0.061331 ± 0.000295488 (W 0.000203843) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.320911 ± 0.0231974 (W 0.00181967) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.251839 ± 0.0017495 (W 0.00126177) | - | - | `*` one row has no measurement here | 0.197006 ± 0.0011222 (W 0.00150876) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.321294 ± 0.00174422 (W 0.00180088) | - | - | `*` one row has no measurement here | 0.252644 ± 0.00251396 (W 0.00162714) | - | - | `*` one row has no measurement here | 0.198947 ± 0.00144996 (W 0.00130907) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.945213 ± 0.00138281 (W 0.00248217) | - | - | `*` one row has no measurement here | 0.547114 ± 0.00292171 (W 0.00191108) | - | - | `*` one row has no measurement here | 0.413463 ± 0.00256578 (W 0.00365829) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.945043 ± 0.00356322 (W 0.00152118) | - | - | `*` one row has no measurement here | 0.554538 ± 0.0039666 (W 0.00214667) | - | - | `*` one row has no measurement here | 0.431573 ± 0.00174222 (W 0.00408421) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.73088 ± 0.00519163 (W 0.00248689) | - | - | `*` one row has no measurement here | 1.04691 ± 0.00253405 (W 0.00311768) | - | - | `*` one row has no measurement here | 0.745375 ± 0.00352161 (W 0.00195881) | - | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.73227 ± 0.00754461 (W 0.00307219) | - | - | `*` one row has no measurement here | 1.04885 ± 0.00399426 (W 0.00278131) | - | - | `*` one row has no measurement here | 0.74841 ± 0.0017459 (W 0.00197931) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.5283 ± 0.016014 (W 0.0113652) | - | - | `*` one row has no measurement here | 3.73545 ± 0.0111969 (W 0.00537765) | - | - | `*` one row has no measurement here | 2.76993 ± 0.0200572 (W 0.00645486) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 6.53713 ± 0.0199301 (W 0.00818172) | - | - | `*` one row has no measurement here | 3.73213 ± 0.0110461 (W 0.00426197) | - | - | `*` one row has no measurement here | 2.76759 ± 0.0172566 (W 0.00323627) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 29.4137 ± 0.154094 (W 0.0404592) | - | - | `*` one row has no measurement here | 15.2645 ± 0.0721286 (W 0.0150284) | - | - | `*` one row has no measurement here | 10.6794 ± 0.103547 (W 0.0194385) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 29.4482 ± 0.19719 (W 0.0469654) | - | - | `*` one row has no measurement here | 15.1363 ± 0.0348618 (W 0.0258694) | - | - | `*` one row has no measurement here | 10.5789 ± 0.113439 (W 0.0152759) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006392 ± 5.65464e-05 (W 7.64084e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0052145 ± 0.000142413 (W 0.00020613) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0062015 ± 0.000244526 (W 0.000387746) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0063765 ± 4.50807e-05 (W 3.89055e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005315 ± 8.03752e-05 (W 0.000171139) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006362 ± 2.04124e-05 (W 0.000476104) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.026049 ± 0.000206313 (W 0.000164309) | - | - | `*` one row has no measurement here | 0.015464 ± 0.000400881 (W 0.0005156) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.013661 ± 0.000387998 (W 0.000520925) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.026264 ± 0.000191824 (W 4.49023e-05) | - | - | `*` one row has no measurement here | 0.013841 ± 0.000248116 (W 0.00035133) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0125135 ± 0.000255116 (W 0.000453992) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.0772945 ± 0.00063315 (W 0.00120226) | - | - | `*` one row has no measurement here | 0.03245 ± 0.0002288 (W 0.000493994) | - | - | `*` one row has no measurement here | 0.0251975 ± 0.000288858 (W 0.000662843) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.0768925 ± 0.000527583 (W 0.000117785) | - | - | `*` one row has no measurement here | 0.034575 ± 0.000325695 (W 0.00126559) | - | - | `*` one row has no measurement here | 0.025428 ± 0.0002294 (W 0.000912205) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.147707 ± 0.000806288 (W 0.00133235) | - | - | `*` one row has no measurement here | 0.052824 ± 0.00049067 (W 0.000731327) | - | - | `*` one row has no measurement here | 0.0398335 ± 0.000578938 (W 0.0011754) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.147572 ± 0.00047296 (W 0.000312235) | - | - | `*` one row has no measurement here | 0.053193 ± 0.00053314 (W 0.000884004) | - | - | `*` one row has no measurement here | 0.040996 ± 0.000718061 (W 0.00111122) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.98859 ± 0.00269771 (W 0.00340466) | - | - | `*` one row has no measurement here | 0.277556 ± 0.00161834 (W 0.00177096) | - | - | `*` one row has no measurement here | 0.163007 ± 0.00438022 (W 0.00204589) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.98922 ± 0.00421455 (W 0.00347307) | - | - | `*` one row has no measurement here | 0.27778 ± 0.00182523 (W 0.00168963) | - | - | `*` one row has no measurement here | 0.164841 ± 0.00398265 (W 0.00216145) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 7.39093 ± 0.0172226 (W 0.010821) | - | - | `*` one row has no measurement here | 1.92333 ± 0.0071564 (W 0.00572288) | - | - | `*` one row has no measurement here | 1.03947 ± 0.0626082 (W 0.00813177) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 7.39596 ± 0.0203493 (W 0.0178219) | - | - | `*` one row has no measurement here | 1.92066 ± 0.0072237 (W 0.00368607) | - | - | `*` one row has no measurement here | 1.04466 ± 0.065863 (W 0.00711465) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.279533 ± 0.0022827 (W 0.00166642) | - | - | `*` one row has no measurement here | 0.08676 ± 0.000988547 (W 0.000934535) | - | - | `*` one row has no measurement here | 0.0782025 ± 0.00134926 (W 0.0021496) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.280745 ± 0.00172673 (W 0.00137957) | - | - | `*` one row has no measurement here | 0.0870475 ± 0.000698631 (W 0.00176684) | - | - | `*` one row has no measurement here | 0.0776995 ± 0.00187477 (W 0.00193598) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 17.4406 ± 0.0587023 (W 0.0183044) | - | - | `*` one row has no measurement here | 4.65086 ± 0.0184824 (W 0.0211571) | - | - | `*` one row has no measurement here | 2.59511 ± 0.0104671 (W 0.0151215) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 17.4235 ± 0.0615266 (W 0.0247976) | - | - | `*` one row has no measurement here | 4.64674 ± 0.0126898 (W 0.0122012) | - | - | `*` one row has no measurement here | 2.59213 ± 0.00940869 (W 0.00709895) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004889 ± 2.63091e-05 (W 5.32617e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0050195 ± 4.87606e-05 (W 8.19253e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004945 ± 0.000106819 (W 5.35629e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.006226 ± 4.24614e-05 (W 9.06662e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0063825 ± 5.38801e-05 (W 6.22429e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006352 ± 3.08572e-05 (W 6.33296e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0173925 ± 0.000384347 (W 0.000176589) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0176175 ± 0.000214447 (W 0.000235485) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017614 ± 0.000271041 (W 0.000172808) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020047 ± 0.000196669 (W 0.000747925) | - | - | `*` one row has no measurement here | 0.0199035 ± 0.000149588 (W 0.000156573) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0200475 ± 0.000129981 (W 0.000155468) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0379355 ± 6.4102e-05 (W 0.000231416) | - | - | `*` one row has no measurement here | 0.0368545 ± 0.000152456 (W 0.000339689) | - | - | `*` one row has no measurement here | 0.0369195 ± 0.000401946 (W 0.000496194) | - | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.041697 ± 0.00018634 (W 0.000215516) | - | - | `*` one row has no measurement here | 0.0407965 ± 0.000177421 (W 0.000489528) | - | - | `*` one row has no measurement here | 0.0409815 ± 0.00038795 (W 0.000496121) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.071355 ± 0.000899448 (W 0.000413962) | - | - | `*` one row has no measurement here | 0.0607325 ± 0.000777954 (W 0.000930298) | - | - | `*` one row has no measurement here | 0.061079 ± 0.000650159 (W 0.00049888) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.076935 ± 0.00104222 (W 0.000540218) | - | - | `*` one row has no measurement here | 0.0673815 ± 0.000812837 (W 0.000722019) | - | - | `*` one row has no measurement here | 0.0678045 ± 0.000283465 (W 0.000781308) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.357913 ± 0.00242223 (W 0.00181223) | - | - | `*` one row has no measurement here | 0.22118 ± 0.00358599 (W 0.00279809) | - | - | `*` one row has no measurement here | 0.209854 ± 0.00177989 (W 0.00181258) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.481815 ± 0.00252699 (W 0.00261528) | - | - | `*` one row has no measurement here | 0.358468 ± 0.0030962 (W 0.0026779) | - | - | `*` one row has no measurement here | 0.350577 ± 0.015004 (W 0.00248702) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.16885 ± 0.0108746 (W 0.0071169) | - | - | `*` one row has no measurement here | 0.998776 ± 0.00461612 (W 0.00519587) | - | - | `*` one row has no measurement here | 0.830559 ± 0.0129592 (W 0.00473663) | - | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.77614 ± 0.00909978 (W 0.0107511) | - | - | `*` one row has no measurement here | 1.61294 ± 0.00740331 (W 0.00780726) | - | - | `*` one row has no measurement here | 1.45241 ± 0.159122 (W 0.0080686) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.148419 ± 0.00137798 (W 0.000562376) | - | - | `*` one row has no measurement here | 0.142056 ± 0.00133829 (W 0.00084378) | - | - | `*` one row has no measurement here | 0.134441 ± 0.000709409 (W 0.000844941) | - | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.156371 ± 0.0011254 (W 0.00140268) | - | - | `*` one row has no measurement here | 0.150272 ± 0.000913472 (W 0.00152751) | - | - | `*` one row has no measurement here | 0.146941 ± 0.000811979 (W 0.00100727) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.6624 ± 0.025268 (W 0.0187153) | - | - | `*` one row has no measurement here | 2.71624 ± 0.0117406 (W 0.00668688) | - | - | `*` one row has no measurement here | 2.23896 ± 0.00743303 (W 0.00537057) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.76889 ± 0.0340954 (W 0.00941206) | - | - | `*` one row has no measurement here | 2.90845 ± 0.00947232 (W 0.00622974) | - | - | `*` one row has no measurement here | 2.47562 ± 0.00709993 (W 0.00590629) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 7.24701 ± 0.0216375 (W 0.0163419) | - | - | `*` one row has no measurement here | 1.97866 ± 0.00460079 (W 0.00325938) | - | - | `*` one row has no measurement here | 1.09913 ± 0.0041688 (W 0.00396885) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 7.30795 ± 0.0238949 (W 0.0294087) | - | - | `*` one row has no measurement here | 2.20285 ± 0.00962417 (W 0.00491046) | - | - | `*` one row has no measurement here | 1.38018 ± 0.00486798 (W 0.00433802) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.245391 ± 0.00130126 (W 0.0017828) | - | - | `*` one row has no measurement here | 0.078569 ± 0.000259739 (W 0.000368772) | - | - | `*` one row has no measurement here | 0.0510235 ± 0.000634052 (W 0.000537381) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.251942 ± 0.00160124 (W 0.00132609) | - | - | `*` one row has no measurement here | 0.089077 ± 0.000296494 (W 0.00113561) | - | - | `*` one row has no measurement here | 0.0629025 ± 0.000650273 (W 0.000691298) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.009919 ± 9.11351e-05 (W 4.53954e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011075 ± 0.000116843 (W 6.08276e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011005 ± 0.000216698 (W 5.18372e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0113115 ± 0.000147744 (W 7.14274e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012468 ± 0.000229065 (W 7.40862e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012433 ± 0.000108978 (W 7.55289e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.039749 ± 0.000288143 (W 7.16448e-05) | - | - | `*` one row has no measurement here | 0.0431455 ± 0.000205478 (W 6.1593e-05) | - | - | `*` one row has no measurement here | 0.042515 ± 0.000165479 (W 0.00010904) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.042035 ± 0.000195127 (W 0.000140683) | - | - | `*` one row has no measurement here | 0.0450495 ± 0.00029703 (W 0.00014281) | - | - | `*` one row has no measurement here | 0.0450255 ± 0.000206845 (W 0.000122081) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098312 ± 0.000845561 (W 0.00115795) | - | - | `*` one row has no measurement here | 0.106869 ± 0.00201381 (W 0.000649271) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.104173 ± 0.00103382 (W 0.000775241) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.101268 ± 0.00060798 (W 0.000617555) | - | - | `*` one row has no measurement here | 0.106874 ± 0.000962404 (W 0.000993206) | - | - | `*` one row has no measurement here | 0.107394 ± 0.000402836 (W 0.00023653) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.210817 ± 0.00115542 (W 0.00126954) | - | - | `*` one row has no measurement here | 0.221495 ± 0.00191907 (W 0.00176991) | - | - | `*` one row has no measurement here | 0.224801 ± 0.00118514 (W 0.00141296) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215106 ± 0.000589157 (W 0.00128819) | - | - | `*` one row has no measurement here | 0.220364 ± 0.00187059 (W 0.00133994) | - | - | `*` one row has no measurement here | 0.23022 ± 0.00084415 (W 0.00141983) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.31733 ± 0.0135133 (W 0.00797271) | - | - | `*` one row has no measurement here | 1.06754 ± 0.00541779 (W 0.00508593) | - | - | `*` one row has no measurement here | 1.05884 ± 0.0066778 (W 0.00371418) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.36113 ± 0.00298901 (W 0.00596218) | - | - | `*` one row has no measurement here | 1.17739 ± 0.00784404 (W 0.00545365) | - | - | `*` one row has no measurement here | 1.16869 ± 0.0150012 (W 0.00598195) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.1466 ± 0.0870805 (W 0.0274759) | - | - | `*` one row has no measurement here | 7.39126 ± 0.0225608 (W 0.0158618) | - | - | `*` one row has no measurement here | 6.73549 ± 0.0454541 (W 0.0131188) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 11.8146 ± 0.0458021 (W 0.0310526) | - | - | `*` one row has no measurement here | 7.715 ± 0.0391928 (W 0.0193387) | - | - | `*` one row has no measurement here | 7.21925 ± 0.120825 (W 0.0147551) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.496367 ± 0.00219539 (W 0.00215122) | - | - | `*` one row has no measurement here | 0.371653 ± 0.00211705 (W 0.00313024) | - | - | `*` one row has no measurement here | 0.378231 ± 0.00461376 (W 0.00218033) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.462174 ± 0.00124522 (W 0.00261123) | - | - | `*` one row has no measurement here | 0.392176 ± 0.00175861 (W 0.00329457) | - | - | `*` one row has no measurement here | 0.391788 ± 0.00275753 (W 0.00422362) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 24.4814 ± 0.176528 (W 0.0404063) | - | - | `*` one row has no measurement here | 9.12739 ± 0.0292198 (W 0.013477) | - | - | `*` one row has no measurement here | 6.68902 ± 0.0248498 (W 0.0162588) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.4836 ± 0.0840868 (W 0.0152794) | - | - | `*` one row has no measurement here | 8.61248 ± 0.0508412 (W 0.0152781) | - | - | `*` one row has no measurement here | 6.59747 ± 0.0149218 (W 0.0125479) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 38.9037 ± 0.290196 (W 0.101076) | - | - | `*` one row has no measurement here | 17.5788 ± 0.0867611 (W 0.0268719) | - | - | `*` one row has no measurement here | 14.1101 ± 0.0322259 (W 0.0134377) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 35.7304 ± 0.148403 (W 0.0779316) | - | - | `*` one row has no measurement here | 17.2932 ± 0.162626 (W 0.0276367) | - | - | `*` one row has no measurement here | 14.0988 ± 0.04497 (W 0.0171134) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.901253 ± 0.00501591 (W 0.00233707) | - | - | `*` one row has no measurement here | 0.5415 ± 0.00437304 (W 0.00610291) | - | - | `*` one row has no measurement here | 0.5436 ± 0.00228347 (W 0.00545123) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.871979 ± 0.00818076 (W 0.0033073) | - | - | `*` one row has no measurement here | 0.535353 ± 0.00430701 (W 0.00259426) | - | - | `*` one row has no measurement here | 0.550684 ± 0.00529206 (W 0.00779502) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.001909 ± 7.50211e-05 (W 3.2451e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001949 ± 7.73089e-05 (W 3.15318e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.001934 ± 0.000151696 (W 2.42759e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0025 ± 0.000103293 (W 6.52632e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.002555 ± 5.67157e-05 (W 4.7452e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0025145 ± 1.4148e-05 (W 4.4037e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008406 ± 0.000319488 (W 3.27624e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.008371 ± 0.000686834 (W 4.45226e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.008381 ± 0.000360605 (W 3.74498e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0098935 ± 0.000378242 (W 5.30498e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.009984 ± 2.71416e-05 (W 4.8483e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009914 ± 0.00037429 (W 5.24442e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0175385 ± 0.000808116 (W 8.78329e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.017888 ± 0.000726329 (W 6.29579e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.016822 ± 0.00112785 (W 3.82123e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0206385 ± 0.00089076 (W 0.000111128) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.021089 ± 0.000124791 (W 0.000105764) | - | - | `*` one row has no measurement here | 0.0210895 ± 0.000859485 (W 8.18786e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0342625 ± 0.000163074 (W 5.12848e-05) | - | - | `*` one row has no measurement here | 0.030651 ± 0.00133127 (W 0.000182549) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.029275 ± 0.00151318 (W 0.000180349) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.039427 ± 0.000154764 (W 0.000140662) | - | - | `*` one row has no measurement here | 0.0367305 ± 0.00144619 (W 0.000232935) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.037068 ± 0.000534895 (W 0.000283678) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.175994 ± 0.000572029 (W 0.00122542) | - | - | `*` one row has no measurement here | 0.112571 ± 0.00265353 (W 0.00169162) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.110714 ± 0.00185281 (W 0.00142009) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.194439 ± 0.00133599 (W 0.00172419) | - | - | `*` one row has no measurement here | 0.134812 ± 0.0022431 (W 0.00087741) | - | - | `*` one row has no measurement here | 0.132971 ± 0.00195422 (W 0.00122847) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.07853 ± 0.00425187 (W 0.00142351) | - | - | `*` one row has no measurement here | 0.437353 ± 0.00290729 (W 0.00186532) | - | - | `*` one row has no measurement here | 0.354693 ± 0.00747702 (W 0.00222337) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.15564 ± 0.00453017 (W 0.00371787) | - | - | `*` one row has no measurement here | 0.539559 ± 0.00375106 (W 0.00209336) | - | - | `*` one row has no measurement here | 0.45394 ± 0.0461714 (W 0.00325151) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0007865 ± 8.09938e-06 (W 3.41611e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000982 ± 1.38624e-05 (W 3.13204e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.000982 ± 9.83192e-06 (W 3.24044e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0018035 ± 1.0469e-05 (W 3.27714e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.002149 ± 2.48328e-05 (W 3.67262e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0021995 ± 3.6187e-05 (W 4.08611e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002705 ± 2.06559e-05 (W 4.06082e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003547 ± 3.32666e-05 (W 4.717e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0033315 ± 2.14546e-05 (W 7.22146e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0039175 ± 1.36198e-05 (W 5.01934e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0051595 ± 4.7437e-05 (W 5.42101e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0048385 ± 4.36062e-05 (W 4.53152e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010018 ± 3.85612e-05 (W 7.04043e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0126535 ± 5.60051e-05 (W 8.59802e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0117765 ± 5.21945e-05 (W 7.92935e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.027376 ± 0.000247553 (W 0.000185115) | - | - | `*` one row has no measurement here | 0.0316225 ± 0.000101362 (W 0.000852643) | - | - | `*` one row has no measurement here | 0.0290635 ± 0.000225758 (W 0.000266667) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0058505 ± 6.17338e-05 (W 2.91737e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006331 ± 3.21289e-05 (W 4.19756e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006377 ± 5.66524e-05 (W 5.16696e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007419 ± 6.23143e-05 (W 0.000116853) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007989 ± 7.88435e-05 (W 6.08176e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.00804 ± 8.90702e-05 (W 6.87155e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.018224 ± 0.000165977 (W 9.80563e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.019316 ± 0.00013578 (W 8.2719e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.019452 ± 0.000171278 (W 7.67528e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.020894 ± 0.000163544 (W 0.000132897) | - | - | `*` one row has no measurement here | 0.021901 ± 0.000197835 (W 0.000144044) | - | - | `*` one row has no measurement here | 0.0219405 ± 0.000172375 (W 9.44047e-05) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.038052 ± 0.000418298 (W 0.000167859) | - | - | `*` one row has no measurement here | 0.0386225 ± 0.000427392 (W 0.00033324) | - | - | `*` one row has no measurement here | 0.0390735 ± 0.000414888 (W 0.000405916) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.041748 ± 0.000374906 (W 0.000124796) | - | - | `*` one row has no measurement here | 0.0426105 ± 0.000499719 (W 0.00039701) | - | - | `*` one row has no measurement here | 0.04258 ± 0.000469247 (W 0.000616951) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.06939 ± 0.00046679 (W 0.000794267) | - | - | `*` one row has no measurement here | 0.0630525 ± 0.000726759 (W 0.000534489) | - | - | `*` one row has no measurement here | 0.064619 ± 0.000286712 (W 0.000633194) | - | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.075077 ± 0.000529569 (W 0.000314255) | - | - | `*` one row has no measurement here | 0.0704015 ± 0.00106287 (W 0.000845967) | - | - | `*` one row has no measurement here | 0.0707965 ± 0.000748573 (W 0.000630921) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.35158 ± 0.00145092 (W 0.00255715) | - | - | `*` one row has no measurement here | 0.224963 ± 0.0020023 (W 0.0028195) | - | - | `*` one row has no measurement here | 0.217259 ± 0.00136631 (W 0.00173529) | - | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.363502 ± 0.000656634 (W 0.00174515) | - | - | `*` one row has no measurement here | 0.368084 ± 0.00304428 (W 0.00352641) | - | - | `*` one row has no measurement here | 0.358658 ± 0.0158016 (W 0.00337793) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.13952 ± 0.00541178 (W 0.00370691) | - | - | `*` one row has no measurement here | 0.947698 ± 0.00370594 (W 0.0037746) | - | - | `*` one row has no measurement here | 0.796662 ± 0.015112 (W 0.00380682) | - | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.20386 ± 0.00814686 (W 0.00602718) | - | - | `*` one row has no measurement here | 1.59802 ± 0.00604497 (W 0.00633447) | - | - | `*` one row has no measurement here | 1.4347 ± 0.189404 (W 0.00455771) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0143315 ± 0.000213075 (W 7.10661e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015403 ± 0.000103455 (W 8.62643e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0153335 ± 0.000115652 (W 8.23237e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.059713 ± 0.000360496 (W 0.000216958) | - | - | `*` one row has no measurement here | 0.0617645 ± 0.00103764 (W 0.000255431) | - | - | `*` one row has no measurement here | 0.0617665 ± 0.000467241 (W 0.000238354) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.127342 ± 0.000953816 (W 0.000703724) | - | - | `*` one row has no measurement here | 0.116997 ± 0.000570111 (W 0.000269411) | - | - | `*` one row has no measurement here | 0.116294 ± 0.000724278 (W 0.000399849) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.216794 ± 0.000873658 (W 0.0012266) | - | - | `*` one row has no measurement here | 0.17681 ± 0.000604182 (W 0.000685795) | - | - | `*` one row has no measurement here | 0.172389 ± 0.000586477 (W 0.000916352) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.830731 ± 0.00496073 (W 0.00195409) | - | - | `*` one row has no measurement here | 0.458769 ± 0.00183069 (W 0.001714) | - | - | `*` one row has no measurement here | 0.459928 ± 0.00324326 (W 0.00183521) | - | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.32881 ± 0.0118279 (W 0.00424347) | - | - | `*` one row has no measurement here | 1.96881 ± 0.00688996 (W 0.00266841) | - | - | `*` one row has no measurement here | 1.30721 ± 0.169817 (W 0.00531005) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.442307 ± 0.00218498 (W 0.00224678) | - | - | `*` one row has no measurement here | 0.386711 ± 0.00203349 (W 0.00222603) | - | - | `*` one row has no measurement here | 0.374323 ± 0.00220252 (W 0.00198376) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 13.8874 ± 0.053349 (W 0.019798) | - | - | `*` one row has no measurement here | 6.66466 ± 0.0328607 (W 0.0120664) | - | - | `*` one row has no measurement here | 5.10674 ± 0.0291773 (W 0.00775947) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 14.0812 ± 0.0844185 (W 0.0156076) | - | - | `*` one row has no measurement here | 3.80212 ± 0.0150833 (W 0.00540971) | - | - | `*` one row has no measurement here | 2.08619 ± 0.0099916 (W 0.00453055) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.375362 ± 0.00202154 (W 0.00227354) | - | - | `*` one row has no measurement here | 0.146731 ± 0.00087605 (W 0.00126851) | - | - | `*` one row has no measurement here | 0.109284 ± 0.000902971 (W 0.000312172) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.023814 ± 0.000163293 (W 8.27172e-05) | - | - | `*` one row has no measurement here | 0.025082 ± 0.000199425 (W 0.000107544) | - | - | `*` one row has no measurement here | 0.025112 ± 0.000157627 (W 8.52667e-05) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0257385 ± 0.000128954 (W 0.000111091) | - | - | `*` one row has no measurement here | 0.027376 ± 8.6217e-05 (W 0.000114776) | - | - | `*` one row has no measurement here | 0.0275165 ± 0.000229347 (W 0.00017769) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.089722 ± 0.000398276 (W 0.000740741) | - | - | `*` one row has no measurement here | 0.0886435 ± 0.000549234 (W 0.000281824) | - | - | `*` one row has no measurement here | 0.088104 ± 0.00053719 (W 0.000366477) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.094129 ± 0.000441891 (W 0.000546483) | - | - | `*` one row has no measurement here | 0.093153 ± 0.000814712 (W 0.000280459) | - | - | `*` one row has no measurement here | 0.0922705 ± 0.000673034 (W 0.000367947) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.215145 ± 0.00080047 (W 0.0013302) | - | - | `*` one row has no measurement here | 0.169769 ± 0.00132127 (W 0.00127685) | - | - | `*` one row has no measurement here | 0.165914 ± 0.00128415 (W 0.000909305) | - | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.22154 ± 0.000993923 (W 0.00155632) | - | - | `*` one row has no measurement here | 0.178254 ± 0.00108365 (W 0.00129688) | - | - | `*` one row has no measurement here | 0.175304 ± 0.0016602 (W 0.00136682) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.393347 ± 0.00222033 (W 0.00188361) | - | - | `*` one row has no measurement here | 0.262236 ± 0.00154515 (W 0.00156343) | - | - | `*` one row has no measurement here | 0.2477 ± 0.00131288 (W 0.00121714) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.424361 ± 0.000467882 (W 0.0031902) | - | - | `*` one row has no measurement here | 0.299443 ± 0.00126233 (W 0.00243429) | - | - | `*` one row has no measurement here | 0.288412 ± 0.000901991 (W 0.00372464) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.59948 ± 0.00815402 (W 0.00380347) | - | - | `*` one row has no measurement here | 0.697629 ± 0.00381239 (W 0.00271398) | - | - | `*` one row has no measurement here | 0.609441 ± 0.00316002 (W 0.00176343) | - | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.79872 ± 0.00615021 (W 0.00669538) | - | - | `*` one row has no measurement here | 0.935102 ± 0.00239849 (W 0.00312815) | - | - | `*` one row has no measurement here | 0.855055 ± 0.0377845 (W 0.00380204) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 9.63035 ± 0.0391887 (W 0.0162223) | - | - | `*` one row has no measurement here | 3.36553 ± 0.00496015 (W 0.00379759) | - | - | `*` one row has no measurement here | 2.10866 ± 0.0315216 (W 0.0038911) | - | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 10.4824 ± 0.0299284 (W 0.0175341) | - | - | `*` one row has no measurement here | 4.37261 ± 0.0114129 (W 0.0114938) | - | - | `*` one row has no measurement here | 3.10594 ± 0.20926 (W 0.0106201) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.74459 ± 0.00269246 (W 0.00319357) | - | - | `*` one row has no measurement here | 0.489415 ± 0.00220669 (W 0.00188303) | - | - | `*` one row has no measurement here | 0.438662 ± 0.00191515 (W 0.00173646) | - | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.90607 ± 0.00437406 (W 0.00139543) | - | - | `*` one row has no measurement here | 0.61912 ± 0.00222256 (W 0.00304848) | - | - | `*` one row has no measurement here | 0.577353 ± 0.00218284 (W 0.00343462) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 31.878 ± 0.182343 (W 0.047026) | - | - | `*` one row has no measurement here | 11.6586 ± 0.0719093 (W 0.00992907) | - | - | `*` one row has no measurement here | 8.0769 ± 0.0209686 (W 0.0151122) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 35.3229 ± 0.182699 (W 0.0490787) | - | - | `*` one row has no measurement here | 14.7443 ± 0.0806654 (W 0.0368619) | - | - | `*` one row has no measurement here | 11.3709 ± 0.0615192 (W 0.0312488) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 14.9622 ± 0.0830333 (W 0.0387643) | - | - | `*` one row has no measurement here | 4.0622 ± 0.0204566 (W 0.00548913) | - | - | `*` one row has no measurement here | 2.24609 ± 0.00842855 (W 0.00408331) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 15.1628 ± 0.0535151 (W 0.0585122) | - | - | `*` one row has no measurement here | 4.34213 ± 0.0140638 (W 0.00501208) | - | - | `*` one row has no measurement here | 2.55757 ± 0.0249399 (W 0.00527902) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.399161 ± 0.00171135 (W 0.00192072) | - | - | `*` one row has no measurement here | 0.160663 ± 0.00150553 (W 0.00101484) | - | - | `*` one row has no measurement here | 0.121731 ± 0.00129912 (W 0.000528228) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.485378 ± 0.00171944 (W 0.00273043) | - | - | `*` one row has no measurement here | 0.241723 ± 0.0028532 (W 0.00528902) | - | - | `*` one row has no measurement here | 0.201964 ± 0.00235394 (W 0.00619193) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.047589 ± 0.000263649 (W 0.000108506) | - | - | `*` one row has no measurement here | 0.04859 ± 0.000308631 (W 0.000120482) | - | - | `*` one row has no measurement here | 0.0485215 ± 0.000302314 (W 0.000123654) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.047839 ± 0.000288664 (W 0.00017528) | - | - | `*` one row has no measurement here | 0.0488525 ± 0.00027667 (W 0.000251916) | - | - | `*` one row has no measurement here | 0.0490875 ± 0.000239476 (W 0.000166662) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.17084 ± 0.00136909 (W 0.00161759) | - | - | `*` one row has no measurement here | 0.172956 ± 0.000929984 (W 0.00101525) | - | - | `*` one row has no measurement here | 0.172519 ± 0.00162563 (W 0.00132437) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.17149 ± 0.00148845 (W 0.00150581) | - | - | `*` one row has no measurement here | 0.173289 ± 0.00100944 (W 0.00151111) | - | - | `*` one row has no measurement here | 0.173335 ± 0.0012012 (W 0.00127385) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.368768 ± 0.00283274 (W 0.00173377) | - | - | `*` one row has no measurement here | 0.382549 ± 0.00154846 (W 0.00153451) | - | - | `*` one row has no measurement here | 0.383205 ± 0.00161742 (W 0.00180122) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.369892 ± 0.00178014 (W 0.00144487) | - | - | `*` one row has no measurement here | 0.381834 ± 0.00109652 (W 0.00167564) | - | - | `*` one row has no measurement here | 0.383464 ± 0.00196466 (W 0.00207054) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.650992 ± 0.00583915 (W 0.00223889) | - | - | `*` one row has no measurement here | 0.680163 ± 0.00408606 (W 0.00208533) | - | - | `*` one row has no measurement here | 0.702916 ± 0.00192754 (W 0.00219121) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.651852 ± 0.00283587 (W 0.00203029) | - | - | `*` one row has no measurement here | 0.705144 ± 0.00301648 (W 0.00218505) | - | - | `*` one row has no measurement here | 0.70215 ± 0.00233171 (W 0.00215586) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.21466 ± 0.00529658 (W 0.00461676) | - | - | `*` one row has no measurement here | 2.88649 ± 0.00837284 (W 0.0104546) | - | - | `*` one row has no measurement here | 2.8571 ± 0.00647551 (W 0.00390792) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.22596 ± 0.00265758 (W 0.00476286) | - | - | `*` one row has no measurement here | 2.88288 ± 0.00903604 (W 0.00862125) | - | - | `*` one row has no measurement here | 2.8527 ± 0.0105161 (W 0.00657118) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 19.4507 ± 0.10103 (W 0.0247914) | - | - | `*` one row has no measurement here | 11.8296 ± 0.0362447 (W 0.0212275) | - | - | `*` one row has no measurement here | 10.8476 ± 0.0504579 (W 0.0115114) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 19.516 ± 0.11159 (W 0.0301619) | - | - | `*` one row has no measurement here | 11.817 ± 0.0377616 (W 0.0186646) | - | - | `*` one row has no measurement here | 10.8183 ± 0.0462535 (W 0.0176282) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.687587 ± 0.00288952 (W 0.00221938) | - | - | `*` one row has no measurement here | 0.630049 ± 0.00344072 (W 0.00223084) | - | - | `*` one row has no measurement here | 0.617477 ± 0.00254885 (W 0.00175227) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.689074 ± 0.00411332 (W 0.00347659) | - | - | `*` one row has no measurement here | 0.630211 ± 0.00220795 (W 0.00162027) | - | - | `*` one row has no measurement here | 0.617817 ± 0.00448669 (W 0.00226009) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.612 ± 0.125879 (W 0.0177512) | - | - | `*` one row has no measurement here | 10.9054 ± 0.0331939 (W 0.0227595) | - | - | `*` one row has no measurement here | 9.29226 ± 0.0501289 (W 0.0175021) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.6128 ± 0.139278 (W 0.0183563) | - | - | `*` one row has no measurement here | 10.9135 ± 0.0430361 (W 0.0187548) | - | - | `*` one row has no measurement here | 9.31671 ± 0.0361132 (W 0.013911) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 21.6421 ± 0.641249 (W 0.027938) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 14.2638 ± 0.0606009 (W 0.0390118) | - | - | `*` one row has no measurement here | 12.6625 ± 0.0364482 (W 0.0116193) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 21.621 ± 0.648218 (W 0.0418881) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 14.2513 ± 0.0448888 (W 0.0158412) | - | - | `*` one row has no measurement here | 12.7311 ± 0.540751 (W 0.0344171) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.724475 ± 0.00471858 (W 0.0055572) | - | - | `*` one row has no measurement here | 0.675021 ± 0.00301652 (W 0.00318349) | - | - | `*` one row has no measurement here | 0.663035 ± 0.00297609 (W 0.00328651) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.728946 ± 0.00246824 (W 0.00290424) | - | - | `*` one row has no measurement here | 0.674812 ± 0.00306181 (W 0.00478632) | - | - | `*` one row has no measurement here | 0.660728 ± 0.00255315 (W 0.00386008) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.133416 ± 0.00128843 (W 0.000636705) | - | - | `*` one row has no measurement here | 0.136106 ± 0.00165847 (W 0.000182763) | - | - | `*` one row has no measurement here | 0.136435 ± 0.00978515 (W 0.000300444) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.134394 ± 0.00122351 (W 0.00111171) | - | - | `*` one row has no measurement here | 0.138834 ± 0.00377567 (W 0.00160943) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.137225 ± 0.00288639 (W 0.000428753) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.528562 ± 0.0124768 (W 0.00168066) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.43711 ± 0.00537308 (W 0.00158941) | - | - | `*` one row has no measurement here | 0.42967 ± 0.00143807 (W 0.00216183) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.528336 ± 0.021821 (W 0.00212353) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.451062 ± 0.00910305 (W 0.00210836) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.44492 ± 0.00176085 (W 0.00342698) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.19687 ± 0.00763141 (W 0.00178838) | - | - | `*` one row has no measurement here | 0.885472 ± 0.00354201 (W 0.00335206) | - | - | `*` one row has no measurement here | 0.876908 ± 0.00371581 (W 0.00214022) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.20045 ± 0.00531149 (W 0.00251017) | - | - | `*` one row has no measurement here | 0.883949 ± 0.00376474 (W 0.0022739) | - | - | `*` one row has no measurement here | 0.875887 ± 0.0027782 (W 0.00245374) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.1263 ± 0.00700687 (W 0.00320566) | - | - | `*` one row has no measurement here | 1.49741 ± 0.00719267 (W 0.00330222) | - | - | `*` one row has no measurement here | 1.50113 ± 0.0137901 (W 0.00333858) | - | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.13443 ± 0.0121734 (W 0.00527798) | - | - | `*` one row has no measurement here | 1.50822 ± 0.00743313 (W 0.00437929) | - | - | `*` one row has no measurement here | 1.49859 ± 0.00976767 (W 0.00304149) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 9.12586 ± 0.0348063 (W 0.0152233) | - | - | `*` one row has no measurement here | 5.7171 ± 0.0199478 (W 0.00900708) | - | - | `*` one row has no measurement here | 5.35189 ± 0.0297979 (W 0.00581432) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 9.15045 ± 0.0472901 (W 0.00953321) | - | - | `*` one row has no measurement here | 5.73049 ± 0.0145949 (W 0.0100321) | - | - | `*` one row has no measurement here | 5.35753 ± 0.0464414 (W 0.00791385) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 49.1659 ± 0.284927 (W 0.0431842) | - | - | `*` one row has no measurement here | 24.0719 ± 0.0602412 (W 0.0541337) | - | - | `*` one row has no measurement here | 20.7944 ± 0.183176 (W 0.0286973) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 49.2356 ± 0.12751 (W 0.0589427) | - | - | `*` one row has no measurement here | 24.1439 ± 0.050831 (W 0.0262997) | - | - | `*` one row has no measurement here | 20.8308 ± 0.149766 (W 0.0374084) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.35608 ± 0.00676008 (W 0.00266295) | - | - | `*` one row has no measurement here | 0.991522 ± 0.00287137 (W 0.00108027) | - | - | `*` one row has no measurement here | 0.945234 ± 0.0036081 (W 0.00178037) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.35864 ± 0.00505413 (W 0.00153177) | - | - | `*` one row has no measurement here | 0.998545 ± 0.00243612 (W 0.00283937) | - | - | `*` one row has no measurement here | 0.949634 ± 0.00206197 (W 0.00236921) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 42.0031 ± 0.142342 (W 0.0427786) | - | - | `*` one row has no measurement here | 18.6017 ± 0.0275909 (W 0.0189173) | - | - | `*` one row has no measurement here | 14.7975 ± 0.0695712 (W 0.0345674) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 42.1543 ± 0.160386 (W 0.0431073) | - | - | `*` one row has no measurement here | 18.7334 ± 0.0728798 (W 0.0252766) | - | - | `*` one row has no measurement here | 14.8376 ± 0.0709946 (W 0.034874) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 44.8294 ± 0.167413 (W 0.271056) | - | - | `*` one row has no measurement here | 21.3143 ± 0.510933 (W 0.017807) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 17.4593 ± 0.0443986 (W 0.0336417) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 44.8326 ± 0.157574 (W 0.0459453) | - | - | `*` one row has no measurement here | 21.4186 ± 0.547716 (W 0.0490302) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 17.5568 ± 0.0501593 (W 0.0277327) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.34876 ± 0.00903065 (W 0.00333345) | - | - | `*` one row has no measurement here | 1.00278 ± 0.00365635 (W 0.00308621) | - | - | `*` one row has no measurement here | 0.952465 ± 0.00430253 (W 0.00319196) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.3615 ± 0.00476605 (W 0.00293741) | - | - | `*` one row has no measurement here | 1.00705 ± 0.00365407 (W 0.00226437) | - | - | `*` one row has no measurement here | 0.958522 ± 0.00505347 (W 0.00213459) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.0854875 ± 0.000412532 (W 0.00124161) | - | - | `*` one row has no measurement here | 0.063766 ± 0.000473337 (W 0.000149598) | - | - | `*` one row has no measurement here | 0.0606385 ± 0.00032269 (W 0.000244394) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.086204 ± 0.00954924 (W 0.000327974) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0641645 ± 0.000383396 (W 0.000228793) | - | - | `*` one row has no measurement here | 0.060899 ± 0.00021647 (W 0.000313434) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.322481 ± 0.0131556 (W 0.0018332) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.252145 ± 0.00203152 (W 0.0011356) | - | - | `*` one row has no measurement here | 0.198288 ± 0.00158151 (W 0.00146341) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.32233 ± 0.0010305 (W 0.00173183) | - | - | `*` one row has no measurement here | 0.251229 ± 0.00201682 (W 0.00156871) | - | - | `*` one row has no measurement here | 0.199827 ± 0.00454327 (W 0.00187452) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.944983 ± 0.00301978 (W 0.00254718) | - | - | `*` one row has no measurement here | 0.544751 ± 0.00246441 (W 0.00200492) | - | - | `*` one row has no measurement here | 0.413953 ± 0.00196085 (W 0.00306973) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.947192 ± 0.00346668 (W 0.00239733) | - | - | `*` one row has no measurement here | 0.558787 ± 0.00151788 (W 0.00357187) | - | - | `*` one row has no measurement here | 0.428992 ± 0.00307972 (W 0.00501336) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.73057 ± 0.00449667 (W 0.00449444) | - | - | `*` one row has no measurement here | 1.04682 ± 0.00283046 (W 0.00226007) | - | - | `*` one row has no measurement here | 0.743319 ± 0.0146145 (W 0.00273622) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 1.7289 ± 0.00905439 (W 0.00314804) | - | - | `*` one row has no measurement here | 1.04594 ± 0.00395964 (W 0.00283684) | - | - | `*` one row has no measurement here | 0.743943 ± 0.00450042 (W 0.00186563) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.51895 ± 0.0298202 (W 0.00891135) | - | - | `*` one row has no measurement here | 3.7152 ± 0.0128723 (W 0.0115295) | - | - | `*` one row has no measurement here | 2.75173 ± 0.0190398 (W 0.00648587) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 6.49846 ± 0.0383764 (W 0.00792696) | - | - | `*` one row has no measurement here | 3.71301 ± 0.0132553 (W 0.00654498) | - | - | `*` one row has no measurement here | 2.73755 ± 0.021508 (W 0.00461452) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 29.1541 ± 0.162536 (W 0.0315064) | - | - | `*` one row has no measurement here | 15.1285 ± 0.0613511 (W 0.0166997) | - | - | `*` one row has no measurement here | 10.5489 ± 0.0898474 (W 0.0109202) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 29.2527 ± 0.243593 (W 0.0694066) | - | - | `*` one row has no measurement here | 14.9787 ± 0.0486318 (W 0.0171647) | - | - | `*` one row has no measurement here | 10.4627 ± 0.0730506 (W 0.0164415) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006813 ± 9.02827e-05 (W 5.77533e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0051 ± 0.000154653 (W 0.000234109) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.005355 ± 0.000107951 (W 0.00014853) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0067875 ± 7.2569e-05 (W 3.82621e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005175 ± 0.000133365 (W 0.000134663) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0052445 ± 8.27464e-05 (W 0.000169559) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.027151 ± 0.000110283 (W 0.000110029) | - | - | `*` one row has no measurement here | 0.013855 ± 0.000217551 (W 0.00036171) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0109455 ± 0.000146725 (W 0.000399004) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0271105 ± 6.63586e-05 (W 7.23339e-05) | - | - | `*` one row has no measurement here | 0.013951 ± 0.00033034 (W 0.0003358) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.011852 ± 0.000269316 (W 0.000445866) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.082297 ± 0.000526608 (W 0.000298341) | - | - | `*` one row has no measurement here | 0.0302665 ± 0.000150813 (W 0.000541964) | - | - | `*` one row has no measurement here | 0.022046 ± 0.00035525 (W 0.000304194) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.082161 ± 0.000280351 (W 0.000678284) | - | - | `*` one row has no measurement here | 0.0305315 ± 0.000195788 (W 0.000887418) | - | - | `*` one row has no measurement here | 0.021951 ± 0.000217536 (W 0.000363101) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.151021 ± 0.000839226 (W 0.00146486) | - | - | `*` one row has no measurement here | 0.05394 ± 0.000337798 (W 0.000382248) | - | - | `*` one row has no measurement here | 0.037023 ± 0.000214672 (W 0.000633011) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.151098 ± 0.000594933 (W 0.00121766) | - | - | `*` one row has no measurement here | 0.054152 ± 0.000271275 (W 0.000277218) | - | - | `*` one row has no measurement here | 0.0380155 ± 0.000738803 (W 0.000706832) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.00546 ± 0.00491051 (W 0.00265119) | - | - | `*` one row has no measurement here | 0.286779 ± 0.0012501 (W 0.00191931) | - | - | `*` one row has no measurement here | 0.173357 ± 0.00199528 (W 0.00211812) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.00506 ± 0.00472067 (W 0.00388756) | - | - | `*` one row has no measurement here | 0.287331 ± 0.00111343 (W 0.0022929) | - | - | `*` one row has no measurement here | 0.172954 ± 0.00439845 (W 0.00193491) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 7.47167 ± 0.0268998 (W 0.0139666) | - | - | `*` one row has no measurement here | 1.95222 ± 0.00587039 (W 0.00308609) | - | - | `*` one row has no measurement here | 1.06806 ± 0.0869666 (W 0.00451133) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 7.46387 ± 0.0318809 (W 0.0131814) | - | - | `*` one row has no measurement here | 1.947 ± 0.00779898 (W 0.0040906) | - | - | `*` one row has no measurement here | 1.07404 ± 0.0871729 (W 0.00535375) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.301256 ± 0.000773074 (W 0.0014249) | - | - | `*` one row has no measurement here | 0.103765 ± 0.00039212 (W 0.00144413) | - | - | `*` one row has no measurement here | 0.0686125 ± 0.000315474 (W 0.000831493) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.301386 ± 0.000567296 (W 0.00149332) | - | - | `*` one row has no measurement here | 0.104015 ± 0.000265388 (W 0.000912175) | - | - | `*` one row has no measurement here | 0.068542 ± 0.000115303 (W 0.000685883) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 17.8318 ± 0.0472662 (W 0.0250632) | - | - | `*` one row has no measurement here | 5.51413 ± 0.0131709 (W 0.0131981) | - | - | `*` one row has no measurement here | 4.04284 ± 0.223479 (W 0.167893) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 17.8515 ± 0.0305303 (W 0.0836449) | - | - | `*` one row has no measurement here | 5.51798 ± 0.00933946 (W 0.0129008) | - | - | `*` one row has no measurement here | 3.88975 ± 0.194559 (W 0.246391) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009788 ± 7.07119e-05 (W 7.1211e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009933 ± 0.00011144 (W 8.72687e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009974 ± 7.47897e-05 (W 8.40517e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0117065 ± 8.97584e-05 (W 0.000126253) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011977 ± 0.00031472 (W 0.000108503) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0119375 ± 7.05986e-05 (W 9.26377e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.038005 ± 0.000251542 (W 0.000164023) | - | - | `*` one row has no measurement here | 0.043638 ± 0.000523709 (W 0.00100745) | - | - | `*` one row has no measurement here | 0.048867 ± 0.000439184 (W 0.000663855) | - | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.044717 ± 0.000319728 (W 0.00023362) | - | - | `*` one row has no measurement here | 0.044362 ± 0.000534568 (W 0.000660819) | - | - | `*` one row has no measurement here | 0.0445385 ± 0.000633371 (W 0.000666863) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0920565 ± 0.000360085 (W 0.000233151) | - | - | `*` one row has no measurement here | 0.097626 ± 0.00177835 (W 0.0017829) | - | - | `*` one row has no measurement here | 0.100373 ± 0.00167352 (W 0.00244287) | - | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.114438 ± 0.000746651 (W 0.00213774) | - | - | `*` one row has no measurement here | 0.106858 ± 0.00164892 (W 0.00155196) | - | - | `*` one row has no measurement here | 0.107481 ± 0.00116807 (W 0.00196742) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.178165 ± 0.00107323 (W 0.00123268) | - | - | `*` one row has no measurement here | 0.170107 ± 0.00166461 (W 0.00186437) | - | - | `*` one row has no measurement here | 0.178246 ± 0.00137434 (W 0.00153919) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.243998 ± 0.00127963 (W 0.00148439) | - | - | `*` one row has no measurement here | 0.21339 ± 0.000966476 (W 0.00192882) | - | - | `*` one row has no measurement here | 0.209504 ± 0.00371722 (W 0.00125442) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.03404 ± 0.00381968 (W 0.0016089) | - | - | `*` one row has no measurement here | 0.624895 ± 0.00489019 (W 0.00266514) | - | - | `*` one row has no measurement here | 0.522981 ± 0.00622036 (W 0.00259312) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.43537 ± 0.00505736 (W 0.00647798) | - | - | `*` one row has no measurement here | 0.951839 ± 0.00521252 (W 0.00322747) | - | - | `*` one row has no measurement here | 0.891159 ± 0.0876139 (W 0.00303694) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 7.03479 ± 0.0175745 (W 0.0122606) | - | - | `*` one row has no measurement here | 3.04492 ± 0.0106271 (W 0.00469966) | - | - | `*` one row has no measurement here | 2.20312 ± 0.0906182 (W 0.00517437) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 9.10106 ± 0.0247694 (W 0.0127235) | - | - | `*` one row has no measurement here | 4.75442 ± 0.0567561 (W 0.0120428) | - | - | `*` one row has no measurement here | 4.08497 ± 0.404673 (W 0.016585) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.654446 ± 0.00155118 (W 0.00210719) | - | - | `*` one row has no measurement here | 0.463164 ± 0.00374753 (W 0.00219989) | - | - | `*` one row has no measurement here | 0.420415 ± 0.00397267 (W 0.00252504) | - | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.616146 ± 0.00152719 (W 0.00299873) | - | - | `*` one row has no measurement here | 0.500801 ± 0.00155915 (W 0.00273588) | - | - | `*` one row has no measurement here | 0.481383 ± 0.00190334 (W 0.0020687) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 23.0604 ± 0.0730668 (W 0.0469453) | - | - | `*` one row has no measurement here | 11.5007 ± 0.0768008 (W 0.0396575) | - | - | `*` one row has no measurement here | 8.35821 ± 0.0152819 (W 0.0200081) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 24.778 ± 0.153374 (W 0.0596501) | - | - | `*` one row has no measurement here | 12.6746 ± 0.0899137 (W 0.036795) | - | - | `*` one row has no measurement here | 10.7552 ± 0.0563049 (W 0.03247) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 22.068 ± 0.0709477 (W 0.0279078) | - | - | `*` one row has no measurement here | 6.26036 ± 0.0108282 (W 0.0119363) | - | - | `*` one row has no measurement here | 3.55728 ± 0.0463457 (W 0.0094048) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 26.614 ± 0.113561 (W 0.0378796) | - | - | `*` one row has no measurement here | 9.82508 ± 0.117779 (W 0.0876804) | - | - | `*` one row has no measurement here | 6.84891 ± 0.0517516 (W 0.0424769) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.538233 ± 0.00217603 (W 0.00259774) | - | - | `*` one row has no measurement here | 0.199218 ± 0.0023324 (W 0.00182547) | - | - | `*` one row has no measurement here | 0.150979 ± 0.00101642 (W 0.00221214) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.675053 ± 0.00274611 (W 0.0019353) | - | - | `*` one row has no measurement here | 0.29856 ± 0.00123781 (W 0.00182077) | - | - | `*` one row has no measurement here | 0.239362 ± 0.000904325 (W 0.0018977) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01375 ± 0.000293098 (W 5.29443e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015038 ± 0.00025912 (W 5.91728e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.015103 ± 0.000189171 (W 6.09044e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0171175 ± 0.000330342 (W 5.97295e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0180245 ± 0.000239083 (W 8.88566e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.018114 ± 0.000327862 (W 7.02279e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.0632755 ± 0.000572321 (W 0.000114612) | - | - | `*` one row has no measurement here | 0.066649 ± 0.00119129 (W 0.000149191) | - | - | `*` one row has no measurement here | 0.0658005 ± 0.000363859 (W 7.35945e-05) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.0731335 ± 0.000714885 (W 0.000707851) | - | - | `*` one row has no measurement here | 0.0755135 ± 0.000282241 (W 0.000175319) | - | - | `*` one row has no measurement here | 0.0756575 ± 0.000717977 (W 0.000159013) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.17713 ± 0.00166603 (W 0.00138774) | - | - | `*` one row has no measurement here | 0.170378 ± 0.000978212 (W 0.00100974) | - | - | `*` one row has no measurement here | 0.173798 ± 0.000923349 (W 0.00107445) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.205911 ± 0.00195313 (W 0.00233065) | - | - | `*` one row has no measurement here | 0.195536 ± 0.000726281 (W 0.00219978) | - | - | `*` one row has no measurement here | 0.202915 ± 0.000577361 (W 0.00229763) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.447118 ± 0.00207239 (W 0.00238294) | - | - | `*` one row has no measurement here | 0.364144 ± 0.00241534 (W 0.00247122) | - | - | `*` one row has no measurement here | 0.367032 ± 0.00260521 (W 0.00251292) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.422191 ± 0.00140597 (W 0.00199269) | - | - | `*` one row has no measurement here | 0.377613 ± 0.00397737 (W 0.00283602) | - | - | `*` one row has no measurement here | 0.385486 ± 0.0046407 (W 0.0029618) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.50591 ± 0.0176452 (W 0.00643657) | - | - | `*` one row has no measurement here | 2.13485 ± 0.019363 (W 0.00683579) | - | - | `*` one row has no measurement here | 1.96894 ± 0.0748909 (W 0.0104472) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.66113 ± 0.0138842 (W 0.00653976) | - | - | `*` one row has no measurement here | 2.45039 ± 0.0202259 (W 0.00780872) | - | - | `*` one row has no measurement here | 2.32457 ± 0.0939028 (W 0.0100726) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 25.0282 ± 0.0731168 (W 0.0491262) | - | - | `*` one row has no measurement here | 12.416 ± 0.0311853 (W 0.0205435) | - | - | `*` one row has no measurement here | 10.5431 ± 0.302096 (W 0.0156785) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 25.9601 ± 0.085275 (W 0.0573116) | - | - | `*` one row has no measurement here | 14.0972 ± 0.0714627 (W 0.0327119) | - | - | `*` one row has no measurement here | 12.4002 ± 0.621049 (W 0.019844) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.15216 ± 0.00580076 (W 0.00222839) | - | - | `*` one row has no measurement here | 0.646396 ± 0.00573066 (W 0.00353668) | - | - | `*` one row has no measurement here | 0.578623 ± 0.00238405 (W 0.00363774) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.03835 ± 0.00413831 (W 0.00251548) | - | - | `*` one row has no measurement here | 0.675521 ± 0.00364373 (W 0.00269611) | - | - | `*` one row has no measurement here | 0.631976 ± 0.00131867 (W 0.0020537) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 62.3423 ± 0.246875 (W 0.36569) | - | - | `*` one row has no measurement here | 19.3769 ± 0.181107 (W 0.0416667) | - | - | `*` one row has no measurement here | 12.1596 ± 0.042432 (W 0.0279914) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 59.055 ± 0.334014 (W 0.177162) | - | - | `*` one row has no measurement here | 20.5811 ± 0.0652139 (W 0.0493807) | - | - | `*` one row has no measurement here | 14.6459 ± 0.0710803 (W 0.0444293) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 58.5377 ± 0.404773 (W 0.0875707) | - | - | `*` one row has no measurement here | 17.0817 ± 0.112241 (W 0.0262164) | - | - | `*` one row has no measurement here | 10.8411 ± 0.0360274 (W 0.0256596) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 92.5208 ± 0.48007 (W 0.36505) | - | - | `*` one row has no measurement here | 37.1407 ± 0.163404 (W 0.123595) | - | - | `*` one row has no measurement here | 29.667 ± 0.113828 (W 0.0817188) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.894509 ± 0.00277531 (W 0.00263924) | - | - | `*` one row has no measurement here | 0.49282 ± 0.0032239 (W 0.00356431) | - | - | `*` one row has no measurement here | 0.450827 ± 0.00225833 (W 0.00321406) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.49039 ± 0.00717149 (W 0.00518814) | - | - | `*` one row has no measurement here | 0.826253 ± 0.00318129 (W 0.00291504) | - | - | `*` one row has no measurement here | 0.757122 ± 0.00561352 (W 0.00430057) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.012684 ± 5.89259e-05 (W 7.96503e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012719 ± 4.47232e-05 (W 4.71993e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012774 ± 5.97341e-05 (W 5.96318e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.012073 ± 7.22784e-05 (W 6.55359e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0121075 ± 5.51749e-05 (W 6.59933e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012057 ± 4.36841e-05 (W 7.48763e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.070209 ± 0.000433349 (W 0.00101978) | - | - | `*` one row has no measurement here | 0.0700175 ± 0.000456421 (W 0.000202596) | - | - | `*` one row has no measurement here | 0.0702455 ± 0.00053942 (W 0.000177246) | - | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.0661985 ± 0.000176712 (W 0.000105501) | - | - | `*` one row has no measurement here | 0.0664785 ± 0.000232039 (W 0.000113701) | - | - | `*` one row has no measurement here | 0.066479 ± 0.000266993 (W 0.00014279) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.114907 ± 0.000551533 (W 0.00126795) | - | - | `*` one row has no measurement here | 0.11275 ± 0.000476342 (W 0.000417299) | - | - | `*` one row has no measurement here | 0.112697 ± 0.000421767 (W 0.000322951) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.109463 ± 0.000503587 (W 0.00128319) | - | - | `*` one row has no measurement here | 0.108632 ± 0.000356308 (W 0.000332025) | - | - | `*` one row has no measurement here | 0.108179 ± 0.000466963 (W 0.000326312) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.21334 ± 0.000867692 (W 0.00143864) | - | - | `*` one row has no measurement here | 0.192825 ± 0.00068494 (W 0.00142751) | - | - | `*` one row has no measurement here | 0.193225 ± 0.000480616 (W 0.00116069) | - | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.209898 ± 0.00102826 (W 0.00128755) | - | - | `*` one row has no measurement here | 0.192906 ± 0.00126317 (W 0.00112053) | - | - | `*` one row has no measurement here | 0.195075 ± 0.00285329 (W 0.00185331) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.910728 ± 0.00300042 (W 0.00323819) | - | - | `*` one row has no measurement here | 0.605558 ± 0.00314554 (W 0.00284952) | - | - | `*` one row has no measurement here | 0.579359 ± 0.00256673 (W 0.00344113) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.877494 ± 0.00378521 (W 0.00202153) | - | - | `*` one row has no measurement here | 0.610005 ± 0.00300292 (W 0.00140655) | - | - | `*` one row has no measurement here | 0.588612 ± 0.0161584 (W 0.00160249) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 4.88636 ± 0.0164498 (W 0.00738693) | - | - | `*` one row has no measurement here | 2.11241 ± 0.00815529 (W 0.00469901) | - | - | `*` one row has no measurement here | 1.74007 ± 0.0148639 (W 0.00361152) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 4.67601 ± 0.0087767 (W 0.0180839) | - | - | `*` one row has no measurement here | 2.13793 ± 0.00490835 (W 0.00346017) | - | - | `*` one row has no measurement here | 1.79589 ± 0.125525 (W 0.00372449) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001077 ± 1.78885e-05 (W 3.27551e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001308 ± 6.31213e-05 (W 3.02594e-05) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.0013075 ± 9.66954e-06 (W 2.99178e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0024695 ± 2.65255e-05 (W 6.5764e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0029855 ± 2.83948e-05 (W 4.07276e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0029805 ± 1.32765e-05 (W 3.93341e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.004298 ± 3.60093e-05 (W 6.4009e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005114 ± 2.4771e-05 (W 3.44582e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.005065 ± 1.54973e-05 (W 6.08763e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0061965 ± 4.13795e-05 (W 4.87799e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007364 ± 3.34106e-05 (W 4.84085e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.007323 ± 4.83487e-05 (W 6.01238e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0168605 ± 8.69061e-05 (W 5.35237e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0172615 ± 7.20111e-05 (W 8.15385e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.016771 ± 9.10174e-05 (W 8.87574e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0536535 ± 0.000640703 (W 0.000365018) | - | - | `*` one row has no measurement here | 0.041202 ± 0.000308205 (W 0.000193783) | - | - | `*` one row has no measurement here | 0.0383865 ± 0.000288147 (W 0.000105635) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0106145 ± 5.49451e-05 (W 4.73375e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0111665 ± 2.80903e-05 (W 5.02054e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011196 ± 5.12211e-05 (W 3.20469e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.013179 ± 6.7671e-05 (W 0.000111068) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013606 ± 7.32548e-05 (W 7.58475e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.013586 ± 7.21593e-05 (W 5.957e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0371595 ± 0.000275042 (W 0.000115826) | - | - | `*` one row has no measurement here | 0.04076 ± 0.000554646 (W 0.000454082) | - | - | `*` one row has no measurement here | 0.0439115 ± 0.000367097 (W 0.0005113) | - | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.045535 ± 0.000372468 (W 0.000121673) | - | - | `*` one row has no measurement here | 0.047618 ± 0.000619983 (W 0.000467908) | - | - | `*` one row has no measurement here | 0.047133 ± 0.000586989 (W 0.000750595) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.089325 ± 0.00037638 (W 0.000755343) | - | - | `*` one row has no measurement here | 0.0885825 ± 0.000324434 (W 0.000863782) | - | - | `*` one row has no measurement here | 0.091884 ± 0.000487596 (W 0.000899661) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.115116 ± 0.00163685 (W 0.00255869) | - | - | `*` one row has no measurement here | 0.110303 ± 0.000460055 (W 0.00155995) | - | - | `*` one row has no measurement here | 0.112149 ± 0.000625752 (W 0.00241291) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.172251 ± 0.000725275 (W 0.00119723) | - | - | `*` one row has no measurement here | 0.137916 ± 0.000852874 (W 0.00119081) | - | - | `*` one row has no measurement here | 0.144956 ± 0.000927546 (W 0.000848356) | - | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.205403 ± 0.000505284 (W 0.0014524) | - | - | `*` one row has no measurement here | 0.17641 ± 0.000744626 (W 0.00121051) | - | - | `*` one row has no measurement here | 0.173062 ± 0.000877404 (W 0.00101164) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 1.00272 ± 0.00258009 (W 0.00220895) | - | - | `*` one row has no measurement here | 0.606751 ± 0.00384107 (W 0.00209689) | - | - | `*` one row has no measurement here | 0.515924 ± 0.00211167 (W 0.00176988) | - | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 1.1788 ± 0.00517577 (W 0.00394197) | - | - | `*` one row has no measurement here | 0.944824 ± 0.00443108 (W 0.0025474) | - | - | `*` one row has no measurement here | 0.890208 ± 0.00304162 (W 0.00279902) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 6.92694 ± 0.229588 (W 0.0117818) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2.85022 ± 0.00645748 (W 0.00579245) | - | - | `*` one row has no measurement here | 2.02226 ± 0.0430594 (W 0.00554209) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 7.6523 ± 0.598735 (W 0.014964) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.65302 ± 0.0671576 (W 0.01704) | - | - | `*` one row has no measurement here | 3.97221 ± 0.0344936 (W 0.0273843) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.03216 ± 0.000184027 (W 0.000148601) | - | - | `*` one row has no measurement here | 0.0328575 ± 0.000116155 (W 9.02571e-05) | - | - | `*` one row has no measurement here | 0.0330215 ± 0.000312207 (W 9.998e-05) | - | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.103893 ± 0.000497236 (W 0.000308793) | - | - | `*` one row has no measurement here | 0.096363 ± 0.000548018 (W 0.000665177) | - | - | `*` one row has no measurement here | 0.094244 ± 0.000436742 (W 0.000682753) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.230115 ± 0.000889172 (W 0.00141997) | - | - | `*` one row has no measurement here | 0.19453 ± 0.000829076 (W 0.00150151) | - | - | `*` one row has no measurement here | 0.179327 ± 0.00126819 (W 0.00151526) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.428669 ± 0.00139549 (W 0.00146487) | - | - | `*` one row has no measurement here | 0.309612 ± 0.00130563 (W 0.00144502) | - | - | `*` one row has no measurement here | 0.276411 ± 0.00110912 (W 0.00162589) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.62827 ± 0.00670672 (W 0.00443619) | - | - | `*` one row has no measurement here | 1.01972 ± 0.00172106 (W 0.00261728) | - | - | `*` one row has no measurement here | 0.89178 ± 0.00272065 (W 0.00277587) | - | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 15.7217 ± 1.2111 (W 0.0197036) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 5.35896 ± 0.0112033 (W 0.00857) | - | - | `*` one row has no measurement here | 2.98884 ± 0.0778988 (W 0.0053097) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.41487 ± 0.00744544 (W 0.00375624) | - | - | `*` one row has no measurement here | 0.823524 ± 0.00273385 (W 0.00265788) | - | - | `*` one row has no measurement here | 0.744644 ± 0.00255564 (W 0.00248943) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 54.5268 ± 0.264414 (W 0.195017) | - | - | `*` one row has no measurement here | 22.1917 ± 0.0779547 (W 0.0238352) | - | - | `*` one row has no measurement here | 15.906 ± 0.0724197 (W 0.0277454) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 52.0797 ± 0.280303 (W 0.0559165) | - | - | `*` one row has no measurement here | 16.0409 ± 0.0919277 (W 0.0301646) | - | - | `*` one row has no measurement here | 10.1158 ± 0.107063 (W 0.02376) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.55984 ± 0.0053326 (W 0.00513879) | - | - | `*` one row has no measurement here | 0.710319 ± 0.00176218 (W 0.00381908) | - | - | `*` one row has no measurement here | 0.565332 ± 0.00371649 (W 0.00283618) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0530955 ± 0.000415343 (W 0.000140984) | - | - | `*` one row has no measurement here | 0.0550875 ± 0.000323419 (W 0.000131807) | - | - | `*` one row has no measurement here | 0.054887 ± 0.000323361 (W 0.000151239) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.050158 ± 0.00033144 (W 0.000476752) | - | - | `*` one row has no measurement here | 0.0518315 ± 0.000270841 (W 0.000147967) | - | - | `*` one row has no measurement here | 0.0518615 ± 0.00033133 (W 0.000163263) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.185513 ± 0.000757472 (W 0.00136243) | - | - | `*` one row has no measurement here | 0.14074 ± 0.00076563 (W 0.000499549) | - | - | `*` one row has no measurement here | 0.140152 ± 0.000883877 (W 0.000885715) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.19431 ± 0.000513697 (W 0.00142501) | - | - | `*` one row has no measurement here | 0.14541 ± 0.000440528 (W 0.000568353) | - | - | `*` one row has no measurement here | 0.139775 ± 0.000322546 (W 0.000571322) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.436752 ± 0.00204637 (W 0.00206497) | - | - | `*` one row has no measurement here | 0.282014 ± 0.00164228 (W 0.00120259) | - | - | `*` one row has no measurement here | 0.257997 ± 0.00160411 (W 0.00156906) | - | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.497208 ± 0.00292906 (W 0.002444) | - | - | `*` one row has no measurement here | 0.323183 ± 0.00198664 (W 0.00157005) | - | - | `*` one row has no measurement here | 0.29994 ± 0.00187845 (W 0.00321266) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.879223 ± 0.00567627 (W 0.00142606) | - | - | `*` one row has no measurement here | 0.483333 ± 0.00278791 (W 0.00177175) | - | - | `*` one row has no measurement here | 0.408988 ± 0.0017799 (W 0.00147247) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.988606 ± 0.00323382 (W 0.0021595) | - | - | `*` one row has no measurement here | 0.5713 ± 0.00319767 (W 0.00278692) | - | - | `*` one row has no measurement here | 0.509156 ± 0.00456209 (W 0.0028333) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 5.52146 ± 0.0121007 (W 0.00929159) | - | - | `*` one row has no measurement here | 1.79607 ± 0.00309046 (W 0.0017706) | - | - | `*` one row has no measurement here | 1.31719 ± 0.00441866 (W 0.00425371) | - | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 5.79862 ± 0.0213263 (W 0.00826461) | - | - | `*` one row has no measurement here | 2.31523 ± 0.00943709 (W 0.00588983) | - | - | `*` one row has no measurement here | 1.87614 ± 0.00525438 (W 0.00571022) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 36.0816 ± 0.354145 (W 0.0720878) | - | - | `*` one row has no measurement here | 10.7351 ± 0.0208351 (W 0.0162972) | - | - | `*` one row has no measurement here | 5.79989 ± 0.0171302 (W 0.00653074) | - | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 37.8881 ± 0.137882 (W 0.0604476) | - | - | `*` one row has no measurement here | 13.1671 ± 0.045495 (W 0.0414504) | - | - | `*` one row has no measurement here | 8.50137 ± 0.0402136 (W 0.0440484) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 2.52768 ± 0.00930619 (W 0.00330803) | - | - | `*` one row has no measurement here | 1.11107 ± 0.00389708 (W 0.00291184) | - | - | `*` one row has no measurement here | 0.931585 ± 0.00382741 (W 0.00526507) | - | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 2.80137 ± 0.0137012 (W 0.0061277) | - | - | `*` one row has no measurement here | 1.48069 ± 0.00711821 (W 0.0051971) | - | - | `*` one row has no measurement here | 1.29521 ± 0.00298153 (W 0.00387686) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 125.922 ± 0.655969 (W 0.470248) | - | - | `*` one row has no measurement here | 40.7427 ± 0.149179 (W 0.0987667) | - | - | `*` one row has no measurement here | 26.0999 ± 0.0830791 (W 0.12346) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 129.286 ± 0.407234 (W 0.174028) | - | - | `*` one row has no measurement here | 49.5379 ± 0.172816 (W 0.139314) | - | - | `*` one row has no measurement here | 36.8541 ± 0.171712 (W 0.237172) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 55.4318 ± 0.117992 (W 0.207834) | - | - | `*` one row has no measurement here | 16.8816 ± 0.0719439 (W 0.0402218) | - | - | `*` one row has no measurement here | 10.5899 ± 0.0730924 (W 0.0222211) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 58.0715 ± 0.134227 (W 0.151629) | - | - | `*` one row has no measurement here | 17.8385 ± 0.117163 (W 0.0459946) | - | - | `*` one row has no measurement here | 11.1719 ± 0.1309 (W 0.0394667) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.64727 ± 0.00764902 (W 0.00630534) | - | - | `*` one row has no measurement here | 0.746876 ± 0.00281845 (W 0.0031457) | - | - | `*` one row has no measurement here | 0.59211 ± 0.00377713 (W 0.00282301) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.4702 ± 0.00929962 (W 0.00341791) | - | - | `*` one row has no measurement here | 0.574538 ± 0.00152667 (W 0.00143899) | - | - | `*` one row has no measurement here | 0.42588 ± 0.00145452 (W 0.00181101) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.055819 ± 0.000244038 (W 9.85394e-05) | - | - | `*` one row has no measurement here | 0.056876 ± 0.000366254 (W 9.78298e-05) | - | - | `*` one row has no measurement here | 0.056906 ± 0.000222388 (W 0.000148716) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.056354 ± 0.000227425 (W 0.000126736) | - | - | `*` one row has no measurement here | 0.0575285 ± 0.000376348 (W 0.000125914) | - | - | `*` one row has no measurement here | 0.0577195 ± 0.000329498 (W 0.000816348) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.212936 ± 0.00101945 (W 0.00152284) | - | - | `*` one row has no measurement here | 0.219493 ± 0.002247 (W 0.00132829) | - | - | `*` one row has no measurement here | 0.219713 ± 0.00141838 (W 0.00126479) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.214453 ± 0.00133478 (W 0.00135867) | - | - | `*` one row has no measurement here | 0.220718 ± 0.000971398 (W 0.00118604) | - | - | `*` one row has no measurement here | 0.223492 ± 0.00128943 (W 0.00122316) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.525102 ± 0.00218665 (W 0.00188833) | - | - | `*` one row has no measurement here | 0.515638 ± 0.00160047 (W 0.00205614) | - | - | `*` one row has no measurement here | 0.526104 ± 0.00250027 (W 0.00226259) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.527259 ± 0.00218179 (W 0.00218555) | - | - | `*` one row has no measurement here | 0.514756 ± 0.0024378 (W 0.00179335) | - | - | `*` one row has no measurement here | 0.536922 ± 0.00254743 (W 0.00137788) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04024 ± 0.00679766 (W 0.00244621) | - | - | `*` one row has no measurement here | 0.938025 ± 0.00728083 (W 0.00399699) | - | - | `*` one row has no measurement here | 0.96989 ± 0.00623257 (W 0.00279307) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.03973 ± 0.00391044 (W 0.00328519) | - | - | `*` one row has no measurement here | 0.94505 ± 0.00408925 (W 0.00326268) | - | - | `*` one row has no measurement here | 0.973946 ± 0.00356176 (W 0.00279633) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.22983 ± 0.0231954 (W 0.0114771) | - | - | `*` one row has no measurement here | 4.09773 ± 0.0251763 (W 0.00819256) | - | - | `*` one row has no measurement here | 4.02621 ± 0.00932207 (W 0.00804962) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 6.23019 ± 0.0278127 (W 0.0132965) | - | - | `*` one row has no measurement here | 4.12107 ± 0.0135126 (W 0.00976259) | - | - | `*` one row has no measurement here | 4.02875 ± 0.0190651 (W 0.00680989) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 43.9482 ± 0.189578 (W 0.107353) | - | - | `*` one row has no measurement here | 19.5914 ± 0.0464922 (W 0.0355935) | - | - | `*` one row has no measurement here | 16.8066 ± 0.0319813 (W 0.0648043) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 43.9157 ± 0.316321 (W 0.208184) | - | - | `*` one row has no measurement here | 19.7124 ± 0.0817868 (W 0.0668041) | - | - | `*` one row has no measurement here | 16.8063 ± 0.0405629 (W 0.0618247) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.51429 ± 0.00711381 (W 0.00478075) | - | - | `*` one row has no measurement here | 1.07898 ± 0.00775768 (W 0.00385899) | - | - | `*` one row has no measurement here | 1.02863 ± 0.00446318 (W 0.00579031) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.51492 ± 0.00595869 (W 0.00383583) | - | - | `*` one row has no measurement here | 1.08824 ± 0.00977257 (W 0.00460872) | - | - | `*` one row has no measurement here | 1.03305 ± 0.0057945 (W 0.00497992) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 60.0734 ± 0.145727 (W 0.0913503) | - | - | `*` one row has no measurement here | 30.007 ± 0.0996268 (W 0.0297297) | - | - | `*` one row has no measurement here | 24.8665 ± 0.0173321 (W 0.0340065) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 60.0307 ± 0.198437 (W 0.0762485) | - | - | `*` one row has no measurement here | 30.0761 ± 0.11436 (W 0.0466663) | - | - | `*` one row has no measurement here | 24.9148 ± 0.0670321 (W 0.0440116) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 54.6011 ± 0.186914 (W 0.0511611) | - | - | `*` one row has no measurement here | 24.5268 ± 0.0601101 (W 0.0403476) | - | - | `*` one row has no measurement here | 19.3357 ± 0.0815984 (W 0.0608068) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 54.6763 ± 0.130841 (W 0.198503) | - | - | `*` one row has no measurement here | 24.5519 ± 0.0506731 (W 0.0310684) | - | - | `*` one row has no measurement here | 19.3624 ± 0.0574278 (W 0.0216444) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.43874 ± 0.00317293 (W 0.00323315) | - | - | `*` one row has no measurement here | 1.01449 ± 0.00413065 (W 0.00253437) | - | - | `*` one row has no measurement here | 0.968733 ± 0.00261399 (W 0.00184309) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.43955 ± 0.00404515 (W 0.00333578) | - | - | `*` one row has no measurement here | 1.02029 ± 0.00454186 (W 0.00161571) | - | - | `*` one row has no measurement here | 0.969324 ± 0.00195789 (W 0.00340425) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.160996 ± 0.00912801 (W 0.0015572) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.161191 ± 0.000652517 (W 0.000144735) | - | - | `*` one row has no measurement here | 0.162587 ± 0.000833748 (W 0.000362219) | - | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.164021 ± 0.0109267 (W 0.00138376) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.164685 ± 0.00184497 (W 0.00139625) | - | - | `*` one row has no measurement here | 0.164689 ± 0.00742181 (W 0.000878206) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.672388 ± 0.0250903 (W 0.00194016) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.524059 ± 0.00280669 (W 0.00131299) | - | - | `*` one row has no measurement here | 0.51265 ± 0.000934293 (W 0.00226452) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.672107 ± 0.00691055 (W 0.00186757) | - | - | `*` one row has no measurement here | 0.527439 ± 0.00238698 (W 0.00178599) | - | - | `*` one row has no measurement here | 0.516165 ± 0.00316189 (W 0.00185846) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.61551 ± 0.00689232 (W 0.00519047) | - | - | `*` one row has no measurement here | 1.09971 ± 0.00571602 (W 0.00320439) | - | - | `*` one row has no measurement here | 1.07464 ± 0.00513142 (W 0.00317477) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.61889 ± 0.0143235 (W 0.00317348) | - | - | `*` one row has no measurement here | 1.10338 ± 0.00318883 (W 0.00215059) | - | - | `*` one row has no measurement here | 1.0857 ± 0.00500813 (W 0.00455268) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.08412 ± 0.0154902 (W 0.00399556) | - | - | `*` one row has no measurement here | 1.94047 ± 0.00810854 (W 0.0058908) | - | - | `*` one row has no measurement here | 1.87122 ± 0.0046923 (W 0.00307973) | - | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 3.09659 ± 0.0119589 (W 0.0100838) | - | - | `*` one row has no measurement here | 1.94408 ± 0.010003 (W 0.0034673) | - | - | `*` one row has no measurement here | 1.87996 ± 0.00687184 (W 0.0045484) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 16.6437 ± 0.0746516 (W 0.019665) | - | - | `*` one row has no measurement here | 8.25749 ± 0.0343314 (W 0.0137695) | - | - | `*` one row has no measurement here | 7.36596 ± 0.0399591 (W 0.0213124) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 16.6584 ± 0.0498114 (W 0.0269195) | - | - | `*` one row has no measurement here | 8.29517 ± 0.01847 (W 0.0143066) | - | - | `*` one row has no measurement here | 7.38538 ± 0.0168763 (W 0.0130291) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 104.861 ± 0.257323 (W 0.252893) | - | - | `*` one row has no measurement here | 40.4644 ± 0.0944384 (W 0.0507063) | - | - | `*` one row has no measurement here | 31.5373 ± 0.0994481 (W 0.0469798) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 104.932 ± 0.403672 (W 0.180777) | - | - | `*` one row has no measurement here | 40.5923 ± 0.171671 (W 0.0652824) | - | - | `*` one row has no measurement here | 31.6355 ± 0.10437 (W 0.0386939) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 3.08528 ± 0.0098455 (W 0.00469174) | - | - | `*` one row has no measurement here | 1.68398 ± 0.00772998 (W 0.00341706) | - | - | `*` one row has no measurement here | 1.48442 ± 0.0079098 (W 0.00590786) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 3.09203 ± 0.00987092 (W 0.00598502) | - | - | `*` one row has no measurement here | 1.69578 ± 0.0113803 (W 0.00365129) | - | - | `*` one row has no measurement here | 1.49607 ± 0.00477029 (W 0.00519944) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 140.981 ± 0.335778 (W 0.276402) | - | - | `*` one row has no measurement here | 53.7125 ± 0.0599817 (W 0.0990347) | - | - | `*` one row has no measurement here | 40.4485 ± 0.113167 (W 0.0704197) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 141.134 ± 0.550081 (W 0.228435) | - | - | `*` one row has no measurement here | 53.9688 ± 0.101969 (W 0.117848) | - | - | `*` one row has no measurement here | 40.5997 ± 0.0938409 (W 0.0897936) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 135.875 ± 0.414499 (W 0.152854) | - | - | `*` one row has no measurement here | 48.7273 ± 0.0883807 (W 0.0772669) | - | - | `*` one row has no measurement here | 35.42 ± 0.132378 (W 0.0386175) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 136.321 ± 0.346737 (W 0.36607) | - | - | `*` one row has no measurement here | 49.0805 ± 0.0888699 (W 0.094263) | - | - | `*` one row has no measurement here | 35.6109 ± 0.0921464 (W 0.0586762) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 3.05603 ± 0.0117105 (W 0.00581606) | - | - | `*` one row has no measurement here | 1.66349 ± 0.0044868 (W 0.00303861) | - | - | `*` one row has no measurement here | 1.46979 ± 0.00648282 (W 0.00420376) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 3.0757 ± 0.00926248 (W 0.00413064) | - | - | `*` one row has no measurement here | 1.68118 ± 0.00512081 (W 0.00400289) | - | - | `*` one row has no measurement here | 1.47531 ± 0.00259827 (W 0.00448376) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.103869 ± 0.00379751 (W 0.000705094) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.084693 ± 0.000332418 (W 0.00135169) | - | - | `*` one row has no measurement here | 0.081267 ± 0.000461399 (W 0.000249877) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.103942 ± 0.000438179 (W 0.00024302) | - | - | `*` one row has no measurement here | 0.0851415 ± 0.000483212 (W 0.000243349) | - | - | `*` one row has no measurement here | 0.0816335 ± 0.000443038 (W 0.00031183) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.40483 ± 0.00166085 (W 0.00248172) | - | - | `*` one row has no measurement here | 0.321554 ± 0.0013307 (W 0.00105768) | - | - | `*` one row has no measurement here | 0.258571 ± 0.00105848 (W 0.00151085) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.410037 ± 0.00106583 (W 0.00240004) | - | - | `*` one row has no measurement here | 0.320724 ± 0.00114876 (W 0.00138788) | - | - | `*` one row has no measurement here | 0.259966 ± 0.000772654 (W 0.00145858) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.17106 ± 0.00392851 (W 0.00275608) | - | - | `*` one row has no measurement here | 0.692165 ± 0.00295353 (W 0.00333915) | - | - | `*` one row has no measurement here | 0.543108 ± 0.00290918 (W 0.00247553) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 1.16176 ± 0.0032956 (W 0.00178717) | - | - | `*` one row has no measurement here | 0.690669 ± 0.00260637 (W 0.00304994) | - | - | `*` one row has no measurement here | 0.544469 ± 0.00341161 (W 0.00802529) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.27169 ± 0.0105641 (W 0.00254525) | - | - | `*` one row has no measurement here | 1.32787 ± 0.0055112 (W 0.00355903) | - | - | `*` one row has no measurement here | 0.977563 ± 0.021627 (W 0.00186217) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 2.27649 ± 0.00664988 (W 0.00425489) | - | - | `*` one row has no measurement here | 1.32978 ± 0.00588645 (W 0.003752) | - | - | `*` one row has no measurement here | 0.97911 ± 0.00441667 (W 0.00230931) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.8021 ± 0.041681 (W 0.00838009) | - | - | `*` one row has no measurement here | 5.28714 ± 0.0181474 (W 0.0086616) | - | - | `*` one row has no measurement here | 3.93428 ± 0.00872728 (W 0.00446122) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 10.784 ± 0.0386669 (W 0.0110371) | - | - | `*` one row has no measurement here | 5.29097 ± 0.0203743 (W 0.00767865) | - | - | `*` one row has no measurement here | 3.94043 ± 0.0180423 (W 0.00857531) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 59.1054 ± 0.216178 (W 0.0565248) | - | - | `*` one row has no measurement here | 24.5012 ± 0.0608156 (W 0.0279356) | - | - | `*` one row has no measurement here | 16.5242 ± 0.0511604 (W 0.021041) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 59.3639 ± 0.171562 (W 0.102135) | - | - | `*` one row has no measurement here | 24.5361 ± 0.0491653 (W 0.0317557) | - | - | `*` one row has no measurement here | 16.4997 ± 0.0436972 (W 0.0189278) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.017978 ± 7.63588e-05 (W 0.000103489) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009874 ± 9.14121e-05 (W 0.000161388) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008756 ± 0.000146038 (W 0.000320914) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.017959 ± 8.5631e-05 (W 8.17789e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009377 ± 0.000114869 (W 0.000126764) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0081155 ± 9.93693e-05 (W 0.000222867) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.091489 ± 0.0004042 (W 0.00156553) | - | - | `*` one row has no measurement here | 0.0368335 ± 0.000285937 (W 0.000638335) | - | - | `*` one row has no measurement here | 0.0245755 ± 0.000185222 (W 0.000675376) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.091708 ± 0.000421631 (W 0.000760875) | - | - | `*` one row has no measurement here | 0.0364535 ± 0.000427016 (W 0.000346425) | - | - | `*` one row has no measurement here | 0.0244955 ± 0.000300968 (W 0.000433358) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.266418 ± 0.000775097 (W 0.00183425) | - | - | `*` one row has no measurement here | 0.0882835 ± 0.00046176 (W 0.000514667) | - | - | `*` one row has no measurement here | 0.055974 ± 0.000305975 (W 0.000564596) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.267116 ± 0.000723192 (W 0.00165859) | - | - | `*` one row has no measurement here | 0.0883565 ± 0.000510415 (W 0.000978056) | - | - | `*` one row has no measurement here | 0.0556045 ± 0.000391828 (W 0.000619493) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.562374 ± 0.00230399 (W 0.00188104) | - | - | `*` one row has no measurement here | 0.159417 ± 0.000623065 (W 0.00109312) | - | - | `*` one row has no measurement here | 0.1026 ± 0.000852234 (W 0.00153591) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.562384 ± 0.0036798 (W 0.00217545) | - | - | `*` one row has no measurement here | 0.160053 ± 0.000644447 (W 0.00119869) | - | - | `*` one row has no measurement here | 0.102834 ± 0.000646785 (W 0.000799788) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 3.87068 ± 0.166759 (W 0.00737178) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.00417 ± 0.00396716 (W 0.00233733) | - | - | `*` one row has no measurement here | 0.527216 ± 0.00332039 (W 0.00210793) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 3.85982 ± 0.167014 (W 0.00357463) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.00235 ± 0.0028919 (W 0.00133578) | - | - | `*` one row has no measurement here | 0.530998 ± 0.00142541 (W 0.00186153) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 28.79 ± 1.19104 (W 0.05589) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.36751 ± 0.00861606 (W 0.00894417) | - | - | `*` one row has no measurement here | 3.84122 ± 0.00949986 (W 0.00598956) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 28.8307 ± 1.17552 (W 0.0469647) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.36786 ± 0.0171172 (W 0.0142681) | - | - | `*` one row has no measurement here | 3.84478 ± 0.00826923 (W 0.00688885) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 1.10371 ± 0.00596675 (W 0.00287742) | - | - | `*` one row has no measurement here | 0.299628 ± 0.00195047 (W 0.001912) | - | - | `*` one row has no measurement here | 0.172384 ± 0.00177104 (W 0.00267512) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 1.10502 ± 0.00486767 (W 0.00131049) | - | - | `*` one row has no measurement here | 0.297613 ± 0.00102206 (W 0.00134569) | - | - | `*` one row has no measurement here | 0.176027 ± 0.00176661 (W 0.00318967) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 68.515 ± 0.21555 (W 0.0972062) | - | - | `*` one row has no measurement here | 17.5294 ± 0.0219733 (W 0.0184377) | - | - | `*` one row has no measurement here | 9.50104 ± 0.0621476 (W 0.0624911) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 68.5476 ± 0.224823 (W 0.0774664) | - | - | `*` one row has no measurement here | 17.5381 ± 0.0301994 (W 0.0183616) | - | - | `*` one row has no measurement here | 9.49072 ± 0.0374933 (W 0.121235) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008395 ± 6.93707e-05 (W 5.06323e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008451 ± 4.67618e-05 (W 9.08779e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.008561 ± 7.32769e-05 (W 9.55841e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009883 ± 0.000112609 (W 9.50976e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.010134 ± 0.000100681 (W 7.93516e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0101195 ± 5.90345e-05 (W 0.000104201) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034435 ± 0.000324943 (W 0.000163445) | - | - | `*` one row has no measurement here | 0.0335685 ± 0.000324805 (W 0.000479785) | - | - | `*` one row has no measurement here | 0.0336685 ± 0.000259665 (W 0.000221454) | - | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037917 ± 0.000245007 (W 0.000132198) | - | - | `*` one row has no measurement here | 0.03761 ± 0.000635802 (W 0.000438538) | - | - | `*` one row has no measurement here | 0.037515 ± 0.000235437 (W 0.000701997) | - | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.0844515 ± 0.000319128 (W 0.000252618) | - | - | `*` one row has no measurement here | 0.0732855 ± 0.00126058 (W 0.000772213) | - | - | `*` one row has no measurement here | 0.075501 ± 0.000995575 (W 0.00101503) | - | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.096945 ± 0.000722434 (W 0.00193738) | - | - | `*` one row has no measurement here | 0.091084 ± 0.00121403 (W 0.0019259) | - | - | `*` one row has no measurement here | 0.093023 ± 0.000575512 (W 0.00243353) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.172219 ± 0.00142366 (W 0.00104911) | - | - | `*` one row has no measurement here | 0.131866 ± 0.00114177 (W 0.00125852) | - | - | `*` one row has no measurement here | 0.127734 ± 0.000766602 (W 0.000703603) | - | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.2195 ± 0.000617363 (W 0.00171831) | - | - | `*` one row has no measurement here | 0.187981 ± 0.000895545 (W 0.00191344) | - | - | `*` one row has no measurement here | 0.184172 ± 0.00266097 (W 0.00139525) | - | - | `*` one row has no measurement here |
| `lu/n256/b1` | 1.0454 ± 0.00343738 (W 0.0027729) | - | - | `*` one row has no measurement here | 0.546768 ± 0.00267025 (W 0.00283432) | - | - | `*` one row has no measurement here | 0.479101 ± 0.00416545 (W 0.00314148) | - | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.33151 ± 0.00592795 (W 0.00357257) | - | - | `*` one row has no measurement here | 0.841132 ± 0.00607719 (W 0.00334812) | - | - | `*` one row has no measurement here | 0.778337 ± 0.053461 (W 0.00412659) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 7.11393 ± 0.0188332 (W 0.0199231) | - | - | `*` one row has no measurement here | 2.76078 ± 0.00852747 (W 0.00773696) | - | - | `*` one row has no measurement here | 2.03375 ± 0.0605968 (W 0.00513738) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 8.49922 ± 0.0309942 (W 0.0178571) | - | - | `*` one row has no measurement here | 4.18345 ± 0.0159623 (W 0.00652088) | - | - | `*` one row has no measurement here | 3.51611 ± 0.284401 (W 0.0110622) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.48691 ± 0.00383582 (W 0.0023545) | - | - | `*` one row has no measurement here | 0.362151 ± 0.00285959 (W 0.0019583) | - | - | `*` one row has no measurement here | 0.345647 ± 0.00225801 (W 0.00159959) | - | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.507222 ± 0.00373762 (W 0.00328004) | - | - | `*` one row has no measurement here | 0.394699 ± 0.00254176 (W 0.00255198) | - | - | `*` one row has no measurement here | 0.376644 ± 0.00220336 (W 0.00204958) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 21.0502 ± 0.0546579 (W 0.0377267) | - | - | `*` one row has no measurement here | 8.68724 ± 0.0165788 (W 0.00879751) | - | - | `*` one row has no measurement here | 6.75877 ± 0.0165324 (W 0.00742927) | - | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 21.5368 ± 0.0745497 (W 0.0287571) | - | - | `*` one row has no measurement here | 9.21795 ± 0.0229303 (W 0.0119667) | - | - | `*` one row has no measurement here | 7.30468 ± 0.0215766 (W 0.0129635) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 22.7772 ± 0.0935885 (W 0.147771) | - | - | `*` one row has no measurement here | 6.0614 ± 0.0152241 (W 0.0109763) | - | - | `*` one row has no measurement here | 3.31892 ± 0.0208537 (W 0.00930916) | - | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 23.2871 ± 0.0984904 (W 0.0450772) | - | - | `*` one row has no measurement here | 6.50595 ± 0.0169544 (W 0.0122984) | - | - | `*` one row has no measurement here | 3.69479 ± 0.0106949 (W 0.010207) | - | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.55198 ± 0.00349573 (W 0.00190128) | - | - | `*` one row has no measurement here | 0.167401 ± 0.000864879 (W 0.000571251) | - | - | `*` one row has no measurement here | 0.102807 ± 0.00748851 (W 0.000534867) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.569002 ± 0.00204859 (W 0.0026053) | - | - | `*` one row has no measurement here | 0.188458 ± 0.000660553 (W 0.00143929) | - | - | `*` one row has no measurement here | 0.129493 ± 0.000794007 (W 0.00100615) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0135905 ± 9.946e-05 (W 3.84139e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0148575 ± 8.3612e-05 (W 4.63116e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0148175 ± 0.000116301 (W 5.60334e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.015153 ± 0.000118134 (W 6.19843e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.01614 ± 0.0001003 (W 4.63087e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0161355 ± 0.000130815 (W 8.05561e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.062604 ± 0.000272202 (W 0.00125288) | - | - | `*` one row has no measurement here | 0.066475 ± 0.00043162 (W 0.000141041) | - | - | `*` one row has no measurement here | 0.065418 ± 0.000286944 (W 0.000120736) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.0661835 ± 0.00029216 (W 0.000105185) | - | - | `*` one row has no measurement here | 0.0683795 ± 0.000402576 (W 0.00016734) | - | - | `*` one row has no measurement here | 0.0684445 ± 0.000413981 (W 0.000159972) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.174524 ± 0.000820676 (W 0.00117446) | - | - | `*` one row has no measurement here | 0.168058 ± 0.0013429 (W 0.00127104) | - | - | `*` one row has no measurement here | 0.173204 ± 0.00204487 (W 0.00146609) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.189837 ± 0.0108749 (W 0.0023586) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.180434 ± 0.00300754 (W 0.00209549) | - | - | `*` one row has no measurement here | 0.190499 ± 0.000768863 (W 0.00195282) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.395263 ± 0.00395669 (W 0.00266793) | - | - | `*` one row has no measurement here | 0.348837 ± 0.00448498 (W 0.00353659) | - | - | `*` one row has no measurement here | 0.348492 ± 0.00477117 (W 0.00202724) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.395507 ± 0.00206106 (W 0.00177015) | - | - | `*` one row has no measurement here | 0.353001 ± 0.00221401 (W 0.00303056) | - | - | `*` one row has no measurement here | 0.356928 ± 0.00581466 (W 0.00298848) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.34514 ± 0.0243873 (W 0.00946297) | - | - | `*` one row has no measurement here | 2.08452 ± 0.0106973 (W 0.00792436) | - | - | `*` one row has no measurement here | 1.95296 ± 0.00791935 (W 0.0083891) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.5451 ± 0.0299702 (W 0.00982462) | - | - | `*` one row has no measurement here | 2.33234 ± 0.00667832 (W 0.00826004) | - | - | `*` one row has no measurement here | 2.19836 ± 0.0611445 (W 0.0202747) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 24.9768 ± 0.153762 (W 0.026948) | - | - | `*` one row has no measurement here | 12.478 ± 0.0575782 (W 0.0166021) | - | - | `*` one row has no measurement here | 10.5589 ± 0.188449 (W 0.021925) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 25.3696 ± 0.353905 (W 0.0379867) | - | - | `*` one row has no measurement here | 13.5524 ± 0.0681274 (W 0.0202128) | - | - | `*` one row has no measurement here | 11.8919 ± 0.445096 (W 0.0265061) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.937881 ± 0.0103763 (W 0.00230691) | - | - | `*` one row has no measurement here | 0.546424 ± 0.00286275 (W 0.00254789) | - | - | `*` one row has no measurement here | 0.501167 ± 0.00338411 (W 0.00244026) | - | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.930884 ± 0.00296251 (W 0.00339199) | - | - | `*` one row has no measurement here | 0.574717 ± 0.00212972 (W 0.00289154) | - | - | `*` one row has no measurement here | 0.532929 ± 0.00313633 (W 0.00367158) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 59.1422 ± 0.301117 (W 0.124756) | - | - | `*` one row has no measurement here | 17.3977 ± 0.123812 (W 0.0205947) | - | - | `*` one row has no measurement here | 11.2403 ± 0.0507347 (W 0.0294787) | - | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 55.7806 ± 0.681498 (W 0.749453) | - | - | `*` one row has no measurement here | 17.0231 ± 0.0830982 (W 0.0300599) | - | - | `*` one row has no measurement here | 11.2993 ± 0.317987 (W 0.0188666) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 96.603 ± 0.946101 (W 0.724957) | - | - | `*` one row has no measurement here | 35.4086 ± 0.450085 (W 0.0629552) | - | - | `*` one row has no measurement here | 27.0199 ± 0.128427 (W 0.132701) | - | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 88.4371 ± 1.01724 (W 0.253058) | - | - | `*` one row has no measurement here | 33.7974 ± 0.628938 (W 0.102853) | - | - | `*` one row has no measurement here | 26.8525 ± 0.0847195 (W 0.0790957) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.41093 ± 0.00955643 (W 0.00363528) | - | - | `*` one row has no measurement here | 0.697403 ± 0.0309261 (W 0.00388608) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.612532 ± 0.0068411 (W 0.00390824) | - | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.3854 ± 0.00645247 (W 0.00462928) | - | - | `*` one row has no measurement here | 0.708373 ± 0.00287544 (W 0.00312101) | - | - | `*` one row has no measurement here | 0.635194 ± 0.00226201 (W 0.00214918) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.011377 ± 7.11496e-05 (W 5.69357e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.011396 ± 5.77249e-05 (W 4.45221e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0114165 ± 5.01358e-05 (W 3.5888e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0120075 ± 7.56589e-05 (W 9.19391e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012093 ± 6.06025e-05 (W 5.85928e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.012077 ± 5.27029e-05 (W 8.33823e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.064686 ± 0.000259607 (W 0.0010315) | - | - | `*` one row has no measurement here | 0.0651055 ± 0.000436856 (W 0.000166954) | - | - | `*` one row has no measurement here | 0.064893 ± 0.000339027 (W 0.000201417) | - | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.066431 ± 0.000287766 (W 0.000138488) | - | - | `*` one row has no measurement here | 0.0665355 ± 0.000322857 (W 0.000173857) | - | - | `*` one row has no measurement here | 0.0666565 ± 0.000224624 (W 0.00010578) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.105832 ± 0.00048274 (W 0.000210432) | - | - | `*` one row has no measurement here | 0.103705 ± 0.000455251 (W 0.000233686) | - | - | `*` one row has no measurement here | 0.103467 ± 0.000307941 (W 0.000217383) | - | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.109781 ± 0.000547403 (W 0.000349063) | - | - | `*` one row has no measurement here | 0.10878 ± 0.000631063 (W 0.000342308) | - | - | `*` one row has no measurement here | 0.108522 ± 0.000269418 (W 0.000646755) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.197604 ± 0.000743333 (W 0.0012254) | - | - | `*` one row has no measurement here | 0.180173 ± 0.000753285 (W 0.00121718) | - | - | `*` one row has no measurement here | 0.18168 ± 0.000257885 (W 0.00116899) | - | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.203823 ± 0.000730691 (W 0.00146724) | - | - | `*` one row has no measurement here | 0.18936 ± 0.00102022 (W 0.00133326) | - | - | `*` one row has no measurement here | 0.189506 ± 0.000616334 (W 0.00109663) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.806614 ± 0.0019216 (W 0.00200825) | - | - | `*` one row has no measurement here | 0.532919 ± 0.00202085 (W 0.00224414) | - | - | `*` one row has no measurement here | 0.513078 ± 0.00231456 (W 0.002288) | - | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.836604 ± 0.00258891 (W 0.00279923) | - | - | `*` one row has no measurement here | 0.569551 ± 0.00252162 (W 0.00232276) | - | - | `*` one row has no measurement here | 0.548898 ± 0.0106304 (W 0.00149272) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 4.42518 ± 0.0165601 (W 0.00909282) | - | - | `*` one row has no measurement here | 1.80314 ± 0.0045823 (W 0.00225899) | - | - | `*` one row has no measurement here | 1.4766 ± 0.0141957 (W 0.00389809) | - | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 4.51341 ± 0.0203143 (W 0.00711677) | - | - | `*` one row has no measurement here | 1.97126 ± 0.00645548 (W 0.00462023) | - | - | `*` one row has no measurement here | 1.63575 ± 0.093157 (W 0.00420095) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.001112 ± 6.33772e-06 (W 3.82697e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.001328 ± 1.02062e-05 (W 2.36872e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0013375 ± 2.2441e-05 (W 3.5882e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0024445 ± 2.26046e-05 (W 3.91844e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.003051 ± 1.64975e-05 (W 3.94272e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0029255 ± 1.93287e-05 (W 3.59618e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0039875 ± 2.20673e-05 (W 6.60624e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0050595 ± 2.63622e-05 (W 5.96234e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.004709 ± 3.20234e-05 (W 3.62828e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`.

### triangular_solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0059815 ± 2.71348e-05 (W 6.3421e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0073835 ± 4.29449e-05 (W 3.55085e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.006988 ± 5.38903e-05 (W 5.14061e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0155545 ± 0.000167397 (W 6.64725e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0180985 ± 0.000179516 (W 0.000215599) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.017628 ± 0.000136208 (W 9.59111e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0516845 ± 0.000827723 (W 0.000403879) | - | - | `*` one row has no measurement here | 0.0438745 ± 0.000889036 (W 0.000385348) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.0436955 ± 0.000165994 (W 0.000413973) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009227 ± 5.20794e-05 (W 3.05928e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0098785 ± 7.18443e-05 (W 7.29591e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0099085 ± 4.5865e-05 (W 5.80141e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011051 ± 7.275e-05 (W 6.95243e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0114865 ± 7.7876e-05 (W 5.96973e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0115565 ± 4.60174e-05 (W 5.06234e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0352825 ± 0.000164713 (W 0.000128777) | - | - | `*` one row has no measurement here | 0.036398 ± 0.000343458 (W 0.000316868) | - | - | `*` one row has no measurement here | 0.036138 ± 0.000387211 (W 0.000313019) | - | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.038642 ± 0.00024568 (W 7.95128e-05) | - | - | `*` one row has no measurement here | 0.040411 ± 0.000257284 (W 0.000575657) | - | - | `*` one row has no measurement here | 0.0400095 ± 0.000494116 (W 0.000631368) | - | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.0865845 ± 0.000520083 (W 0.00118356) | - | - | `*` one row has no measurement here | 0.076811 ± 0.000341663 (W 0.000420576) | - | - | `*` one row has no measurement here | 0.0773715 ± 0.000381133 (W 0.000534855) | - | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.099976 ± 0.000695176 (W 0.0019587) | - | - | `*` one row has no measurement here | 0.0955645 ± 0.000723216 (W 0.00249088) | - | - | `*` one row has no measurement here | 0.0963715 ± 0.000596862 (W 0.00247221) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.171589 ± 0.000975468 (W 0.00107072) | - | - | `*` one row has no measurement here | 0.134462 ± 0.00120367 (W 0.000950641) | - | - | `*` one row has no measurement here | 0.133541 ± 0.00151272 (W 0.000587566) | - | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.177749 ± 0.00112515 (W 0.00143069) | - | - | `*` one row has no measurement here | 0.150241 ± 0.00128989 (W 0.000757385) | - | - | `*` one row has no measurement here | 0.146667 ± 0.000888494 (W 0.000752706) | - | - | `*` one row has no measurement here |
| `solve/n256/b1` | 1.03442 ± 0.038103 (W 0.00335006) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.524657 ± 0.00226496 (W 0.00346168) | - | - | `*` one row has no measurement here | 0.470922 ± 0.00160801 (W 0.00222434) | - | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 1.07277 ± 0.0738852 (W 0.00253382) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.839414 ± 0.00347992 (W 0.00364128) | - | - | `*` one row has no measurement here | 0.778681 ± 0.00277271 (W 0.00287764) | - | - | `*` one row has no measurement here |
| `solve/n512/b1` | 7.01571 ± 0.0235792 (W 0.0104944) | - | - | `*` one row has no measurement here | 2.56662 ± 0.00969341 (W 0.00416613) | - | - | `*` one row has no measurement here | 1.89416 ± 0.0259811 (W 0.0037746) | - | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 7.17863 ± 0.0339707 (W 0.0126666) | - | - | `*` one row has no measurement here | 4.07645 ± 0.0489835 (W 0.0105168) | - | - | `*` one row has no measurement here | 3.38637 ± 0.0141307 (W 0.00758679) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0244205 ± 0.000251208 (W 0.000146882) | - | - | `*` one row has no measurement here | 0.025287 ± 0.000192851 (W 0.000106166) | - | - | `*` one row has no measurement here | 0.0252875 ± 0.000203565 (W 0.000104897) | - | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.103292 ± 0.000574908 (W 0.00144861) | - | - | `*` one row has no measurement here | 0.088619 ± 0.000371455 (W 0.000385077) | - | - | `*` one row has no measurement here | 0.086728 ± 0.000451459 (W 0.000484872) | - | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.238842 ± 0.00234541 (W 0.00132786) | - | - | `*` one row has no measurement here | 0.177129 ± 0.000832502 (W 0.00123971) | - | - | `*` one row has no measurement here | 0.168607 ± 0.000899246 (W 0.00127955) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.439464 ± 0.00343372 (W 0.00162825) | - | - | `*` one row has no measurement here | 0.285452 ± 0.00211639 (W 0.00184749) | - | - | `*` one row has no measurement here | 0.261156 ± 0.00146474 (W 0.00222122) | - | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.38093 ± 0.00743702 (W 0.00275113) | - | - | `*` one row has no measurement here | 0.930632 ± 0.00408862 (W 0.0012147) | - | - | `*` one row has no measurement here | 0.837539 ± 0.0040079 (W 0.00204753) | - | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 14.8328 ± 0.04385 (W 0.0160253) | - | - | `*` one row has no measurement here | 5.05684 ± 0.0135133 (W 0.00639505) | - | - | `*` one row has no measurement here | 2.81694 ± 0.00807262 (W 0.00431262) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.17159 ± 0.00336664 (W 0.00349785) | - | - | `*` one row has no measurement here | 0.72307 ± 0.00276555 (W 0.00284043) | - | - | `*` one row has no measurement here | 0.66772 ± 0.00313802 (W 0.00177286) | - | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 47.5297 ± 0.160551 (W 0.0379823) | - | - | `*` one row has no measurement here | 19.3914 ± 0.0359701 (W 0.0296912) | - | - | `*` one row has no measurement here | 14.2281 ± 0.0381768 (W 0.0204726) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 50.6287 ± 0.226779 (W 0.143164) | - | - | `*` one row has no measurement here | 13.1033 ± 0.0490102 (W 0.0162819) | - | - | `*` one row has no measurement here | 6.87586 ± 0.0285996 (W 0.0116663) | - | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.25687 ± 0.00383632 (W 0.00278941) | - | - | `*` one row has no measurement here | 0.394653 ± 0.00180751 (W 0.00188837) | - | - | `*` one row has no measurement here | 0.251394 ± 0.00093472 (W 0.00151019) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0457355 ± 0.000245752 (W 0.000217698) | - | - | `*` one row has no measurement here | 0.0471375 ± 0.000231391 (W 0.000166953) | - | - | `*` one row has no measurement here | 0.047183 ± 0.000191653 (W 0.000130798) | - | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0482195 ± 0.000307666 (W 0.000224636) | - | - | `*` one row has no measurement here | 0.0500285 ± 0.000323091 (W 0.000190793) | - | - | `*` one row has no measurement here | 0.0499735 ± 0.000225521 (W 0.000150655) | - | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.182013 ± 0.000974819 (W 0.00156334) | - | - | `*` one row has no measurement here | 0.130283 ± 0.000924782 (W 0.0005475) | - | - | `*` one row has no measurement here | 0.123689 ± 0.000762805 (W 0.00040757) | - | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.187588 ± 0.0010194 (W 0.00138997) | - | - | `*` one row has no measurement here | 0.13814 ± 0.00223848 (W 0.00113407) | - | - | `*` one row has no measurement here | 0.132768 ± 0.000463728 (W 0.000604384) | - | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.443373 ± 0.00173069 (W 0.00189619) | - | - | `*` one row has no measurement here | 0.260692 ± 0.0018023 (W 0.0018918) | - | - | `*` one row has no measurement here | 0.234869 ± 0.000398124 (W 0.00174362) | - | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.48109 ± 0.00232411 (W 0.00233135) | - | - | `*` one row has no measurement here | 0.30779 ± 0.000848218 (W 0.00211949) | - | - | `*` one row has no measurement here | 0.284298 ± 0.000908129 (W 0.00227631) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.88023 ± 0.0033259 (W 0.00154268) | - | - | `*` one row has no measurement here | 0.447969 ± 0.00228515 (W 0.00232644) | - | - | `*` one row has no measurement here | 0.37295 ± 0.00203115 (W 0.00168469) | - | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.959758 ± 0.00412285 (W 0.00251131) | - | - | `*` one row has no measurement here | 0.546027 ± 0.00184416 (W 0.00289228) | - | - | `*` one row has no measurement here | 0.481612 ± 0.00454138 (W 0.00295132) | - | - | `*` one row has no measurement here |
| `qr/n256/b1` | 5.24491 ± 0.0202136 (W 0.0076652) | - | - | `*` one row has no measurement here | 1.70856 ± 0.00212212 (W 0.00228783) | - | - | `*` one row has no measurement here | 1.26543 ± 0.00385764 (W 0.00268672) | - | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 5.6913 ± 0.0237907 (W 0.00818989) | - | - | `*` one row has no measurement here | 2.20412 ± 0.00616676 (W 0.00842036) | - | - | `*` one row has no measurement here | 1.77124 ± 0.00738228 (W 0.00535895) | - | - | `*` one row has no measurement here |
| `qr/n512/b1` | 35.332 ± 0.139146 (W 0.0393453) | - | - | `*` one row has no measurement here | 10.3296 ± 0.0164691 (W 0.00650592) | - | - | `*` one row has no measurement here | 5.57921 ± 0.0133958 (W 0.0086808) | - | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 37.1961 ± 0.158064 (W 0.0521916) | - | - | `*` one row has no measurement here | 12.4899 ± 0.0302095 (W 0.0194454) | - | - | `*` one row has no measurement here | 7.80986 ± 0.0166029 (W 0.0209187) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 2.32692 ± 0.011935 (W 0.00276217) | - | - | `*` one row has no measurement here | 1.06116 ± 0.00263919 (W 0.00278575) | - | - | `*` one row has no measurement here | 0.86087 ± 0.00318155 (W 0.00183906) | - | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 2.67257 ± 0.0104635 (W 0.0039501) | - | - | `*` one row has no measurement here | 1.35427 ± 0.00286362 (W 0.00676115) | - | - | `*` one row has no measurement here | 1.16928 ± 0.00422854 (W 0.00472481) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 118.245 ± 0.397687 (W 0.344398) | - | - | `*` one row has no measurement here | 38.8545 ± 0.0297238 (W 0.0733798) | - | - | `*` one row has no measurement here | 26.3401 ± 0.0720448 (W 0.0549825) | - | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 125.812 ± 0.359986 (W 0.174893) | - | - | `*` one row has no measurement here | 45.485 ± 0.22525 (W 0.117001) | - | - | `*` one row has no measurement here | 33.0078 ± 0.0801012 (W 0.0897284) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 53.9665 ± 0.283363 (W 0.126839) | - | - | `*` one row has no measurement here | 13.9393 ± 0.0622373 (W 0.0239676) | - | - | `*` one row has no measurement here | 7.35298 ± 0.0213903 (W 0.0131882) | - | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 54.4953 ± 0.259392 (W 0.168727) | - | - | `*` one row has no measurement here | 14.4763 ± 0.0347025 (W 0.020605) | - | - | `*` one row has no measurement here | 7.84746 ± 0.0290387 (W 0.0177057) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.3412 ± 0.00443414 (W 0.00246733) | - | - | `*` one row has no measurement here | 0.429785 ± 0.00185238 (W 0.00155607) | - | - | `*` one row has no measurement here | 0.275301 ± 0.000814635 (W 0.000909899) | - | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.36537 ± 0.00533508 (W 0.00439275) | - | - | `*` one row has no measurement here | 0.463699 ± 0.00225946 (W 0.0019169) | - | - | `*` one row has no measurement here | 0.314265 ± 0.00989475 (W 0.00192067) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.056626 ± 0.000351815 (W 0.000119607) | - | - | `*` one row has no measurement here | 0.058158 ± 0.000254389 (W 8.26182e-05) | - | - | `*` one row has no measurement here | 0.058029 ± 0.000234449 (W 9.95165e-05) | - | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.0569825 ± 0.000329646 (W 0.000118258) | - | - | `*` one row has no measurement here | 0.058388 ± 0.000237982 (W 0.000129911) | - | - | `*` one row has no measurement here | 0.0586995 ± 0.000293175 (W 8.88629e-05) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.212332 ± 0.00112857 (W 0.00140323) | - | - | `*` one row has no measurement here | 0.218139 ± 0.000725728 (W 0.00119596) | - | - | `*` one row has no measurement here | 0.218154 ± 0.0017278 (W 0.00161385) | - | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.212502 ± 0.000751199 (W 0.00150581) | - | - | `*` one row has no measurement here | 0.218714 ± 0.000907458 (W 0.00120199) | - | - | `*` one row has no measurement here | 0.222197 ± 0.000865279 (W 0.00119033) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.533249 ± 0.00222438 (W 0.00224602) | - | - | `*` one row has no measurement here | 0.521896 ± 0.00145421 (W 0.00187595) | - | - | `*` one row has no measurement here | 0.532854 ± 0.00218047 (W 0.00202538) | - | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.532797 ± 0.00252248 (W 0.00211107) | - | - | `*` one row has no measurement here | 0.520425 ± 0.00205932 (W 0.00181073) | - | - | `*` one row has no measurement here | 0.542169 ± 0.00222282 (W 0.0017621) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.018 ± 0.00567149 (W 0.00142331) | - | - | `*` one row has no measurement here | 0.915879 ± 0.00491374 (W 0.00245577) | - | - | `*` one row has no measurement here | 0.953177 ± 0.00479843 (W 0.00192338) | - | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.01778 ± 0.00281272 (W 0.00147837) | - | - | `*` one row has no measurement here | 0.92033 ± 0.00616546 (W 0.00269205) | - | - | `*` one row has no measurement here | 0.953607 ± 0.00534389 (W 0.00324501) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.0722 ± 0.0490163 (W 0.0138297) | - | - | `*` one row has no measurement here | 3.98097 ± 0.0064806 (W 0.0105115) | - | - | `*` one row has no measurement here | 3.8937 ± 0.0110995 (W 0.0111156) | - | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 6.10105 ± 0.0228432 (W 0.0127904) | - | - | `*` one row has no measurement here | 3.9848 ± 0.017164 (W 0.0126332) | - | - | `*` one row has no measurement here | 3.9091 ± 0.0184516 (W 0.0108412) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 42.8805 ± 0.0863822 (W 0.14271) | - | - | `*` one row has no measurement here | 18.6495 ± 0.19593 (W 0.0620813) | - | - | `*` one row has no measurement here | 15.8809 ± 0.0673723 (W 0.030397) | - | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 43.0272 ± 0.174111 (W 0.18337) | - | - | `*` one row has no measurement here | 18.7958 ± 0.0469814 (W 0.0626087) | - | - | `*` one row has no measurement here | 15.9262 ± 0.0636283 (W 0.0635331) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.44552 ± 0.00409607 (W 0.00170214) | - | - | `*` one row has no measurement here | 1.0178 ± 0.00332411 (W 0.00207539) | - | - | `*` one row has no measurement here | 0.969164 ± 0.0051822 (W 0.0027557) | - | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.44846 ± 0.00591395 (W 0.00451223) | - | - | `*` one row has no measurement here | 1.02688 ± 0.00319415 (W 0.00302557) | - | - | `*` one row has no measurement here | 0.968382 ± 0.00121825 (W 0.00388228) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 54.4855 ± 0.179273 (W 0.0811128) | - | - | `*` one row has no measurement here | 24.4646 ± 0.0782275 (W 0.0231926) | - | - | `*` one row has no measurement here | 19.311 ± 0.214344 (W 0.0379785) | - | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 54.6158 ± 0.173005 (W 0.107624) | - | - | `*` one row has no measurement here | 24.547 ± 0.0507826 (W 0.0255565) | - | - | `*` one row has no measurement here | 19.3251 ± 0.0291938 (W 0.0389406) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 60.1473 ± 0.158222 (W 0.10062) | - | - | `*` one row has no measurement here | 30.0432 ± 0.0976048 (W 0.0336985) | - | - | `*` one row has no measurement here | 24.8741 ± 0.0378389 (W 0.0367464) | - | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 60.192 ± 0.145488 (W 0.0544399) | - | - | `*` one row has no measurement here | 30.0596 ± 0.0430123 (W 0.0505196) | - | - | `*` one row has no measurement here | 24.9125 ± 0.0629258 (W 0.0368882) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.52122 ± 0.0052138 (W 0.00451162) | - | - | `*` one row has no measurement here | 1.08185 ± 0.00723719 (W 0.00590411) | - | - | `*` one row has no measurement here | 1.03722 ± 0.00910615 (W 0.00500994) | - | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.52139 ± 0.00447863 (W 0.00777999) | - | - | `*` one row has no measurement here | 1.09408 ± 0.00681933 (W 0.00500657) | - | - | `*` one row has no measurement here | 1.03629 ± 0.0055705 (W 0.00457472) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.160143 ± 0.0024401 (W 0.000402052) | - | - | `*` one row has no measurement here | 0.164901 ± 0.0102297 (W 0.000840411) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.163119 ± 0.00171908 (W 0.00124922) | - | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.161042 ± 0.00148906 (W 0.00125171) | - | - | `*` one row has no measurement here | 0.164881 ± 0.0125633 (W 0.0015343) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.164322 ± 0.00177956 (W 0.000662075) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.673158 ± 0.00278495 (W 0.00223013) | - | - | `*` one row has no measurement here | 0.523744 ± 0.0016757 (W 0.00165599) | - | - | `*` one row has no measurement here | 0.511607 ± 0.00261071 (W 0.00223454) | - | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.674826 ± 0.00267888 (W 0.00174794) | - | - | `*` one row has no measurement here | 0.53083 ± 0.00386403 (W 0.00136349) | - | - | `*` one row has no measurement here | 0.515503 ± 0.00328444 (W 0.00180334) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.61719 ± 0.00878944 (W 0.00383282) | - | - | `*` one row has no measurement here | 1.10168 ± 0.00399804 (W 0.00289881) | - | - | `*` one row has no measurement here | 1.07597 ± 0.00394084 (W 0.00277838) | - | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.61378 ± 0.018545 (W 0.00243555) | - | - | `*` one row has no measurement here | 1.10325 ± 0.00616941 (W 0.0029629) | - | - | `*` one row has no measurement here | 1.08617 ± 0.0062463 (W 0.00441517) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.08433 ± 0.014914 (W 0.00747414) | - | - | `*` one row has no measurement here | 1.93508 ± 0.00722285 (W 0.00262006) | - | - | `*` one row has no measurement here | 1.86256 ± 0.00375417 (W 0.00335761) | - | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 3.09251 ± 0.00796053 (W 0.00417487) | - | - | `*` one row has no measurement here | 1.94263 ± 0.00613994 (W 0.00488554) | - | - | `*` one row has no measurement here | 1.87308 ± 0.00844489 (W 0.00362996) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 16.5185 ± 0.068523 (W 0.0177984) | - | - | `*` one row has no measurement here | 8.17794 ± 0.0176465 (W 0.0145418) | - | - | `*` one row has no measurement here | 7.26149 ± 0.0262717 (W 0.0120888) | - | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 16.5455 ± 0.0705997 (W 0.0205068) | - | - | `*` one row has no measurement here | 8.22332 ± 0.0292917 (W 0.00819162) | - | - | `*` one row has no measurement here | 7.31017 ± 0.0210509 (W 0.0113297) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 103.986 ± 0.329095 (W 0.143592) | - | - | `*` one row has no measurement here | 39.6019 ± 0.0796556 (W 0.0730615) | - | - | `*` one row has no measurement here | 30.6549 ± 0.0690918 (W 0.0383321) | - | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 103.919 ± 0.412329 (W 0.137158) | - | - | `*` one row has no measurement here | 39.6672 ± 0.108882 (W 0.0590318) | - | - | `*` one row has no measurement here | 30.8202 ± 0.125041 (W 0.0845438) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 3.05342 ± 0.018574 (W 0.00276606) | - | - | `*` one row has no measurement here | 1.64375 ± 0.00684859 (W 0.00335163) | - | - | `*` one row has no measurement here | 1.44915 ± 0.00499698 (W 0.00562136) | - | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 3.05846 ± 0.0115314 (W 0.00443194) | - | - | `*` one row has no measurement here | 1.65727 ± 0.00852021 (W 0.00269198) | - | - | `*` one row has no measurement here | 1.46736 ± 0.00531067 (W 0.0041336) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 135.559 ± 0.454457 (W 0.399381) | - | - | `*` one row has no measurement here | 48.369 ± 0.0834355 (W 0.0700461) | - | - | `*` one row has no measurement here | 34.9772 ± 0.089518 (W 0.0563994) | - | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 135.722 ± 0.483385 (W 0.168813) | - | - | `*` one row has no measurement here | 48.6646 ± 0.0800384 (W 0.108042) | - | - | `*` one row has no measurement here | 35.2821 ± 0.139399 (W 0.0698108) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 141.207 ± 0.385365 (W 0.12446) | - | - | `*` one row has no measurement here | 54.0246 ± 0.0421263 (W 0.0886174) | - | - | `*` one row has no measurement here | 40.7413 ± 0.200897 (W 0.0852922) | - | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 141.656 ± 0.380874 (W 0.365642) | - | - | `*` one row has no measurement here | 54.2425 ± 0.0949347 (W 0.118103) | - | - | `*` one row has no measurement here | 40.9671 ± 0.0941224 (W 0.0596682) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 3.11647 ± 0.0102417 (W 0.0041902) | - | - | `*` one row has no measurement here | 1.70873 ± 0.00968518 (W 0.00399985) | - | - | `*` one row has no measurement here | 1.51961 ± 0.00370321 (W 0.00502546) | - | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 3.11972 ± 0.0109803 (W 0.00663461) | - | - | `*` one row has no measurement here | 1.72074 ± 0.00600533 (W 0.00621231) | - | - | `*` one row has no measurement here | 1.52432 ± 0.00480345 (W 0.00441094) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.104193 ± 0.000505268 (W 0.00111727) | - | - | `*` one row has no measurement here | 0.08474 ± 0.00053598 (W 0.000238023) | - | - | `*` one row has no measurement here | 0.0816065 ± 0.00037831 (W 0.000186383) | - | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.104404 ± 0.00604614 (W 0.00111997) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.085492 ± 0.0003856 (W 0.000195688) | - | - | `*` one row has no measurement here | 0.082062 ± 0.000359299 (W 0.000223492) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.403543 ± 0.00137144 (W 0.00200053) | - | - | `*` one row has no measurement here | 0.320789 ± 0.000945608 (W 0.00122018) | - | - | `*` one row has no measurement here | 0.259192 ± 0.00120223 (W 0.00108347) | - | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.40937 ± 0.0136886 (W 0.00232005) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 0.322338 ± 0.00110661 (W 0.00109722) | - | - | `*` one row has no measurement here | 0.260206 ± 0.00105342 (W 0.00115503) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.17043 ± 0.00337519 (W 0.00343146) | - | - | `*` one row has no measurement here | 0.689641 ± 0.00137498 (W 0.00190955) | - | - | `*` one row has no measurement here | 0.541251 ± 0.00320204 (W 0.00228249) | - | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 1.16402 ± 0.0038563 (W 0.0023188) | - | - | `*` one row has no measurement here | 0.690742 ± 0.00229656 (W 0.0026045) | - | - | `*` one row has no measurement here | 0.545339 ± 0.00331897 (W 0.00174915) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 2.27581 ± 0.00683746 (W 0.00679327) | - | - | `*` one row has no measurement here | 1.3227 ± 0.00582353 (W 0.00324444) | - | - | `*` one row has no measurement here | 0.973295 ± 0.00539168 (W 0.00235443) | - | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 2.27655 ± 0.010045 (W 0.00593993) | - | - | `*` one row has no measurement here | 1.32878 ± 0.00552277 (W 0.00269006) | - | - | `*` one row has no measurement here | 0.975558 ± 0.00587581 (W 0.00285092) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 10.7733 ± 0.0311123 (W 0.0100643) | - | - | `*` one row has no measurement here | 5.24954 ± 0.022494 (W 0.00438281) | - | - | `*` one row has no measurement here | 3.8915 ± 0.0142796 (W 0.0052384) | - | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 10.7613 ± 0.0447773 (W 0.0175582) | - | - | `*` one row has no measurement here | 5.24507 ± 0.0190219 (W 0.00508935) | - | - | `*` one row has no measurement here | 3.89497 ± 0.0154433 (W 0.00493396) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 58.9987 ± 0.162599 (W 0.0569835) | - | - | `*` one row has no measurement here | 24.3548 ± 0.0376073 (W 0.0195314) | - | - | `*` one row has no measurement here | 16.3215 ± 0.0495042 (W 0.0225843) | - | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 59.1994 ± 0.122938 (W 0.0567043) | - | - | `*` one row has no measurement here | 24.3981 ± 0.0630431 (W 0.0157474) | - | - | `*` one row has no measurement here | 16.3042 ± 0.0466498 (W 0.0177245) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0179085 ± 0.000104274 (W 0.000123694) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009969 ± 0.000217461 (W 0.000214684) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) | 0.00777 ± 0.000169087 (W 0.000175062) | - | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.017898 ± 9.55196e-05 (W 6.6176e-05) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.009813 ± 8.66989e-05 (W 0.000155369) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) | 0.0078295 ± 9.05075e-05 (W 0.000156964) | - | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.09022 ± 0.00033168 (W 0.00136436) | - | - | `*` one row has no measurement here | 0.0359615 ± 0.000193428 (W 0.000326438) | - | - | `*` one row has no measurement here | 0.0235085 ± 0.000362406 (W 0.000337937) | - | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0908025 ± 0.000574537 (W 0.000978703) | - | - | `*` one row has no measurement here | 0.0361025 ± 0.000237588 (W 0.00024143) | - | - | `*` one row has no measurement here | 0.0244205 ± 0.000261008 (W 0.000322526) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.271494 ± 0.000853482 (W 0.0013282) | - | - | `*` one row has no measurement here | 0.0872815 ± 0.000426699 (W 0.000679619) | - | - | `*` one row has no measurement here | 0.0530445 ± 0.000647273 (W 0.000406968) | - | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.271066 ± 0.000870447 (W 0.00141541) | - | - | `*` one row has no measurement here | 0.0875035 ± 0.000442713 (W 0.00058132) | - | - | `*` one row has no measurement here | 0.0527695 ± 0.000424424 (W 0.000518979) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.557325 ± 0.00276448 (W 0.00196443) | - | - | `*` one row has no measurement here | 0.158807 ± 0.000694704 (W 0.00107113) | - | - | `*` one row has no measurement here | 0.100886 ± 0.000748391 (W 0.000698665) | - | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.557238 ± 0.00219596 (W 0.00191826) | - | - | `*` one row has no measurement here | 0.159222 ± 0.000550606 (W 0.00135561) | - | - | `*` one row has no measurement here | 0.100765 ± 0.000615744 (W 0.000786674) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 3.83274 ± 0.286033 (W 0.0124748) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.00224 ± 0.00419979 (W 0.00271044) | - | - | `*` one row has no measurement here | 0.537287 ± 0.000920307 (W 0.00196615) | - | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 3.8337 ± 0.286269 (W 0.00523674) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.00558 ± 0.00381919 (W 0.00243969) | - | - | `*` one row has no measurement here | 0.539287 ± 0.00235733 (W 0.00222339) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 28.6476 ± 0.0958079 (W 0.0747457) | - | - | `*` one row has no measurement here | 7.37677 ± 0.0138702 (W 0.00670887) | - | - | `*` one row has no measurement here | 3.8509 ± 0.00479159 (W 0.00737768) | - | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 28.6107 ± 0.0794749 (W 0.0330423) | - | - | `*` one row has no measurement here | 7.38431 ± 0.0154168 (W 0.0125) | - | - | `*` one row has no measurement here | 3.85896 ± 0.0123178 (W 0.00821295) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | faer-fork 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | faer-fork 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 1.15082 ± 0.00693204 (W 0.00264629) | - | - | `*` one row has no measurement here | 0.34073 ± 0.0018305 (W 0.00240804) | - | - | `*` one row has no measurement here | 0.200007 ± 0.0011767 (W 0.00171662) | - | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 1.14715 ± 0.00477321 (W 0.00316784) | - | - | `*` one row has no measurement here | 0.342221 ± 0.00102635 (W 0.00180091) | - | - | `*` one row has no measurement here | 0.201033 ± 0.00190102 (W 0.00208059) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 69.3381 ± 0.280073 (W 0.0645852) | - | - | `*` one row has no measurement here | 19.3187 ± 0.0152199 (W 0.0221444) | - | - | `*` one row has no measurement here | 12.5656 ± 0.0140108 (W 0.0470591) | - | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 69.2836 ± 0.267935 (W 0.125832) | - | - | `*` one row has no measurement here | 19.3173 ± 0.0178517 (W 0.0247987) | - | - | `*` one row has no measurement here | 12.5675 ± 0.0163687 (W 0.0517439) | - | - | `*` one row has no measurement here |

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
- harness commit: `e7a1baa48af15fb7767986acb7501818796ec8ec`
- toolkit commit: `ec1366c391cbd5023116ddcb6fdadc9c5b76f582`
- measured binary SHA-256: `6ba8fea0520b48e8b9c3541aef0d4d9f4dda98e9b9d102866e3f862e9a1ad118`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --vendor aocl --engines faer-fork,lapack-aocl --threads 1,4,8 --reps 5 --aa 6 --prime-ms 250 --label pub-93da6217-20261120-aocl`
- raw data: `data/results/zen5-cpu/faer-kernels/20261120T231505Z-pub-93da6217-20261120-aocl/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 6.0.0; kernel dispatched to `blis=zen5, flame=avx512dq`; openmp threading; config `AOCL-BLAS 6.0.0 Build 20261026; AOCL-LAPACK 6.0.0 Build 20261026, supports LAPACK 3.12.1 w/o Index-64 interfaces; mapped=/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libaoclutils.so:/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libblis-mt.so.6.0.0:/opt/AMD/aocl/6.0.0/gcc/MT/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD Ryzen AI 9 HX 470`
- logical CPUs: `24`
- L3: `24 MiB (2 instances)`
- L3 domains: `0-3: 16 MiB shared; 4-11: 8 MiB shared`
- OS / arch: `Linux 7.0.0-43-generic` / `x86_64`
- hostname: `f990be0ea5d6`
- CPU sets: 1T -> `4`, 4T -> `4-7`, 8T -> `4-11`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
