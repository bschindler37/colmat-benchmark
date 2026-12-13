# `faer-kernels` on `zen5-cpu`

## Summary

- hardware: `AMD Ryzen AI 9 HX 470`, `24` logical CPUs, L3 `24 MiB (2 instances)`, profile `zen5-cpu`, host `shinaoka-EVO-X1Pro`
- timestamp: `2026-10-18T01:29:10.514340Z`
- colmat (fork, measured) commit: `0627828d965b4abbf5eb14cc012f524a42966e85`, colmat version `0.24.4`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.79%, worst 77.94% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 24 of 288 engine cells exceed 5% and carry `!`; median within-process relative SD 0.40%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n64/b1` | 0.086813 ± 0.000130885 (W 0.00157498) | 0.129624 ± 0.000112518 (W 0.00141491) | 0.29831 ± 0.134025 (W 0.0014239) | 🔵 faer-fork 1.49× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.118504 ± 0.0109397 (W 0.00962325) | 0.48508 ± 0.0111455 (W 0.0169765) | 0.298701 ± 0.133787 (W 0.00151413) | 🔵 faer-fork 4.09× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% | 0.112361 ± 0.00106521 (W 0.00205966) | 0.620265 ± 0.00340471 (W 0.00900791) | 0.29817 ± 0.133758 (W 0.00165971) | 🔵 faer-fork 5.52× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.328789 ± 0.00355982 (W 0.00177331) | 0.535063 ± 0.00303534 (W 0.0038021) | 0.368993 ± 0.0023632 (W 0.00213081) | 🔵 faer-fork 1.63× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  | 0.381446 ± 0.01987 (W 0.0131672) | 1.47557 ± 0.0100476 (W 0.0157666) | 0.197982 ± 0.000652414 (W 0.00179298) | 🔵 faer-fork 3.87× faster than `faer-upstream` | 🔴 faer-fork 1.93× slower than `lapack-mkl` | `!` between-start range over 5% | 0.363641 ± 0.00486166 (W 0.00334847) | 1.98572 ± 0.017821 (W 0.0265512) | 0.157866 ± 0.00111075 (W 0.00154355) | 🔵 faer-fork 5.46× faster than `faer-upstream` | 🔴 faer-fork 2.30× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 1.59459 ± 0.0137909 (W 0.0031946) | 2.88947 ± 0.00548969 (W 0.00716508) | 2.04522 ± 0.00986114 (W 0.00609414) | 🔵 faer-fork 1.81× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  | 1.47206 ± 0.0200852 (W 0.0296777) | 5.64414 ± 0.0368103 (W 0.0631896) | 0.66984 ± 0.00338697 (W 0.00338909) | 🔵 faer-fork 3.83× faster than `faer-upstream` | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  | 1.42988 ± 0.0140159 (W 0.0120667) | 6.70884 ± 0.0269088 (W 0.0571148) | 0.572423 ± 0.000912143 (W 0.00350825) | 🔵 faer-fork 4.69× faster than `faer-upstream` | 🔴 faer-fork 2.50× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 8.90158 ± 0.119038 (W 0.0111123) | 17.6047 ± 0.0293164 (W 0.0207956) | 14.1456 ± 0.0378718 (W 0.0193741) | 🔵 faer-fork 1.98× faster than `faer-upstream` | 🔵 faer-fork 1.59× faster than `lapack-mkl` |  | 5.27254 ± 0.0484677 (W 0.0198488) | 22.2818 ± 0.197815 (W 0.0917142) | 3.8643 ± 0.00299065 (W 0.00283818) | 🔵 faer-fork 4.23× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 4.87851 ± 0.0229925 (W 0.0345506) | 25.2488 ± 0.147051 (W 0.119648) | 2.3179 ± 0.0040986 (W 0.00226185) | 🔵 faer-fork 5.18× faster than `faer-upstream` | 🔴 faer-fork 2.10× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n64/b1` | 0.121128 ± 0.000493889 (W 0.000433856) | 0.117822 ± 0.000432974 (W 0.00153989) | 0.134122 ± 8.59089e-05 (W 0.000999248) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 0.174206 ± 0.00459 (W 0.00824814) | 0.475543 ± 0.00593217 (W 0.010505) | 0.144802 ± 0.00103208 (W 0.000949774) | 🔵 faer-fork 2.73× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` | `!` between-start range over 5% | 0.162546 ± 0.00255316 (W 0.00227708) | 0.652725 ± 0.00803199 (W 0.0148263) | 0.158458 ± 0.00046695 (W 0.00221051) | 🔵 faer-fork 4.02× faster than `faer-upstream` | · |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.515007 ± 0.00380433 (W 0.00213071) | 0.511062 ± 0.000747263 (W 0.0029133) | 0.750753 ± 0.00402909 (W 0.00419594) | · | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  | 0.592244 ± 0.0164259 (W 0.0281539) | 1.42077 ± 0.024953 (W 0.0240741) | 0.47989 ± 0.00228245 (W 0.00319255) | 🔵 faer-fork 2.40× faster than `faer-upstream` | 🔴 faer-fork 1.23× slower than `lapack-mkl` | `!` between-start range over 5% | 0.593362 ± 0.00436287 (W 0.011658) | 1.94205 ± 0.042331 (W 0.0180063) | 0.436008 ± 0.000782376 (W 0.00399837) | 🔵 faer-fork 3.27× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  |
| `qr/n256/b1` | 2.8832 ± 0.00731305 (W 0.00418064) | 2.93517 ± 0.00109834 (W 0.00270795) | 4.32443 ± 0.00921669 (W 0.0112299) | · | 🔵 faer-fork 1.50× faster than `lapack-mkl` |  | 1.99058 ± 0.0140174 (W 0.0281517) | 3.80337 ± 0.0445212 (W 0.081452) | 2.01324 ± 0.00605074 (W 0.00778306) | 🔵 faer-fork 1.91× faster than `faer-upstream` | · |  | 1.83698 ± 0.0058793 (W 0.0170427) | 4.84193 ± 0.0608939 (W 0.0778622) | 1.80009 ± 0.00453161 (W 0.00706054) | 🔵 faer-fork 2.64× faster than `faer-upstream` | · |  |
| `qr/n512/b1` | 20.2306 ± 1.09342 (W 0.0248899) | 20.7316 ± 1.09323 (W 0.0592249) | 30.6322 ± 0.27276 (W 0.0478102) | · | 🔵 faer-fork 1.51× faster than `lapack-mkl` | `!` between-start range over 5% | 9.5096 ± 0.860779 (W 0.0552878) | 13.7894 ± 0.940455 (W 0.0584703) | 12.094 ± 0.0824125 (W 0.026485) | 🔵 faer-fork 1.45× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 8.80261 ± 0.0317877 (W 0.0497606) | 15.8941 ± 0.0967112 (W 0.190211) | 10.538 ± 0.196163 (W 0.0318321) | 🔵 faer-fork 1.81× faster than `faer-upstream` | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n64/b1` | 0.516372 ± 0.00378892 (W 0.00203371) | 0.515839 ± 0.00409753 (W 0.00258016) | 0.265919 ± 0.000250899 (W 0.000996225) | · | 🔴 faer-fork 1.94× slower than `lapack-mkl` |  | 0.516509 ± 0.000846076 (W 0.00195338) | 0.517 ± 0.00176444 (W 0.00182807) | 0.269727 ± 0.000151318 (W 0.00100973) | · | 🔴 faer-fork 1.91× slower than `lapack-mkl` |  | 0.515991 ± 0.00191757 (W 0.00181522) | 0.515488 ± 0.00116966 (W 0.00195479) | 0.271612 ± 0.00111777 (W 0.0018973) | · | 🔴 faer-fork 1.90× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.69684 ± 0.00646401 (W 0.0051375) | 2.70058 ± 0.00845997 (W 0.00300604) | 1.19183 ± 0.00128696 (W 0.0026796) | · | 🔴 faer-fork 2.26× slower than `lapack-mkl` |  | 2.23172 ± 0.00739708 (W 0.0033615) | 2.23021 ± 0.00545331 (W 0.00380517) | 1.14029 ± 0.00167281 (W 0.00245141) | · | 🔴 faer-fork 1.96× slower than `lapack-mkl` |  | 2.27805 ± 0.0346949 (W 0.00343861) | 2.28201 ± 0.0376621 (W 0.00640574) | 1.12519 ± 0.00276511 (W 0.00217261) | · | 🔴 faer-fork 2.02× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.4626 ± 0.029306 (W 0.0195144) | 12.4811 ± 0.0424329 (W 0.015891) | 6.96267 ± 0.00534737 (W 0.008817) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 10.811 ± 0.00409708 (W 0.0266256) | 10.8267 ± 0.0384716 (W 0.0547287) | 6.13049 ± 0.0137113 (W 0.00856963) | · | 🔴 faer-fork 1.76× slower than `lapack-mkl` |  | 10.9704 ± 0.0236521 (W 0.0180152) | 10.9652 ± 0.0230767 (W 0.0202868) | 5.99929 ± 0.0040639 (W 0.00936117) | · | 🔴 faer-fork 1.83× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 66.6155 ± 0.140162 (W 0.0749738) | 66.6671 ± 0.0943494 (W 0.0624349) | 48.1154 ± 0.469074 (W 0.0230386) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 48.0854 ± 0.240571 (W 0.394434) | 47.9872 ± 0.0331378 (W 0.317758) | 25.7953 ± 0.103978 (W 0.0381874) | · | 🔴 faer-fork 1.86× slower than `lapack-mkl` |  | 49.5578 ± 0.281899 (W 0.301249) | 49.2898 ± 0.571401 (W 0.272635) | 22.3498 ± 0.052941 (W 0.0281053) | · | 🔴 faer-fork 2.22× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n64/b1` | 0.910661 ± 0.00449421 (W 0.000917883) | 0.910966 ± 0.00367548 (W 0.00135185) | 0.722451 ± 0.00094126 (W 0.00265572) | · | 🔴 faer-fork 1.26× slower than `lapack-mkl` |  | 0.952403 ± 0.00475323 (W 0.0037861) | 0.949959 ± 0.00258684 (W 0.00831632) | 0.667504 ± 0.00730015 (W 0.00201909) | · | 🔴 faer-fork 1.43× slower than `lapack-mkl` |  | 0.964179 ± 0.00238387 (W 0.00263938) | 0.982405 ± 0.0196159 (W 0.0162703) | 0.66115 ± 0.00660617 (W 0.00200666) | · | 🔴 faer-fork 1.46× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.68222 ± 0.00510209 (W 0.00421441) | 3.68922 ± 0.00317174 (W 0.006302) | 3.38978 ± 0.00437893 (W 0.0138787) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 3.02801 ± 0.00957589 (W 0.0152426) | 3.0175 ± 0.00939306 (W 0.0396343) | 2.63619 ± 0.00607922 (W 0.00831689) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 3.04948 ± 0.0115551 (W 0.0141222) | 3.14674 ± 0.0125931 (W 0.0121389) | 2.50775 ± 0.000592581 (W 0.00475636) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.4517 ± 0.0242167 (W 0.0142842) | 18.4548 ± 0.00412549 (W 0.0170192) | 18.0406 ± 0.00853456 (W 0.0258151) | · | · |  | 13.6652 ± 0.0296678 (W 0.0250333) | 13.6929 ± 0.0177259 (W 0.0809827) | 12.4858 ± 0.0350827 (W 0.0335529) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 13.5264 ± 0.0294729 (W 0.0540089) | 13.8312 ± 0.0378191 (W 0.0342782) | 11.4736 ± 0.0119469 (W 0.0250492) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.976 ± 0.322907 (W 0.0624523) | 105.62 ± 0.275343 (W 0.084798) | 117.104 ± 0.367452 (W 0.532969) | · | 🔵 faer-fork 1.11× faster than `lapack-mkl` |  | 61.5279 ± 0.267073 (W 0.375414) | 61.5162 ± 0.135486 (W 0.191832) | 57.6551 ± 0.150653 (W 0.0739039) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 59.5347 ± 0.374586 (W 0.441529) | 60.8006 ± 0.0857308 (W 0.270499) | 48.5624 ± 2.24594 (W 0.155902) | · | 🔴 faer-fork 1.23× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n64/b1` | 0.073047 ± 0.000123452 (W 0.000212222) | 0.074751 ± 0.000564025 (W 0.00128241) | 0.289684 ± 0.000242155 (W 0.00153769) | · | 🔵 faer-fork 3.97× faster than `lapack-mkl` |  | 0.103835 ± 0.00349355 (W 0.00750092) | 0.411792 ± 0.0226156 (W 0.007959) | 0.289414 ± 0.000145583 (W 0.00128523) | 🔵 faer-fork 3.97× faster than `faer-upstream` | 🔵 faer-fork 2.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 0.092473 ± 0.00489985 (W 0.0140483) | 0.564723 ± 0.0142213 (W 0.0165166) | 0.289445 ± 6.06987e-05 (W 0.00154601) | 🔵 faer-fork 6.11× faster than `faer-upstream` | 🔵 faer-fork 3.13× faster than `lapack-mkl` | `!` between-start range over 5% |

