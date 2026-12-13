# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

## Summary

- hardware: `AMD EPYC 7702`, `128` logical CPUs, L3 `16384K`, profile `ohtaka-cpu`, host `c18u01n1`
- timestamp: `2026-12-09T20:58:47.728360Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `aocl` 5.1.0, linked shared, kernel `blis=zen2, flame=avx2`, openmp threading, config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.39%, worst 140.18% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 146 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 0.93%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 495.999 ± 4.67062 (W 0.6189) | 389.081 ± 0.576625 (W 0.327199) | 🔴 colmat 1.27× slower than `lapack-aocl` |  | 47.9376 ± 0.203716 (W 0.279599) | 38.785 ± 0.266963 (W 0.681538) | 🔴 colmat 1.24× slower than `lapack-aocl` |  | 34.2026 ± 1.34419 (W 0.155114) | 26.2769 ± 1.81708 (W 1.42011) | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 32.1894 ± 4.7321 (W 0.0799732) | 20.3965 ± 2.85845 (W 0.974216) | 🔴 colmat 1.58× slower than `lapack-aocl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5% | 42.2637 ± 1.31811 (W 0.190202) | 29.0251 ± 0.37185 (W 11.7901) | 🔴 colmat 1.46× slower than `lapack-aocl` (marginal: spread 0.89 of the difference) |  |

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 174.202 ± 0.544023 (W 0.462581) | 285.469 ± 0.573459 (W 0.600472) | 🔵 colmat 1.64× faster than `lapack-aocl` |  | 39.9142 ± 1.62729 (W 2.02501) | 59.9422 ± 0.60404 (W 0.70865) | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% | 40.962 ± 0.859676 (W 1.01999) | 53.5685 ± 0.264124 (W 0.316363) | 🔵 colmat 1.31× faster than `lapack-aocl` |  | 52.3268 ± 3.56236 (W 1.76438) | 54.8292 ± 0.0704215 (W 0.394288) | · | `!` between-start range over 5%; `p` position effect over 5% | 76.5234 ± 0.799271 (W 0.708917) | 61.6966 ± 3.91391 (W 1.79764) | 🔴 colmat 1.24× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 200.504 ± 0.854084 (W 0.527483) | - | - | `*` one row has no measurement here | 66.4161 ± 0.757521 (W 1.11709) | - | - | `*` one row has no measurement here | 63.1551 ± 1.44043 (W 2.08216) | - | - | `*` one row has no measurement here | 67.9217 ± 0.718095 (W 1.2453) | - | - | `*` one row has no measurement here | 93.3661 ± 0.266349 (W 0.381239) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/2048x128/b1` | 1.1991 ± 0.00370665 (W 0.0208306) | 1.68705 ± 0.00225779 (W 0.00673509) | 🔵 colmat 1.41× faster than `lapack-aocl` |  | 1.06716 ± 0.00255195 (W 0.0135228) | 1.82453 ± 0.0111178 (W 0.015894) | 🔵 colmat 1.71× faster than `lapack-aocl` |  | 1.29595 ± 0.00252225 (W 0.00494183) | 1.81582 ± 0.013155 (W 0.0244023) | 🔵 colmat 1.40× faster than `lapack-aocl` |  | 1.59388 ± 0.0107537 (W 0.00818317) | 1.84449 ± 0.027085 (W 0.0357289) | 🔵 colmat 1.16× faster than `lapack-aocl` |  | 2.28357 ± 0.0927929 (W 0.10415) | 1.95225 ± 0.0338909 (W 0.0186225) | 🔴 colmat 1.17× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.25742 ± 0.011149 (W 0.0125687) | - | - | `*` one row has no measurement here | 1.38595 ± 0.00436568 (W 0.0110712) | - | - | `*` one row has no measurement here | 1.62268 ± 9.89949e-05 (W 0.00348417) | - | - | `*` one row has no measurement here | 1.94302 ± 0.000900147 (W 0.00624468) | - | - | `*` one row has no measurement here | 2.66192 ± 0.00585272 (W 0.0085513) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/128x2048/b1` | 1.55571 ± 0.018908 (W 0.012086) | 1.38849 ± 0.000468105 (W 0.00346887) | 🔴 colmat 1.12× slower than `lapack-aocl` |  | 0.323586 ± 0.00166524 (W 0.0097971) | 0.570237 ± 0.0792037 (W 0.0124213) | 🔵 colmat 1.76× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 0.354614 ± 0.000545179 (W 0.00371975) | 0.55358 ± 0.0529566 (W 0.0181524) | 🔵 colmat 1.56× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 0.490767 ± 0.00389616 (W 0.00230054) | 0.534324 ± 0.00534856 (W 0.0145138) | 🔵 colmat 1.09× faster than `lapack-aocl` |  | 0.896403 ± 0.0136868 (W 0.00516526) | 0.580015 ± 0.0472814 (W 0.0282929) | 🔴 colmat 1.55× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.55878 ± 0.00189717 (W 0.00842705) | - | - | `*` one row has no measurement here | 0.534911 ± 0.00459124 (W 0.0104418) | - | - | `*` one row has no measurement here | 0.589378 ± 0.00292601 (W 0.00627994) | - | - | `*` one row has no measurement here | 0.850837 ± 0.0010352 (W 0.00398498) | - | - | `*` one row has no measurement here | 1.39131 ± 0.00269266 (W 0.00518607) | - | - | `*` one row has no measurement here |

### lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n1023/b1` | 19.7038 ± 0.0158187 (W 0.0325724) | 20.1201 ± 0.0551176 (W 0.0589818) | · |  | 7.29769 ± 0.0154559 (W 0.187925) | 8.45543 ± 0.54708 (W 0.352135) | 🔵 colmat 1.16× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% | 8.49158 ± 0.0670238 (W 0.0624768) | 8.36972 ± 0.287456 (W 0.402425) | · |  | 10.4595 ± 0.673521 (W 0.0482605) | 8.66327 ± 0.576075 (W 0.560548) | 🔴 colmat 1.21× slower than `lapack-aocl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5% | 18.9439 ± 0.495119 (W 0.286103) | 8.8157 ± 0.525703 (W 0.202203) | 🔴 colmat 2.15× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 25.9952 ± 0.330842 (W 0.233852) | - | - | `*` one row has no measurement here | 14.8972 ± 0.149488 (W 0.471052) | - | - | `*` one row has no measurement here | 14.6155 ± 0.207065 (W 0.448578) | - | - | `*` one row has no measurement here | 16.7183 ± 0.16329 (W 0.0815901) | - | - | `*` one row has no measurement here | 20.5848 ± 0.0405087 (W 0.199053) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.5656 ± 0.0382835 (W 0.0281611) | 20.4745 ± 0.0795502 (W 0.0725418) | · |  | 7.46451 ± 0.16141 (W 0.162316) | 9.77928 ± 0.188192 (W 0.179684) | 🔵 colmat 1.31× faster than `lapack-aocl` |  | 8.65767 ± 0.0435366 (W 0.0633386) | 10.4526 ± 0.309979 (W 0.352701) | 🔵 colmat 1.21× faster than `lapack-aocl` |  | 10.4631 ± 0.552284 (W 0.0989627) | 11.1463 ± 0.0968284 (W 0.448424) | · | `!` between-start range over 5% | 18.7849 ± 0.162793 (W 0.260868) | 11.2526 ± 0.271897 (W 1.4354) | 🔴 colmat 1.67× slower than `lapack-aocl` |  |
| `lu/n1025/b1 [api-inclusive]` | 25.6355 ± 0.272894 (W 0.151699) | - | - | `*` one row has no measurement here | 14.6784 ± 0.176263 (W 0.147613) | - | - | `*` one row has no measurement here | 13.4645 ± 0.111034 (W 0.126323) | - | - | `*` one row has no measurement here | 14.503 ± 0.205832 (W 0.153826) | - | - | `*` one row has no measurement here | 20.3599 ± 0.0879952 (W 0.186999) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 159.26 ± 7.44602 (W 1.15773) | 193.171 ± 1.30197 (W 1.44713) | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% | 16.3358 ± 0.241179 (W 0.342168) | 25.9073 ± 0.167951 (W 0.654106) | 🔵 colmat 1.59× faster than `lapack-aocl` |  | 16.0688 ± 0.602987 (W 0.840589) | 27.2796 ± 0.620592 (W 13.9599) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 21.56 ± 1.14345 (W 1.25486) | 71.6577 ± 18.3152 (W 13.6735) | 🔵 colmat 3.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 33.4182 ± 0.174088 (W 0.34874) | 510.498 ± 33.3948 (W 67.4193) | 🔵 colmat 15.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 137.568 ± 0.990554 (W 0.436958) | - | - | `*` one row has no measurement here | 29.1016 ± 1.01105 (W 1.08767) | - | - | `*` one row has no measurement here | 28.4451 ± 2.40379 (W 1.06797) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 32.333 ± 2.58344 (W 1.2529) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 45.3062 ± 0.763069 (W 0.110715) | - | - | `*` one row has no measurement here |

### cholesky, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n1023/b1` | 10.8673 ± 0.301579 (W 0.0383848) | 11.2237 ± 0.0610961 (W 0.0210395) | · |  | 2.89227 ± 0.0508572 (W 0.132235) | 4.11902 ± 0.122494 (W 0.192174) | 🔵 colmat 1.42× faster than `lapack-aocl` |  | 3.31032 ± 0.0325128 (W 0.0516244) | 9.4998 ± 0.680665 (W 0.164327) | 🔵 colmat 2.87× faster than `lapack-aocl` | `!` between-start range over 5% | 4.86758 ± 0.119241 (W 0.104131) | 36.2776 ± 0.460238 (W 26.2317) | 🔵 colmat 7.45× faster than `lapack-aocl` (marginal: spread 0.84 of the difference) |  | 6.9534 ± 0.04468 (W 0.0986807) | 359.181 ± 2.75789 (W 26.9897) | 🔵 colmat 51.66× faster than `lapack-aocl` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 15.8901 ± 1.06797 (W 0.0357442) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 5.10138 ± 0.0290791 (W 0.0404057) | - | - | `*` one row has no measurement here | 5.51146 ± 0.103641 (W 0.00984114) | - | - | `*` one row has no measurement here | 6.65306 ± 0.240626 (W 0.0122287) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 8.93957 ± 0.381296 (W 0.0594785) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 11.7946 ± 0.0324406 (W 0.0419102) | 11.9458 ± 0.0142411 (W 0.0396822) | · |  | 2.96673 ± 0.0159629 (W 0.112568) | 4.10127 ± 0.173218 (W 0.0688435) | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5% | 3.55253 ± 0.0701202 (W 0.044148) | 8.70815 ± 0.133413 (W 85.8606) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  | 4.61794 ± 0.18408 (W 0.0550094) | 35.9286 ± 0.441543 (W 36.9917) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 6.4901 ± 0.257545 (W 0.0685869) | 393.691 ± 19.2585 (W 21.8985) | 🔵 colmat 60.66× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 10.5742 ± 0.0575967 (W 0.0187586) | - | - | `*` one row has no measurement here | 4.42972 ± 0.0722783 (W 0.0346835) | - | - | `*` one row has no measurement here | 5.05603 ± 0.0597746 (W 0.0101127) | - | - | `*` one row has no measurement here | 6.01336 ± 0.00299955 (W 0.0291276) | - | - | `*` one row has no measurement here | 9.24521 ± 0.825172 (W 0.518337) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n2048/b1` | 167.086 ± 2.99837 (W 0.431188) | 157.31 ± 0.84309 (W 0.394577) | 🔴 colmat 1.06× slower than `lapack-aocl` |  | 39.7106 ± 1.01711 (W 0.837769) | 51.3666 ± 0.664889 (W 3.89943) | 🔵 colmat 1.29× faster than `lapack-aocl` |  | 39.1575 ± 1.15736 (W 1.12214) | 46.0848 ± 0.0902346 (W 1.32746) | 🔵 colmat 1.18× faster than `lapack-aocl` |  | 47.0733 ± 4.28804 (W 1.48216) | 46.9884 ± 0.340081 (W 8.76134) | · | `!` between-start range over 5%; `p` position effect over 5% | 71.9124 ± 0.663434 (W 1.07307) | 49.2592 ± 0.182128 (W 1.00358) | 🔴 colmat 1.46× slower than `lapack-aocl` |  |
| `solve/n2048/b1 [api-inclusive]` | 188.634 ± 0.131583 (W 0.223619) | - | - | `*` one row has no measurement here | 67.3203 ± 0.652211 (W 1.1453) | - | - | `*` one row has no measurement here | 64.8804 ± 7.01898 (W 0.562826) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 69.8903 ± 0.382509 (W 1.86909) | - | - | `*` one row has no measurement here | 92.7472 ± 0.453605 (W 0.64754) | - | - | `*` one row has no measurement here |

### solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `solve/n1023/b1` | 19.5999 ± 0.0115181 (W 0.0597832) | 18.3512 ± 0.041027 (W 0.0385466) | 🔴 colmat 1.07× slower than `lapack-aocl` |  | 6.41451 ± 0.0212924 (W 0.0993369) | 7.23631 ± 0.225113 (W 8.49759) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  | 7.31496 ± 0.00901632 (W 0.0622477) | 7.35834 ± 0.760441 (W 0.334439) | · | `!` between-start range over 5%; `p` position effect over 5% | 9.33537 ± 0.0210866 (W 0.0251925) | 7.55656 ± 0.300604 (W 0.317762) | 🔴 colmat 1.24× slower than `lapack-aocl` | `!` between-start range over 5% | 17.0851 ± 0.147705 (W 0.388462) | 7.47137 ± 0.249396 (W 0.126746) | 🔴 colmat 2.29× slower than `lapack-aocl` |  |
| `solve/n1023/b1 [api-inclusive]` | 26.1493 ± 0.0550193 (W 0.141097) | - | - | `*` one row has no measurement here | 14.8713 ± 0.0107912 (W 0.228376) | - | - | `*` one row has no measurement here | 15.2346 ± 0.184948 (W 0.199387) | - | - | `*` one row has no measurement here | 17.0959 ± 0.412571 (W 0.0952146) | - | - | `*` one row has no measurement here | 22.0691 ± 0.141576 (W 0.66808) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.4137 ± 0.0164084 (W 0.0487104) | 18.6036 ± 0.00352634 (W 0.0313493) | 🔴 colmat 1.10× slower than `lapack-aocl` |  | 6.47539 ± 0.0205839 (W 0.106148) | 8.67638 ± 0.106099 (W 0.324821) | 🔵 colmat 1.34× faster than `lapack-aocl` |  | 7.46121 ± 0.0824465 (W 0.0318972) | 9.39888 ± 0.340594 (W 1.1785) | 🔵 colmat 1.26× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% | 9.26323 ± 0.113304 (W 0.0546377) | 9.50229 ± 0.550075 (W 0.339358) | · | `!` between-start range over 5%; `p` position effect over 5% | 17.1251 ± 0.189734 (W 0.295578) | 10.1427 ± 0.580396 (W 0.206291) | 🔴 colmat 1.69× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 25.5263 ± 1.04433 (W 0.129323) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 14.2018 ± 0.0543454 (W 0.401677) | - | - | `*` one row has no measurement here | 15.0369 ± 0.0975829 (W 0.245917) | - | - | `*` one row has no measurement here | 16.6301 ± 0.278951 (W 0.0477189) | - | - | `*` one row has no measurement here | 21.7896 ± 0.256336 (W 0.536593) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n2048/b1` | 1.90375 ± 0.0172357 (W 0.0165177) | 1.59115 ± 0.000721956 (W 0.0221209) | 🔴 colmat 1.20× slower than `lapack-aocl` |  | 0.32037 ± 0.0292233 (W 0.0047432) | 1.5183 ± 0.0722182 (W 0.0166914) | 🔵 colmat 4.74× faster than `lapack-aocl` | `!` between-start range over 5% | 0.345708 ± 0.00332199 (W 0.0101312) | 1.37553 ± 0.0976232 (W 0.0133726) | 🔵 colmat 3.98× faster than `lapack-aocl` | `!` between-start range over 5% | 0.462874 ± 0.00542634 (W 0.0190914) | 1.32201 ± 0.10436 (W 0.0102747) | 🔵 colmat 2.86× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 0.679921 ± 0.0236428 (W 0.0389031) | 1.56854 ± 0.0573803 (W 0.0161663) | 🔵 colmat 2.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1023/b1` | 0.110494 ± 0.00517885 (W 0.00100553) | 0.068169 ± 0.000468105 (W 0.000434611) | 🔴 colmat 1.62× slower than `lapack-aocl` | `!` between-start range over 5% | 0.10062 ± 0.00304622 (W 0.00275701) | 0.068084 ± 0.000418607 (W 0.00030037) | 🔴 colmat 1.48× slower than `lapack-aocl` |  | 0.125287 ± 0.00120491 (W 0.00582932) | 0.0691955 ± 0.00112642 (W 0.000640805) | 🔴 colmat 1.81× slower than `lapack-aocl` |  | 0.157332 ± 0.000148492 (W 0.00791893) | 0.0690155 ± 0.000900147 (W 0.00166846) | 🔴 colmat 2.28× slower than `lapack-aocl` |  | 0.188306 ± 0.0213949 (W 0.0128169) | 0.0690805 ± 0.000835093 (W 0.000306278) | 🔴 colmat 2.73× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.126478 ± 0.00262124 (W 0.0022516) | 0.0714805 ± 0.00021991 (W 0.00200143) | 🔴 colmat 1.77× slower than `lapack-aocl` |  | 0.100996 ± 0.000560029 (W 0.00237121) | 0.0698565 ± 0.0001492 (W 0.000235173) | 🔴 colmat 1.45× slower than `lapack-aocl` |  | 0.120983 ± 0.000318905 (W 0.00589497) | 0.070007 ± 0.000148492 (W 0.00117442) | 🔴 colmat 1.73× slower than `lapack-aocl` |  | 0.160373 ± 0.00469024 (W 0.0103354) | 0.0722265 ± 0.000184555 (W 0.00204271) | 🔴 colmat 2.22× slower than `lapack-aocl` |  | 0.200599 ± 0.00171403 (W 0.0117094) | 0.071395 ± 0.000963079 (W 0.000637559) | 🔴 colmat 2.81× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n2048/b1` | 3252.75 ± 15.1629 (W 13.295) | 45196.8 ± 275.366 (W 137.427) | 🔵 colmat 13.89× faster than `lapack-aocl` |  | 179.729 ± 8.43069 (W 37.6594) | 46123.8 ± 296.152 (W 70.8204) | 🔵 colmat 256.63× faster than `lapack-aocl` | `!` between-start range over 5% | 129.414 ± 23.9057 (W 11.2735) | 43943.4 ± 1980.27 (W 76.6692) | 🔵 colmat 339.56× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 99.5167 ± 2.34163 (W 4.6376) | 43883.4 ± 275.248 (W 26.6442) | 🔵 colmat 440.97× faster than `lapack-aocl` |  | 184.403 ± 3.03518 (W 1.84039) | 32188.6 ± 8706.33 (W 26.339) | 🔵 colmat 174.56× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3220.83 ± 6.71953 (W 20.6474) | - | - | `*` one row has no measurement here | 186.163 ± 6.28313 (W 28.6089) | - | - | `*` one row has no measurement here | 119.527 ± 10.8396 (W 19.6615) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 117.305 ± 3.4755 (W 1.46213) | - | - | `*` one row has no measurement here | 193.974 ± 2.3271 (W 2.1322) | - | - | `*` one row has no measurement here |

### full_piv_lu, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1023/b1` | 106.353 ± 0.298263 (W 0.0940457) | 488.672 ± 8.31266 (W 0.235493) | 🔵 colmat 4.59× faster than `lapack-aocl` |  | 19.3797 ± 0.465401 (W 0.0790051) | 487.8 ± 5.54345 (W 0.265194) | 🔵 colmat 25.17× faster than `lapack-aocl` |  | 21.838 ± 0.0061688 (W 0.0602626) | 492.195 ± 10.5143 (W 2.6926) | 🔵 colmat 22.54× faster than `lapack-aocl` |  | 34.5075 ± 0.272615 (W 0.0869613) | 499.229 ± 0.614532 (W 1.93944) | 🔵 colmat 14.47× faster than `lapack-aocl` |  | 65.3072 ± 0.489826 (W 0.741935) | 487.788 ± 35.6372 (W 13.9503) | 🔵 colmat 7.47× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 101.332 ± 0.213299 (W 1.0148) | - | - | `*` one row has no measurement here | 24.8702 ± 0.215424 (W 0.194756) | - | - | `*` one row has no measurement here | 27.894 ± 0.223145 (W 0.119276) | - | - | `*` one row has no measurement here | 39.7636 ± 0.91783 (W 0.118866) | - | - | `*` one row has no measurement here | 59.8745 ± 0.935457 (W 0.497226) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 107.798 ± 0.317277 (W 0.0555099) | 511.393 ± 7.69587 (W 0.165041) | 🔵 colmat 4.74× faster than `lapack-aocl` |  | 17.4052 ± 0.136897 (W 0.0459794) | 517.264 ± 0.652781 (W 0.478453) | 🔵 colmat 29.72× faster than `lapack-aocl` |  | 19.421 ± 0.333964 (W 0.0663233) | 517 ± 0.935437 (W 0.406366) | 🔵 colmat 26.62× faster than `lapack-aocl` |  | 30.3424 ± 0.42946 (W 0.0501636) | 516.263 ± 1.85069 (W 1.66386) | 🔵 colmat 17.01× faster than `lapack-aocl` |  | 56.2791 ± 0.436211 (W 0.800185) | 517.809 ± 9.53459 (W 5.84688) | 🔵 colmat 9.20× faster than `lapack-aocl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 104.363 ± 0.32278 (W 0.8411) | - | - | `*` one row has no measurement here | 22.35 ± 0.217521 (W 0.11016) | - | - | `*` one row has no measurement here | 24.74 ± 0.231732 (W 0.126567) | - | - | `*` one row has no measurement here | 36.2354 ± 0.256437 (W 0.130061) | - | - | `*` one row has no measurement here | 52.2927 ± 0.25789 (W 0.589626) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n2048/b1` | 2658.18 ± 12.3956 (W 11.5841) | 3039.05 ± 3.62795 (W 5.46961) | 🔵 colmat 1.14× faster than `lapack-aocl` |  | 258.971 ± 2.66097 (W 4.28287) | 1478.76 ± 23.2102 (W 23.2118) | 🔵 colmat 5.71× faster than `lapack-aocl` |  | 258.634 ± 6.97154 (W 2.00971) | 3025.85 ± 105.414 (W 796.891) | 🔵 colmat 11.70× faster than `lapack-aocl` |  | 414.475 ± 1.84238 (W 5.65232) | 3288.19 ± 171.446 (W 796.733) | 🔵 colmat 7.93× faster than `lapack-aocl` | `!` between-start range over 5% | 866.685 ± 100.727 (W 17.3173) | 5742 ± 473.064 (W 650.863) | 🔵 colmat 6.63× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 2684.51 ± 2.25943 (W 9.92934) | - | - | `*` one row has no measurement here | 274.172 ± 1.45164 (W 2.3501) | - | - | `*` one row has no measurement here | 268.449 ± 6.17318 (W 3.03287) | - | - | `*` one row has no measurement here | 498.615 ± 1.88452 (W 88.3505) | - | - | `*` one row has no measurement here | 2166.92 ± 485.062 (W 452.934) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### eigh, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `eigh/n1023/b1` | 248.253 ± 0.456578 (W 0.459514) | 195.095 ± 0.220359 (W 0.472796) | 🔴 colmat 1.27× slower than `lapack-aocl` |  | 60.2944 ± 0.585977 (W 0.87448) | 125.734 ± 0.812043 (W 7.92718) | 🔵 colmat 2.09× faster than `lapack-aocl` |  | 63.2914 ± 0.0563713 (W 0.447491) | 203.05 ± 51.1971 (W 192.273) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 95.5079 ± 0.36569 (W 0.276578) | 1002.86 ± 132.145 (W 497.464) | 🔵 colmat 10.50× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 172.327 ± 2.5343 (W 0.469188) | 1216.19 ± 81.3659 (W 856.102) | 🔵 colmat 7.06× faster than `lapack-aocl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 253.296 ± 0.255073 (W 1.08624) | - | - | `*` one row has no measurement here | 63.6042 ± 0.244332 (W 1.98656) | - | - | `*` one row has no measurement here | 68.2906 ± 0.864808 (W 2.83263) | - | - | `*` one row has no measurement here | 100.041 ± 5.3532 (W 5.36752) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 190.877 ± 0.463708 (W 5.69104) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 249.798 ± 0.639193 (W 0.336924) | 198.228 ± 0.102281 (W 0.55064) | 🔴 colmat 1.26× slower than `lapack-aocl` |  | 59.9537 ± 0.0718505 (W 0.595839) | 128.276 ± 0.804913 (W 3.54524) | 🔵 colmat 2.14× faster than `lapack-aocl` |  | 65.1536 ± 0.0765599 (W 0.434283) | 151.379 ± 0.921673 (W 16.3871) | 🔵 colmat 2.32× faster than `lapack-aocl` |  | 98.1227 ± 0.0965349 (W 0.46242) | 559.284 ± 39.3562 (W 173.208) | 🔵 colmat 5.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 172.624 ± 2.5336 (W 1.19265) | 1393.76 ± 77.5186 (W 284.666) | 🔵 colmat 8.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 254.482 ± 0.849201 (W 1.20409) | - | - | `*` one row has no measurement here | 63.3378 ± 0.675732 (W 2.14298) | - | - | `*` one row has no measurement here | 70.0346 ± 0.647087 (W 2.70625) | - | - | `*` one row has no measurement here | 102.014 ± 7.21509 (W 5.01622) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 192.273 ± 1.84782 (W 3.05227) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n2048/b1` | 380.355 ± 2.72292 (W 0.732795) | 903.852 ± 0.757109 (W 2.09143) | 🔵 colmat 2.38× faster than `lapack-aocl` |  | 37.3741 ± 0.785047 (W 0.629542) | 265.147 ± 3.37798 (W 14.8162) | 🔵 colmat 7.09× faster than `lapack-aocl` |  | 38.5957 ± 0.997684 (W 0.974348) | 624.712 ± 164.776 (W 1430.84) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% | 56.6246 ± 3.52633 (W 1.01055) | 515.736 ± 27.7796 (W 629.976) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 98.9658 ± 2.10037 (W 3.86792) | 575.089 ± 24.4508 (W 25.665) | 🔵 colmat 5.81× faster than `lapack-aocl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/2048x128/b1` | 3.04921 ± 0.0107664 (W 0.00267848) | 6.39179 ± 0.00903612 (W 0.0325731) | 🔵 colmat 2.10× faster than `lapack-aocl` |  | 2.55799 ± 0.292995 (W 0.0320332) | 6.42499 ± 0.0284992 (W 0.0230596) | 🔵 colmat 2.51× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 2.80018 ± 0.388672 (W 0.0245331) | 6.39472 ± 0.0176713 (W 0.0283673) | 🔵 colmat 2.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 3.03397 ± 0.00829719 (W 0.013628) | 6.3871 ± 0.0161213 (W 0.0295915) | 🔵 colmat 2.11× faster than `lapack-aocl` |  | 4.90316 ± 0.233789 (W 0.00866834) | 6.38613 ± 0.00610162 (W 0.0341077) | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/128x2048/b1` | 3.16397 ± 0.0087158 (W 0.00486443) | 8.21335 ± 0.00361756 (W 0.0237953) | 🔵 colmat 2.60× faster than `lapack-aocl` |  | 0.594713 ± 5.65685e-05 (W 0.0228344) | 8.08459 ± 0.0379405 (W 0.0322905) | 🔵 colmat 13.59× faster than `lapack-aocl` |  | 0.579024 ± 0.000906511 (W 0.00761422) | 8.22496 ± 0.0259119 (W 0.052636) | 🔵 colmat 14.20× faster than `lapack-aocl` |  | 0.653594 ± 0.0323473 (W 0.00451963) | 8.199 ± 0.0347529 (W 0.0382255) | 🔵 colmat 12.54× faster than `lapack-aocl` | `!` between-start range over 5% | 1.00282 ± 0.0399918 (W 0.0171391) | 8.23956 ± 0.001055 (W 0.036869) | 🔵 colmat 8.22× faster than `lapack-aocl` | `!` between-start range over 5% |

