# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u05n2`
- timestamp: `2026-12-03T18:46:57.344988Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.15, linked shared, kernel `Zen`, pthread threading, config `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.03%, worst 190.15% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 170 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 0.90%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 492.042 ± 0.119138 (W 1.05035) | 407.099 ± 0.128675 (W 0.148938) | 🔴 colmat 1.21× slower than `lapack-openblas` |  | 47.0968 ± 0.677142 (W 0.22089) | 60.9973 ± 0.663515 (W 0.372578) | 🔵 colmat 1.30× faster than `lapack-openblas` |  | 32.2933 ± 3.49815 (W 0.0601435) | 61.1089 ± 2.47903 (W 0.720492) | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5% | 31.894 ± 3.2896 (W 0.242181) | 91.2813 ± 16.5796 (W 9.0071) | 🔵 colmat 2.86× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 44.8936 ± 2.62357 (W 0.284498) | 146.49 ± 21.2661 (W 27.584) | 🔵 colmat 3.26× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 174.438 ± 1.04494 (W 0.238524) | 180.486 ± 0.84553 (W 0.313242) | · |  | 41.5746 ± 1.56867 (W 1.1065) | 53.6363 ± 0.733582 (W 0.5893) | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% | 42.7802 ± 0.0548764 (W 2.09222) | 89.069 ± 0.50116 (W 2.71553) | 🔵 colmat 2.08× faster than `lapack-openblas` |  | 50.6724 ± 0.29856 (W 2.59285) | 164.145 ± 41.1131 (W 27.1345) | 🔵 colmat 3.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 78.0743 ± 1.18411 (W 1.22716) | 619.856 ± 439.467 (W 1446.94) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 200.027 ± 1.4348 (W 0.635856) | - | - | `*` one row has no measurement here | 67.3241 ± 1.64095 (W 1.26661) | - | - | `*` one row has no measurement here | 64.0181 ± 0.216962 (W 1.36253) | - | - | `*` one row has no measurement here | 73.1155 ± 1.39334 (W 2.15369) | - | - | `*` one row has no measurement here | 94.099 ± 0.549055 (W 1.04636) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/2048x128/b1` | 1.19683 ± 0.00124027 (W 0.00987382) | 1.57241 ± 0.0183706 (W 0.0068358) | 🔵 colmat 1.31× faster than `lapack-openblas` |  | 1.07176 ± 0.0125752 (W 0.0137716) | 1.10134 ± 0.0082682 (W 0.0683247) | · |  | 1.30475 ± 0.000113137 (W 0.00516456) | 1.76294 ± 0.401695 (W 0.0205425) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.62372 ± 0.00906157 (W 0.00677316) | 36.9251 ± 49.6469 (W 14.99) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.34569 ± 0.0102368 (W 0.0210729) | 2.98389 ± 0.184932 (W 0.0427333) | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.25019 ± 0.00264317 (W 0.0094017) | - | - | `*` one row has no measurement here | 1.35798 ± 0.0112409 (W 0.0128209) | - | - | `*` one row has no measurement here | 1.63216 ± 0.00116178 (W 0.0152566) | - | - | `*` one row has no measurement here | 1.96508 ± 0.0409556 (W 0.00525203) | - | - | `*` one row has no measurement here | 2.65659 ± 0.0216636 (W 0.0117016) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/128x2048/b1` | 1.55811 ± 0.0163221 (W 0.0135254) | 1.86864 ± 0.0222307 (W 0.0103673) | 🔵 colmat 1.20× faster than `lapack-openblas` |  | 0.324884 ± 0.00488752 (W 0.00641181) | 1.62287 ± 0.107334 (W 0.0173356) | 🔵 colmat 5.00× faster than `lapack-openblas` | `!` between-start range over 5% | 0.359409 ± 0.00103379 (W 0.00546574) | 1.30373 ± 0.129237 (W 0.0145795) | 🔵 colmat 3.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 0.489173 ± 0.00811971 (W 0.00363931) | 23.2601 ± 29.4588 (W 26.1438) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.87975 ± 0.023874 (W 0.00409028) | 5.55078 ± 0.413484 (W 0.0274239) | 🔵 colmat 6.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.55806 ± 0.0168115 (W 0.0104551) | - | - | `*` one row has no measurement here | 0.544784 ± 0.00876247 (W 0.0103434) | - | - | `*` one row has no measurement here | 0.59824 ± 0.00175645 (W 0.00336334) | - | - | `*` one row has no measurement here | 0.844164 ± 0.00107834 (W 0.00513544) | - | - | `*` one row has no measurement here | 1.40051 ± 0.00266226 (W 0.00901254) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1023/b1` | 19.6724 ± 0.0558225 (W 0.0359048) | 21.6984 ± 0.0327115 (W 0.0904126) | 🔵 colmat 1.10× faster than `lapack-openblas` |  | 7.03397 ± 0.401306 (W 0.176408) | 9.82859 ± 0.0372716 (W 0.36793) | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% | 8.13886 ± 0.503149 (W 0.0557614) | 12.6925 ± 1.68692 (W 0.107811) | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 10.0418 ± 0.0317399 (W 0.0222096) | 32.9434 ± 0.118052 (W 0.203333) | 🔵 colmat 3.28× faster than `lapack-openblas` |  | 18.658 ± 0.935447 (W 0.257503) | 99.274 ± 22.1835 (W 0.685536) | 🔵 colmat 5.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 26.3562 ± 0.022655 (W 0.135914) | - | - | `*` one row has no measurement here | 14.3938 ± 0.088266 (W 0.210001) | - | - | `*` one row has no measurement here | 14.8367 ± 0.146701 (W 0.255629) | - | - | `*` one row has no measurement here | 14.9394 ± 0.108221 (W 0.121063) | - | - | `*` one row has no measurement here | 21.0579 ± 0.644318 (W 0.344265) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.7666 ± 0.238064 (W 0.189113) | 21.6212 ± 0.0413997 (W 0.0933825) | · |  | 7.47133 ± 0.130836 (W 0.227486) | 9.85442 ± 0.317745 (W 0.174217) | 🔵 colmat 1.32× faster than `lapack-openblas` |  | 8.6493 ± 0.0546091 (W 0.26667) | 13.6468 ± 0.569919 (W 0.463064) | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% | 10.9746 ± 1.35608 (W 0.207876) | 33.8562 ± 0.113977 (W 0.595039) | 🔵 colmat 3.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 19.0849 ± 0.0289645 (W 0.142374) | 100.639 ± 1.93832 (W 0.621033) | 🔵 colmat 5.27× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 26.006 ± 0.359739 (W 0.318455) | - | - | `*` one row has no measurement here | 14.1943 ± 0.329886 (W 0.253015) | - | - | `*` one row has no measurement here | 14.8261 ± 0.211049 (W 0.138909) | - | - | `*` one row has no measurement here | 14.1093 ± 0.467197 (W 0.213082) | - | - | `*` one row has no measurement here | 21.7443 ± 0.0305251 (W 0.316797) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 161.279 ± 0.454771 (W 0.663172) | 78.228 ± 0.17895 (W 0.315373) | 🔴 colmat 2.06× slower than `lapack-openblas` |  | 16.4782 ± 1.1388 (W 0.359935) | 18.4062 ± 0.159936 (W 0.411077) | 🔵 colmat 1.12× faster than `lapack-openblas` (marginal: spread 0.84 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 17.1698 ± 0.954232 (W 1.45504) | 26.0543 ± 7.67736 (W 2.37137) | · | `!` between-start range over 5%; `p` position effect over 5% | 20.518 ± 1.17244 (W 0.589181) | 30.9513 ± 6.54509 (W 1.49907) | 🔵 colmat 1.51× faster than `lapack-openblas` (marginal: spread 0.89 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 33.6011 ± 0.0941293 (W 0.148042) | 57.9214 ± 18.0783 (W 6.13674) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 137.44 ± 0.488173 (W 0.269415) | - | - | `*` one row has no measurement here | 28.1835 ± 0.872112 (W 1.29729) | - | - | `*` one row has no measurement here | 30.7771 ± 1.97265 (W 1.14526) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 32.8717 ± 0.724453 (W 1.2633) | - | - | `*` one row has no measurement here | 45.28 ± 0.264609 (W 0.111978) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1023/b1` | 11.0497 ± 0.0143274 (W 0.025662) | 11.3352 ± 0.0866312 (W 0.0335058) | · |  | 2.92593 ± 0.170628 (W 0.10813) | 3.7673 ± 0.0476357 (W 0.0830846) | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 3.45848 ± 0.357048 (W 0.182216) | 4.53053 ± 0.30852 (W 0.112694) | 🔵 colmat 1.31× faster than `lapack-openblas` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% | 4.71598 ± 0.0183876 (W 0.0482357) | 7.71118 ± 0.0242679 (W 0.0799361) | 🔵 colmat 1.64× faster than `lapack-openblas` |  | 6.80966 ± 0.102885 (W 0.108329) | 13.1817 ± 0.214533 (W 0.0955282) | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 14.7806 ± 0.428832 (W 0.0910477) | - | - | `*` one row has no measurement here | 5.07342 ± 0.149638 (W 0.055077) | - | - | `*` one row has no measurement here | 5.41515 ± 0.0556182 (W 0.0181419) | - | - | `*` one row has no measurement here | 6.59335 ± 0.00440315 (W 0.0147444) | - | - | `*` one row has no measurement here | 8.97256 ± 0.0687492 (W 0.0701985) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 11.7491 ± 0.0182172 (W 0.0488298) | 11.0346 ± 0.0295507 (W 0.069046) | 🔴 colmat 1.06× slower than `lapack-openblas` |  | 3.00914 ± 0.107974 (W 0.101628) | 3.85231 ± 0.0113773 (W 0.0382416) | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% | 3.44763 ± 0.0145735 (W 0.0822859) | 4.34218 ± 0.077786 (W 0.169094) | 🔵 colmat 1.26× faster than `lapack-openblas` |  | 4.35794 ± 0.0224344 (W 0.0599921) | 7.34208 ± 0.0832661 (W 0.0600578) | 🔵 colmat 1.68× faster than `lapack-openblas` |  | 5.6465 ± 0.0328607 (W 0.0279932) | 11.8194 ± 1.03691 (W 0.0677371) | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 10.5451 ± 0.116548 (W 0.0350193) | - | - | `*` one row has no measurement here | 4.43931 ± 0.106536 (W 0.067052) | - | - | `*` one row has no measurement here | 4.94095 ± 0.0376124 (W 0.0109417) | - | - | `*` one row has no measurement here | 5.97131 ± 0.0441539 (W 0.0234546) | - | - | `*` one row has no measurement here | 8.19403 ± 0.141694 (W 0.100397) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n2048/b1` | 168.932 ± 0.540696 (W 0.32803) | 160.087 ± 0.149716 (W 0.217793) | 🔴 colmat 1.06× slower than `lapack-openblas` |  | 39.5152 ± 1.75486 (W 0.996092) | 54.8218 ± 1.4876 (W 1.3094) | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% | 38.3818 ± 1.10815 (W 1.05266) | 91.0278 ± 0.42153 (W 1.05721) | 🔵 colmat 2.37× faster than `lapack-openblas` |  | 46.9281 ± 0.767621 (W 1.78742) | 180.301 ± 3.12751 (W 27.8616) | 🔵 colmat 3.84× faster than `lapack-openblas` |  | 70.0818 ± 0.44004 (W 1.2097) | 859.195 ± 18.4689 (W 33.1822) | 🔵 colmat 12.26× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 188.628 ± 0.31927 (W 0.378659) | - | - | `*` one row has no measurement here | 68.2354 ± 1.38573 (W 0.928937) | - | - | `*` one row has no measurement here | 65.8908 ± 1.249 (W 1.2925) | - | - | `*` one row has no measurement here | 70.7134 ± 0.496013 (W 2.25336) | - | - | `*` one row has no measurement here | 93.35 ± 0.0198534 (W 0.517311) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1023/b1` | 19.557 ± 0.135654 (W 0.0399398) | 20.9155 ± 0.0251313 (W 0.0832331) | 🔵 colmat 1.07× faster than `lapack-openblas` |  | 6.44168 ± 0.129965 (W 0.104307) | 9.03299 ± 0.097283 (W 0.135074) | 🔵 colmat 1.40× faster than `lapack-openblas` |  | 7.33183 ± 0.0297664 (W 0.0393561) | 12.385 ± 0.775637 (W 0.27225) | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5% | 10.2089 ± 0.929691 (W 0.175481) | 32.8164 ± 0.100886 (W 0.139647) | 🔵 colmat 3.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 17.8095 ± 0.151696 (W 0.52396) | 102.171 ± 0.561832 (W 8.93678) | 🔵 colmat 5.74× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 26.3016 ± 0.22902 (W 0.14787) | - | - | `*` one row has no measurement here | 14.4866 ± 0.179394 (W 0.175618) | - | - | `*` one row has no measurement here | 15.4785 ± 0.152 (W 0.283575) | - | - | `*` one row has no measurement here | 16.9345 ± 0.738764 (W 0.165787) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 21.6555 ± 0.0944369 (W 0.544397) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.371 ± 0.0288075 (W 0.073613) | 20.9878 ± 0.0312174 (W 0.093941) | · |  | 6.59516 ± 0.0301659 (W 0.115861) | 9.13956 ± 0.225468 (W 0.144639) | 🔵 colmat 1.39× faster than `lapack-openblas` |  | 7.45426 ± 0.0619411 (W 0.116027) | 12.8952 ± 0.967683 (W 0.450787) | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5% | 9.81963 ± 0.553903 (W 0.0403528) | 33.7514 ± 0.718713 (W 0.508702) | 🔵 colmat 3.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 17.9032 ± 0.109529 (W 0.480353) | 110.482 ± 11.2593 (W 4.04762) | 🔵 colmat 6.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 26.0483 ± 0.0257175 (W 0.14122) | - | - | `*` one row has no measurement here | 14.6093 ± 0.123207 (W 0.152477) | - | - | `*` one row has no measurement here | 15.212 ± 0.230603 (W 0.151811) | - | - | `*` one row has no measurement here | 16.2647 ± 0.489568 (W 0.138501) | - | - | `*` one row has no measurement here | 21.4746 ± 0.00347119 (W 0.491009) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n2048/b1` | 1.92843 ± 0.00092136 (W 0.0190297) | 2.94239 ± 0.101862 (W 0.0246061) | 🔵 colmat 1.53× faster than `lapack-openblas` |  | 0.315271 ± 0.00607051 (W 0.00548925) | 2.93902 ± 0.0935573 (W 0.0161443) | 🔵 colmat 9.32× faster than `lapack-openblas` |  | 0.404092 ± 0.0027061 (W 0.00782173) | 2.74605 ± 0.0573138 (W 0.0396447) | 🔵 colmat 6.80× faster than `lapack-openblas` |  | 0.533537 ± 0.0881444 (W 0.015004) | 2.35065 ± 0.27336 (W 0.0285508) | 🔵 colmat 4.41× faster than `lapack-openblas` | `!` between-start range over 5% | 0.679504 ± 0.0030045 (W 0.0267845) | 2.67355 ± 0.0940035 (W 0.0631658) | 🔵 colmat 3.93× faster than `lapack-openblas` |  |

### triangular_solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1023/b1` | 0.111786 ± 0.0025866 (W 0.00292201) | 0.300368 ± 0.000296278 (W 0.00328381) | 🔵 colmat 2.69× faster than `lapack-openblas` |  | 0.0998585 ± 0.00134704 (W 0.00205419) | 0.281327 ± 0.00200465 (W 0.00160173) | 🔵 colmat 2.82× faster than `lapack-openblas` |  | 0.128543 ± 0.000495682 (W 0.0043938) | 0.282899 ± 0.00231719 (W 0.00383891) | 🔵 colmat 2.20× faster than `lapack-openblas` |  | 0.169375 ± 0.00539098 (W 0.00919453) | 0.288771 ± 0.00269903 (W 0.00353486) | 🔵 colmat 1.70× faster than `lapack-openblas` |  | 0.215557 ± 0.00600758 (W 0.0139297) | 0.294611 ± 0.00159382 (W 0.00493529) | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.112518 ± 0.00013435 (W 0.00185245) | 0.299256 ± 0.000919946 (W 0.00309885) | 🔵 colmat 2.66× faster than `lapack-openblas` |  | 0.0985115 ± 0.00252932 (W 0.00440473) | 0.299405 ± 0.00490237 (W 0.00535348) | 🔵 colmat 3.04× faster than `lapack-openblas` |  | 0.121284 ± 0.00179322 (W 0.00674688) | 0.298484 ± 0.00426527 (W 0.0025311) | 🔵 colmat 2.46× faster than `lapack-openblas` |  | 0.159856 ± 0.00526441 (W 0.0120501) | 0.29378 ± 0.00821092 (W 0.00426171) | 🔵 colmat 1.84× faster than `lapack-openblas` |  | 0.203805 ± 0.00908208 (W 0.0124603) | 0.30185 ± 0.0126671 (W 0.00461628) | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n2048/b1` | 3249.89 ± 6.26404 (W 10.0153) | 40913.7 ± 76.4463 (W 54.2753) | 🔵 colmat 12.59× faster than `lapack-openblas` |  | 150.997 ± 28.3442 (W 28.2503) | 38560.6 ± 315.238 (W 40.5556) | 🔵 colmat 255.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 107.998 ± 5.80781 (W 12.8954) | 37857 ± 1650.95 (W 35.7517) | 🔵 colmat 350.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 96.3643 ± 1.44009 (W 4.60005) | 39859.5 ± 633.73 (W 159.282) | 🔵 colmat 413.63× faster than `lapack-openblas` |  | 175.8 ± 2.7926 (W 2.14875) | 45822.7 ± 4882.76 (W 2386.66) | 🔵 colmat 260.65× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3255.05 ± 87.6446 (W 20.9588) | - | - | `*` one row has no measurement here | 197.169 ± 4.04637 (W 27.224) | - | - | `*` one row has no measurement here | 145.852 ± 10.5441 (W 10.5526) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 123.216 ± 10.7639 (W 1.24286) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 200.189 ± 8.47095 (W 5.03919) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### full_piv_lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1023/b1` | 106.001 ± 0.0823143 (W 0.0545216) | 433.422 ± 0.368686 (W 0.311308) | 🔵 colmat 4.09× faster than `lapack-openblas` |  | 19.6748 ± 0.0765464 (W 0.0923764) | 1763.55 ± 8.26793 (W 0.862332) | 🔵 colmat 89.64× faster than `lapack-openblas` |  | 22.0585 ± 0.336354 (W 0.0538087) | 2042.98 ± 1.47983 (W 1.02759) | 🔵 colmat 92.62× faster than `lapack-openblas` |  | 32.6208 ± 0.243687 (W 0.126586) | 2492.77 ± 11.2746 (W 0.754185) | 🔵 colmat 76.42× faster than `lapack-openblas` |  | 65.1633 ± 4.20678 (W 0.565645) | 3579.73 ± 43.1629 (W 745.433) | 🔵 colmat 54.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 101.086 ± 0.213938 (W 0.714221) | - | - | `*` one row has no measurement here | 24.6044 ± 0.185256 (W 0.140541) | - | - | `*` one row has no measurement here | 27.4679 ± 0.278503 (W 0.153492) | - | - | `*` one row has no measurement here | 37.6918 ± 0.944188 (W 0.139326) | - | - | `*` one row has no measurement here | 59.2332 ± 0.0211552 (W 1.63581) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 108.093 ± 0.012216 (W 0.0953723) | 466.144 ± 2.12309 (W 0.503491) | 🔵 colmat 4.31× faster than `lapack-openblas` |  | 16.9513 ± 0.0299545 (W 0.11869) | 1782.58 ± 7.46565 (W 0.691471) | 🔵 colmat 105.16× faster than `lapack-openblas` |  | 18.7083 ± 0.3312 (W 0.0355573) | 2056.82 ± 2.43865 (W 0.544856) | 🔵 colmat 109.94× faster than `lapack-openblas` |  | 29.5259 ± 0.0981846 (W 0.0463357) | 2544.34 ± 35.051 (W 1.38767) | 🔵 colmat 86.17× faster than `lapack-openblas` |  | 54.5353 ± 2.87492 (W 1.23067) | 3598.48 ± 32.8408 (W 13.5948) | 🔵 colmat 65.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 104.158 ± 0.0573732 (W 0.620995) | - | - | `*` one row has no measurement here | 22.3443 ± 0.166703 (W 0.123068) | - | - | `*` one row has no measurement here | 24.6955 ± 0.125388 (W 0.119131) | - | - | `*` one row has no measurement here | 34.0167 ± 2.30439 (W 0.117321) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 52.0074 ± 0.0365369 (W 0.860059) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n2048/b1` | 2646.01 ± 9.78389 (W 9.11325) | 2811.02 ± 6.04287 (W 6.8023) | 🔵 colmat 1.06× faster than `lapack-openblas` |  | 263.773 ± 1.51344 (W 2.49031) | 1149.08 ± 22.0226 (W 4.22548) | 🔵 colmat 4.36× faster than `lapack-openblas` |  | 261.869 ± 0.972769 (W 2.16992) | 1156.49 ± 7.46225 (W 4.02513) | 🔵 colmat 4.42× faster than `lapack-openblas` |  | 411.896 ± 6.49182 (W 11.5002) | 1561.65 ± 22.4776 (W 22.21) | 🔵 colmat 3.79× faster than `lapack-openblas` |  | 770.406 ± 13.404 (W 33.0599) | 2111.18 ± 509.953 (W 146.136) | 🔵 colmat 2.74× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 2682.8 ± 13.4275 (W 12.2164) | - | - | `*` one row has no measurement here | 277.751 ± 1.1977 (W 1.73414) | - | - | `*` one row has no measurement here | 275.077 ± 1.16064 (W 2.84571) | - | - | `*` one row has no measurement here | 516.827 ± 56.0525 (W 40.7659) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1902.65 ± 228.424 (W 482.877) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### eigh, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1023/b1` | 250.39 ± 0.461904 (W 0.61502) | 204.945 ± 0.664011 (W 0.47379) | 🔴 colmat 1.22× slower than `lapack-openblas` |  | 59.5617 ± 0.197645 (W 0.424675) | 119.369 ± 0.0559802 (W 0.276657) | 🔵 colmat 2.00× faster than `lapack-openblas` |  | 63.9497 ± 1.06237 (W 0.147642) | 135.211 ± 3.16472 (W 0.642468) | 🔵 colmat 2.11× faster than `lapack-openblas` |  | 96.0405 ± 0.42695 (W 0.262264) | 191.517 ± 8.00782 (W 8.92477) | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5% | 173.845 ± 0.841782 (W 1.44924) | 353.847 ± 3.56699 (W 7.17372) | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 256.834 ± 0.0137652 (W 1.57778) | - | - | `*` one row has no measurement here | 63.6791 ± 2.89147 (W 2.17505) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 67.6792 ± 3.1321 (W 1.39111) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 100.616 ± 6.71749 (W 6.15307) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 187.249 ± 2.67072 (W 4.32688) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 248.927 ± 0.712397 (W 0.588063) | 207.493 ± 1.21708 (W 0.913448) | 🔴 colmat 1.20× slower than `lapack-openblas` |  | 59.8899 ± 0.718155 (W 0.306698) | 122.148 ± 0.0768264 (W 0.509995) | 🔵 colmat 2.04× faster than `lapack-openblas` |  | 64.8958 ± 0.604964 (W 0.2373) | 133.868 ± 2.44391 (W 0.372624) | 🔵 colmat 2.06× faster than `lapack-openblas` |  | 97.548 ± 0.702789 (W 0.605605) | 209.603 ± 26.2497 (W 20.0695) | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 172.347 ± 1.44503 (W 1.36258) | 356.184 ± 0.710277 (W 6.27753) | 🔵 colmat 2.07× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 255.677 ± 0.803139 (W 1.19078) | - | - | `*` one row has no measurement here | 64.3723 ± 0.592028 (W 2.14952) | - | - | `*` one row has no measurement here | 70.3227 ± 5.05402 (W 1.66114) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 97.8198 ± 2.16874 (W 3.11901) | - | - | `*` one row has no measurement here | 189.435 ± 0.707013 (W 4.85193) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 383.823 ± 2.08173 (W 2.25631) | 798.534 ± 1.5936 (W 3.83415) | 🔵 colmat 2.08× faster than `lapack-openblas` |  | 38.2139 ± 0.508255 (W 0.660632) | 402.561 ± 18.1962 (W 1.37558) | 🔵 colmat 10.53× faster than `lapack-openblas` | `!` between-start range over 5% | 38.9247 ± 1.27202 (W 0.978813) | 393.447 ± 32.4998 (W 9.26405) | 🔵 colmat 10.11× faster than `lapack-openblas` | `!` between-start range over 5% | 57.0933 ± 1.89933 (W 3.66633) | 437.517 ± 59.0406 (W 17.9444) | 🔵 colmat 7.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 97.7382 ± 0.889636 (W 4.67253) | 477.955 ± 10.4424 (W 55.34) | 🔵 colmat 4.89× faster than `lapack-openblas` |  |