### qr_factor, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.27688 ± 0.000553418 (W 0.00173731) | 0.279436 ± 0.00436372 (W 0.00168402) | 0.333528 ± 0.000593323 (W 0.00294489) | · | 🔵 faer-fork 1.20× faster than `lapack-mkl` |  | 0.313588 ± 0.0202814 (W 0.00893263) | 1.16411 ± 0.0265321 (W 0.0252971) | 0.183054 ± 0.000456072 (W 0.00227088) | 🔵 faer-fork 3.71× faster than `faer-upstream` | 🔴 faer-fork 1.71× slower than `lapack-mkl` | `!` between-start range over 5% | 0.325962 ± 0.000995535 (W 0.00465904) | 1.6053 ± 0.0363771 (W 0.0226881) | 0.145623 ± 0.000822262 (W 0.000748467) | 🔵 faer-fork 4.92× faster than `faer-upstream` | 🔴 faer-fork 2.24× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 1.36444 ± 0.00524589 (W 0.00190234) | 1.3815 ± 0.0106047 (W 0.00288623) | 1.89296 ± 0.00926993 (W 0.00610788) | · | 🔵 faer-fork 1.39× faster than `lapack-mkl` |  | 1.36701 ± 0.0195488 (W 0.027652) | 3.06508 ± 0.04682 (W 0.0344063) | 0.622228 ± 0.00374666 (W 0.00273152) | 🔵 faer-fork 2.24× faster than `faer-upstream` | 🔴 faer-fork 2.20× slower than `lapack-mkl` |  | 1.3429 ± 0.00738922 (W 0.0134912) | 4.14338 ± 0.0170016 (W 0.0755302) | 0.541809 ± 0.00259602 (W 0.00352317) | 🔵 faer-fork 3.09× faster than `faer-upstream` | 🔴 faer-fork 2.48× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 7.94249 ± 0.106528 (W 0.0115603) | 8.00955 ± 0.0929619 (W 0.0130283) | 13.3888 ± 0.0543571 (W 0.0175763) | · | 🔵 faer-fork 1.69× faster than `lapack-mkl` |  | 4.88105 ± 0.0566381 (W 0.0369223) | 8.44989 ± 0.0971738 (W 0.0467002) | 3.69593 ± 0.0292344 (W 0.00459235) | 🔵 faer-fork 1.73× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  | 4.58783 ± 0.0246881 (W 0.0231582) | 10.259 ± 0.118306 (W 0.0538119) | 2.24175 ± 0.00548097 (W 0.00574414) | 🔵 faer-fork 2.24× faster than `faer-upstream` | 🔴 faer-fork 2.05× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n64/b1` | 0.114094 ± 0.00021689 (W 0.000358218) | 0.114906 ± 0.000537793 (W 0.00148795) | 0.115747 ± 0.000463635 (W 0.00121792) | · | · |  | 0.149762 ± 0.000768202 (W 0.00430347) | 0.487105 ± 0.0147325 (W 0.00473719) | 0.126227 ± 0.000869667 (W 0.000948992) | 🔵 faer-fork 3.25× faster than `faer-upstream` | 🔴 faer-fork 1.19× slower than `lapack-mkl` | `!` between-start range over 5% | 0.146014 ± 0.000140119 (W 0.00108655) | 0.668889 ± 0.0102803 (W 0.0192704) | 0.139071 ± 0.00129858 (W 0.00171567) | 🔵 faer-fork 4.58× faster than `faer-upstream` | · |  |