### qr_factor, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1023/b1` | 38.0703 ± 0.0290578 (W 0.0739445) | 51.9231 ± 0.18976 (W 0.066751) | 🔵 colmat 1.36× faster than `lapack-aocl` |  | 8.54121 ± 0.358635 (W 0.0985945) | 26.8006 ± 1.0093 (W 1.11792) | 🔵 colmat 3.14× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 11.1186 ± 0.264403 (W 0.14185) | 51.1835 ± 1.02521 (W 4.04279) | 🔵 colmat 4.60× faster than `lapack-aocl` |  | 14.6777 ± 0.711767 (W 0.139121) | 227.052 ± 150.25 (W 106.725) | · | `!` between-start range over 5%; `p` position effect over 5% | 25.7758 ± 1.7534 (W 1.44298) | 281.998 ± 11.03 (W 61.4142) | 🔵 colmat 10.94× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 40.3805 ± 0.146133 (W 0.102197) | 51.7716 ± 0.0604336 (W 0.0913044) | 🔵 colmat 1.28× faster than `lapack-aocl` |  | 9.80727 ± 0.805971 (W 0.442714) | 26.5952 ± 1.00765 (W 1.09496) | 🔵 colmat 2.71× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 10.2398 ± 0.190206 (W 0.210102) | 52.2504 ± 1.15828 (W 6.04603) | 🔵 colmat 5.10× faster than `lapack-aocl` |  | 13.7905 ± 0.309849 (W 0.377641) | 374.622 ± 12.9245 (W 111.065) | 🔵 colmat 27.17× faster than `lapack-aocl` |  | 29.1123 ± 0.89661 (W 2.22628) | 220.434 ± 57.3804 (W 94.9785) | 🔵 colmat 7.57× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n2048/b1` | 1018.1 ± 4.49541 (W 2.83658) | 2515.8 ± 1.88798 (W 1.4083) | 🔵 colmat 2.47× faster than `lapack-aocl` |  | 78.0466 ± 1.07418 (W 1.25955) | 707.952 ± 9.6388 (W 18.2354) | 🔵 colmat 9.07× faster than `lapack-aocl` |  | 72.1929 ± 2.79676 (W 3.13062) | 2863.24 ± 2838.08 (W 2375.83) | · | `!` between-start range over 5%; `p` position effect over 5% | 80.0148 ± 4.87415 (W 3.80198) | 1009.99 ± 58.9644 (W 1146.24) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% | 110.385 ± 1.46024 (W 2.44773) | 1354.86 ± 69.6258 (W 330.539) | 🔵 colmat 12.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 1017.57 ± 6.43836 (W 2.5883) | - | - | `*` one row has no measurement here | 107.501 ± 0.0316572 (W 1.67359) | - | - | `*` one row has no measurement here | 102.013 ± 2.9871 (W 2.47607) | - | - | `*` one row has no measurement here | 124.851 ± 10.3878 (W 7.44445) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 146.607 ± 2.6284 (W 4.72465) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/2048x128/b1` | 6.24716 ± 0.000407294 (W 0.00741355) | 13.7435 ± 0.192061 (W 0.055819) | 🔵 colmat 2.20× faster than `lapack-aocl` |  | 2.92309 ± 0.156705 (W 0.0567424) | 10.8015 ± 0.0866835 (W 0.058205) | 🔵 colmat 3.70× faster than `lapack-aocl` | `!` between-start range over 5% | 3.1605 ± 0.00581737 (W 0.0299547) | 14.3366 ± 0.178139 (W 0.0928309) | 🔵 colmat 4.54× faster than `lapack-aocl` |  | 3.78144 ± 0.0922902 (W 0.020783) | 16.0989 ± 0.0478188 (W 0.141114) | 🔵 colmat 4.26× faster than `lapack-aocl` |  | 7.02441 ± 0.106412 (W 0.0369821) | 16.8808 ± 0.654299 (W 0.0964406) | 🔵 colmat 2.40× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 7.39802 ± 0.044955 (W 0.0198219) | - | - | `*` one row has no measurement here | 4.18435 ± 0.235332 (W 0.0240746) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.63217 ± 0.0300259 (W 0.0311571) | - | - | `*` one row has no measurement here | 5.37519 ± 0.00519865 (W 0.0113117) | - | - | `*` one row has no measurement here | 9.19678 ± 0.0655198 (W 0.0256272) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/128x2048/b1` | 3.34049 ± 0.0226925 (W 0.00300949) | 8.66887 ± 0.0452669 (W 0.0184654) | 🔵 colmat 2.60× faster than `lapack-aocl` |  | 0.671007 ± 0.00903965 (W 0.0287614) | 9.21582 ± 0.0568344 (W 0.0464098) | 🔵 colmat 13.73× faster than `lapack-aocl` |  | 0.652025 ± 0.00618506 (W 0.00694059) | 9.2014 ± 0.0700821 (W 0.0269555) | 🔵 colmat 14.11× faster than `lapack-aocl` |  | 0.735429 ± 0.00147361 (W 0.0086544) | 9.27652 ± 0.0330671 (W 0.0462741) | 🔵 colmat 12.61× faster than `lapack-aocl` |  | 1.14761 ± 0.0917506 (W 0.00735904) | 9.40295 ± 0.0702341 (W 0.0367392) | 🔵 colmat 8.19× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 3.37168 ± 0.0135821 (W 0.00551759) | - | - | `*` one row has no measurement here | 0.96098 ± 0.0240374 (W 0.0200153) | - | - | `*` one row has no measurement here | 1.06252 ± 0.00332977 (W 0.00494081) | - | - | `*` one row has no measurement here | 1.32701 ± 0.000516188 (W 0.0100459) | - | - | `*` one row has no measurement here | 2.01121 ± 0.0103923 (W 0.00888551) | - | - | `*` one row has no measurement here |

