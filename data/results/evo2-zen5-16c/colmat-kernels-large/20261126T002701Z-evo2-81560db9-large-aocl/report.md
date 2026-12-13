# `colmat-kernels-large` on `evo2-zen5-16c`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `32` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c`, host `EVO-X2`
- timestamp: `2026-11-26T02:45:51.600890Z`
- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `evo2-zen5-16c` profile: one per family, drawn from the runs its current pages hold.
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.14%, worst 5358.44% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 103 of 1160 engine cells exceed 5% and carry `!`; median within-process relative SD 0.26%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.34094 ± 0.0116833 (W 0.0171902) | - | - | `*` one row has no measurement here | 2.84618 ± 0.00766559 (W 0.0148027) | - | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 9.50238 ± 0.0362581 (W 0.0278099) | - | - | `*` one row has no measurement here | 8.3779 ± 0.0621994 (W 0.0251444) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 13.6567 ± 0.132007 (W 0.118532) | - | - | `*` one row has no measurement here | 8.23157 ± 0.0651317 (W 0.0703174) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 26.6241 ± 0.36678 (W 0.0632538) | - | - | `*` one row has no measurement here | 22.6125 ± 0.229139 (W 0.134826) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.247055 ± 0.00154896 (W 0.00227186) | - | - | `*` one row has no measurement here | 0.252292 ± 0.000508408 (W 0.00198221) | - | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.441433 ± 0.00255599 (W 0.00300598) | - | - | `*` one row has no measurement here | 0.425008 ± 0.0024347 (W 0.00231495) | - | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.233893 ± 0.00134863 (W 0.00176721) | - | - | `*` one row has no measurement here | 0.201717 ± 0.000706547 (W 0.00158434) | - | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.470241 ± 0.00210309 (W 0.0017723) | - | - | `*` one row has no measurement here | 0.460711 ± 0.00334087 (W 0.00257785) | - | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.897068 ± 0.00337686 (W 0.00230682) | - | - | `*` one row has no measurement here | 0.66878 ± 0.00229912 (W 0.0039305) | - | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.98381 ± 0.00756169 (W 0.00388209) | - | - | `*` one row has no measurement here | 1.83559 ± 0.0105761 (W 0.0039103) | - | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.969028 ± 0.00477008 (W 0.00303817) | - | - | `*` one row has no measurement here | 0.716422 ± 0.0272477 (W 0.00374371) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.98338 ± 0.00767976 (W 0.00473583) | - | - | `*` one row has no measurement here | 1.80793 ± 0.0111898 (W 0.00422965) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 20.5131 ± 0.967176 (W 0.109562) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 11.4761 ± 0.0764465 (W 0.0204222) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 25.393 ± 0.208573 (W 0.101476) | - | - | `*` one row has no measurement here | 16.7082 ± 0.104712 (W 0.0574691) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 65.5854 ± 0.448551 (W 0.209412) | - | - | `*` one row has no measurement here | 35.2277 ± 0.305815 (W 0.0407659) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 79.0999 ± 0.967164 (W 0.274651) | - | - | `*` one row has no measurement here | 50.6717 ± 0.394414 (W 0.210429) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.71324 ± 0.00250987 (W 0.00193999) | - | - | `*` one row has no measurement here | 0.607623 ± 0.00218887 (W 0.00309773) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.886016 ± 0.00716661 (W 0.00332801) | - | - | `*` one row has no measurement here | 0.844007 ± 0.00530416 (W 0.00335718) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.731479 ± 0.00545495 (W 0.00225918) | - | - | `*` one row has no measurement here | 0.624518 ± 0.00427505 (W 0.00252311) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.938908 ± 0.00501676 (W 0.00238467) | - | - | `*` one row has no measurement here | 0.877847 ± 0.00507057 (W 0.00485101) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.36938 ± 0.021176 (W 0.0130934) | - | - | `*` one row has no measurement here | 2.36128 ± 0.018078 (W 0.00841685) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.21689 ± 0.0133431 (W 0.0108496) | - | - | `*` one row has no measurement here | 3.3976 ± 0.0214447 (W 0.0072417) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.51504 ± 0.0174478 (W 0.00617496) | - | - | `*` one row has no measurement here | 2.42702 ± 0.0152632 (W 0.00753656) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.2699 ± 0.0181635 (W 0.00938948) | - | - | `*` one row has no measurement here | 3.40229 ± 0.0143421 (W 0.00997304) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.48084 ± 0.0403511 (W 0.00548783) | - | - | `*` one row has no measurement here | 1.68581 ± 0.0243931 (W 0.00376916) | - | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.54036 ± 0.072339 (W 0.00870579) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.94198 ± 0.0282891 (W 0.00542642) | - | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.45801 ± 0.0111897 (W 0.013325) | - | - | `*` one row has no measurement here | 4.0355 ± 0.00779059 (W 0.00651778) | - | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.59645 ± 0.13211 (W 0.028399) | - | - | `*` one row has no measurement here | 5.55446 ± 0.179274 (W 0.0154693) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.094107 ± 0.000418625 (W 0.000462802) | - | - | `*` one row has no measurement here | 0.090548 ± 0.000792208 (W 0.000558238) | - | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.110075 ± 0.00147888 (W 0.000345743) | - | - | `*` one row has no measurement here | 0.108207 ± 0.00162206 (W 0.00041009) | - | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.0865225 ± 0.00148974 (W 0.000494184) | - | - | `*` one row has no measurement here | 0.083688 ± 0.000574125 (W 0.000364534) | - | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.107451 ± 0.00132584 (W 0.000857833) | - | - | `*` one row has no measurement here | 0.101254 ± 0.00273224 (W 0.000700344) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.346671 ± 0.0023813 (W 0.00221453) | - | - | `*` one row has no measurement here | 0.277654 ± 0.00164722 (W 0.00193573) | - | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.454122 ± 0.00334644 (W 0.00148674) | - | - | `*` one row has no measurement here | 0.395934 ± 0.0133738 (W 0.00242125) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.338191 ± 0.00222898 (W 0.00170963) | - | - | `*` one row has no measurement here | 0.26999 ± 0.00313016 (W 0.00167595) | - | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.52168 ± 0.00619291 (W 0.0022282) | - | - | `*` one row has no measurement here | 0.473376 ± 0.00889454 (W 0.00253653) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.0595195 ± 0.0017151 (W 0.00084878) | 0.065878 ± 0.000407944 (W 0.000281861) | 🔵 colmat 1.11× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% | 0.052752 ± 0.00173757 (W 0.000603769) | 0.0647355 ± 0.00708659 (W 0.000915403) | · | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.123537 ± 0.00551096 (W 0.000866892) | 0.142507 ± 0.0126696 (W 0.00279139) | · | `!` between-start range over 5%; `p` position effect over 5% | 0.0985195 ± 0.00807218 (W 0.000563214) | 0.171815 ± 0.0140438 (W 0.00927608) | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.0086895 ± 9.71302e-05 (W 8.18975e-05) | 0.005375 ± 1.64641e-05 (W 3.37543e-05) | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.008285 ± 0.000135904 (W 7.42659e-05) | 0.005355 ± 2.68328e-05 (W 2.79234e-05) | 🔴 colmat 1.55× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00848 ± 6.20666e-05 (W 8.62075e-05) | 0.0053345 ± 1.72095e-05 (W 2.84929e-05) | 🔴 colmat 1.59× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0087095 ± 8.6765e-05 (W 8.00148e-05) | 0.005315 ± 8.16497e-06 (W 2.36025e-05) | 🔴 colmat 1.64× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.022199 ± 0.0011005 (W 0.000222468) | 0.019639 ± 0.00132182 (W 0.000248123) | · | `!` between-start range over 5% | 0.0204695 ± 0.00117732 (W 0.000182775) | 0.018789 ± 0.00137354 (W 0.00020073) | · | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.0213 ± 0.000272219 (W 0.000157275) | 0.019269 ± 0.000421251 (W 0.000237951) | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5% | 0.019159 ± 0.000184731 (W 0.000100687) | 0.01901 ± 0.000661352 (W 0.0002043) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.25482 ± 0.0155856 (W 0.0111027) | - | - | `*` one row has no measurement here | 2.84034 ± 0.0430583 (W 0.0130332) | - | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.58179 ± 0.0613549 (W 0.0250018) | - | - | `*` one row has no measurement here | 4.4777 ± 0.0134319 (W 0.0190372) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 13.3902 ± 0.0447059 (W 0.0655357) | - | - | `*` one row has no measurement here | 8.56154 ± 0.0608603 (W 0.037842) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.8096 ± 0.122742 (W 0.0783081) | - | - | `*` one row has no measurement here | 12.9444 ± 0.0533205 (W 0.0577809) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.192944 ± 0.00144302 (W 0.00128746) | - | - | `*` one row has no measurement here | 0.198444 ± 0.000991345 (W 0.00146166) | - | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.274357 ± 0.000893281 (W 0.00191937) | - | - | `*` one row has no measurement here | 0.261447 ± 0.00199885 (W 0.00163751) | - | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.233048 ± 0.0013247 (W 0.00161861) | - | - | `*` one row has no measurement here | 0.200257 ± 0.000901133 (W 0.00163523) | - | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.472097 ± 0.00373161 (W 0.00309498) | - | - | `*` one row has no measurement here | 0.466377 ± 0.00441749 (W 0.00364258) | - | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.873886 ± 0.00185051 (W 0.00178221) | - | - | `*` one row has no measurement here | 0.656257 ± 0.00527051 (W 0.00191878) | - | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.96402 ± 0.00523987 (W 0.00463818) | - | - | `*` one row has no measurement here | 1.83353 ± 0.00570713 (W 0.00552026) | - | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.932119 ± 0.00474941 (W 0.00282861) | - | - | `*` one row has no measurement here | 0.705639 ± 0.00503963 (W 0.00369116) | - | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.95476 ± 0.003998 (W 0.00797556) | - | - | `*` one row has no measurement here | 1.81202 ± 0.0197794 (W 0.00553616) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.21109 ± 0.0451923 (W 0.0197751) | - | - | `*` one row has no measurement here | 4.6661 ± 0.0148332 (W 0.0101213) | - | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 24.6467 ± 0.381297 (W 0.0728114) | - | - | `*` one row has no measurement here | 13.7026 ± 0.0629169 (W 0.0384859) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.413366 ± 0.00145433 (W 0.00157678) | - | - | `*` one row has no measurement here | 0.388325 ± 0.000733137 (W 0.00193841) | - | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.435379 ± 0.0007319 (W 0.0016122) | - | - | `*` one row has no measurement here | 0.410765 ± 0.000562426 (W 0.00200814) | - | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.71374 ± 0.00614724 (W 0.00565179) | - | - | `*` one row has no measurement here | 1.16971 ± 0.00429813 (W 0.00275446) | - | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.66037 ± 0.00604898 (W 0.00248199) | - | - | `*` one row has no measurement here | 1.30835 ± 0.00486817 (W 0.00418455) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.663 ± 0.418614 (W 0.0291831) | - | - | `*` one row has no measurement here | 10.3665 ± 0.279873 (W 0.0268557) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 23.2725 ± 0.0966012 (W 0.0788048) | - | - | `*` one row has no measurement here | 16.5397 ± 0.0842928 (W 0.031909) | - | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 60.4381 ± 1.9454 (W 0.315961) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 35.4705 ± 0.698399 (W 0.0688455) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 67.6248 ± 0.474703 (W 0.14453) | - | - | `*` one row has no measurement here | 46.8182 ± 0.581782 (W 0.17201) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.602417 ± 0.00273124 (W 0.003145) | - | - | `*` one row has no measurement here | 0.5108 ± 0.000814647 (W 0.0028254) | - | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.9429 ± 0.00560411 (W 0.00547915) | - | - | `*` one row has no measurement here | 0.873001 ± 0.00449096 (W 0.00386478) | - | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.632037 ± 0.00250251 (W 0.00276027) | - | - | `*` one row has no measurement here | 0.540295 ± 0.00246894 (W 0.00270723) | - | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.991708 ± 0.00468363 (W 0.00304625) | - | - | `*` one row has no measurement here | 0.924284 ± 0.00416667 (W 0.00320183) | - | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.88135 ± 0.00797539 (W 0.00767923) | - | - | `*` one row has no measurement here | 1.82118 ± 0.00538035 (W 0.00438474) | - | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 4.33935 ± 0.0397256 (W 0.00961701) | - | - | `*` one row has no measurement here | 3.38892 ± 0.00548147 (W 0.00799452) | - | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.79741 ± 0.0201926 (W 0.00443985) | - | - | `*` one row has no measurement here | 1.96073 ± 0.0635787 (W 0.00583193) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1 [api-inclusive]` | 4.25831 ± 0.0162757 (W 0.0163419) | - | - | `*` one row has no measurement here | 3.51917 ± 0.0123868 (W 0.00860066) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 70.7099 ± 1.51984 (W 0.638301) | - | - | `*` one row has no measurement here | 55.2516 ± 1.72939 (W 0.615069) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 70.4825 ± 1.00771 (W 0.154299) | - | - | `*` one row has no measurement here | 57.1611 ± 2.21944 (W 0.214848) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 199.256 ± 0.455385 (W 0.133341) | - | - | `*` one row has no measurement here | 143.434 ± 0.221376 (W 0.18386) | - | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 204.688 ± 0.393791 (W 0.262204) | - | - | `*` one row has no measurement here | 148.406 ± 0.249883 (W 0.267507) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.61975 ± 0.00589177 (W 0.00389024) | - | - | `*` one row has no measurement here | 2.55533 ± 0.00876133 (W 0.006017) | - | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.61252 ± 0.00464019 (W 0.00398501) | - | - | `*` one row has no measurement here | 2.55657 ± 0.00450495 (W 0.00538843) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.67302 ± 0.00589435 (W 0.0045453) | - | - | `*` one row has no measurement here | 2.58718 ± 0.0158072 (W 0.00364827) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.66563 ± 0.00617031 (W 0.00604347) | - | - | `*` one row has no measurement here | 2.58366 ± 0.00467637 (W 0.00399613) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.3007 ± 0.0230397 (W 0.012821) | - | - | `*` one row has no measurement here | 9.9639 ± 0.0116262 (W 0.013215) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 11.3421 ± 0.0371918 (W 0.0120307) | - | - | `*` one row has no measurement here | 9.95282 ± 0.0166798 (W 0.00809859) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.3361 ± 0.0210074 (W 0.0112469) | - | - | `*` one row has no measurement here | 10.0187 ± 0.0224068 (W 0.00652058) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 11.3533 ± 0.0359339 (W 0.0100885) | - | - | `*` one row has no measurement here | 10.0444 ± 0.0331136 (W 0.0101264) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 116.247 ± 1.44444 (W 0.131089) | - | - | `*` one row has no measurement here | 88.5375 ± 0.13386 (W 0.125494) | - | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 131.259 ± 1.22729 (W 0.226283) | - | - | `*` one row has no measurement here | 103.201 ± 0.961199 (W 0.339223) | - | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 327.353 ± 0.686506 (W 0.277834) | - | - | `*` one row has no measurement here | 231.757 ± 1.89345 (W 0.181973) | - | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 359.262 ± 1.74951 (W 0.571523) | - | - | `*` one row has no measurement here | 261.698 ± 2.07484 (W 0.649921) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.88009 ± 0.00971368 (W 0.00778638) | - | - | `*` one row has no measurement here | 4.54303 ± 0.0105081 (W 0.00531528) | - | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.87401 ± 0.00893965 (W 0.0058368) | - | - | `*` one row has no measurement here | 4.54384 ± 0.0137528 (W 0.00513449) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.97129 ± 0.00468318 (W 0.00886849) | - | - | `*` one row has no measurement here | 4.60948 ± 0.00735815 (W 0.00655402) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.9851 ± 0.0085972 (W 0.00685028) | - | - | `*` one row has no measurement here | 4.61239 ± 0.00974194 (W 0.00888846) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.7227 ± 0.0460597 (W 0.0307147) | - | - | `*` one row has no measurement here | 17.6182 ± 0.0231329 (W 0.0214039) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 20.7815 ± 0.0394546 (W 0.0276976) | - | - | `*` one row has no measurement here | 17.7214 ± 0.0260656 (W 0.0209648) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.928 ± 0.0475369 (W 0.0158903) | - | - | `*` one row has no measurement here | 17.7805 ± 0.0203667 (W 0.0163216) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 21.0546 ± 0.0610047 (W 0.024502) | - | - | `*` one row has no measurement here | 17.8525 ± 0.0221916 (W 0.00968992) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 45.9815 ± 0.18148 (W 0.0441303) | - | - | `*` one row has no measurement here | 28.813 ± 0.0331223 (W 0.0317719) | - | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 50.6412 ± 0.227454 (W 0.235937) | - | - | `*` one row has no measurement here | 33.7624 ± 0.209505 (W 0.192966) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 128.409 ± 0.478099 (W 0.109257) | - | - | `*` one row has no measurement here | 76.763 ± 0.196647 (W 0.117998) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 139.728 ± 0.446397 (W 0.201127) | - | - | `*` one row has no measurement here | 86.9367 ± 0.296172 (W 0.296957) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.21783 ± 0.00984603 (W 0.00300601) | - | - | `*` one row has no measurement here | 1.63064 ± 0.00696862 (W 0.00290111) | - | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.21784 ± 0.00742512 (W 0.00389873) | - | - | `*` one row has no measurement here | 1.63817 ± 0.00278672 (W 0.00260044) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.23149 ± 0.00612277 (W 0.00386093) | - | - | `*` one row has no measurement here | 1.63953 ± 0.00530925 (W 0.00388071) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.23818 ± 0.00520213 (W 0.00408018) | - | - | `*` one row has no measurement here | 1.65446 ± 0.00569751 (W 0.00306499) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 9.3628 ± 0.0286087 (W 0.00888486) | - | - | `*` one row has no measurement here | 6.34776 ± 0.0241606 (W 0.0107367) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 9.48316 ± 0.0237507 (W 0.0128247) | - | - | `*` one row has no measurement here | 6.39638 ± 0.010502 (W 0.0115614) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 9.5529 ± 0.029386 (W 0.0145186) | - | - | `*` one row has no measurement here | 6.57705 ± 0.0282684 (W 0.00736629) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 9.53529 ± 0.0160322 (W 0.0108667) | - | - | `*` one row has no measurement here | 6.58464 ± 0.0198005 (W 0.00727898) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.75124 ± 0.00712869 (W 0.00617261) | 9.3837 ± 0.649534 (W 0.0157729) | 🔵 colmat 2.50× faster than `lapack-aocl` | `!` between-start range over 5% | 2.61162 ± 0.00587285 (W 0.0087239) | 5.15325 ± 0.0171361 (W 0.0107004) | 🔵 colmat 1.97× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.6679 ± 0.0128367 (W 0.0163528) | - | - | `*` one row has no measurement here | 6.53244 ± 0.0199695 (W 0.0139915) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.4685 ± 0.0534834 (W 0.0215486) | 21.8322 ± 0.0439871 (W 0.02763) | 🔵 colmat 2.09× faster than `lapack-aocl` |  | 6.66315 ± 0.0274255 (W 0.015782) | 12.6486 ± 0.0784546 (W 0.0439831) | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 21.8042 ± 0.123531 (W 0.104311) | - | - | `*` one row has no measurement here | 17.8701 ± 0.184378 (W 0.205419) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.165463 ± 0.000855325 (W 0.00150334) | 0.220228 ± 0.00074875 (W 0.00179405) | 🔵 colmat 1.33× faster than `lapack-aocl` |  | 0.150404 ± 0.00087285 (W 0.000970978) | 0.195089 ± 0.000743179 (W 0.00229838) | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.365615 ± 0.00141683 (W 0.00251198) | - | - | `*` one row has no measurement here | 0.349456 ± 0.00129008 (W 0.00217363) | - | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.172695 ± 0.000821134 (W 0.00144715) | 0.224853 ± 0.00241698 (W 0.00163301) | 🔵 colmat 1.30× faster than `lapack-aocl` |  | 0.158259 ± 0.000498608 (W 0.00156759) | 0.213253 ± 0.010016 (W 0.00307395) | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.38325 ± 0.00258267 (W 0.00336136) | - | - | `*` one row has no measurement here | 0.374281 ± 0.00316551 (W 0.00265902) | - | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.722039 ± 0.00220786 (W 0.00211131) | 0.885061 ± 0.00649322 (W 0.00234015) | 🔵 colmat 1.23× faster than `lapack-aocl` |  | 0.560995 ± 0.00158102 (W 0.00205388) | 0.804999 ± 0.00996028 (W 0.00333604) | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.65053 ± 0.0107267 (W 0.00284565) | - | - | `*` one row has no measurement here | 1.49759 ± 0.00615271 (W 0.00449313) | - | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.77749 ± 0.0030926 (W 0.00262613) | 0.971409 ± 0.00736272 (W 0.00260378) | 🔵 colmat 1.25× faster than `lapack-aocl` |  | 0.596471 ± 0.00226124 (W 0.0028406) | 0.752603 ± 1.40428 (W 0.00340055) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.6427 ± 0.0103278 (W 0.004846) | - | - | `*` one row has no measurement here | 1.47006 ± 0.00988713 (W 0.00371356) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 22.3255 ± 0.250635 (W 0.0305678) | 2475.36 ± 11.7094 (W 3.55885) | 🔵 colmat 110.88× faster than `lapack-aocl` |  | 12.2146 ± 0.0518819 (W 0.0384424) | 2485.98 ± 38.0996 (W 3.56612) | 🔵 colmat 203.52× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 23.3722 ± 0.144423 (W 0.0371655) | - | - | `*` one row has no measurement here | 14.7858 ± 0.1444 (W 0.0323445) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 72.6294 ± 0.183181 (W 0.0804979) | 8759.52 ± 20.4507 (W 13.0434) | 🔵 colmat 120.61× faster than `lapack-aocl` |  | 38.282 ± 0.0917242 (W 0.0363643) | 8765.74 ± 19.8613 (W 7.08612) | 🔵 colmat 228.98× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 72.9295 ± 0.278101 (W 0.274526) | - | - | `*` one row has no measurement here | 44.9033 ± 0.420959 (W 0.204381) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.654798 ± 0.00224848 (W 0.00242822) | 9.01415 ± 0.00788718 (W 0.00388263) | 🔵 colmat 13.77× faster than `lapack-aocl` |  | 0.579703 ± 0.00441347 (W 0.00344345) | 9.01937 ± 0.0360001 (W 0.00540652) | 🔵 colmat 15.56× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.816606 ± 0.00540258 (W 0.00407727) | - | - | `*` one row has no measurement here | 0.77209 ± 0.00510431 (W 0.00322392) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.66374 ± 0.00231445 (W 0.00247623) | 9.23086 ± 0.0163214 (W 0.0305714) | 🔵 colmat 13.91× faster than `lapack-aocl` |  | 0.584779 ± 0.00195614 (W 0.00353711) | 9.22655 ± 0.00574362 (W 0.00548808) | 🔵 colmat 15.78× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.852823 ± 0.00641636 (W 0.00413138) | - | - | `*` one row has no measurement here | 0.789678 ± 0.00575842 (W 0.00387843) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.23592 ± 0.0303833 (W 0.00727317) | 78.3247 ± 2.14747 (W 0.0504974) | 🔵 colmat 24.20× faster than `lapack-aocl` | `!` between-start range over 5% | 2.27415 ± 0.0173287 (W 0.00478265) | 77.8147 ± 0.597649 (W 0.028128) | 🔵 colmat 34.22× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.87525 ± 0.0170238 (W 0.00732058) | - | - | `*` one row has no measurement here | 3.06141 ± 0.0138139 (W 0.00709361) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.31363 ± 0.0127431 (W 0.00945157) | 73.0803 ± 0.0757481 (W 0.038287) | 🔵 colmat 22.05× faster than `lapack-aocl` |  | 2.30582 ± 0.00504865 (W 0.00692445) | 73.0936 ± 0.0520427 (W 0.0416739) | 🔵 colmat 31.70× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.92441 ± 0.0116611 (W 0.00687515) | - | - | `*` one row has no measurement here | 3.06086 ± 0.00927531 (W 0.00732906) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.78738 ± 0.00805972 (W 0.00307488) | 1.62898 ± 0.00219053 (W 0.0054093) | 🔴 colmat 1.10× slower than `lapack-aocl` |  | 1.22653 ± 0.0108089 (W 0.00394112) | 1.08188 ± 0.0039775 (W 0.00650096) | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 2.13133 ± 0.0278458 (W 0.00485747) | - | - | `*` one row has no measurement here | 1.5339 ± 0.00869228 (W 0.00518448) | - | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.31072 ± 0.00863629 (W 0.00770696) | 4.8915 ± 0.00857632 (W 0.0233279) | 🔴 colmat 1.09× slower than `lapack-aocl` |  | 3.23907 ± 0.00976395 (W 0.00721992) | 2.77102 ± 0.00670333 (W 0.0147047) | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.43994 ± 0.0175665 (W 0.0170091) | - | - | `*` one row has no measurement here | 4.39132 ± 0.077514 (W 0.0120356) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.0879575 ± 0.000438747 (W 0.000478413) | 0.088792 ± 0.000356459 (W 0.00140022) | · |  | 0.082962 ± 0.000741278 (W 0.000449147) | 0.088106 ± 0.000258724 (W 0.00083326) | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.112757 ± 0.00058448 (W 0.00057049) | - | - | `*` one row has no measurement here | 0.110811 ± 0.000725097 (W 0.00101346) | - | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.0846275 ± 0.00109772 (W 0.000699113) | 0.100067 ± 0.00249704 (W 0.00231924) | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5% | 0.080554 ± 0.000707059 (W 0.000652927) | 0.109044 ± 2.3844 (W 0.00372185) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.108439 ± 0.000517889 (W 0.000467041) | - | - | `*` one row has no measurement here | 0.103969 ± 0.00105963 (W 0.000690477) | - | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.342861 ± 0.00108405 (W 0.00194791) | 0.371132 ± 0.00113579 (W 0.00228486) | 🔵 colmat 1.08× faster than `lapack-aocl` |  | 0.279805 ± 0.00237353 (W 0.00210058) | 0.35617 ± 0.00196562 (W 0.00277078) | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.454831 ± 0.000942217 (W 0.00190159) | - | - | `*` one row has no measurement here | 0.394645 ± 0.00531648 (W 0.00177514) | - | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.343351 ± 0.00235402 (W 0.0030816) | 0.39021 ± 0.00346444 (W 0.00453971) | 🔵 colmat 1.14× faster than `lapack-aocl` |  | 0.279517 ± 0.00429371 (W 0.0011956) | 0.373146 ± 0.00511799 (W 0.00466882) | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.419254 ± 0.00541051 (W 0.00169237) | - | - | `*` one row has no measurement here | 0.370891 ± 0.00273289 (W 0.00220568) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.0725325 ± 0.000647768 (W 0.000661861) | 0.112339 ± 0.00283253 (W 0.00101123) | 🔵 colmat 1.55× faster than `lapack-aocl` | `!` between-start range over 5% | 0.063948 ± 0.000809358 (W 0.00056768) | 0.082827 ± 0.00291291 (W 0.000797122) | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.129287 ± 0.00158572 (W 0.00149048) | 0.21438 ± 0.00383215 (W 0.00192835) | 🔵 colmat 1.66× faster than `lapack-aocl` | `!` between-start range over 5% | 0.107516 ± 0.0031581 (W 0.000280202) | 0.156779 ± 0.00225808 (W 0.00227058) | 🔵 colmat 1.46× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01007 ± 9.54367e-05 (W 0.000165037) | 0.004535 ± 2.09165e-05 (W 2.79668e-05) | 🔴 colmat 2.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.00954 ± 0.000117854 (W 0.000102314) | 0.004315 ± 2.52982e-05 (W 2.85213e-05) | 🔴 colmat 2.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.009765 ± 0.000162111 (W 0.000195136) | 0.00444 ± 1.04003e-05 (W 1.76491e-05) | 🔴 colmat 2.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0103545 ± 0.000104873 (W 0.000121591) | 0.00432 ± 1.73253e-05 (W 2.11383e-05) | 🔴 colmat 2.40× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.02875 ± 0.000801526 (W 0.000433854) | 0.019669 ± 0.000262991 (W 0.000226759) | 🔴 colmat 1.46× slower than `lapack-aocl` | `!` between-start range over 5% | 0.0259645 ± 0.000540083 (W 0.000268682) | 0.0183395 ± 0.000525011 (W 0.000228381) | 🔴 colmat 1.42× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.0264445 ± 0.000267025 (W 0.00029007) | 0.017749 ± 0.000342172 (W 0.000154464) | 🔴 colmat 1.49× slower than `lapack-aocl` | `!` between-start range over 5% | 0.0235195 ± 0.000197089 (W 0.000267864) | 0.017585 ± 0.000228582 (W 0.000171984) | 🔴 colmat 1.34× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.60112 ± 0.00897484 (W 0.0047462) | 4.21616 ± 0.685571 (W 0.0317479) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.47683 ± 0.0126902 (W 0.00839701) | 2.28728 ± 0.0142066 (W 0.00923716) | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 4.16793 ± 0.0213256 (W 0.0073645) | - | - | `*` one row has no measurement here | 3.08659 ± 0.0145592 (W 0.00880445) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 10.1871 ± 0.0119759 (W 0.0179744) | 11.4772 ± 0.737387 (W 0.0132222) | · | `!` between-start range over 5% | 6.48001 ± 0.00891381 (W 0.0174393) | 7.06147 ± 0.0241276 (W 0.0200014) | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.4898 ± 0.0236172 (W 0.0286062) | - | - | `*` one row has no measurement here | 8.79005 ± 0.0299729 (W 0.0217061) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.163757 ± 0.000483451 (W 0.00121912) | 0.184866 ± 0.00144029 (W 0.00137901) | 🔵 colmat 1.13× faster than `lapack-aocl` |  | 0.150726 ± 0.000574329 (W 0.00115227) | 0.176183 ± 0.00489796 (W 0.00262864) | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.206397 ± 0.000757161 (W 0.00164755) | - | - | `*` one row has no measurement here | 0.193488 ± 0.00074383 (W 0.00209729) | - | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.168798 ± 0.000696629 (W 0.00156534) | 0.193486 ± 0.00235336 (W 0.00144858) | 🔵 colmat 1.15× faster than `lapack-aocl` |  | 0.156099 ± 0.00128217 (W 0.00101732) | 0.17847 ± 0.000890292 (W 0.00287615) | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.387379 ± 0.00357268 (W 0.00300605) | - | - | `*` one row has no measurement here | 0.37946 ± 0.00171964 (W 0.00303428) | - | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.705356 ± 0.00333682 (W 0.00220364) | 0.669997 ± 0.00683335 (W 0.00267879) | 🔴 colmat 1.05× slower than `lapack-aocl` |  | 0.556434 ± 0.00239688 (W 0.00319749) | 0.632332 ± 0.0143733 (W 0.0037933) | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.6286 ± 0.00478965 (W 0.00431428) | - | - | `*` one row has no measurement here | 1.49117 ± 0.0113503 (W 0.00290276) | - | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.748541 ± 0.00396153 (W 0.00300495) | 0.763321 ± 0.0048244 (W 0.00383718) | · |  | 0.57685 ± 0.00278746 (W 0.00303443) | 0.64247 ± 7.95602 (W 3.09159) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.62309 ± 0.0127733 (W 0.0052856) | - | - | `*` one row has no measurement here | 1.46531 ± 0.00891817 (W 0.00370708) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 7.60333 ± 0.0505397 (W 0.00736311) | 14.2332 ± 0.0606766 (W 0.0177374) | 🔵 colmat 1.87× faster than `lapack-aocl` |  | 4.26139 ± 0.0110018 (W 0.00925326) | 7.89854 ± 0.033981 (W 0.0349216) | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 21.8812 ± 0.149563 (W 0.0301476) | 39.2252 ± 0.10031 (W 0.0299877) | 🔵 colmat 1.79× faster than `lapack-aocl` |  | 11.7828 ± 0.0670647 (W 0.0265434) | 20.1424 ± 0.0412556 (W 0.0317292) | 🔵 colmat 1.71× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.361871 ± 0.00219936 (W 0.00199837) | 0.644869 ± 0.00310349 (W 0.00452306) | 🔵 colmat 1.78× faster than `lapack-aocl` |  | 0.358571 ± 0.00213986 (W 0.00210967) | 0.502325 ± 0.00694901 (W 0.00677954) | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.371812 ± 0.000514707 (W 0.00193799) | 0.683475 ± 0.00378982 (W 0.00363866) | 🔵 colmat 1.84× faster than `lapack-aocl` |  | 0.368815 ± 0.000783715 (W 0.00222312) | 0.532685 ± 0.00280123 (W 0.0117747) | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.53779 ± 0.00340616 (W 0.00507703) | 2.79541 ± 0.0129992 (W 0.00933922) | 🔵 colmat 1.82× faster than `lapack-aocl` |  | 1.07289 ± 0.00703806 (W 0.0021066) | 1.84424 ± 0.00680017 (W 0.0221161) | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 1.46198 ± 0.00358722 (W 0.00341984) | 2.88304 ± 0.0101749 (W 0.0099414) | 🔵 colmat 1.97× faster than `lapack-aocl` |  | 1.18776 ± 0.000936597 (W 0.00260079) | 1.9098 ± 0.00887772 (W 0.0171155) | 🔵 colmat 1.61× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 15.6933 ± 0.123725 (W 0.0175763) | 51.6924 ± 0.221125 (W 0.0752586) | 🔵 colmat 3.29× faster than `lapack-aocl` |  | 8.74812 ± 0.0389461 (W 0.0422404) | 41.6621 ± 0.223136 (W 0.098016) | 🔵 colmat 4.76× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 21.0303 ± 0.131194 (W 0.0747039) | - | - | `*` one row has no measurement here | 14.5546 ± 0.0840301 (W 0.0244965) | - | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 47.3434 ± 0.111807 (W 0.0372809) | 132.074 ± 0.14344 (W 0.205718) | 🔵 colmat 2.79× faster than `lapack-aocl` |  | 25.3986 ± 0.112048 (W 0.0595017) | 99.6815 ± 0.107071 (W 0.324755) | 🔵 colmat 3.92× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 63.2201 ± 0.467677 (W 0.146627) | - | - | `*` one row has no measurement here | 42.2782 ± 0.633068 (W 0.0961611) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.547225 ± 0.00128439 (W 0.00259861) | 1.23646 ± 0.0071326 (W 0.00674499) | 🔵 colmat 2.26× faster than `lapack-aocl` |  | 0.476367 ± 0.00210481 (W 0.00283394) | 1.26065 ± 0.00834245 (W 0.0112938) | 🔵 colmat 2.65× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.863516 ± 0.0039239 (W 0.00351223) | - | - | `*` one row has no measurement here | 0.800034 ± 0.00464623 (W 0.0033979) | - | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.562593 ± 0.00190242 (W 0.00254071) | 1.30946 ± 0.00227144 (W 0.00891804) | 🔵 colmat 2.33× faster than `lapack-aocl` |  | 0.489702 ± 0.00180128 (W 0.00237048) | 1.33185 ± 0.02514 (W 0.0220476) | 🔵 colmat 2.72× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 0.906724 ± 0.00488419 (W 0.00461865) | - | - | `*` one row has no measurement here | 0.838271 ± 0.00584807 (W 0.00425583) | - | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.64054 ± 0.00891701 (W 0.00301789) | 5.12062 ± 0.0654248 (W 0.0142553) | 🔵 colmat 1.94× faster than `lapack-aocl` |  | 1.69121 ± 0.0035743 (W 0.00451916) | 4.09341 ± 0.0149922 (W 0.225819) | 🔵 colmat 2.42× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.96873 ± 0.0139874 (W 0.00493694) | - | - | `*` one row has no measurement here | 3.05549 ± 0.0165545 (W 0.00671726) | - | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.62129 ± 0.158956 (W 0.00454032) | 5.28201 ± 0.0133914 (W 0.0123379) | 🔵 colmat 2.02× faster than `lapack-aocl` | `!` between-start range over 5% | 1.83022 ± 0.0127993 (W 0.00521357) | 4.24903 ± 0.032184 (W 0.0380473) | 🔵 colmat 2.32× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.89304 ± 0.00756029 (W 0.00588272) | - | - | `*` one row has no measurement here | 3.15834 ± 0.0160066 (W 0.00797251) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 59.8625 ± 0.169848 (W 0.0684732) | 159.544 ± 1.06175 (W 0.407773) | 🔵 colmat 2.67× faster than `lapack-aocl` |  | 44.6051 ± 0.136022 (W 0.0586221) | 157.234 ± 6.24566 (W 1.11597) | 🔵 colmat 3.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 59.9502 ± 0.163399 (W 0.0543074) | - | - | `*` one row has no measurement here | 44.6181 ± 0.10127 (W 0.0279021) | - | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 177.301 ± 0.575325 (W 0.100722) | 354.367 ± 2.69795 (W 1.05788) | 🔵 colmat 2.00× faster than `lapack-aocl` |  | 120.937 ± 0.222948 (W 0.136476) | 341.873 ± 12.1049 (W 2.80794) | 🔵 colmat 2.83× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1536/b1 [api-inclusive]` | 182.729 ± 0.676564 (W 0.319289) | - | - | `*` one row has no measurement here | 126.32 ± 0.117338 (W 0.172124) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.60661 ± 0.0070009 (W 0.00574037) | 3.35364 ± 0.0608755 (W 0.00431938) | 🔵 colmat 1.29× faster than `lapack-aocl` |  | 2.54087 ± 0.00543943 (W 0.00290228) | 3.30555 ± 0.0260245 (W 0.00574124) | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.60488 ± 0.00454121 (W 0.00378942) | - | - | `*` one row has no measurement here | 2.54529 ± 0.00723499 (W 0.0050231) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.68611 ± 0.00652499 (W 0.00590511) | 3.44606 ± 0.0222909 (W 0.00582037) | 🔵 colmat 1.28× faster than `lapack-aocl` |  | 2.60265 ± 0.00974702 (W 0.00501717) | 3.45426 ± 0.0142769 (W 0.00594246) | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.67731 ± 0.00327791 (W 0.00401393) | - | - | `*` one row has no measurement here | 2.58894 ± 0.00727212 (W 0.00603697) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.2825 ± 0.0222046 (W 0.00877629) | 21.9799 ± 0.286293 (W 0.0166612) | 🔵 colmat 1.95× faster than `lapack-aocl` |  | 9.98875 ± 0.0293657 (W 0.00962983) | 21.2848 ± 0.138223 (W 0.0224968) | 🔵 colmat 2.13× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 11.2497 ± 0.0361297 (W 0.00747866) | - | - | `*` one row has no measurement here | 9.98462 ± 0.0268567 (W 0.0100106) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.3514 ± 0.0326738 (W 0.0135792) | 22.1909 ± 0.219557 (W 0.0245695) | 🔵 colmat 1.95× faster than `lapack-aocl` |  | 10.0026 ± 0.00688895 (W 0.00828866) | 21.8552 ± 0.127087 (W 0.0148871) | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 11.3118 ± 0.0312715 (W 0.0166965) | - | - | `*` one row has no measurement here | 9.99765 ± 0.0205019 (W 0.00834596) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 108.162 ± 0.121638 (W 0.159582) | 266.065 ± 3.61298 (W 2.43059) | 🔵 colmat 2.46× faster than `lapack-aocl` |  | 80.0797 ± 0.277791 (W 0.0672719) | 257.113 ± 12.5207 (W 2.6305) | 🔵 colmat 3.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 123.29 ± 0.255421 (W 0.283869) | - | - | `*` one row has no measurement here | 94.3761 ± 0.407642 (W 0.168078) | - | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 308.248 ± 0.586854 (W 0.188851) | 633.915 ± 3.20142 (W 3.87495) | 🔵 colmat 2.06× faster than `lapack-aocl` |  | 212.487 ± 0.169259 (W 0.266549) | 558.826 ± 6.51456 (W 2.27564) | 🔵 colmat 2.63× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 341.66 ± 0.570753 (W 0.529371) | - | - | `*` one row has no measurement here | 242.706 ± 0.790757 (W 0.234698) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.86653 ± 0.0113026 (W 0.00903175) | 5.86225 ± 0.0231314 (W 0.0109574) | 🔵 colmat 1.20× faster than `lapack-aocl` |  | 4.50666 ± 0.00874212 (W 0.00791095) | 5.71823 ± 0.0863729 (W 0.0154872) | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.87525 ± 0.00312156 (W 0.0077353) | - | - | `*` one row has no measurement here | 4.52888 ± 0.00378803 (W 0.00544074) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.9617 ± 0.00524051 (W 0.00840298) | 5.98579 ± 0.0220005 (W 0.0119313) | 🔵 colmat 1.21× faster than `lapack-aocl` |  | 4.60296 ± 0.00856168 (W 0.00533615) | 5.89931 ± 0.0445057 (W 0.0176412) | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.96806 ± 0.00743337 (W 0.00672472) | - | - | `*` one row has no measurement here | 4.60633 ± 0.00970634 (W 0.00479311) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.7212 ± 0.0384428 (W 0.0212893) | 31.8759 ± 0.239401 (W 0.0238909) | 🔵 colmat 1.54× faster than `lapack-aocl` |  | 17.7072 ± 0.100264 (W 0.0271156) | 29.7701 ± 0.126405 (W 0.0286825) | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 20.7537 ± 0.0286894 (W 0.0203452) | - | - | `*` one row has no measurement here | 17.7437 ± 0.0378547 (W 0.01841) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.872 ± 0.0312679 (W 0.0213901) | 32.6598 ± 0.164356 (W 0.0352271) | 🔵 colmat 1.56× faster than `lapack-aocl` |  | 17.7367 ± 0.0230123 (W 0.0123498) | 30.5251 ± 0.090869 (W 0.0350586) | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 20.9551 ± 0.0379217 (W 0.0193597) | - | - | `*` one row has no measurement here | 17.8396 ± 0.0322148 (W 0.0140676) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 45.4562 ± 0.0640094 (W 0.0383018) | 110.548 ± 1.12721 (W 1.04691) | 🔵 colmat 2.43× faster than `lapack-aocl` |  | 28.4237 ± 0.0676237 (W 0.0240598) | 101.797 ± 1.44839 (W 6.30493) | 🔵 colmat 3.58× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 50.07 ± 0.177327 (W 0.182228) | - | - | `*` one row has no measurement here | 33.0394 ± 0.173485 (W 0.192974) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 127.397 ± 0.405109 (W 0.144319) | 288.089 ± 10.68 (W 0.765936) | 🔵 colmat 2.26× faster than `lapack-aocl` | `!` between-start range over 5% | 75.4287 ± 0.249872 (W 0.0923034) | 260.872 ± 1.03492 (W 0.607156) | 🔵 colmat 3.46× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 137.848 ± 0.315114 (W 0.359391) | - | - | `*` one row has no measurement here | 85.7361 ± 0.252886 (W 0.264762) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.21926 ± 0.00678618 (W 0.00464415) | 3.78833 ± 0.00849418 (W 0.00868503) | 🔵 colmat 1.71× faster than `lapack-aocl` |  | 1.63151 ± 0.00424607 (W 0.00313883) | 3.92495 ± 0.0146889 (W 0.0192584) | 🔵 colmat 2.41× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.21917 ± 0.00674676 (W 0.0039813) | - | - | `*` one row has no measurement here | 1.63981 ± 0.00629995 (W 0.00293108) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.22508 ± 0.0055056 (W 0.00508172) | 3.81784 ± 0.0102696 (W 0.00957116) | 🔵 colmat 1.72× faster than `lapack-aocl` |  | 1.64879 ± 0.00498629 (W 0.00534636) | 3.97063 ± 0.0220225 (W 0.0170926) | 🔵 colmat 2.41× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.2412 ± 0.0078256 (W 0.00533922) | - | - | `*` one row has no measurement here | 1.65121 ± 0.00429172 (W 0.00323134) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 9.32556 ± 0.00757154 (W 0.00761715) | 16.4771 ± 0.200158 (W 0.103363) | 🔵 colmat 1.77× faster than `lapack-aocl` |  | 6.33983 ± 0.0153954 (W 0.00782815) | 15.9835 ± 0.0486216 (W 0.0599985) | 🔵 colmat 2.52× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 9.44212 ± 0.0333246 (W 0.0103427) | - | - | `*` one row has no measurement here | 6.4139 ± 0.0161981 (W 0.00774547) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 9.44673 ± 0.0085638 (W 0.0091051) | 16.182 ± 0.0788165 (W 0.0319741) | 🔵 colmat 1.71× faster than `lapack-aocl` |  | 6.45013 ± 0.0209412 (W 0.00870457) | 15.7683 ± 0.0320038 (W 0.0475784) | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 9.42125 ± 0.0131413 (W 0.00779883) | - | - | `*` one row has no measurement here | 6.44623 ± 0.0224263 (W 0.00823451) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.2757 ± 0.0271719 (W 0.0486894) | - | - | `*` one row has no measurement here | 8.2523 ± 0.0529279 (W 0.0311651) | - | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 24.8033 ± 0.367158 (W 0.123078) | - | - | `*` one row has no measurement here | 20.6997 ± 0.299802 (W 0.112568) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 45.9967 ± 0.149782 (W 0.254609) | - | - | `*` one row has no measurement here | 29.8505 ± 0.181366 (W 0.222498) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 68.0559 ± 0.331437 (W 0.204517) | - | - | `*` one row has no measurement here | 54.0313 ± 0.460724 (W 0.482619) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.474502 ± 0.00161964 (W 0.00193515) | - | - | `*` one row has no measurement here | 0.432318 ± 0.00118641 (W 0.00253287) | - | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.958303 ± 0.003543 (W 0.0030476) | - | - | `*` one row has no measurement here | 0.91189 ± 0.00537371 (W 0.00258589) | - | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.49248 ± 0.00136486 (W 0.00219718) | - | - | `*` one row has no measurement here | 0.413554 ± 0.00173271 (W 0.00193253) | - | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.967427 ± 0.00524074 (W 0.0036645) | - | - | `*` one row has no measurement here | 0.911905 ± 0.00350088 (W 0.0026311) | - | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.10881 ± 0.00544764 (W 0.00540046) | - | - | `*` one row has no measurement here | 1.49616 ± 0.00460026 (W 0.00449413) | - | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 4.18292 ± 0.0242525 (W 0.00846101) | - | - | `*` one row has no measurement here | 3.64959 ± 0.0109097 (W 0.00821208) | - | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.21868 ± 0.0103627 (W 0.00590424) | - | - | `*` one row has no measurement here | 1.56117 ± 0.00243738 (W 0.00430611) | - | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 4.21386 ± 0.0167177 (W 0.00812716) | - | - | `*` one row has no measurement here | 3.68058 ± 0.0204787 (W 0.00829562) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 47.3655 ± 0.167279 (W 0.13533) | - | - | `*` one row has no measurement here | 25.5926 ± 0.145929 (W 0.0868035) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 58.7257 ± 0.310847 (W 0.217287) | - | - | `*` one row has no measurement here | 37.9071 ± 0.163206 (W 0.164666) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 237.127 ± 1.28303 (W 1.96925) | - | - | `*` one row has no measurement here | 117.708 ± 0.379856 (W 0.778699) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 243.313 ± 2.77908 (W 2.20125) | - | - | `*` one row has no measurement here | 134.802 ± 1.18079 (W 1.30741) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.15418 ± 0.00680749 (W 0.00298283) | - | - | `*` one row has no measurement here | 0.88252 ± 0.00565758 (W 0.00285532) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.61842 ± 0.00812303 (W 0.00387639) | - | - | `*` one row has no measurement here | 1.38094 ± 0.0113865 (W 0.00415845) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.19286 ± 0.00459819 (W 0.00354999) | - | - | `*` one row has no measurement here | 0.921585 ± 0.0414083 (W 0.00241053) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.64554 ± 0.0069084 (W 0.00362593) | - | - | `*` one row has no measurement here | 1.40793 ± 0.00867572 (W 0.00439041) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.64396 ± 0.0174441 (W 0.00995621) | - | - | `*` one row has no measurement here | 4.03561 ± 0.00995805 (W 0.00676037) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.53019 ± 0.0276181 (W 0.00849312) | - | - | `*` one row has no measurement here | 6.07934 ± 0.023894 (W 0.00796394) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.74935 ± 0.00726562 (W 0.00472953) | - | - | `*` one row has no measurement here | 4.12218 ± 0.0148275 (W 0.00675576) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.65486 ± 0.0245561 (W 0.0120376) | - | - | `*` one row has no measurement here | 6.1594 ± 0.0164252 (W 0.00693714) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.81246 ± 0.0186753 (W 0.0130032) | - | - | `*` one row has no measurement here | 3.35777 ± 0.0654039 (W 0.0123066) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 6.97714 ± 0.049901 (W 0.00884389) | - | - | `*` one row has no measurement here | 4.84982 ± 0.106543 (W 0.0131958) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.8169 ± 0.131076 (W 0.0174083) | - | - | `*` one row has no measurement here | 9.68894 ± 0.0489532 (W 0.0102293) | - | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 32.1968 ± 0.128724 (W 0.0657126) | - | - | `*` one row has no measurement here | 24.7272 ± 0.272157 (W 0.106649) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.243604 ± 0.000846284 (W 0.00103574) | - | - | `*` one row has no measurement here | 0.216198 ± 0.00147531 (W 0.00186009) | - | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.296434 ± 0.000791432 (W 0.00178503) | - | - | `*` one row has no measurement here | 0.275969 ± 0.00602964 (W 0.00157108) | - | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.225247 ± 0.00109207 (W 0.00145401) | - | - | `*` one row has no measurement here | 0.192897 ± 0.00407201 (W 0.00160672) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.272783 ± 0.00154971 (W 0.00156036) | - | - | `*` one row has no measurement here | 0.244103 ± 0.00126238 (W 0.00181225) | - | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.985967 ± 0.00336689 (W 0.002082) | - | - | `*` one row has no measurement here | 0.709627 ± 0.00264069 (W 0.00213403) | - | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.27462 ± 0.0129418 (W 0.00436871) | - | - | `*` one row has no measurement here | 1.00436 ± 0.0053157 (W 0.001737) | - | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.957518 ± 0.00361851 (W 0.00169594) | - | - | `*` one row has no measurement here | 0.672764 ± 0.00150897 (W 0.00185314) | - | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.20764 ± 0.00926363 (W 0.00292919) | - | - | `*` one row has no measurement here | 0.949993 ± 0.00769596 (W 0.00134855) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.112816 ± 0.00209193 (W 0.000699853) | 0.180325 ± 0.00283134 (W 0.00183559) | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5% | 0.092796 ± 0.00241873 (W 0.00145532) | 0.182238 ± 0.011214 (W 0.00165512) | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.221452 ± 0.00276106 (W 0.00208531) | 0.409505 ± 0.0175698 (W 0.00282733) | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% | 0.163229 ± 0.00699345 (W 0.00248912) | 0.394752 ± 0.0208288 (W 0.00342217) | 🔵 colmat 2.42× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01459 ± 0.000110156 (W 0.000163082) | 0.0126245 ± 7.37304e-05 (W 5.31994e-05) | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0141905 ± 9.29762e-05 (W 0.000108422) | 0.01254 ± 6.36252e-05 (W 4.69094e-05) | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.014155 ± 0.000213673 (W 8.42939e-05) | 0.01232 ± 0.000106097 (W 0.000128903) | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0135645 ± 0.000195295 (W 6.04224e-05) | 0.01222 ± 0.000140649 (W 3.5e-05) | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.037135 ± 0.000225871 (W 0.000293482) | 0.047463 ± 0.000218652 (W 0.000248742) | 🔵 colmat 1.28× faster than `lapack-aocl` |  | 0.0340495 ± 0.000999415 (W 0.000165574) | 0.0468885 ± 0.00195661 (W 0.000293934) | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.0367185 ± 0.000275888 (W 0.000313305) | 0.046754 ± 0.000302828 (W 0.000301127) | 🔵 colmat 1.27× faster than `lapack-aocl` |  | 0.03256 ± 0.000469942 (W 0.000240625) | 0.0465085 ± 0.000356585 (W 0.000259001) | 🔵 colmat 1.43× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.165 ± 0.0452732 (W 0.0418595) | - | - | `*` one row has no measurement here | 8.42972 ± 0.036865 (W 0.0482351) | - | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 15.9233 ± 0.176837 (W 0.0763649) | - | - | `*` one row has no measurement here | 11.8238 ± 0.142456 (W 0.0471616) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 45.8519 ± 0.191554 (W 0.198574) | - | - | `*` one row has no measurement here | 30.2017 ± 0.105878 (W 0.195548) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 67.9761 ± 0.636377 (W 0.367455) | - | - | `*` one row has no measurement here | 53.8351 ± 0.538616 (W 0.276061) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.411313 ± 0.00144676 (W 0.00202985) | - | - | `*` one row has no measurement here | 0.379565 ± 0.00137061 (W 0.00235339) | - | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.964283 ± 0.00459914 (W 0.00359798) | - | - | `*` one row has no measurement here | 0.911818 ± 0.00580045 (W 0.00290475) | - | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.484146 ± 0.00268764 (W 0.00181096) | - | - | `*` one row has no measurement here | 0.405885 ± 0.00155355 (W 0.00239966) | - | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.967368 ± 0.00440501 (W 0.00339542) | - | - | `*` one row has no measurement here | 0.910753 ± 0.00467939 (W 0.0023452) | - | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.0839 ± 0.00879565 (W 0.0038866) | - | - | `*` one row has no measurement here | 1.46932 ± 0.00292763 (W 0.00350607) | - | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 4.18805 ± 0.0241464 (W 0.0106324) | - | - | `*` one row has no measurement here | 3.65363 ± 0.0149257 (W 0.00639835) | - | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.1531 ± 0.00561664 (W 0.0045848) | - | - | `*` one row has no measurement here | 1.52564 ± 0.00589176 (W 0.004274) | - | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 4.21158 ± 0.0130032 (W 0.0106814) | - | - | `*` one row has no measurement here | 3.6659 ± 0.0122851 (W 0.00562559) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 24.5156 ± 0.135277 (W 0.0666714) | - | - | `*` one row has no measurement here | 13.5114 ± 0.0748974 (W 0.0509746) | - | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 82.2124 ± 0.35892 (W 0.32729) | - | - | `*` one row has no measurement here | 46.8752 ± 0.334761 (W 0.162162) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.861506 ± 0.000814297 (W 0.00337725) | - | - | `*` one row has no measurement here | 0.78732 ± 0.00322449 (W 0.00231683) | - | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.892424 ± 0.00383923 (W 0.00222828) | - | - | `*` one row has no measurement here | 0.814813 ± 0.00288301 (W 0.0028276) | - | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 4.08895 ± 0.0194987 (W 0.00576237) | - | - | `*` one row has no measurement here | 2.41743 ± 0.0420634 (W 0.00439743) | - | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 3.98637 ± 0.00724781 (W 0.00597865) | - | - | `*` one row has no measurement here | 2.82304 ± 0.00987247 (W 0.00623686) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 54.6151 ± 0.970032 (W 0.147766) | - | - | `*` one row has no measurement here | 29.8458 ± 0.927608 (W 0.178383) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 68.5392 ± 0.364749 (W 0.156974) | - | - | `*` one row has no measurement here | 44.8335 ± 0.251873 (W 0.265411) | - | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 179.942 ± 9.35721 (W 1.32374) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 97.9517 ± 2.33944 (W 1.7232) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 208.196 ± 0.595671 (W 0.423908) | - | - | `*` one row has no measurement here | 130.369 ± 0.83502 (W 0.396515) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.45239 ± 0.00530673 (W 0.00304951) | - | - | `*` one row has no measurement here | 1.12033 ± 0.0031305 (W 0.00255537) | - | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.1767 ± 0.00551755 (W 0.00462214) | - | - | `*` one row has no measurement here | 1.85891 ± 0.00659838 (W 0.00590974) | - | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.51289 ± 0.0055521 (W 0.0047678) | - | - | `*` one row has no measurement here | 1.16723 ± 0.00306258 (W 0.00368403) | - | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.22808 ± 0.0488699 (W 0.0064303) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 1.91636 ± 0.00915945 (W 0.00563559) | - | - | `*` one row has no measurement here |
| `qr/n511/b1` | 8.0273 ± 0.0335858 (W 0.00962141) | - | - | `*` one row has no measurement here | 4.50839 ± 0.00757767 (W 0.00689252) | - | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 10.8942 ± 0.0430787 (W 0.0133963) | - | - | `*` one row has no measurement here | 7.51237 ± 0.0195365 (W 0.0153491) | - | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.98875 ± 0.00705825 (W 0.0330026) | - | - | `*` one row has no measurement here | 4.98558 ± 0.0184806 (W 0.0110222) | - | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 10.792 ± 0.0414517 (W 0.0167745) | - | - | `*` one row has no measurement here | 7.92728 ± 0.0321911 (W 0.0109924) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 143.81 ± 2.63119 (W 0.878422) | - | - | `*` one row has no measurement here | 100.686 ± 11.3883 (W 0.827076) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 144.607 ± 8.23576 (W 0.298776) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 97.9023 ± 22.2231 (W 0.673897) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 544.809 ± 2.62162 (W 2.76348) | - | - | `*` one row has no measurement here | 338.649 ± 9.49608 (W 1.56217) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1 [api-inclusive]` | 559.154 ± 46.549 (W 2.5309) | - | - | `*` one row has no measurement here; `!` between-start range over 5% | 347.701 ± 4.22944 (W 1.84059) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.03022 ± 0.00756353 (W 0.00857124) | - | - | `*` one row has no measurement here | 3.70858 ± 0.0117102 (W 0.00527568) | - | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.03275 ± 0.00840645 (W 0.00813303) | - | - | `*` one row has no measurement here | 3.7124 ± 0.00686298 (W 0.00479078) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.1472 ± 0.00700101 (W 0.00640046) | - | - | `*` one row has no measurement here | 3.81293 ± 0.0116907 (W 0.00820912) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.15415 ± 0.00809985 (W 0.00812156) | - | - | `*` one row has no measurement here | 3.80146 ± 0.0075573 (W 0.00465218) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 20.8539 ± 0.0332282 (W 0.017941) | - | - | `*` one row has no measurement here | 16.4569 ± 0.0736599 (W 0.0179561) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 20.8375 ± 0.0355441 (W 0.0195797) | - | - | `*` one row has no measurement here | 16.4666 ± 0.022554 (W 0.0136293) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.148 ± 0.0394594 (W 0.0146059) | - | - | `*` one row has no measurement here | 16.7 ± 0.0364984 (W 0.0165651) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 21.1475 ± 0.0519578 (W 0.0178602) | - | - | `*` one row has no measurement here | 16.6909 ± 0.0393978 (W 0.0156074) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 232.313 ± 0.44397 (W 0.186895) | - | - | `*` one row has no measurement here | 156.174 ± 0.779685 (W 0.551335) | - | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 261.931 ± 0.843169 (W 0.335385) | - | - | `*` one row has no measurement here | 186.252 ± 4.10586 (W 1.14853) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 816.315 ± 7.1775 (W 0.937885) | - | - | `*` one row has no measurement here | 507.768 ± 4.23717 (W 1.03696) | - | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 883.358 ± 3.24284 (W 4.13948) | - | - | `*` one row has no measurement here | 569.349 ± 3.51828 (W 2.51606) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.29375 ± 0.0203497 (W 0.0099318) | - | - | `*` one row has no measurement here | 6.3196 ± 0.0168901 (W 0.0121277) | - | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 7.31901 ± 0.0191026 (W 0.0104996) | - | - | `*` one row has no measurement here | 6.37006 ± 0.0113415 (W 0.0104096) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.44565 ± 0.0209752 (W 0.00935495) | - | - | `*` one row has no measurement here | 6.47271 ± 0.0189295 (W 0.0101522) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 7.49202 ± 0.0138168 (W 0.0139085) | - | - | `*` one row has no measurement here | 6.51983 ± 0.0110098 (W 0.00825164) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.8297 ± 0.0837379 (W 0.0266265) | - | - | `*` one row has no measurement here | 28.0326 ± 0.0262839 (W 0.0359876) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 36.9346 ± 0.0575667 (W 0.043851) | - | - | `*` one row has no measurement here | 28.1532 ± 0.0534129 (W 0.0190808) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 37.3545 ± 0.0325153 (W 0.0315446) | - | - | `*` one row has no measurement here | 28.3745 ± 0.0675303 (W 0.0331788) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 37.5405 ± 0.0692814 (W 0.0422394) | - | - | `*` one row has no measurement here | 28.4898 ± 0.0894921 (W 0.0312665) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 101.713 ± 0.17783 (W 0.0599664) | - | - | `*` one row has no measurement here | 59.6177 ± 0.175357 (W 0.152209) | - | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 109.5 ± 0.268152 (W 0.34251) | - | - | `*` one row has no measurement here | 66.8883 ± 0.359757 (W 0.195973) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 315.969 ± 0.542837 (W 0.347914) | - | - | `*` one row has no measurement here | 178.99 ± 0.200362 (W 0.342311) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 340.719 ± 0.613919 (W 0.530265) | - | - | `*` one row has no measurement here | 202.821 ± 0.582251 (W 0.447654) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 3.2503 ± 0.0102171 (W 0.00418148) | - | - | `*` one row has no measurement here | 2.33246 ± 0.00475953 (W 0.00663212) | - | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 3.28118 ± 0.0136557 (W 0.00354937) | - | - | `*` one row has no measurement here | 2.35167 ± 0.00553542 (W 0.00409456) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 3.29206 ± 0.00995494 (W 0.00568434) | - | - | `*` one row has no measurement here | 2.3489 ± 0.00757852 (W 0.00450869) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 3.31872 ± 0.0107913 (W 0.0054716) | - | - | `*` one row has no measurement here | 2.37292 ± 0.00564759 (W 0.00467262) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 16.6495 ± 0.0687116 (W 0.0196407) | - | - | `*` one row has no measurement here | 10.6338 ± 0.0206043 (W 0.0111963) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 16.7458 ± 0.0990473 (W 0.0196807) | - | - | `*` one row has no measurement here | 10.7 ± 0.0451379 (W 0.0098297) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 16.5691 ± 0.0120583 (W 0.0104471) | - | - | `*` one row has no measurement here | 10.715 ± 0.0209021 (W 0.0174567) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 16.6696 ± 0.0308205 (W 0.0156229) | - | - | `*` one row has no measurement here | 10.7677 ± 0.055407 (W 0.0114972) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.1872 ± 0.00992417 (W 0.0301571) | 19.4906 ± 0.178503 (W 0.014222) | 🔵 colmat 1.74× faster than `lapack-aocl` |  | 7.10193 ± 0.0152926 (W 0.0195503) | 8.89039 ± 0.125499 (W 0.0352199) | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 21.1895 ± 0.239465 (W 0.0560284) | - | - | `*` one row has no measurement here | 17.3465 ± 0.190074 (W 0.169122) | - | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 34.9779 ± 0.0304224 (W 0.0439869) | 61.7545 ± 0.544087 (W 0.0977223) | 🔵 colmat 1.77× faster than `lapack-aocl` |  | 21.0474 ± 0.115016 (W 0.06137) | 27.9307 ± 0.439908 (W 0.0865287) | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 59.5073 ± 0.282611 (W 0.224083) | - | - | `*` one row has no measurement here | 45.7732 ± 0.198648 (W 0.169401) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.401825 ± 0.00092189 (W 0.00173582) | 0.311544 ± 0.00603656 (W 0.00221739) | 🔴 colmat 1.29× slower than `lapack-aocl` |  | 0.343816 ± 0.00151184 (W 0.00179098) | 0.284392 ± 0.00429445 (W 0.001938) | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.859413 ± 0.0039144 (W 0.00227694) | - | - | `*` one row has no measurement here | 0.806277 ± 0.00458921 (W 0.00371003) | - | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.416969 ± 0.00148894 (W 0.00183576) | 0.3244 ± 0.000846299 (W 0.00185814) | 🔴 colmat 1.29× slower than `lapack-aocl` |  | 0.35526 ± 0.00101873 (W 0.00237332) | 0.303121 ± 0.00204335 (W 0.00177345) | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.86326 ± 0.00378227 (W 0.00403164) | - | - | `*` one row has no measurement here | 0.803527 ± 0.00379482 (W 0.00304325) | - | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.91148 ± 0.00915747 (W 0.0050453) | 1.788 ± 0.0103017 (W 0.00550329) | 🔴 colmat 1.07× slower than `lapack-aocl` |  | 1.3769 ± 0.00295306 (W 0.00319625) | 1.06981 ± 0.00798267 (W 0.00443549) | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.76699 ± 0.00975365 (W 0.00893127) | - | - | `*` one row has no measurement here | 3.2282 ± 0.0134386 (W 0.00657565) | - | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.98712 ± 0.00629327 (W 0.00458218) | 1.83595 ± 0.0333471 (W 0.00332657) | 🔴 colmat 1.08× slower than `lapack-aocl` |  | 1.41859 ± 0.00232317 (W 0.0042108) | 1.10066 ± 0.00511968 (W 0.00520107) | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.79262 ± 0.0135488 (W 0.00545008) | - | - | `*` one row has no measurement here | 3.24185 ± 0.0143239 (W 0.00489695) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 49.6332 ± 0.340788 (W 0.0195068) | 7523.7 ± 15.4417 (W 8.46572) | 🔵 colmat 151.59× faster than `lapack-aocl` |  | 26.4293 ± 0.330851 (W 0.0398309) | 7546.65 ± 10.9434 (W 5.88887) | 🔵 colmat 285.54× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 54.9293 ± 0.146433 (W 0.170546) | - | - | `*` one row has no measurement here | 34.0231 ± 0.206556 (W 0.129583) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 224.461 ± 4.41508 (W 1.00621) | 25646.4 ± 47.9424 (W 13.7338) | 🔵 colmat 114.26× faster than `lapack-aocl` | `!` between-start range over 5% | 109.224 ± 1.63605 (W 0.266483) | 25580 ± 55.1409 (W 12.2425) | 🔵 colmat 234.20× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 232.365 ± 3.54212 (W 1.57966) | - | - | `*` one row has no measurement here | 124.789 ± 1.44729 (W 0.866095) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.09039 ± 0.00452856 (W 0.0019915) | 114.089 ± 0.122794 (W 0.0527801) | 🔵 colmat 104.63× faster than `lapack-aocl` |  | 0.834333 ± 0.0053472 (W 0.00227966) | 113.848 ± 0.37897 (W 0.124107) | 🔵 colmat 136.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.50048 ± 0.0056884 (W 0.00489036) | - | - | `*` one row has no measurement here | 1.27385 ± 0.00497451 (W 0.00441858) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.10958 ± 0.00835502 (W 0.00299037) | 116.453 ± 0.319416 (W 0.0501087) | 🔵 colmat 104.95× faster than `lapack-aocl` |  | 0.849186 ± 0.0057186 (W 0.00322699) | 116.035 ± 1.28237 (W 0.0873653) | 🔵 colmat 136.64× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.54319 ± 0.00666945 (W 0.00516556) | - | - | `*` one row has no measurement here | 1.29527 ± 0.00800661 (W 0.003035) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.45067 ± 0.0184216 (W 0.00837216) | 913.832 ± 2.5258 (W 0.457409) | 🔵 colmat 141.66× faster than `lapack-aocl` |  | 3.93895 ± 0.0107471 (W 0.00814767) | 916.131 ± 2.73496 (W 1.32252) | 🔵 colmat 232.58× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.08661 ± 0.0178476 (W 0.0116158) | - | - | `*` one row has no measurement here | 5.67609 ± 0.0184299 (W 0.00723513) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.5249 ± 0.0357047 (W 0.00953903) | 921.294 ± 2.42282 (W 0.215811) | 🔵 colmat 141.20× faster than `lapack-aocl` |  | 3.98702 ± 0.00724675 (W 0.00781038) | 922.113 ± 2.47584 (W 0.30458) | 🔵 colmat 231.28× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.2174 ± 0.0330423 (W 0.00912413) | - | - | `*` one row has no measurement here | 5.72405 ± 0.0155631 (W 0.00822595) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.64243 ± 0.0290317 (W 0.00790415) | 5.92689 ± 0.0186444 (W 0.0190083) | · |  | 3.35897 ± 0.023519 (W 0.00611817) | 4.07985 ± 0.00908088 (W 0.0161096) | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.47902 ± 0.042399 (W 0.017334) | - | - | `*` one row has no measurement here | 4.3034 ± 0.0572801 (W 0.00707248) | - | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.9576 ± 0.162831 (W 0.0396949) | 17.0432 ± 0.218254 (W 0.032772) | 🔴 colmat 1.05× slower than `lapack-aocl` (marginal: spread 0.62 of the difference) |  | 9.78263 ± 0.0405762 (W 0.0108999) | 10.3557 ± 0.0229327 (W 0.0262551) | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 29.9712 ± 0.318865 (W 0.068339) | - | - | `*` one row has no measurement here | 22.2496 ± 0.0851906 (W 0.0496698) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.234955 ± 0.00111291 (W 0.00124186) | 0.363441 ± 0.00199258 (W 0.00327462) | 🔵 colmat 1.55× faster than `lapack-aocl` |  | 0.207144 ± 0.00216071 (W 0.00184189) | 0.412979 ± 0.00522425 (W 0.00679349) | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.297497 ± 0.000831858 (W 0.00162834) | - | - | `*` one row has no measurement here | 0.272425 ± 0.00201888 (W 0.0020264) | - | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.216351 ± 0.000961288 (W 0.00130959) | 0.405918 ± 0.00258201 (W 0.0044886) | 🔵 colmat 1.88× faster than `lapack-aocl` |  | 0.187045 ± 0.000941591 (W 0.00159282) | 0.447607 ± 0.00477346 (W 0.0107246) | 🔵 colmat 2.39× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.275269 ± 0.00252492 (W 0.00138235) | - | - | `*` one row has no measurement here | 0.244678 ± 0.00105174 (W 0.00153409) | - | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.962384 ± 0.00323853 (W 0.00150541) | 1.20232 ± 0.00272282 (W 0.0077404) | 🔵 colmat 1.25× faster than `lapack-aocl` |  | 0.700325 ± 0.00325271 (W 0.00183929) | 1.10275 ± 6.42054 (W 0.00806682) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.13353 ± 0.0156962 (W 0.00287834) | - | - | `*` one row has no measurement here | 0.887046 ± 0.011028 (W 0.00133564) | - | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.939478 ± 0.00401754 (W 0.00221353) | 1.25309 ± 0.00472711 (W 0.00643971) | 🔵 colmat 1.33× faster than `lapack-aocl` |  | 0.670686 ± 0.00751374 (W 0.00238354) | 1.12467 ± 0.00345264 (W 0.00687303) | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.0886 ± 0.00510138 (W 0.00284568) | - | - | `*` one row has no measurement here | 0.825721 ± 0.00316568 (W 0.0021965) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.11739 ± 0.00112424 (W 0.000657796) | 0.183078 ± 0.00176708 (W 0.00186599) | 🔵 colmat 1.56× faster than `lapack-aocl` |  | 0.101032 ± 0.000935779 (W 0.000601842) | 0.18875 ± 0.0035109 (W 0.00191466) | 🔵 colmat 1.87× faster than `lapack-aocl` |  |
| `triangular_solve/n1536/b1` | 0.25712 ± 0.00555448 (W 0.00193278) | 0.448033 ± 0.0125199 (W 0.00393699) | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% | 0.197897 ± 0.00243578 (W 0.00250914) | 0.460221 ± 0.0113873 (W 0.00403344) | 🔵 colmat 2.33× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01599 ± 0.00014903 (W 0.000245483) | 0.0126545 ± 0.000213786 (W 4.67839e-05) | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.01569 ± 0.000272008 (W 0.000117957) | 0.01257 ± 0.000168036 (W 5.72166e-05) | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01559 ± 0.000180323 (W 0.000160242) | 0.012525 ± 7.83556e-05 (W 5.43441e-05) | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) | 0.0152695 ± 7.4942e-05 (W 0.000108818) | 0.0124 ± 9.85224e-05 (W 3.3825e-05) | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.041639 ± 0.000269828 (W 0.000401798) | 0.0468485 ± 0.000213417 (W 0.000371692) | 🔵 colmat 1.13× faster than `lapack-aocl` |  | 0.0395235 ± 0.000312308 (W 0.000193095) | 0.047404 ± 0.00122113 (W 0.000463954) | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.0400935 ± 0.000554005 (W 0.00030323) | 0.0475685 ± 0.000318951 (W 0.000268899) | 🔵 colmat 1.19× faster than `lapack-aocl` |  | 0.0381145 ± 0.000468575 (W 0.000292879) | 0.047634 ± 0.00118691 (W 0.000318025) | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.0748 ± 0.019244 (W 0.0148734) | 15.5076 ± 0.248945 (W 0.0271828) | 🔵 colmat 1.40× faster than `lapack-aocl` |  | 7.10216 ± 0.0166428 (W 0.0140336) | 7.26986 ± 0.133563 (W 0.0169383) | · |  |
| `solve/n1024/b1 [api-inclusive]` | 13.0346 ± 0.0653615 (W 0.0247925) | - | - | `*` one row has no measurement here | 8.99057 ± 0.00998257 (W 0.0106406) | - | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 34.8892 ± 0.0248364 (W 0.049899) | 52.7923 ± 0.108282 (W 0.11923) | 🔵 colmat 1.51× faster than `lapack-aocl` |  | 21.3391 ± 0.0185799 (W 0.0314516) | 24.2747 ± 0.17338 (W 0.0341969) | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 59.3733 ± 0.27659 (W 0.0931319) | - | - | `*` one row has no measurement here | 45.8467 ± 0.425908 (W 0.0854095) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.394554 ± 0.00082554 (W 0.00221646) | 0.294516 ± 0.00541064 (W 0.00224602) | 🔴 colmat 1.34× slower than `lapack-aocl` |  | 0.34125 ± 0.000811701 (W 0.00208309) | 0.279182 ± 0.00119606 (W 0.00240276) | 🔴 colmat 1.22× slower than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.857901 ± 0.00343156 (W 0.00316768) | - | - | `*` one row has no measurement here | 0.806782 ± 0.00662257 (W 0.00307824) | - | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.410443 ± 0.00161275 (W 0.00198397) | 0.304876 ± 0.00281637 (W 0.00224197) | 🔴 colmat 1.35× slower than `lapack-aocl` |  | 0.349597 ± 0.0014326 (W 0.00213502) | 0.298619 ± 0.0042808 (W 0.00339892) | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.864851 ± 0.00438101 (W 0.00253121) | - | - | `*` one row has no measurement here | 0.809094 ± 0.00248067 (W 0.00244429) | - | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.88244 ± 0.00414744 (W 0.00570685) | 1.73502 ± 0.0052712 (W 0.00591648) | 🔴 colmat 1.08× slower than `lapack-aocl` |  | 1.35464 ± 0.00588135 (W 0.00324243) | 1.05604 ± 0.00780615 (W 0.005105) | 🔴 colmat 1.28× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.75768 ± 0.0344362 (W 0.00796922) | - | - | `*` one row has no measurement here | 3.2287 ± 0.00967084 (W 0.00647627) | - | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.93646 ± 0.0081502 (W 0.00346441) | 1.77521 ± 0.0299863 (W 0.00364131) | 🔴 colmat 1.09× slower than `lapack-aocl` |  | 1.38869 ± 0.00454814 (W 0.00312042) | 1.10243 ± 0.00911879 (W 0.00506297) | 🔴 colmat 1.26× slower than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.76133 ± 0.0128512 (W 0.00608671) | - | - | `*` one row has no measurement here | 3.22704 ± 0.00937322 (W 0.00598152) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 22.7718 ± 0.10365 (W 0.0272932) | 42.5284 ± 0.593912 (W 0.0474235) | 🔵 colmat 1.87× faster than `lapack-aocl` |  | 12.452 ± 0.107687 (W 0.0125423) | 34.8616 ± 14.3447 (W 0.392535) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1536/b1` | 70.7566 ± 0.187292 (W 0.0918342) | 121.323 ± 1.67905 (W 0.434953) | 🔵 colmat 1.71× faster than `lapack-aocl` |  | 37.4966 ± 0.393935 (W 0.0588186) | 92.3738 ± 2.81878 (W 1.04247) | 🔵 colmat 2.46× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.802592 ± 0.00345967 (W 0.00206641) | 1.40801 ± 0.0174418 (W 0.00388408) | 🔵 colmat 1.75× faster than `lapack-aocl` |  | 0.747035 ± 0.00160159 (W 0.00228043) | 1.42925 ± 0.0201888 (W 0.012395) | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.818706 ± 0.00199657 (W 0.00264392) | 1.38432 ± 0.00705644 (W 0.0100837) | 🔵 colmat 1.69× faster than `lapack-aocl` |  | 0.762592 ± 0.00235027 (W 0.00217618) | 1.45197 ± 0.0112315 (W 0.0112448) | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 3.89435 ± 0.0086837 (W 0.00486641) | 5.61211 ± 17.3375 (W 0.0167075) | · | `!` between-start range over 5%; `p` position effect over 5% | 2.30512 ± 0.00630205 (W 0.00431369) | 5.01273 ± 0.0298051 (W 0.0415737) | 🔵 colmat 2.17× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 3.76267 ± 0.0169954 (W 0.00460823) | 5.66046 ± 0.0341392 (W 0.0208075) | 🔵 colmat 1.50× faster than `lapack-aocl` |  | 2.68506 ± 0.00269493 (W 0.00782672) | 5.10402 ± 0.0200982 (W 0.0251613) | 🔵 colmat 1.90× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 50.7611 ± 0.184425 (W 0.0500648) | 87.2679 ± 2.3739 (W 0.187524) | 🔵 colmat 1.72× faster than `lapack-aocl` | `!` between-start range over 5% | 27.1062 ± 0.393195 (W 0.0480319) | 58.9211 ± 9.77628 (W 0.398996) | 🔵 colmat 2.17× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 64.7153 ± 0.450602 (W 0.119832) | - | - | `*` one row has no measurement here | 41.466 ± 0.210647 (W 0.0707761) | - | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 163.294 ± 0.492781 (W 0.137781) | 258.291 ± 4.21407 (W 0.890031) | 🔵 colmat 1.58× faster than `lapack-aocl` |  | 86.7626 ± 0.425127 (W 0.176492) | 183.772 ± 11.89 (W 1.0497) | 🔵 colmat 2.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 200.461 ± 1.10441 (W 0.369416) | - | - | `*` one row has no measurement here | 122.641 ± 0.958828 (W 0.353242) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.39045 ± 0.00216173 (W 0.00324367) | 2.46206 ± 12.0155 (W 0.0083095) | · | `!` between-start range over 5%; `p` position effect over 5% | 1.08067 ± 0.00130138 (W 0.00282298) | 2.22061 ± 0.0108128 (W 0.0128129) | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 2.07658 ± 0.0068926 (W 0.00404697) | - | - | `*` one row has no measurement here | 1.76541 ± 0.00423498 (W 0.00317841) | - | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.42447 ± 0.00260214 (W 0.00364914) | 2.47905 ± 0.0168088 (W 0.00657547) | 🔵 colmat 1.74× faster than `lapack-aocl` |  | 1.10244 ± 0.00323872 (W 0.00254235) | 2.28321 ± 0.0206113 (W 0.0169039) | 🔵 colmat 2.07× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.12253 ± 0.00871154 (W 0.0050037) | - | - | `*` one row has no measurement here | 1.80286 ± 0.0101269 (W 0.00616454) | - | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.75715 ± 0.0180712 (W 0.00838841) | 10.8731 ± 31.1476 (W 0.0206378) | · | `!` between-start range over 5%; `p` position effect over 5% | 4.34628 ± 0.0108405 (W 0.00518009) | 8.44021 ± 0.385115 (W 0.050679) | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n511/b1 [api-inclusive]` | 10.4517 ± 0.0241842 (W 0.0127878) | - | - | `*` one row has no measurement here | 7.0817 ± 0.0135596 (W 0.0124926) | - | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.70334 ± 0.0217919 (W 0.0122307) | 11.1422 ± 0.0407688 (W 0.017112) | 🔵 colmat 1.45× faster than `lapack-aocl` |  | 4.76835 ± 0.0124429 (W 0.00822764) | 8.64789 ± 0.0352049 (W 0.0413409) | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 10.3415 ± 0.023002 (W 0.0089546) | - | - | `*` one row has no measurement here | 7.45954 ± 0.0341564 (W 0.0100989) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 132.583 ± 0.295653 (W 0.142104) | 172.357 ± 6.65498 (W 1.5734) | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% | 87.295 ± 0.130304 (W 0.181024) | 146.736 ± 5.64605 (W 1.25282) | 🔵 colmat 1.68× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 132.26 ± 0.840185 (W 0.11233) | - | - | `*` one row has no measurement here | 87.5744 ± 0.35153 (W 0.195584) | - | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 522.356 ± 4.16286 (W 1.41244) | 527.762 ± 5.84088 (W 3.89807) | · |  | 314.277 ± 1.61594 (W 0.897986) | 425.137 ± 8.78562 (W 1.99737) | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1536/b1 [api-inclusive]` | 533.124 ± 3.88091 (W 1.65036) | - | - | `*` one row has no measurement here | 324.596 ± 14.8545 (W 0.923751) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.05654 ± 0.00576559 (W 0.00622849) | 4.55021 ± 0.0138462 (W 0.00854931) | 🔵 colmat 1.12× faster than `lapack-aocl` |  | 3.72919 ± 0.00768083 (W 0.0057938) | 4.26701 ± 0.0208099 (W 0.00906899) | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 4.05126 ± 0.00814048 (W 0.00571027) | - | - | `*` one row has no measurement here | 3.7342 ± 0.00884382 (W 0.00581125) | - | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.174 ± 0.0106851 (W 0.00552446) | 4.64681 ± 0.0130596 (W 0.0080286) | 🔵 colmat 1.11× faster than `lapack-aocl` |  | 3.82899 ± 0.0105105 (W 0.0059473) | 4.4203 ± 0.0207286 (W 0.00739294) | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 4.17475 ± 0.00774605 (W 0.00548435) | - | - | `*` one row has no measurement here | 3.82951 ± 0.0111424 (W 0.00550596) | - | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 20.8844 ± 0.0459747 (W 0.0150797) | 21.7639 ± 0.112603 (W 0.0196138) | · |  | 16.4647 ± 0.029906 (W 0.0233033) | 18.1869 ± 0.276183 (W 0.0207413) | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 20.8353 ± 0.0492158 (W 0.0131295) | - | - | `*` one row has no measurement here | 16.4484 ± 0.0474515 (W 0.01963) | - | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.1517 ± 0.0561305 (W 0.0217536) | 22.2045 ± 0.0890187 (W 0.0192564) | · |  | 16.7183 ± 0.0717692 (W 0.012881) | 18.661 ± 0.0636124 (W 0.0217111) | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 21.1872 ± 0.0269459 (W 0.0222579) | - | - | `*` one row has no measurement here | 16.7194 ± 0.0358872 (W 0.0252083) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 224.396 ± 0.3824 (W 0.227145) | 325.726 ± 4.77768 (W 1.94117) | 🔵 colmat 1.45× faster than `lapack-aocl` |  | 147.055 ± 0.271551 (W 0.129557) | 281.309 ± 8.72837 (W 4.57053) | 🔵 colmat 1.91× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 254.718 ± 0.629128 (W 0.371135) | - | - | `*` one row has no measurement here | 176.439 ± 0.219541 (W 0.430127) | - | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 800.051 ± 3.69153 (W 1.37827) | 981.841 ± 8.40382 (W 5.63606) | 🔵 colmat 1.23× faster than `lapack-aocl` |  | 488.487 ± 1.83564 (W 0.806243) | 764.554 ± 2.45507 (W 3.82014) | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 862.931 ± 1.30063 (W 2.35189) | - | - | `*` one row has no measurement here | 549.487 ± 3.84731 (W 1.25912) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.2917 ± 0.0148028 (W 0.0127014) | 8.40848 ± 0.0121307 (W 0.0166538) | 🔵 colmat 1.15× faster than `lapack-aocl` |  | 6.35256 ± 0.00976857 (W 0.00786678) | 7.61319 ± 0.0153506 (W 0.012778) | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 7.33279 ± 0.0144453 (W 0.0120034) | - | - | `*` one row has no measurement here | 6.39327 ± 0.0133361 (W 0.00690516) | - | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.47121 ± 0.0104626 (W 0.00989505) | 8.56154 ± 0.0350253 (W 0.0179072) | 🔵 colmat 1.15× faster than `lapack-aocl` |  | 6.48163 ± 0.0177414 (W 0.0115602) | 7.8386 ± 0.0247365 (W 0.0107387) | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 7.50921 ± 0.0111241 (W 0.00944998) | - | - | `*` one row has no measurement here | 6.52632 ± 0.0120267 (W 0.00967237) | - | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.7629 ± 0.0482071 (W 0.0389898) | 39.6459 ± 0.0926212 (W 0.0605295) | 🔵 colmat 1.08× faster than `lapack-aocl` |  | 28.0109 ± 0.0341009 (W 0.0444782) | 32.0505 ± 0.209552 (W 0.0558476) | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 36.8704 ± 0.061022 (W 0.0342665) | - | - | `*` one row has no measurement here | 28.0802 ± 0.0246574 (W 0.031696) | - | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 37.2757 ± 0.0479086 (W 0.0451691) | 40.2001 ± 0.297947 (W 0.0574544) | 🔵 colmat 1.08× faster than `lapack-aocl` |  | 28.3668 ± 0.0585599 (W 0.0366115) | 32.6487 ± 0.172671 (W 0.0749252) | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 37.4581 ± 0.063352 (W 0.0424841) | - | - | `*` one row has no measurement here | 28.435 ± 0.0424131 (W 0.0270947) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 100.735 ± 0.124775 (W 0.0897625) | 502.304 ± 3.26004 (W 1.26391) | 🔵 colmat 4.99× faster than `lapack-aocl` |  | 58.7624 ± 0.114586 (W 0.0868771) | 491.53 ± 9.3993 (W 2.27057) | 🔵 colmat 8.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 108.388 ± 0.262795 (W 0.191426) | - | - | `*` one row has no measurement here | 66.0094 ± 0.209234 (W 0.270516) | - | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 312.6 ± 0.507654 (W 0.303348) | 2032 ± 8.45243 (W 4.03578) | 🔵 colmat 6.50× faster than `lapack-aocl` |  | 175.986 ± 0.281829 (W 0.25966) | 2019.16 ± 15.7482 (W 7.11504) | 🔵 colmat 11.47× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 339.6 ± 0.426898 (W 0.642359) | - | - | `*` one row has no measurement here | 201.765 ± 0.528366 (W 0.445638) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 3.25544 ± 0.00973847 (W 0.00503324) | 10.0316 ± 0.0829465 (W 0.00513466) | 🔵 colmat 3.08× faster than `lapack-aocl` |  | 2.32967 ± 0.00423083 (W 0.00529043) | 10.4469 ± 0.112269 (W 0.0151622) | 🔵 colmat 4.48× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 3.29442 ± 0.00859256 (W 0.00610239) | - | - | `*` one row has no measurement here | 2.35925 ± 0.00500805 (W 0.00392581) | - | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 3.2978 ± 0.010973 (W 0.00620755) | 10.4591 ± 0.0832139 (W 0.0129023) | 🔵 colmat 3.17× faster than `lapack-aocl` |  | 2.35267 ± 0.00497443 (W 0.00325376) | 10.5902 ± 0.100457 (W 0.0140354) | 🔵 colmat 4.50× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 3.32106 ± 0.0111068 (W 0.00516464) | - | - | `*` one row has no measurement here | 2.37227 ± 0.00173827 (W 0.00391779) | - | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 16.4818 ± 0.0497623 (W 0.00906857) | 70.7016 ± 0.614949 (W 0.061565) | 🔵 colmat 4.29× faster than `lapack-aocl` |  | 10.5291 ± 0.0499518 (W 0.0128257) | 72.7019 ± 1.25404 (W 0.0667425) | 🔵 colmat 6.90× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 16.5929 ± 0.050764 (W 0.0123177) | - | - | `*` one row has no measurement here | 10.5875 ± 0.0268543 (W 0.00942221) | - | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 16.4762 ± 0.0439904 (W 0.0150905) | 71.9734 ± 0.195526 (W 0.0633599) | 🔵 colmat 4.37× faster than `lapack-aocl` |  | 10.5966 ± 0.0210924 (W 0.0116644) | 72.7529 ± 0.35644 (W 0.0970208) | 🔵 colmat 6.87× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 16.5459 ± 0.0194511 (W 0.0131236) | - | - | `*` one row has no measurement here | 10.6516 ± 0.0283952 (W 0.0177264) | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.13769 ± 0.222644 (W 0.00539404) | 9.40976 ± 0.135106 (W 0.0489605) | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5% | 3.12963 ± 0.00553718 (W 0.00588751) | 6.67442 ± 0.508122 (W 0.0596504) | 🔵 colmat 2.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 21.7124 ± 0.20441 (W 0.0202197) | 41.2479 ± 1.01343 (W 0.138366) | 🔵 colmat 1.90× faster than `lapack-aocl` | `!` between-start range over 5% | 11.2573 ± 0.0375108 (W 0.0209169) | 20.7581 ± 0.881526 (W 0.171995) | 🔵 colmat 1.84× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.13185 ± 0.0218787 (W 0.00719043) | 9.3767 ± 0.352246 (W 0.0541988) | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5% | 3.13463 ± 0.00394619 (W 0.00505465) | 6.67905 ± 0.536298 (W 0.0612392) | 🔵 colmat 2.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 21.7232 ± 0.241223 (W 0.0219028) | 40.9927 ± 0.558049 (W 0.164548) | 🔵 colmat 1.89× faster than `lapack-aocl` |  | 11.2525 ± 0.0169829 (W 0.0195925) | 20.5996 ± 0.249188 (W 0.189502) | 🔵 colmat 1.83× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.5651 ± 0.0596584 (W 0.0125314) | 31.0066 ± 0.582144 (W 0.024798) | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% | 11.9733 ± 0.0183599 (W 0.0101024) | 15.3774 ± 0.869448 (W 0.0165008) | 🔵 colmat 1.28× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 79.6648 ± 0.342309 (W 0.043529) | 82.4204 ± 0.189183 (W 0.0617289) | · |  | 40.4484 ± 0.0993544 (W 0.0280943) | 43.5212 ± 0.114539 (W 0.0420194) | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3), `8T` (CPU 0-7)