### qr, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.487735 ± 0.000349412 (W 0.00270512) | 0.488407 ± 0.00299602 (W 0.00272786) | 0.715085 ± 0.0209823 (W 0.00509711) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` | `!` between-start range over 5% | 0.5702 ± 0.0119739 (W 0.0357934) | 1.43179 ± 0.022814 (W 0.0245083) | 0.476304 ± 0.0232426 (W 0.00256196) | 🔵 faer-fork 2.51× faster than `faer-upstream` | 🔴 faer-fork 1.20× slower than `lapack-mkl` | `!` between-start range over 5% | 0.562698 ± 0.00424333 (W 0.0202693) | 1.90031 ± 0.00633399 (W 0.0138313) | 0.423375 ± 0.0161463 (W 0.00368185) | 🔵 faer-fork 3.38× faster than `faer-upstream` | 🔴 faer-fork 1.33× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n256/b1` | 2.77321 ± 0.0108888 (W 0.00502564) | 2.78596 ± 0.00495515 (W 0.00252457) | 4.34826 ± 0.00918095 (W 0.0144649) | · | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  | 1.91209 ± 0.0122434 (W 0.0231977) | 3.65754 ± 0.0368947 (W 0.0299271) | 2.18437 ± 0.0256114 (W 0.00592486) | 🔵 faer-fork 1.91× faster than `faer-upstream` | 🔵 faer-fork 1.14× faster than `lapack-mkl` |  | 1.742 ± 0.0096758 (W 0.0217016) | 4.68019 ± 0.0454735 (W 0.0532116) | 2.04723 ± 0.0114839 (W 0.00685799) | 🔵 faer-fork 2.69× faster than `faer-upstream` | 🔵 faer-fork 1.18× faster than `lapack-mkl` |  |
| `qr/n512/b1` | 19.5762 ± 1.02863 (W 0.015517) | 19.65 ± 0.905391 (W 0.0298433) | 30.4107 ± 0.0629441 (W 0.0249619) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | `!` between-start range over 5% | 8.98903 ± 0.830374 (W 0.0835443) | 12.6424 ± 0.870356 (W 0.116737) | 13.026 ± 0.242267 (W 0.00886849) | 🔵 faer-fork 1.41× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 8.28052 ± 0.0341562 (W 0.0470166) | 14.7524 ± 0.0559455 (W 0.126209) | 10.6208 ± 0.206137 (W 0.0182336) | 🔵 faer-fork 1.78× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n64/b1` | 0.537562 ± 0.00516833 (W 0.00162487) | 0.534775 ± 0.00498715 (W 0.00175844) | 0.25515 ± 0.00150109 (W 0.00172586) | · | 🔴 faer-fork 2.11× slower than `lapack-mkl` |  | 0.535889 ± 0.000467701 (W 0.00179947) | 0.535779 ± 0.00188822 (W 0.00169486) | 0.259337 ± 0.00106666 (W 0.00184188) | · | 🔴 faer-fork 2.07× slower than `lapack-mkl` |  | 0.535464 ± 0.00152194 (W 0.00151782) | 0.536578 ± 0.0018426 (W 0.00179864) | 0.259038 ± 0.000557122 (W 0.00136361) | · | 🔴 faer-fork 2.07× slower than `lapack-mkl` |  |

### svd_values, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 2.61398 ± 0.00703012 (W 0.00508334) | 2.62086 ± 0.00364562 (W 0.00528222) | 1.15995 ± 0.00171077 (W 0.00297994) | · | 🔴 faer-fork 2.25× slower than `lapack-mkl` |  | 2.19296 ± 0.0205506 (W 0.0183877) | 2.16015 ± 0.00899197 (W 0.00533586) | 1.13973 ± 0.00741646 (W 0.0013849) | · | 🔴 faer-fork 1.92× slower than `lapack-mkl` |  | 2.15487 ± 0.00342251 (W 0.00310676) | 2.15629 ± 0.0297368 (W 0.00527972) | 1.11497 ± 0.0033435 (W 0.00271843) | · | 🔴 faer-fork 1.93× slower than `lapack-mkl` |  |
| `svd_values/n256/b1` | 12.2834 ± 0.0313111 (W 0.0188614) | 12.2863 ± 0.0324415 (W 0.01717) | 6.84503 ± 0.0125761 (W 0.0140285) | · | 🔴 faer-fork 1.79× slower than `lapack-mkl` |  | 10.6597 ± 0.0135619 (W 0.0242853) | 10.6523 ± 0.0136057 (W 0.0345617) | 6.10698 ± 0.0359132 (W 0.00984141) | · | 🔴 faer-fork 1.75× slower than `lapack-mkl` |  | 10.8131 ± 0.0362925 (W 0.0152629) | 10.8128 ± 0.0176832 (W 0.0276262) | 6.00033 ± 0.033304 (W 0.0116639) | · | 🔴 faer-fork 1.80× slower than `lapack-mkl` |  |
| `svd_values/n512/b1` | 65.6066 ± 0.0690586 (W 0.38099) | 65.6391 ± 0.170939 (W 0.038108) | 47.593 ± 0.301096 (W 0.0352286) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 47.2006 ± 0.301897 (W 0.289471) | 47.1102 ± 0.170899 (W 0.396595) | 25.5656 ± 0.0716642 (W 0.0293687) | · | 🔴 faer-fork 1.85× slower than `lapack-mkl` |  | 48.0046 ± 0.726512 (W 0.254822) | 48.1316 ± 0.380372 (W 0.474106) | 22.3038 ± 0.0733828 (W 0.0238667) | · | 🔴 faer-fork 2.15× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n64/b1` | 0.95821 ± 0.00341204 (W 0.0010988) | 0.957108 ± 0.0032383 (W 0.0015657) | 0.698773 ± 0.00138155 (W 0.00632951) | · | 🔴 faer-fork 1.37× slower than `lapack-mkl` |  | 0.990297 ± 0.00289818 (W 0.00166393) | 0.993193 ± 0.002978 (W 0.00218697) | 0.648266 ± 0.000389432 (W 0.00259685) | · | 🔴 faer-fork 1.53× slower than `lapack-mkl` |  | 1.00816 ± 0.00186737 (W 0.00576836) | 1.00653 ± 0.00186286 (W 0.00516094) | 0.641115 ± 0.00619472 (W 0.00264376) | · | 🔴 faer-fork 1.57× slower than `lapack-mkl` |  |