### qr, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qr/n1023/b1` | 93.7129 ± 0.0712233 (W 0.130665) | 129.701 ± 1.00168 (W 0.0940955) | 🔵 colmat 1.38× faster than `lapack-aocl` |  | 16.6036 ± 0.853998 (W 0.654625) | 57.039 ± 1.68076 (W 4.11752) | 🔵 colmat 3.44× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 16.1367 ± 0.0537981 (W 0.575167) | 113.647 ± 0.927061 (W 23.8641) | 🔵 colmat 7.04× faster than `lapack-aocl` |  | 19.0374 ± 0.684731 (W 0.413368) | 445.373 ± 89.5746 (W 144.228) | 🔵 colmat 23.39× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 25.7581 ± 1.79741 (W 0.756784) | 408.015 ± 98.4217 (W 65.095) | 🔵 colmat 15.84× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 100.235 ± 0.153145 (W 0.797568) | - | - | `*` one row has no measurement here | 25.2619 ± 0.0704745 (W 0.163017) | - | - | `*` one row has no measurement here | 24.9881 ± 0.116465 (W 0.210977) | - | - | `*` one row has no measurement here | 27.5742 ± 1.3256 (W 0.284669) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 32.6239 ± 0.107852 (W 0.981223) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 99.1638 ± 0.258818 (W 0.196255) | 129.248 ± 0.217288 (W 0.117107) | 🔵 colmat 1.30× faster than `lapack-aocl` |  | 17.3638 ± 0.535007 (W 0.908161) | 58.0677 ± 0.0470558 (W 3.60234) | 🔵 colmat 3.34× faster than `lapack-aocl` |  | 15.5214 ± 0.400478 (W 0.362038) | 99.8797 ± 1.55794 (W 64.1533) | 🔵 colmat 6.43× faster than `lapack-aocl` (marginal: spread 0.76 of the difference) |  | 18.4132 ± 0.305167 (W 0.773661) | 436.521 ± 23.7143 (W 111.94) | 🔵 colmat 23.71× faster than `lapack-aocl` | `!` between-start range over 5% | 25.7098 ± 3.49911 (W 0.909212) | 349.463 ± 68.2978 (W 96.2688) | 🔵 colmat 13.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 105.516 ± 0.517906 (W 0.829995) | - | - | `*` one row has no measurement here | 25.3528 ± 0.0341837 (W 0.271983) | - | - | `*` one row has no measurement here | 24.5963 ± 0.37623 (W 0.163609) | - | - | `*` one row has no measurement here | 26.9428 ± 0.421213 (W 0.209815) | - | - | `*` one row has no measurement here | 29.662 ± 0.518458 (W 0.831499) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n2048/b1` | 4982.83 ± 2.11681 (W 6.19628) | 6080 ± 46.0951 (W 7.23019) | 🔵 colmat 1.22× faster than `lapack-aocl` |  | 363.551 ± 10.1904 (W 19.9499) | 2573.59 ± 209.434 (W 9.68215) | 🔵 colmat 7.08× faster than `lapack-aocl` | `!` between-start range over 5% | 591.56 ± 44.6052 (W 26.6931) | 2634.82 ± 498.521 (W 206.105) | 🔵 colmat 4.45× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 747.801 ± 45.9427 (W 104.745) | 7255.41 ± 495.13 (W 1858.21) | 🔵 colmat 9.70× faster than `lapack-aocl` | `!` between-start range over 5% | 1382.64 ± 12.053 (W 109.925) | 5060.43 ± 2138.91 (W 1550.25) | 🔵 colmat 3.66× faster than `lapack-aocl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 5050.57 ± 34.5124 (W 5.74193) | - | - | `*` one row has no measurement here | 440.575 ± 31.4377 (W 30.6907) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 575.735 ± 64.835 (W 70.173) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1053.33 ± 39.6765 (W 45.3204) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1843.53 ± 77.2907 (W 381.279) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_values, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/2048x128/b1` | 3.93204 ± 0.00557554 (W 0.0126783) | 7.75825 ± 0.0173764 (W 0.0166804) | 🔵 colmat 1.97× faster than `lapack-aocl` |  | 3.94096 ± 0.0360299 (W 0.0277196) | 7.74022 ± 0.0099497 (W 0.0437114) | 🔵 colmat 1.96× faster than `lapack-aocl` |  | 4.35217 ± 0.127312 (W 0.0295537) | 7.73512 ± 0.0101562 (W 0.032101) | 🔵 colmat 1.78× faster than `lapack-aocl` |  | 4.95727 ± 0.0395046 (W 0.0142814) | 7.72845 ± 0.0167662 (W 0.039164) | 🔵 colmat 1.56× faster than `lapack-aocl` |  | 6.98155 ± 0.0715132 (W 0.242646) | 7.76387 ± 0.0232914 (W 0.023332) | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 3.92512 ± 0.0147425 (W 0.00827244) | - | - | `*` one row has no measurement here | 4.0348 ± 0.197542 (W 0.0562686) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 4.39098 ± 0.0883685 (W 0.0369121) | - | - | `*` one row has no measurement here | 4.97287 ± 0.0164515 (W 0.00691639) | - | - | `*` one row has no measurement here | 7.02014 ± 0.00389121 (W 0.0803447) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/128x2048/b1` | 4.37083 ± 0.00919734 (W 0.0184196) | 10.6829 ± 0.0248414 (W 0.0328665) | 🔵 colmat 2.44× faster than `lapack-aocl` |  | 3.92793 ± 0.0856596 (W 0.0255729) | 10.7391 ± 0.027865 (W 0.0503205) | 🔵 colmat 2.73× faster than `lapack-aocl` |  | 4.23257 ± 0.126144 (W 0.0180056) | 10.558 ± 0.0337693 (W 0.0397644) | 🔵 colmat 2.49× faster than `lapack-aocl` |  | 4.94063 ± 0.0166531 (W 0.022287) | 10.7934 ± 0.251035 (W 0.0769034) | 🔵 colmat 2.18× faster than `lapack-aocl` |  | 7.02016 ± 0.00999637 (W 0.226562) | 10.5666 ± 0.0142956 (W 0.0307775) | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.36995 ± 0.00157402 (W 0.0236374) | - | - | `*` one row has no measurement here | 3.99934 ± 0.0165265 (W 0.0238069) | - | - | `*` one row has no measurement here | 4.24972 ± 0.12098 (W 0.0190705) | - | - | `*` one row has no measurement here | 5.03348 ± 0.131819 (W 0.0191522) | - | - | `*` one row has no measurement here | 7.0626 ± 0.0986506 (W 0.0174349) | - | - | `*` one row has no measurement here |