### qr_factor, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/2048x128/b1` | 3.05771 ± 0.00586686 (W 0.00306886) | 5.52959 ± 0.0209714 (W 0.049566) | 🔵 colmat 1.81× faster than `lapack-openblas` |  | 2.3557 ± 0.144093 (W 0.0359429) | 1.9891 ± 0.00647498 (W 0.0150912) | 🔴 colmat 1.18× slower than `lapack-openblas` | `!` between-start range over 5% | 2.90049 ± 0.439314 (W 0.0202239) | 2.83444 ± 0.0575246 (W 0.175756) | · | `!` between-start range over 5%; `p` position effect over 5% | 3.14921 ± 0.26707 (W 0.00920978) | 4.65574 ± 0.826019 (W 0.0688934) | 🔵 colmat 1.48× faster than `lapack-openblas` (marginal: spread 0.78 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 5.00009 ± 0.0759949 (W 0.00746223) | 5.71072 ± 2.04174 (W 0.285958) | · | `!` between-start range over 5%; `p` position effect over 5% |

### qr_factor, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/128x2048/b1` | 3.14728 ± 0.00175009 (W 0.0155097) | 8.3407 ± 0.0340189 (W 0.0489579) | 🔵 colmat 2.65× faster than `lapack-openblas` |  | 0.582545 ± 0.000219203 (W 0.0145892) | 1.89493 ± 0.00784606 (W 0.0233615) | 🔵 colmat 3.25× faster than `lapack-openblas` |  | 0.590566 ± 0.00769261 (W 0.0096683) | 2.21596 ± 0.0479164 (W 0.0149147) | 🔵 colmat 3.75× faster than `lapack-openblas` |  | 0.65118 ± 0.0194829 (W 0.00379055) | 3.57376 ± 0.152133 (W 0.159438) | 🔵 colmat 5.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 0.947674 ± 0.0288825 (W 0.00701907) | 8.33572 ± 0.240346 (W 0.0254119) | 🔵 colmat 8.80× faster than `lapack-openblas` |  |

