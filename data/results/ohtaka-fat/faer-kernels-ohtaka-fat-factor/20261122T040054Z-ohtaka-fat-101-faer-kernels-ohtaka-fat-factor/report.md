# `faer-kernels-ohtaka-fat-factor` on `ohtaka-fat`

## Summary

- hardware: `Intel Xeon Platinum 8280`, `112` logical CPUs, L3 `39424K`, profile `ohtaka-fat`, host `c18fat4`
- timestamp: `2026-11-22T04:27:46.796286Z`
- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`, colmat version `0.34.0`, features `std, rayon`
- vendor arm: `mkl` 2025.2, linked shared, kernel not reported by the vendor
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `ohtaka-fat` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band; below the timing baseline `·` also covers a ratio within 1.10×.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

Verification was narrowed (`verification.grid`): only the shapes n = 2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every verified cell matches a successful verification census, including operation variants.
Each process retains 3 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 0.69%, worst 56.95% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 5 of 48 engine cells exceed 5% and carry `!`; median within-process relative SD 0.36%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, factor-ohtaka-fat

Threads: `16T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,85,89,93,97,101,105,109,2,6,10,14,18,22,26,30), `112T` (CPU 0-111)

| case | faer-fork 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | faer-fork 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | faer-fork 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | faer-fork 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `lu/n2048/b1` | 19.8084 ± 0.0306128 (W 0.0788344) | 15.2774 ± 0.252055 (W 0.0642801) | 🔴 faer-fork 1.30× slower than `lapack-mkl` |  | 27.9344 ± 0.0134449 (W 0.141831) | 12.5881 ± 0.0409266 (W 0.0992206) | 🔴 faer-fork 2.22× slower than `lapack-mkl` |  | 34.1401 ± 0.354799 (W 0.186695) | 12.5274 ± 0.333216 (W 0.468265) | 🔴 faer-fork 2.73× slower than `lapack-mkl` |  | 35.6182 ± 0.158683 (W 0.223188) | 11.0856 ± 0.112916 (W 0.115583) | 🔴 faer-fork 3.21× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 39.4954 ± 0.697456 (W 0.14206) | - | - | `*` one row has no measurement here | 47.8351 ± 0.59802 (W 0.110094) | - | - | `*` one row has no measurement here | 54.6976 ± 0.231757 (W 0.201111) | - | - | `*` one row has no measurement here | 55.8307 ± 0.261091 (W 0.1765) | - | - | `*` one row has no measurement here |
| `lu/n4096/b1` | 100.231 ± 0.187863 (W 0.140045) | 73.7284 ± 0.372114 (W 0.21745) | 🔴 faer-fork 1.36× slower than `lapack-mkl` |  | 122.066 ± 0.683004 (W 0.396093) | 54.4801 ± 0.644765 (W 0.265697) | 🔴 faer-fork 2.24× slower than `lapack-mkl` |  | 141.985 ± 0.214794 (W 0.120821) | 102.654 ± 1.99716 (W 0.425641) | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  | 145.87 ± 0.261588 (W 0.444262) | 71.2541 ± 1.63946 (W 0.801323) | 🔴 faer-fork 2.05× slower than `lapack-mkl` |  |
| `lu/n4096/b1 [api-inclusive]` | 186.323 ± 0.600397 (W 0.327842) | - | - | `*` one row has no measurement here | 213.832 ± 2.84485 (W 0.235562) | - | - | `*` one row has no measurement here | 234.666 ± 1.28319 (W 0.235427) | - | - | `*` one row has no measurement here | 238.624 ± 0.0514463 (W 0.213609) | - | - | `*` one row has no measurement here |

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, factor-ohtaka-fat

Threads: `16T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60), `32T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13), `64T` (CPU 0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,85,89,93,97,101,105,109,2,6,10,14,18,22,26,30), `112T` (CPU 0-111)