### svd_values, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_values/n1023/b1` | 189.22 ± 0.423886 (W 0.218812) | 181.631 ± 1.20754 (W 0.417519) | · |  | 74.4562 ± 0.134827 (W 0.490794) | 150.338 ± 0.979098 (W 0.697492) | 🔵 colmat 2.02× faster than `lapack-aocl` |  | 93.7301 ± 0.289673 (W 0.566924) | 151.879 ± 0.465582 (W 0.581589) | 🔵 colmat 1.62× faster than `lapack-aocl` |  | 136.662 ± 7.51888 (W 1.93087) | 153.697 ± 0.558938 (W 0.88724) | 🔵 colmat 1.12× faster than `lapack-aocl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% | 210.69 ± 4.27085 (W 3.12657) | 165.627 ± 1.88561 (W 1.37488) | 🔴 colmat 1.27× slower than `lapack-aocl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 189.503 ± 0.138227 (W 1.58795) | - | - | `*` one row has no measurement here | 75.5867 ± 0.623349 (W 3.99402) | - | - | `*` one row has no measurement here | 96.6137 ± 0.616456 (W 2.18567) | - | - | `*` one row has no measurement here | 135.58 ± 6.17348 (W 4.60304) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 198.56 ± 2.89611 (W 5.87893) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 179.99 ± 0.302449 (W 0.323293) | 187.785 ± 0.671638 (W 0.65697) | · |  | 73.6099 ± 0.123089 (W 0.430044) | 157.575 ± 0.418092 (W 0.46416) | 🔵 colmat 2.14× faster than `lapack-aocl` |  | 95.1214 ± 0.305853 (W 1.52778) | 158.11 ± 0.0418848 (W 0.526826) | 🔵 colmat 1.66× faster than `lapack-aocl` |  | 131.173 ± 0.262985 (W 0.308154) | 158.909 ± 0.201895 (W 1.45168) | 🔵 colmat 1.21× faster than `lapack-aocl` |  | 209.677 ± 2.59902 (W 0.906301) | 171.054 ± 0.781038 (W 8.18818) | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 180.147 ± 0.0317031 (W 1.4458) | - | - | `*` one row has no measurement here | 73.4885 ± 0.395657 (W 0.305968) | - | - | `*` one row has no measurement here | 95.8763 ± 0.755984 (W 1.56798) | - | - | `*` one row has no measurement here | 138.32 ± 0.155471 (W 6.50183) | - | - | `*` one row has no measurement here | 201 ± 4.34787 (W 4.32497) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n2048/b1` | 7192.17 ± 20.7255 (W 4.52718) | 10549.4 ± 254.433 (W 7.23117) | 🔵 colmat 1.47× faster than `lapack-aocl` |  | 724.378 ± 14.2648 (W 28.6694) | 3167.43 ± 750.693 (W 7.02124) | 🔵 colmat 4.37× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 924.718 ± 172.602 (W 94.492) | 3553.42 ± 312.925 (W 147.015) | 🔵 colmat 3.84× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 1148.14 ± 108.037 (W 95.2409) | 8312.76 ± 125.412 (W 2645.71) | 🔵 colmat 7.24× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 1538.02 ± 174.447 (W 264.157) | 8764.73 ± 72.5198 (W 2279.17) | 🔵 colmat 5.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 6159.17 ± 359.86 (W 606.092) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 730.831 ± 11.5312 (W 26.5798) | - | - | `*` one row has no measurement here | 879.499 ± 79.5633 (W 102.319) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1213.42 ± 35.4905 (W 76.9324) | - | - | `*` one row has no measurement here | 2650.49 ± 213.064 (W 736.972) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