### qr_factor, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1023/b1` | 38.193 ± 0.568033 (W 0.0783214) | 49.7656 ± 0.094036 (W 0.0910509) | 🔵 colmat 1.30× faster than `lapack-openblas` |  | 8.39903 ± 0.264527 (W 0.0862256) | 26.924 ± 0.141201 (W 0.467142) | 🔵 colmat 3.21× faster than `lapack-openblas` |  | 10.9531 ± 0.0328189 (W 0.213844) | 31.5366 ± 1.67842 (W 1.95688) | 🔵 colmat 2.88× faster than `lapack-openblas` | `!` between-start range over 5% | 15.0843 ± 1.5883 (W 0.249608) | 53.4721 ± 5.49068 (W 0.316299) | 🔵 colmat 3.54× faster than `lapack-openblas` | `!` between-start range over 5% | 25.3678 ± 0.0328387 (W 0.771985) | 87.8786 ± 1.11971 (W 1.25825) | 🔵 colmat 3.46× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 40.3085 ± 0.0331089 (W 0.0994195) | 50.1458 ± 0.058407 (W 0.0528804) | 🔵 colmat 1.24× faster than `lapack-openblas` |  | 9.76464 ± 0.651146 (W 0.54133) | 27.2113 ± 0.00228325 (W 0.239991) | 🔵 colmat 2.79× faster than `lapack-openblas` | `!` between-start range over 5% | 11.0612 ± 0.994505 (W 0.300293) | 30.5282 ± 0.283451 (W 1.08668) | 🔵 colmat 2.76× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 15.1996 ± 0.548526 (W 0.396689) | 49.8045 ± 0.162295 (W 0.547821) | 🔵 colmat 3.28× faster than `lapack-openblas` | `!` between-start range over 5% | 28.8355 ± 0.25527 (W 1.44223) | 92.127 ± 1.49859 (W 1.34736) | 🔵 colmat 3.19× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n2048/b1` | 1011.64 ± 2.4015 (W 1.48172) | 2135.01 ± 13.7192 (W 3.58295) | 🔵 colmat 2.11× faster than `lapack-openblas` |  | 78.4907 ± 0.886604 (W 1.46663) | 1166.49 ± 10.8885 (W 4.98074) | 🔵 colmat 14.86× faster than `lapack-openblas` |  | 72.1907 ± 5.86409 (W 2.62946) | 1074.21 ± 71.9709 (W 3.46295) | 🔵 colmat 14.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 80.7317 ± 3.86361 (W 5.156) | 1218.41 ± 110.18 (W 12.1757) | 🔵 colmat 15.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 107.08 ± 0.172726 (W 2.92854) | 1506.31 ± 244.809 (W 7.17142) | 🔵 colmat 14.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n2048/b1 [api-inclusive]` | 1005.63 ± 5.06595 (W 3.02471) | - | - | `*` one row has no measurement here | 106.685 ± 0.672613 (W 1.33493) | - | - | `*` one row has no measurement here | 101.122 ± 2.81572 (W 3.6209) | - | - | `*` one row has no measurement here | 123.805 ± 0.489261 (W 4.88766) | - | - | `*` one row has no measurement here | 137.488 ± 3.73467 (W 6.03694) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/2048x128/b1` | 6.2698 ± 0.0343477 (W 0.0307607) | 11.0485 ± 0.138104 (W 0.106662) | 🔵 colmat 1.76× faster than `lapack-openblas` |  | 2.90284 ± 0.129383 (W 0.0513064) | 5.06547 ± 0.822974 (W 0.146459) | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 3.19999 ± 0.0712771 (W 0.0183229) | 6.59147 ± 0.734389 (W 0.0305505) | 🔵 colmat 2.06× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 3.97451 ± 0.334528 (W 0.0296516) | 9.44962 ± 0.438903 (W 0.27137) | 🔵 colmat 2.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 7.61346 ± 0.823984 (W 0.0185666) | 13.0126 ± 1.05517 (W 0.31548) | 🔵 colmat 1.71× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 6.98549 ± 0.0105225 (W 0.0149194) | - | - | `*` one row has no measurement here | 4.18054 ± 0.216027 (W 0.0616288) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.73336 ± 0.203707 (W 0.0332672) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 5.75415 ± 0.376722 (W 0.0156453) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 9.54139 ± 0.582688 (W 0.0300083) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### qr, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/128x2048/b1` | 3.34117 ± 0.0106497 (W 0.00415615) | 8.78477 ± 0.00707885 (W 0.036415) | 🔵 colmat 2.63× faster than `lapack-openblas` |  | 0.621373 ± 0.00374201 (W 0.0150893) | 2.36352 ± 0.0148655 (W 0.0283515) | 🔵 colmat 3.80× faster than `lapack-openblas` |  | 0.655918 ± 0.00263468 (W 0.00650495) | 3.51231 ± 1.05339 (W 0.0170295) | 🔵 colmat 5.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 0.732163 ± 0.00331633 (W 0.00312353) | 4.36331 ± 0.042273 (W 0.0278122) | 🔵 colmat 5.96× faster than `lapack-openblas` |  | 1.07143 ± 0.0593758 (W 0.00863655) | 9.74265 ± 2.47283 (W 0.595103) | 🔵 colmat 9.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 3.35653 ± 0.0147439 (W 0.00352545) | - | - | `*` one row has no measurement here | 0.98256 ± 0.0120922 (W 0.0255083) | - | - | `*` one row has no measurement here | 1.04156 ± 0.0251299 (W 0.00531259) | - | - | `*` one row has no measurement here | 1.30565 ± 0.0135687 (W 0.00685773) | - | - | `*` one row has no measurement here | 1.63291 ± 0.082175 (W 0.0144478) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### qr, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1023/b1` | 93.3838 ± 1.22743 (W 0.151539) | 127.439 ± 0.43962 (W 0.202934) | 🔵 colmat 1.36× faster than `lapack-openblas` |  | 16.3006 ± 0.609285 (W 0.743649) | 63.7762 ± 0.389274 (W 0.751186) | 🔵 colmat 3.91× faster than `lapack-openblas` | `!` between-start range over 5% | 17.0742 ± 1.59865 (W 0.772826) | 90.0376 ± 4.08814 (W 7.01103) | 🔵 colmat 5.27× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 18.2348 ± 0.160607 (W 0.510898) | 113.575 ± 1.57547 (W 3.00324) | 🔵 colmat 6.23× faster than `lapack-openblas` |  | 30.3882 ± 2.42121 (W 1.42551) | 200.327 ± 7.04911 (W 13.3527) | 🔵 colmat 6.59× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 100.894 ± 1.15061 (W 0.267859) | - | - | `*` one row has no measurement here | 24.7044 ± 0.633748 (W 0.258875) | - | - | `*` one row has no measurement here | 24.7444 ± 0.972256 (W 0.24678) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 28.2119 ± 0.408505 (W 0.233537) | - | - | `*` one row has no measurement here | 32.5032 ± 0.0767777 (W 2.4768) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 99.0816 ± 0.176773 (W 0.0749702) | 126.95 ± 0.127345 (W 0.109259) | 🔵 colmat 1.28× faster than `lapack-openblas` |  | 17.7273 ± 0.0801187 (W 0.764654) | 64.8598 ± 0.718304 (W 2.29405) | 🔵 colmat 3.66× faster than `lapack-openblas` |  | 16.417 ± 1.12809 (W 0.608834) | 76.0841 ± 1.70195 (W 5.96024) | 🔵 colmat 4.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 18.039 ± 0.162534 (W 0.600006) | 122.343 ± 7.17618 (W 7.85393) | 🔵 colmat 6.78× faster than `lapack-openblas` | `!` between-start range over 5% | 23.8865 ± 3.14214 (W 0.697107) | 200.079 ± 16.6752 (W 21.3252) | 🔵 colmat 8.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 106.066 ± 0.915493 (W 0.239649) | - | - | `*` one row has no measurement here | 24.8325 ± 0.0702023 (W 0.350164) | - | - | `*` one row has no measurement here | 24.3343 ± 0.0287764 (W 0.246847) | - | - | `*` one row has no measurement here | 27.6816 ± 1.1051 (W 0.515557) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 30.7033 ± 1.01056 (W 0.931108) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n2048/b1` | 5008.7 ± 2.67945 (W 9.45899) | 5810.8 ± 100.543 (W 17.1564) | 🔵 colmat 1.16× faster than `lapack-openblas` |  | 385.238 ± 26.5818 (W 22.1495) | 2468.04 ± 44.8973 (W 8.28112) | 🔵 colmat 6.41× faster than `lapack-openblas` | `!` between-start range over 5% | 614.557 ± 64.8464 (W 76.4796) | 2070.71 ± 186.574 (W 62.0142) | 🔵 colmat 3.37× faster than `lapack-openblas` | `!` between-start range over 5% | 728.591 ± 75.0444 (W 59.5653) | 1956.71 ± 266.178 (W 101.221) | 🔵 colmat 2.69× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 1280.28 ± 14.7839 (W 116.161) | 2691.71 ± 641.338 (W 187.286) | 🔵 colmat 2.10× faster than `lapack-openblas` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 4993.42 ± 45.3375 (W 7.20653) | - | - | `*` one row has no measurement here | 422.879 ± 3.80479 (W 26.7767) | - | - | `*` one row has no measurement here | 653.929 ± 23.8959 (W 79.6513) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1079.31 ± 131.428 (W 98.0182) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1902.09 ± 15.9511 (W 328.291) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/2048x128/b1` | 3.96063 ± 0.0238677 (W 0.0100689) | 8.1257 ± 0.127674 (W 0.110612) | 🔵 colmat 2.05× faster than `lapack-openblas` |  | 4.18797 ± 0.0332319 (W 0.0498378) | 5.62612 ± 0.421016 (W 0.0439639) | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5% | 4.32741 ± 0.201744 (W 0.0569579) | 6.61309 ± 0.0730187 (W 0.0670275) | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% | 5.26565 ± 0.0776884 (W 0.0404755) | 8.10811 ± 1.14714 (W 0.0359171) | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 7.33844 ± 0.0925928 (W 0.0960281) | 9.97128 ± 2.83969 (W 0.176258) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 3.98213 ± 0.00219698 (W 0.0154924) | - | - | `*` one row has no measurement here | 4.19676 ± 0.0849476 (W 0.0484332) | - | - | `*` one row has no measurement here | 4.51553 ± 0.398643 (W 0.0480529) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 5.3117 ± 0.123504 (W 0.0475241) | - | - | `*` one row has no measurement here | 7.66739 ± 0.323928 (W 0.127948) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/128x2048/b1` | 4.43108 ± 0.0323176 (W 0.0254693) | 12.8491 ± 0.218025 (W 0.0371174) | 🔵 colmat 2.90× faster than `lapack-openblas` |  | 4.07673 ± 0.133486 (W 0.0499486) | 18.7015 ± 0.0368827 (W 0.0333882) | 🔵 colmat 4.59× faster than `lapack-openblas` |  | 4.31212 ± 0.138324 (W 0.0300537) | 26.4293 ± 2.82399 (W 0.603041) | 🔵 colmat 6.13× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 5.37274 ± 0.484022 (W 0.0250445) | 41.9976 ± 10.7864 (W 0.314915) | 🔵 colmat 7.82× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 7.18421 ± 0.121605 (W 0.133666) | 44.0128 ± 5.19482 (W 1.64411) | 🔵 colmat 6.13× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.42805 ± 0.0358517 (W 0.0451243) | - | - | `*` one row has no measurement here | 4.12238 ± 0.145968 (W 0.0441451) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.32519 ± 0.0984095 (W 0.0336107) | - | - | `*` one row has no measurement here | 5.47404 ± 0.589013 (W 0.0201592) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 7.22487 ± 0.188744 (W 0.102229) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1023/b1` | 189.782 ± 0.231553 (W 0.26703) | 175.232 ± 0.321553 (W 0.70134) | 🔴 colmat 1.08× slower than `lapack-openblas` |  | 76.2797 ± 0.684505 (W 0.464261) | 109.553 ± 0.423217 (W 0.260696) | 🔵 colmat 1.44× faster than `lapack-openblas` |  | 99.5628 ± 6.46858 (W 5.09031) | 119.633 ± 4.21826 (W 3.22912) | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5% | 146.089 ± 18.9637 (W 1.2867) | 160.383 ± 0.944188 (W 4.58353) | · | `!` between-start range over 5%; `p` position effect over 5% | 219.393 ± 1.61644 (W 10.5316) | 293.047 ± 26.71 (W 17.7282) | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1023/b1 [api-inclusive]` | 190.68 ± 0.255705 (W 1.41751) | - | - | `*` one row has no measurement here | 79.9708 ± 0.964022 (W 4.35513) | - | - | `*` one row has no measurement here | 97.8414 ± 0.400746 (W 3.25614) | - | - | `*` one row has no measurement here | 134.906 ± 5.87271 (W 7.61615) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 210.463 ± 4.90442 (W 3.58736) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 180.899 ± 0.786955 (W 0.2308) | 180.739 ± 0.913092 (W 0.616438) | · |  | 75.419 ± 0.0522849 (W 0.339705) | 114.089 ± 0.204778 (W 0.209205) | 🔵 colmat 1.51× faster than `lapack-openblas` |  | 96.1199 ± 0.139939 (W 2.29524) | 118.554 ± 3.7886 (W 2.24137) | 🔵 colmat 1.23× faster than `lapack-openblas` |  | 155.318 ± 16.2426 (W 10.0948) | 186.071 ± 21.1216 (W 25.0277) | · | `!` between-start range over 5%; `p` position effect over 5% | 222.47 ± 26.3257 (W 13.2368) | 320.887 ± 3.72636 (W 5.58976) | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 181.714 ± 0.706419 (W 1.28052) | - | - | `*` one row has no measurement here | 79.3847 ± 0.558992 (W 4.30255) | - | - | `*` one row has no measurement here | 102.381 ± 1.27196 (W 4.45478) | - | - | `*` one row has no measurement here | 137.804 ± 1.77574 (W 4.89265) | - | - | `*` one row has no measurement here | 203.416 ± 3.9971 (W 9.42128) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n2048/b1` | 7074.3 ± 28.0645 (W 9.17595) | 8904.26 ± 141.365 (W 10.1704) | 🔵 colmat 1.26× faster than `lapack-openblas` |  | 713.415 ± 24.3244 (W 39.9484) | 3993.54 ± 278.547 (W 13.9261) | 🔵 colmat 5.60× faster than `lapack-openblas` | `!` between-start range over 5% | 1131.24 ± 175.397 (W 178.379) | 3637.22 ± 53.1379 (W 97.4346) | 🔵 colmat 3.22× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 1186.55 ± 107.55 (W 120.552) | 3892.26 ± 9.85537 (W 259.103) | 🔵 colmat 3.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 1745.84 ± 135.386 (W 194.221) | 5217.43 ± 152.59 (W 1065.73) | 🔵 colmat 2.99× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 7112.68 ± 44.3735 (W 50.7695) | - | - | `*` one row has no measurement here | 780.814 ± 43.4849 (W 26.7997) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 988.671 ± 68.3253 (W 78.7502) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1268.5 ± 68.3546 (W 142.236) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 2544.59 ± 1.92821 (W 174.118) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/2048x128/b1` | 8.91262 ± 0.0747843 (W 0.0284329) | 17.4506 ± 0.237516 (W 0.0379036) | 🔵 colmat 1.96× faster than `lapack-openblas` |  | 6.06396 ± 0.0245196 (W 0.112077) | 11.1757 ± 1.07443 (W 0.113697) | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 6.47057 ± 0.113288 (W 0.0606114) | 14.2801 ± 1.27091 (W 0.112064) | 🔵 colmat 2.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 7.48938 ± 0.133677 (W 0.0249148) | 15.1856 ± 0.109051 (W 0.102199) | 🔵 colmat 2.03× faster than `lapack-openblas` |  | 11.4479 ± 0.194644 (W 0.129395) | 18.1334 ± 0.538572 (W 0.753648) | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.9929 ± 0.00991788 (W 0.0493961) | - | - | `*` one row has no measurement here | 6.20259 ± 0.166857 (W 0.0671232) | - | - | `*` one row has no measurement here | 6.74962 ± 0.101783 (W 0.0620345) | - | - | `*` one row has no measurement here | 7.97071 ± 0.312602 (W 0.0339675) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 11.9458 ± 0.057765 (W 0.0338061) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/128x2048/b1` | 9.34948 ± 0.0857233 (W 0.126599) | 26.9392 ± 0.221772 (W 0.228963) | 🔵 colmat 2.88× faster than `lapack-openblas` |  | 6.10187 ± 0.101997 (W 0.0488457) | 36.2294 ± 0.222304 (W 0.0688045) | 🔵 colmat 5.94× faster than `lapack-openblas` |  | 6.40208 ± 0.0573372 (W 0.0526148) | 47.8638 ± 0.0313326 (W 0.403006) | 🔵 colmat 7.48× faster than `lapack-openblas` |  | 7.48732 ± 0.0041387 (W 0.0217404) | 64.9182 ± 1.41144 (W 1.50752) | 🔵 colmat 8.67× faster than `lapack-openblas` |  | 11.5788 ± 0.191158 (W 0.0181087) | 145.788 ± 1.85624 (W 10.8332) | 🔵 colmat 12.59× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.38524 ± 0.0278635 (W 0.0713038) | - | - | `*` one row has no measurement here | 6.38759 ± 0.0224973 (W 0.0626036) | - | - | `*` one row has no measurement here | 6.70741 ± 0.0777273 (W 0.0499336) | - | - | `*` one row has no measurement here | 7.94342 ± 0.00475529 (W 0.0226467) | - | - | `*` one row has no measurement here | 12.2556 ± 0.565726 (W 0.109385) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_thin, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1023/b1` | 440.257 ± 2.29372 (W 0.408732) | 448.443 ± 2.75999 (W 1.04296) | · |  | 143.735 ± 1.08796 (W 0.831698) | 273.633 ± 3.94352 (W 1.17148) | 🔵 colmat 1.90× faster than `lapack-openblas` |  | 165.278 ± 5.52845 (W 1.13828) | 292.909 ± 8.0683 (W 8.48049) | 🔵 colmat 1.77× faster than `lapack-openblas` |  | 218.728 ± 11.2772 (W 1.01365) | 386.712 ± 6.36791 (W 9.38719) | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% | 303.802 ± 0.274715 (W 3.77252) | 653.01 ± 11.9154 (W 16.4746) | 🔵 colmat 2.15× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 453.446 ± 3.49724 (W 0.61346) | - | - | `*` one row has no measurement here | 156.865 ± 0.0791656 (W 0.965552) | - | - | `*` one row has no measurement here | 167.981 ± 6.60578 (W 1.1575) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 216.715 ± 2.2866 (W 2.01993) | - | - | `*` one row has no measurement here | 317.013 ± 6.21174 (W 6.67122) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 437.817 ± 2.09341 (W 0.713415) | 448.814 ± 0.739788 (W 1.07765) | · |  | 146.327 ± 0.322151 (W 0.558499) | 274.2 ± 7.31355 (W 1.27791) | 🔵 colmat 1.87× faster than `lapack-openblas` |  | 167.554 ± 4.06158 (W 0.800876) | 292.933 ± 1.55171 (W 5.51113) | 🔵 colmat 1.75× faster than `lapack-openblas` |  | 212.194 ± 4.45542 (W 3.52651) | 391.431 ± 10.4047 (W 8.68745) | 🔵 colmat 1.84× faster than `lapack-openblas` |  | 315.424 ± 0.77463 (W 4.11501) | 646.683 ± 32.1933 (W 31.2341) | 🔵 colmat 2.05× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 450.807 ± 2.87318 (W 0.912973) | - | - | `*` one row has no measurement here | 161.206 ± 0.224286 (W 2.40017) | - | - | `*` one row has no measurement here | 170.205 ± 3.27818 (W 4.91163) | - | - | `*` one row has no measurement here | 219.541 ± 4.3958 (W 5.36565) | - | - | `*` one row has no measurement here | 331.212 ± 1.09829 (W 7.19455) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 964.272 ± 12.74 (W 2.32086) | 1042.49 ± 2.53865 (W 0.701836) | 🔵 colmat 1.08× faster than `lapack-openblas` |  | 107.102 ± 2.155 (W 0.968493) | 533.992 ± 9.26302 (W 4.11961) | 🔵 colmat 4.99× faster than `lapack-openblas` |  | 74.739 ± 5.09828 (W 1.00567) | 543.796 ± 6.43801 (W 10.0323) | 🔵 colmat 7.28× faster than `lapack-openblas` | `!` between-start range over 5% | 64.8157 ± 5.80356 (W 0.579057) | 549.42 ± 11.2339 (W 7.87633) | 🔵 colmat 8.48× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 107.903 ± 17.1514 (W 19.1472) | 645.198 ± 11.0325 (W 26.5521) | 🔵 colmat 5.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 956.958 ± 10.7521 (W 1.64661) | 1351.82 ± 2.68779 (W 3.07072) | 🔵 colmat 1.41× faster than `lapack-openblas` |  | 108.607 ± 2.98191 (W 1.11528) | 732.553 ± 17.0807 (W 3.27749) | 🔵 colmat 6.75× faster than `lapack-openblas` |  | 67.3928 ± 2.49853 (W 0.504658) | 642.206 ± 64.8877 (W 2.93008) | 🔵 colmat 9.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 67.0589 ± 6.71837 (W 3.21357) | 744.022 ± 101.802 (W 25.7505) | 🔵 colmat 11.10× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 133.786 ± 16.5222 (W 14.1689) | 966.712 ± 206.21 (W 104.578) | 🔵 colmat 7.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-openblas 1T | vs `lapack-openblas` 1T | notes 1T | colmat 16T | lapack-openblas 16T | vs `lapack-openblas` 16T | notes 16T | colmat 32T | lapack-openblas 32T | vs `lapack-openblas` 32T | notes 32T | colmat 64T | lapack-openblas 64T | vs `lapack-openblas` 64T | notes 64T | colmat 128T | lapack-openblas 128T | vs `lapack-openblas` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.17066 ± 0.00657539 (W 0.00896169) | 3.90803 ± 0.0107056 (W 0.00502079) | 🔵 colmat 1.23× faster than `lapack-openblas` |  | 1.17087 ± 0.00647639 (W 0.0482116) | 1.40658 ± 0.0140446 (W 0.0183864) | 🔵 colmat 1.20× faster than `lapack-openblas` |  | 0.938522 ± 0.0353094 (W 0.0155039) | 1.54639 ± 0.113188 (W 0.0168596) | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 1.54158 ± 0.00707107 (W 0.0128076) | 2.53942 ± 0.243153 (W 0.0156917) | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% | 4.11291 ± 0.238845 (W 0.0508951) | 4.79288 ± 0.847944 (W 0.0264824) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.16485 ± 0.00822648 (W 0.00306337) | 5.38359 ± 0.00661216 (W 0.00804618) | 🔵 colmat 1.70× faster than `lapack-openblas` |  | 1.27103 ± 0.267247 (W 0.0352056) | 3.05389 ± 0.776487 (W 0.0134254) | 🔵 colmat 2.40× faster than `lapack-openblas` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% | 0.923064 ± 0.0476922 (W 0.0199488) | 3.94784 ± 0.416551 (W 0.0406963) | 🔵 colmat 4.28× faster than `lapack-openblas` | `!` between-start range over 5% | 1.46648 ± 0.0148344 (W 0.00678011) | 4.74615 ± 0.0972406 (W 0.0110418) | 🔵 colmat 3.24× faster than `lapack-openblas` |  | 4.01358 ± 0.11773 (W 0.0263986) | 8.77462 ± 0.850424 (W 0.169175) | 🔵 colmat 2.19× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `7ffcea81a0e385f9b3136590c579daeae7567b7c`
- toolkit commit: `33bf3a3c8677992558c1a7a99e5b98b6a8553172`
- measured binary SHA-256: `a07dd556ba10319994f29d9734d54b662f8c5bb185e5f5b4508bdfd28b5e6f49`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-judged2 --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261203T165336Z-pin81560-judged2/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-small.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked shared; openblas 0.3.15; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u05n2`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 32T: **allocated**, process allowed `0-31` (32 CPUs, per NUMA node 16/16/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