| case | faer-fork 16T | lapack-mkl 16T | vs `lapack-mkl` 16T | notes 16T | faer-fork 32T | lapack-mkl 32T | vs `lapack-mkl` 32T | notes 32T | faer-fork 64T | lapack-mkl 64T | vs `lapack-mkl` 64T | notes 64T | faer-fork 112T | lapack-mkl 112T | vs `lapack-mkl` 112T | notes 112T |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `cholesky/n2048/b1` | 7.96786 ± 0.0729642 (W 0.0277263) | 7.47051 ± 0.132381 (W 0.0676742) | · |  | 10.3703 ± 0.0266947 (W 0.0143839) | 5.63294 ± 0.450687 (W 0.724747) | 🔴 faer-fork 1.84× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 11.3796 ± 0.0420799 (W 0.0918591) | 5.86711 ± 0.843327 (W 0.749524) | 🔴 faer-fork 1.94× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% | 11.495 ± 0.0180736 (W 0.0540003) | 5.1595 ± 2.07784 (W 0.899983) | 🔴 faer-fork 2.23× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 15.5719 ± 0.0707969 (W 0.0547666) | - | - | `*` one row has no measurement here | 20.3354 ± 0.418199 (W 0.0531596) | - | - | `*` one row has no measurement here | 22.1975 ± 0.0659582 (W 0.0497891) | - | - | `*` one row has no measurement here | 21.6225 ± 0.342417 (W 0.0730678) | - | - | `*` one row has no measurement here |
| `cholesky/n4096/b1` | 69.744 ± 0.193106 (W 0.0694931) | 37.2299 ± 0.0663422 (W 0.26155) | 🔴 faer-fork 1.87× slower than `lapack-mkl` |  | 60.506 ± 0.0982688 (W 0.109964) | 56.7844 ± 3.13794 (W 2.56314) | · | `!` between-start range over 5% | 66.1548 ± 0.712365 (W 0.1029) | 64.2875 ± 12.9643 (W 14.7149) | · | `!` between-start range over 5%; `p` position effect over 5% | 51.2454 ± 0.146643 (W 0.0856379) | 26.3219 ± 0.228921 (W 0.326725) | 🔴 faer-fork 1.95× slower than `lapack-mkl` |  |
| `cholesky/n4096/b1 [api-inclusive]` | 114.154 ± 0.0578251 (W 0.111774) | - | - | `*` one row has no measurement here | 106.372 ± 0.0867118 (W 0.215437) | - | - | `*` one row has no measurement here | 109.413 ± 0.0565869 (W 1.35199) | - | - | `*` one row has no measurement here | 98.0261 ± 0.166908 (W 0.419663) | - | - | `*` one row has no measurement here |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above)
- harness commit: `4c1237ceb2c0717c537f89c3d7ef59bb3e866e85`
- toolkit commit: `34cf62b2504fa68857c5c1a33c125d22c5620452`
- measured binary SHA-256: `98d8630aedfa98879e82eb12d7141ac57ada4716a9c0b420232a780a710c069e`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 111`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 3 reps, priming 100 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (priming 100 ms < 250 ms; 3 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-fat faer-kernels-ohtaka-fat-factor --vendor mkl --checkout /home/k0156/k015600/cb101/extern/t4a-faer --upstream /home/k0156/k015600/cb101/extern/upstream-faer --label ohtaka-fat-101-faer-kernels-ohtaka-fat-factor --reps 3 --aa 2 --prime-ms 100`
- raw data: `data/results/ohtaka-fat/faer-kernels-ohtaka-fat-factor/20261122T040054Z-ohtaka-fat-101-faer-kernels-ohtaka-fat-factor/`

**What was measured**

The `faer dense kernels and decompositions` workload, declared in `benchmarks/suites/faer-kernels-ohtaka-fat-factor.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `faer-fork` as built in this run: `faer-fork` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2025.2; kernel not reported by the vendor

**Hardware**

- CPU: `Intel Xeon Platinum 8280`
- logical CPUs: `112`
- L3: `39424K`
- L3 domains: `39424 KiB per socket: 4 domains of 28 CPUs, one per NUMA node, node k = CPUs = k mod 4`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18fat4`
- CPU sets: 16T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60`, 32T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13`, 64T -> `0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,108,1,5,9,13,17,21,25,29,33,37,41,45,49,53,57,61,65,69,73,77,81,85,89,93,97,101,105,109,2,6,10,14,18,22,26,30`, 112T -> `0-111`
- CPU allocation: **not recorded** - the CPU sets above are the declared ones, never read back from the measured process
</details>