### svd_thin, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/2048x128/b1` | 8.95222 ± 0.00463296 (W 0.0133717) | 18.2354 ± 0.121096 (W 0.0444919) | 🔵 colmat 2.04× faster than `lapack-aocl` |  | 6.03557 ± 0.029678 (W 0.0483969) | 17.178 ± 0.014519 (W 0.0586087) | 🔵 colmat 2.85× faster than `lapack-aocl` |  | 6.63049 ± 0.011849 (W 0.0346827) | 18.4335 ± 0.115527 (W 0.131217) | 🔵 colmat 2.78× faster than `lapack-aocl` |  | 7.41531 ± 0.128727 (W 0.024672) | 21.965 ± 0.605755 (W 0.306958) | 🔵 colmat 2.96× faster than `lapack-aocl` |  | 11.3584 ± 0.0638638 (W 0.0238477) | 24.0316 ± 0.462913 (W 0.29734) | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.86461 ± 0.0689323 (W 0.0384722) | - | - | `*` one row has no measurement here | 6.3931 ± 0.0216056 (W 0.089021) | - | - | `*` one row has no measurement here | 6.82134 ± 0.00270256 (W 0.0401888) | - | - | `*` one row has no measurement here | 7.75516 ± 0.0408453 (W 0.0295664) | - | - | `*` one row has no measurement here | 11.9428 ± 0.0385013 (W 0.132858) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/128x2048/b1` | 9.32654 ± 0.0720881 (W 0.0906919) | 23.1994 ± 0.0280601 (W 0.0943327) | 🔵 colmat 2.49× faster than `lapack-aocl` |  | 6.12883 ± 0.0103464 (W 0.104744) | 23.3477 ± 0.133731 (W 0.12098) | 🔵 colmat 3.81× faster than `lapack-aocl` |  | 6.38776 ± 0.0269881 (W 0.0476597) | 24.404 ± 0.255886 (W 0.230717) | 🔵 colmat 3.82× faster than `lapack-aocl` |  | 7.41813 ± 0.0626086 (W 0.0220948) | 25.4802 ± 0.240833 (W 0.190671) | 🔵 colmat 3.43× faster than `lapack-aocl` |  | 11.5814 ± 0.235869 (W 0.11608) | 24.7421 ± 0.0198096 (W 0.107633) | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.31413 ± 0.000895904 (W 0.086657) | - | - | `*` one row has no measurement here | 6.48453 ± 0.276813 (W 0.0614231) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 6.60168 ± 0.0191895 (W 0.0231208) | - | - | `*` one row has no measurement here | 7.69312 ± 0.0333365 (W 0.0254659) | - | - | `*` one row has no measurement here | 12.032 ± 0.121058 (W 0.110821) | - | - | `*` one row has no measurement here |