### svd_thin, linalg-mid

Threads: `1T` (CPU 4), `4T` (CPU 4-7), `8T` (CPU 4-11)

| case | faer-fork 1T | faer-upstream 1T | lapack-mkl 1T | vs `faer-upstream` 1T | vs `lapack-mkl` 1T | notes 1T | faer-fork 4T | faer-upstream 4T | lapack-mkl 4T | vs `faer-upstream` 4T | vs `lapack-mkl` 4T | notes 4T | faer-fork 8T | faer-upstream 8T | lapack-mkl 8T | vs `faer-upstream` 8T | vs `lapack-mkl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 3.67974 ± 0.00211511 (W 0.005403) | 3.68371 ± 0.00217488 (W 0.00328751) | 3.31473 ± 0.00187561 (W 0.0156523) | · | 🔴 faer-fork 1.11× slower than `lapack-mkl` |  | 2.99654 ± 0.00569209 (W 0.0180741) | 2.99873 ± 0.00387527 (W 0.034106) | 2.59649 ± 0.0112884 (W 0.0059688) | · | 🔴 faer-fork 1.15× slower than `lapack-mkl` |  | 3.02833 ± 0.0122483 (W 0.00943457) | 3.09641 ± 0.0164139 (W 0.0097722) | 2.47288 ± 0.00731698 (W 0.00376533) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |
| `svd_thin/n256/b1` | 18.3423 ± 0.0117933 (W 0.0180141) | 18.3415 ± 0.0310767 (W 0.0223276) | 17.7776 ± 0.0454525 (W 0.0292445) | · | · |  | 13.5476 ± 0.0757647 (W 0.0477086) | 13.521 ± 0.0691704 (W 0.0379023) | 12.4016 ± 0.0785252 (W 0.0180656) | · | 🔴 faer-fork 1.09× slower than `lapack-mkl` |  | 13.3736 ± 0.0251913 (W 0.0142145) | 13.7237 ± 0.0263759 (W 0.0709074) | 11.3464 ± 0.024037 (W 0.019419) | · | 🔴 faer-fork 1.18× slower than `lapack-mkl` |  |
| `svd_thin/n512/b1` | 105.029 ± 0.313448 (W 0.0787431) | 105.049 ± 0.251027 (W 0.131462) | 113.915 ± 0.964801 (W 0.327198) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` |  | 60.6072 ± 0.0984681 (W 0.178959) | 60.7332 ± 0.256456 (W 0.476091) | 56.4115 ± 0.0989782 (W 0.0997982) | · | 🔴 faer-fork 1.07× slower than `lapack-mkl` |  | 58.214 ± 0.0271326 (W 0.522009) | 59.5006 ± 0.386694 (W 0.412011) | 47.7389 ± 1.22588 (W 0.0986593) | · | 🔴 faer-fork 1.22× slower than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `3c59451a45c29f2af56c74b5b58d073810b76a9c`
- toolkit commit: `c04ea318cf7f002a751d58212fe31fc79d915665`
- measured binary SHA-256: `7f53c095fa4ce2e7f2bb9356b147b5b1b15e47f1f2371fc1c1ef5373da4b3edc`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py zen5-cpu faer-kernels --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --regimes linalg-small,linalg-mid --shapes 64,128,256,512 --families qr_factor,qr,svd_values,svd_thin --threads 1,4,8 --dtypes f64 --reps 5 --aa 3 --prime-ms 250 --label candidate-qr-apply-split-only-mkl`
- raw data: `data/results/zen5-cpu/faer-kernels/20261018T011734Z-candidate-qr-apply-split-only-mkl/`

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