| case | colmat 4T | lapack-aocl 4T | vs `lapack-aocl` 4T | notes 4T | colmat 8T | lapack-aocl 8T | vs `lapack-aocl` 8T | notes 8T |
|---|---|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.606 ± 0.0547358 (W 0.0212987) | 30.4815 ± 0.379277 (W 0.0238091) | 🔵 colmat 1.29× faster than `lapack-aocl` |  | 11.9714 ± 0.0304638 (W 0.00889836) | 15.3427 ± 0.279974 (W 0.0108248) | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 79.7927 ± 0.259635 (W 0.0454324) | 82.3654 ± 0.14747 (W 0.0889402) | · |  | 40.4302 ± 0.0871315 (W 0.0260841) | 43.8627 ± 0.0539462 (W 0.0364023) | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `5ee382265b3ed6081be88d113019fdd3797cac5b`
- toolkit commit: `b1302a25e837d7ab9070005fcb9afdc5e18afd37`
- measured binary SHA-256: `b0a783c7c4d311a008da25e35f94a920930c8c9b634ac3ed613f81652ca7c441`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c colmat-kernels-large --vendor aocl --engines colmat,lapack-aocl --threads 4,8 --regimes linalg-large,gemm-large,linalg-boundary --shapes 1024,1536,1024x1024x1024,1536x1536x1536,255,257,511,513 --reps 5 --aa 6 --prime-ms 250 --label evo2-81560db9-large-aocl`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c`
- raw data: `data/results/evo2-zen5-16c/colmat-kernels-large/20261126T002701Z-evo2-81560db9-large-aocl/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `32`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7,16-23: 32 MiB shared; 8-15,24-31: 32 MiB shared`
- OS / arch: `Linux 7.0.0-42-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 4T -> `0-3`, 8T -> `0-7`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