### svd_thin, linalg-ohtaka-boundary

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1023/b1` | 440.422 ± 0.364352 (W 0.514564) | 439.886 ± 0.465332 (W 0.937865) | · |  | 142.771 ± 0.480599 (W 0.725821) | 254.653 ± 1.18709 (W 9.45955) | 🔵 colmat 1.78× faster than `lapack-aocl` |  | 164.927 ± 4.21778 (W 4.14303) | 262.644 ± 0.312794 (W 4.50527) | 🔵 colmat 1.59× faster than `lapack-aocl` |  | 203.518 ± 1.13895 (W 3.92575) | 292.549 ± 14.7981 (W 41.7583) | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5% | 300.074 ± 3.40652 (W 2.78547) | 912.267 ± 38.9193 (W 216.065) | 🔵 colmat 3.04× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 454.602 ± 0.019811 (W 1.59925) | - | - | `*` one row has no measurement here | 154.899 ± 0.659738 (W 1.06236) | - | - | `*` one row has no measurement here | 171.907 ± 4.31283 (W 3.37476) | - | - | `*` one row has no measurement here | 218.093 ± 1.57757 (W 2.49847) | - | - | `*` one row has no measurement here | 312.514 ± 0.510677 (W 9.67336) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 437.787 ± 0.31935 (W 0.652656) | 447.706 ± 0.698136 (W 1.22632) | · |  | 144.178 ± 0.754794 (W 1.01288) | 261.856 ± 0.939166 (W 3.60961) | 🔵 colmat 1.82× faster than `lapack-aocl` |  | 161.022 ± 0.352561 (W 6.07318) | 270.039 ± 0.945202 (W 1.62801) | 🔵 colmat 1.68× faster than `lapack-aocl` |  | 208.766 ± 2.85494 (W 6.02035) | 485.599 ± 131.187 (W 77.282) | 🔵 colmat 2.33× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 309.232 ± 1.22782 (W 2.6892) | 1079.94 ± 91.5882 (W 153.944) | 🔵 colmat 3.49× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 451.727 ± 0.432609 (W 0.695949) | - | - | `*` one row has no measurement here | 156.878 ± 0.9814 (W 1.71571) | - | - | `*` one row has no measurement here | 171.925 ± 1.5634 (W 1.41166) | - | - | `*` one row has no measurement here | 219.777 ± 2.3738 (W 2.9499) | - | - | `*` one row has no measurement here | 325.61 ± 4.38719 (W 5.74751) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-ohtaka

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 952.651 ± 13.363 (W 1.19633) | 872.725 ± 0.104315 (W 1.43991) | 🔴 colmat 1.09× slower than `lapack-aocl` |  | 104.455 ± 4.19593 (W 1.71263) | 342.642 ± 5.96708 (W 1.19877) | 🔵 colmat 3.28× faster than `lapack-aocl` | `!` between-start range over 5% | 73.5657 ± 7.20056 (W 0.868956) | 310.544 ± 12.9425 (W 6.55836) | 🔵 colmat 4.22× faster than `lapack-aocl` | `!` between-start range over 5% | 68.3729 ± 9.52225 (W 0.487567) | 314.798 ± 21.6605 (W 42.4998) | 🔵 colmat 4.60× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 94.2934 ± 4.19161 (W 11.7498) | 340.793 ± 2.47296 (W 7.99123) | 🔵 colmat 3.61× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 937.969 ± 28.6361 (W 1.94774) | 1764.27 ± 2.21548 (W 1.95273) | 🔵 colmat 1.88× faster than `lapack-aocl` |  | 104.211 ± 4.94338 (W 1.49246) | 435.587 ± 11.1772 (W 14.1926) | 🔵 colmat 4.18× faster than `lapack-aocl` | `!` between-start range over 5% | 66.4305 ± 6.49719 (W 0.709574) | 1702.61 ± 54.4798 (W 435.668) | 🔵 colmat 25.63× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 71.8641 ± 10.172 (W 3.0344) | 855.393 ± 151.389 (W 549.672) | 🔵 colmat 11.90× faster than `lapack-aocl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; `p` position effect over 5% | 116.15 ± 2.30965 (W 3.49874) | 903.021 ± 53.7767 (W 255.149) | 🔵 colmat 7.77× faster than `lapack-aocl` | `!` between-start range over 5% |

### householder_apply, linalg-ohtaka-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process), `16T` (CPU 0-15, allocated, verified in the measured process), `32T` (CPU 0-31, allocated, verified in the measured process), `64T` (CPU 0-63, allocated, verified in the measured process), `128T` (CPU 0-127, allocated, verified in the measured process)

| case | colmat 1T | lapack-aocl 1T | vs `lapack-aocl` 1T | notes 1T | colmat 16T | lapack-aocl 16T | vs `lapack-aocl` 16T | notes 16T | colmat 32T | lapack-aocl 32T | vs `lapack-aocl` 32T | notes 32T | colmat 64T | lapack-aocl 64T | vs `lapack-aocl` 64T | notes 64T | colmat 128T | lapack-aocl 128T | vs `lapack-aocl` 128T | notes 128T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.16476 ± 0.00206687 (W 0.00256174) | 5.93967 ± 0.00161927 (W 0.00730005) | 🔵 colmat 1.88× faster than `lapack-aocl` |  | 1.17813 ± 0.0763081 (W 0.0345978) | 1.76227 ± 0.0173404 (W 0.0444157) | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 0.925938 ± 0.10305 (W 0.0187696) | 3.89273 ± 0.0550553 (W 0.0993106) | 🔵 colmat 4.20× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 1.54869 ± 0.00850791 (W 0.00585538) | 8.07316 ± 0.319065 (W 0.17829) | 🔵 colmat 5.21× faster than `lapack-aocl` | `!` between-start range over 5% | 3.95344 ± 0.020125 (W 0.0197179) | 7.502 ± 0.0414195 (W 0.10921) | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.15958 ± 0.00399374 (W 0.00331055) | 5.12817 ± 0.0129655 (W 0.0105235) | 🔵 colmat 1.62× faster than `lapack-aocl` |  | 1.19362 ± 0.0584268 (W 0.0488492) | 4.25294 ± 0.27949 (W 0.0366912) | 🔵 colmat 3.56× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 0.938217 ± 0.0624213 (W 0.0172001) | 7.66564 ± 0.0209099 (W 0.074884) | 🔵 colmat 8.17× faster than `lapack-aocl` | `!` between-start range over 5% | 1.61515 ± 0.103461 (W 0.00683145) | 7.68063 ± 0.630951 (W 0.0684491) | 🔵 colmat 4.76× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% | 3.95146 ± 0.038439 (W 0.0119094) | 8.69396 ± 0.156655 (W 0.0664265) | 🔵 colmat 2.20× faster than `lapack-aocl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `419e1227b442cc97502061308508ad6b0f779a94`
- toolkit commit: `0a2ff1bfa6c121a165011a4425c51142bab74e3b`
- measured binary SHA-256: `4569fbf2ee62ac33f4c65ae948bdfd60574f29e3f398a3ad460aeffdd4dd3716`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor aocl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-small-aocl-full2 --reps 5 --aa 2 --prime-ms 250 --threads 1,16,32,64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261209T190121Z-pin81560-small-aocl-full2/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-small.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.1.0; kernel dispatched to `blis=zen2, flame=avx2`; openmp threading; config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u01n1`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 32T: **allocated**, process allowed `0-31` (32 CPUs, per NUMA node 16/16/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
</details>
