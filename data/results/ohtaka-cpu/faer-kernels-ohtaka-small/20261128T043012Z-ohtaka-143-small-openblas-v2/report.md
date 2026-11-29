# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `fa9436f2038f42ca27745217a803f0092c584576`
- toolkit commit: `fd052b4defad668a55ed2d4751c369f6817658a3`
- measured binary SHA-256: `a68635edda2b40dc0da82494cbe7a837ed58618bc7f7ccc1f94be993b5258f91`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-11-28T06:36:53.722906Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label ohtaka-143-small-openblas-v2 --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261128T043012Z-ohtaka-143-small-openblas-v2/`

## What was measured

- **Workload** — Direct calls into one faer revision: square and rectangular dense matrices, C (row-major) and F (column-major) order, `f64` and `c64`. A shape is `N` for square, `MxN` for rectangular, or `MxKxN` for `gemm`, which is a three-index operation and cannot be written as two. Sizes are the matrix dimensions, not a memory budget, so a case name says exactly what was factored. `gemm` measures `linalg::matmul::matmul` into a caller-prepared destination with `Accum::Replace`; there is no operator path, so one shape is one work.
  Source: The fork's own public API (`faer/src/linalg`): `matmul`, the QR factor and composite, `upgrade_householder_factor`, the block/sequence Householder apply, LU and full-pivot LU, Cholesky, triangular solve, solve, thin SVD, singular values and the symmetric/nonsymmetric eigensolvers. Inputs are seeded from the case, so `verify` and `run` measure the same matrices and a rerun is reproducible.
  Known blind spot: NOT L3-LOCAL: on the ohtaka-cpu profile the L3 domains are 4 CPUs each (32 of them), so no thread row above 1T sits in one L3 domain, unlike the evo2 profile's one-domain cells. 16T spans 4 L3 domains (the fewest that give 16 CPUs; NUMA node 0), 32T 8, 64T 16 and 128T 32, each whole, with the recorder pinned outside them for the rows below 128T. Read these cells as N threads over N/4 private 16 MiB caches, not as a shared-L3 measurement; the sets can be checked against the node's cache topology with `python3 scripts/cpu_sets.py check ohtaka-cpu` on a compute node (#143; it was run there and agreed with these sets; CI runs it only against a synthetic 32x4 topology, so on a real node it is run by hand).
  Known blind spot: Only the faer entry points are measured. tlinalg's packing, batch loop and lane policy, tenferro's tensor construction and dtype dispatch, and the small-`m` decode-projection shapes are other repositories' rows (tlinalg-benchmark, tenferro-benchmark).
  Known blind spot: Vendor C-order cells use CBLAS/LAPACKE row-major entry points. Workspace allocation or layout conversion internal to those APIs remains timed; these are not prepared-column-major or transpose measurements.
  Known blind spot: `gemm` covers the tall class's two Householder legs (a 16-wide basis and a 240-column target over 4096 rows: the reduction and the write-back) beside a vendor `?gemm` on the same leg. A single leg beside a vendor gemm is a diagnostic reference, not the equivalent implementation of the whole update, and the row is labelled accordingly.
  Known blind spot: `householder_apply` measures block apply and the one-block sequence form as two distinct rows, labelled with basis width min(m,n) and target width n. QR fixture preparation is outside timing. Independently varied basis/target widths and multi-panel sequences are not covered.
  Known blind spot: Allocation performed inside the measured call stays inside the clock. The fork's two row splits allocate their partial buffers inside the public call, and the public scratch function does not expose them; the campaign reports that as it is instead of changing faer's API to make the boundary look cleaner.
  Known blind spot: `cholesky`, `eigh`, `solve` and `triangular_solve` are measured on square shapes only: the matrix they factor or solve with is square by definition (self-adjoint for the first two, a triangular factor for the last). `lu` and `full_piv_lu` are not gated that way -- they take the declared rectangular shapes too, with `min(m, n)` pivots and a trapezoidal `L` or `U`, which is what `dgetrf` does as well -- so a rectangular LU cell is measured in both orders beside its square one.
  Known blind spot: BLIS, sparse, iterative and GPU arms are later declarations, not machinery built now.
  Known blind spot: A vendor arm records the library it linked. Only OpenBLAS reports the kernel its runtime dispatched to; MKL names no kernel and no processor count, so its manifest leaves both empty rather than inferring them.
  Known blind spot: The upstream faer row is not measured on this profile: the 2-process-set budget (`--aa 2`) needs a 2-row arm, so only the colmat fork and OpenBLAS are measured. The upstream faer revision printed in the page header is the pinned baseline of the campaign, not a measured column.
  Known blind spot: Machine state not shown elsewhere: the ISSP ohtaka compute node exposes no cpufreq interface, so boost and governor are unrecorded; the layout is 2 sockets, 8 NUMA nodes of 16 cores (node k = CPUs 16k..16k+15), SMT off, 16 MiB L3 per 4-core CCX. The timing settings of a run are the ones in its page's `timing policy` line (and, when they are below the frozen v2 baseline, its `timing baseline` line); this note does not restate them.
  Known blind spot: No MKL arm and no SMT: this suite is measured on one ISSP ohtaka node with SMT off; at 128T every CPU is measured and no observer CPU exists (the run is recorded with an observer-unavailable caveat that covers the whole run, although the recorder was pinned to CPUs 64-127 for the rows up to 64T).
  Known blind spot: Coverage is the declared grid only (see `runs`): the twelve families the landing page compares (gemm, lu, cholesky, solve, qr_factor, qr, eigh, svd_thin, svd_values, full_piv_lu, triangular_solve, householder_apply) at the sizes and thread budgets of the ohtaka-cpu profile, f64 and F order only. `eig` (the non-symmetric eigensolver) and `upgrade_factor` are not declared: the harness implements neither for any row. Runs recorded before this declaration widened (colmat-benchmark#129) measured gemm, lu, cholesky and qr_factor only; their pages stay what they measured and are not a coverage claim for the other families.
  Known blind spot: `full_piv_lu` is declared on square shapes only, because its vendor route is LAPACK `?getc2`, which is square only (#133); the faer rows would take a rectangular shape, but a rectangular cell would have no vendor opponent. `?getc2` is also the unblocked, level-2 routine against colmat's blocked `full_piv_lu`, with no vendor-blocked alternative, so the vendor row does not scale with the thread budget the way the faer row does: that row measures the route, not a like-for-like algorithm (`fbench info` prints it as `route_difference.full_piv_lu`).
  Known blind spot: Rectangular shapes (the tall and wide populations) carry only the families defined on them: `lu`, `qr_factor`, `qr`, `svd_values`, `svd_thin`, and `householder_apply` on the tall shape. `cholesky`, `solve`, `triangular_solve`, `eigh` and `full_piv_lu` are square-only here and appear in the square populations alone; `householder_apply` is not declared on the wide shape, as in the zen5 suites. The `cholesky`/`eigh`/`solve`/`triangular_solve` sentence above describes the harness's gate; on this profile the declaration never reaches it.
  Known blind spot: `householder_apply`, `triangular_solve` and `full_piv_lu` vendor routes (`?larfb`/`?ormqr`, `?trsm`, `?getc2`) take the operands the faer rows built: reflectors, `T` (`?larft`) and the triangular factor are prepared outside timing, so the vendor row times the apply or solve alone, as the faer rows do (`docs/reliable-measurement.md`).
  Known blind spot: The boundary population is 1023 and 1025, the zen5 suites' 255/257 and 511/513 block-boundary diagnostic moved up to this suite's tier; it stays at or below 2048, which is this suite's ceiling. The 2047/2049 pair is not declared: 2049 would cross into the large suite's tier.
- **Rows** — one row per engine in every table below:
  - `colmat` — (undocumented in the suite declaration)
  - `lapack-openblas` — CBLAS `?gemm` plus LAPACK drivers linked against OpenBLAS: vendor calls and their marshalling, vendor-owned threading. The vendor's own thread budget is set by the harness before the row and read back, and the vendor identity and the dispatched kernel are recorded in the manifest.
    Identity: the OpenBLAS build recorded in this run's manifest (`providers[openblas]`)
    Caveat: LAPACK and BLAS own their threading, so this row's thread budget is the vendor's, not the harness pool's. Where a family has no LAPACK route the row is absent and the CSV says the case was skipped for it.
    As measured: linked static; openblas 0.3.32; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128`

## Hardware

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u03n1`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`

Every timed cell matches a successful verification census, including operation variants.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 2 complete process sets are recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 2.70%, worst 177.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 236 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 0.91%. A cell whose `±`, `!` or `p` is as large as the difference you are reading is not evidence of a regression.
The `vs colmat` column is the rotation-averaged ratio
exp(mean over starts of log(engine median / colmat median)),
with the per-start ratios beside it: `R > 1`
means the engine was slower than that first-declared row in that start. It removes a
row-position
effect only under one position effect shared by the engines and stable across starts,
and only where every declared engine has a measured row (`*` marks a cell where one has
no row, so no ratio there is position-balanced). `!` marks a cell where some engine's own
per-start median range exceeds 5% of its median, and `p` a balanced cell whose estimated
position-effect ratio exceeds 1.05. Flagged cells are retained, not discarded; the
between-start variation can exceed the difference being compared.
The `vs` columns mark only differences larger than the spread this run recorded for those
two rows (combined between-start SD, floored at 5%), larger than the sum of the two rows' `±`
and larger than each row's `W`, always with the measured library as the subject:
`🔵 <row> X faster than <row>` / `🔴 <row> X slower than <row>` (the subject is the first column of the table, the compared row is named in
the cell, not only in the column header), `·` inside the band or within the rows' `±`, `?` a row's
`W` is as large as the difference (not evidence either way; rerun the cell), `(marginal: …)` a
verdict whose largest spread is at least 60% of its difference, `-` that row is not
measured in this arm. `notes` carries the cell warnings (`*` a declared row has no measurement,
`!` between-start range over 5%, `p` position effect over 5%, dispatch-dominated means the
row is under 20 us so 4T/8T pay thread-region start-up). Per-start ratios and every
chronological sample are in the run directory named at the top of this page (`run*.csv`).
These describe the recorded revisions; they are not a regression claim.

## gemm-ohtaka, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 492.865 ± 3.02632 (W 0.498107) | 408.009 ± 0.395365 (W 0.220062) | 🔴 colmat 1.21× slower than `lapack-openblas` |  |

## gemm-ohtaka, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 48.1656 ± 0.269297 (W 0.266902) | 50.9775 ± 3.70316 (W 0.3724) | · | `!` between-start range over 5% |

## gemm-ohtaka, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 30.0411 ± 0.596049 (W 0.0755193) | 33.815 ± 4.53019 (W 0.524497) | · | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 29.0767 ± 0.319346 (W 0.17182) | 36.9287 ± 2.5821 (W 0.713134) | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |

## gemm-ohtaka, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 44.3937 ± 2.8624 (W 0.243351) | 78.7429 ± 0.601238 (W 4.03808) | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 161.841 ± 0.170029 (W 0.640088) | 77.7105 ± 0.0990593 (W 0.436407) | 🔴 colmat 2.08× slower than `lapack-openblas` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 138.002 ± 0.230593 (W 0.240316) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 2653.96 ± 4.98173 (W 11.4204) | 2796.45 ± 5.82108 (W 5.43593) | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 2689.75 ± 11.7984 (W 15.4799) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 3268 ± 29.4943 (W 14.2643) | 41471.7 ± 187.53 (W 35.5381) | 🔵 colmat 12.69× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3230.48 ± 10.6857 (W 10.5493) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 839.805 ± 170.22 (W 1.05807) | 1018.67 ± 34.3326 (W 0.509873) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 828.587 ± 173.149 (W 1.27416) | 1217.85 ± 185.83 (W 2.24879) | 🔵 colmat 1.47× faster than `lapack-openblas` (marginal: spread 0.92 of the difference) | `!` between-start range over 5% |
| `lu/n2048/b1` | 173.951 ± 0.416748 (W 0.253451) | 179.961 ± 0.328083 (W 0.441726) | · |  |
| `lu/n2048/b1 [api-inclusive]` | 199.401 ± 0.13924 (W 0.4372) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 1008.22 ± 15.4274 (W 2.12368) | 2145.48 ± 23.5073 (W 4.03404) | 🔵 colmat 2.13× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 1010.66 ± 15.2552 (W 2.69168) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 383.522 ± 2.14728 (W 0.415917) | 772.004 ± 2.46229 (W 1.42564) | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 164.204 ± 0.783786 (W 0.359996) | 158.971 ± 0.373177 (W 0.231304) | · |  |
| `solve/n2048/b1 [api-inclusive]` | 188.175 ± 0.666109 (W 0.292147) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 5648.99 ± 2116.01 (W 7.44967) | 7584.06 ± 1641.82 (W 513.45) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 5675.35 ± 2118.84 (W 35.2548) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 5024.42 ± 44.2373 (W 17.6557) | 5827.29 ± 204.772 (W 19.5905) | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 5034.92 ± 4.57232 (W 16.582) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 1.92274 ± 0.00543412 (W 0.0223475) | 2.97413 ± 0.00162988 (W 0.0202969) | 🔵 colmat 1.55× faster than `lapack-openblas` |  |

## linalg-ohtaka, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 15.9541 ± 1.0872 (W 0.717155) | 17.9922 ± 1.4274 (W 0.337472) | · | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 25.997 ± 4.95282 (W 0.701081) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n2048/b1` | 245.235 ± 21.3759 (W 3.25544) | 937.036 ± 120.446 (W 1.95415) | 🔵 colmat 3.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 257.082 ± 25.1764 (W 2.32485) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 134.956 ± 68.295 (W 14.0343) | 30946.8 ± 10768.4 (W 20.4203) | 🔵 colmat 229.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 153.891 ± 79.5688 (W 23.2527) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 96.4899 ± 31.487 (W 0.868625) | 510.314 ± 55.7232 (W 1.08162) | 🔵 colmat 5.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 95.2752 ± 30.2053 (W 0.612094) | 618.333 ± 84.9286 (W 1.58539) | 🔵 colmat 6.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 36.6508 ± 7.69265 (W 1.51276) | 49.0997 ± 11.7054 (W 0.363067) | · | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 57.2176 ± 14.6707 (W 0.954588) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 74.3714 ± 4.60367 (W 0.97691) | 1021.15 ± 133.295 (W 4.74815) | 🔵 colmat 13.73× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 96.4015 ± 12.1574 (W 0.549329) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 36.2438 ± 2.24914 (W 0.351675) | 399.998 ± 60.2056 (W 2.42981) | 🔵 colmat 11.04× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 35.5369 ± 7.51553 (W 1.01915) | 50.7225 ± 8.93599 (W 0.561978) | · | `!` between-start range over 5% |
| `solve/n2048/b1 [api-inclusive]` | 57.0192 ± 15.8906 (W 0.827026) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n2048/b1` | 679.392 ± 108.012 (W 14.3392) | 3828.03 ± 1189.71 (W 8.88275) | 🔵 colmat 5.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 737.208 ± 160.761 (W 31.3396) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 355.19 ± 44.4223 (W 8.85628) | 2273.14 ± 964.654 (W 4.60337) | 🔵 colmat 6.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 373.283 ± 74.1765 (W 21.9558) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.342247 ± 0.0951299 (W 0.00641763) | 2.14818 ± 0.956196 (W 0.0223315) | 🔵 colmat 6.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 19.6998 ± 0.988153 (W 1.34148) | 19.9353 ± 0.102192 (W 0.21064) | · | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 26.5138 ± 6.48354 (W 0.836373) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n2048/b1` | 260.487 ± 2.12291 (W 5.69943) | 873.689 ± 5.54976 (W 7.03753) | 🔵 colmat 3.35× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 258.665 ± 9.3405 (W 3.09274) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 99.4917 ± 19.3715 (W 8.60008) | 39158.4 ± 1556.62 (W 63.609) | 🔵 colmat 393.58× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 132.302 ± 60.4115 (W 4.13363) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 74.1266 ± 18.8118 (W 0.590206) | 536.557 ± 8.94284 (W 10.2873) | 🔵 colmat 7.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 72.2626 ± 18.8307 (W 0.973103) | 612.112 ± 23.623 (W 1.24901) | 🔵 colmat 8.47× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 42.8213 ± 1.69782 (W 0.884065) | 86.282 ± 7.56247 (W 0.272088) | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 59.2813 ± 8.50294 (W 1.67201) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 73.6164 ± 1.40634 (W 5.73702) | 1090.37 ± 8.2751 (W 68.5988) | 🔵 colmat 14.81× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 92.5976 ± 11.6688 (W 1.53563) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 40.8444 ± 1.93975 (W 1.55227) | 449.497 ± 4.57591 (W 2.8289) | 🔵 colmat 11.01× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n2048/b1` | 40.1472 ± 0.226335 (W 1.29067) | 91.3711 ± 1.93118 (W 0.720044) | 🔵 colmat 2.28× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 61.3672 ± 10.3789 (W 0.698998) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n2048/b1` | 879.545 ± 237.857 (W 57.5825) | 4021.97 ± 972.308 (W 1140.88) | 🔵 colmat 4.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 864.093 ± 206.532 (W 15.1039) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 541.921 ± 132.882 (W 43.8522) | 2789.46 ± 232.186 (W 4980.76) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 541.971 ± 124.979 (W 21.1009) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.369583 ± 0.013836 (W 0.00440454) | 2.59254 ± 0.168525 (W 0.060061) | 🔵 colmat 7.01× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 19.6987 ± 2.47034 (W 0.792825) | 23.5692 ± 1.42648 (W 1.83448) | · | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 31.2954 ± 4.53475 (W 0.944441) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n2048/b1` | 387.765 ± 12.1667 (W 6.67728) | 1173.82 ± 99.3126 (W 22.9481) | 🔵 colmat 3.03× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 472.02 ± 46.8848 (W 53.4267) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 99.4227 ± 4.46161 (W 5.48951) | 33635.5 ± 7442.9 (W 2933.07) | 🔵 colmat 338.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 117.989 ± 18.967 (W 1.46682) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 61.789 ± 6.89508 (W 0.313465) | 522.326 ± 56.634 (W 14.9483) | 🔵 colmat 8.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 64.8344 ± 1.44305 (W 4.49609) | 642.55 ± 24.1132 (W 988.962) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `lu/n2048/b1` | 47.4232 ± 3.56071 (W 2.03896) | 185.19 ± 30.0014 (W 39.8196) | 🔵 colmat 3.91× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 65.3098 ± 8.52453 (W 1.6157) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 79.211 ± 9.63928 (W 1.75856) | 1099.07 ± 116.617 (W 453.319) | 🔵 colmat 13.88× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 106.716 ± 14.4431 (W 3.2677) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 58.9657 ± 3.69829 (W 5.42637) | 440.212 ± 35.9433 (W 13.0111) | 🔵 colmat 7.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n2048/b1` | 44.827 ± 0.647909 (W 1.98452) | 161.268 ± 4.03111 (W 29.9521) | 🔵 colmat 3.60× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 65.0018 ± 8.59736 (W 1.69239) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n2048/b1` | 1090.09 ± 332.284 (W 34.3142) | 6511.32 ± 2743.71 (W 10107.2) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1113.34 ± 303.552 (W 68.506) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 805.669 ± 221.136 (W 52.3843) | 12011 ± 13186.7 (W 9222.59) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 806.401 ± 281.431 (W 64.355) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.469277 ± 0.00828871 (W 0.0115184) | 2.31775 ± 0.259688 (W 0.0634797) | 🔵 colmat 4.94× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 33.2104 ± 0.539149 (W 0.161908) | 24.3902 ± 0.355787 (W 1.43312) | 🔴 colmat 1.36× slower than `lapack-openblas` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 44.7201 ± 0.541331 (W 0.201494) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 793.326 ± 17.2451 (W 42.5563) | 1793.4 ± 144.823 (W 53.6636) | 🔵 colmat 2.26× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 1362.53 ± 204.523 (W 396.329) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 181.05 ± 8.0131 (W 1.88441) | 48408.9 ± 2774.8 (W 3255.53) | 🔵 colmat 267.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 195.404 ± 2.30184 (W 2.45117) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 97.6628 ± 1.14569 (W 6.68293) | 647.141 ± 23.5872 (W 12.8459) | 🔵 colmat 6.63× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 129.299 ± 13.2421 (W 10.3282) | 858.603 ± 2.36025 (W 2537) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 74.1775 ± 4.44509 (W 2.29513) | 494.098 ± 244.506 (W 1308.9) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 94.4728 ± 0.140441 (W 0.722239) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 106.354 ± 2.09747 (W 2.20382) | 8912.38 ± 10776.4 (W 3734.46) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n2048/b1 [api-inclusive]` | 135.242 ± 0.647834 (W 2.82583) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 92.1682 ± 3.03708 (W 3.59094) | 471.459 ± 17.153 (W 63.7023) | 🔵 colmat 5.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n2048/b1` | 72.5805 ± 1.11008 (W 0.733201) | 303.423 ± 60.0876 (W 177.608) | 🔵 colmat 4.18× faster than `lapack-openblas` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1 [api-inclusive]` | 89.818 ± 3.62873 (W 0.975457) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n2048/b1` | 1932.44 ± 566.63 (W 328.931) | 24878.2 ± 9646.31 (W 15201.8) | 🔵 colmat 12.87× faster than `lapack-openblas` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 2422.28 ± 167.91 (W 300.499) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 1294.83 ± 94.3107 (W 113.092) | 27908.2 ± 12662 (W 15655.3) | 🔵 colmat 21.55× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 1902.18 ± 104.938 (W 195.826) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.680858 ± 0.0255605 (W 0.0211102) | 2.56146 ± 0.479044 (W 0.0227296) | 🔵 colmat 3.76× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-tall, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.16193 ± 0.00503672 (W 0.00298633) | 3.87949 ± 0.00609172 (W 0.00555099) | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.18159 ± 0.0279265 (W 0.00475921) | 5.90326 ± 0.00908279 (W 0.0035338) | 🔵 colmat 1.86× faster than `lapack-openblas` |  |
| `lu/2048x128/b1` | 1.21121 ± 0.0106554 (W 0.0123813) | 1.55887 ± 0.00751018 (W 0.00580543) | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.25477 ± 0.00852983 (W 0.0107242) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 6.26113 ± 0.00100692 (W 0.00482467) | 11.497 ± 0.0493306 (W 0.0508319) | 🔵 colmat 1.84× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 7.30203 ± 0.188374 (W 0.0997241) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.04463 ± 8.55599e-05 (W 0.001552) | 5.50408 ± 0.00432254 (W 0.0414139) | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 8.9022 ± 0.0921106 (W 0.0397329) | 17.2254 ± 0.643012 (W 0.113416) | 🔵 colmat 1.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.95235 ± 0.0704328 (W 0.0519444) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 3.94167 ± 0.0206871 (W 0.0184374) | 8.00276 ± 0.0915866 (W 0.0606489) | 🔵 colmat 2.03× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 3.94029 ± 0.00819537 (W 0.0189579) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.13492 ± 0.00876388 (W 0.0441771) | 1.3604 ± 0.0341469 (W 0.024583) | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.13751 ± 0.0440648 (W 0.0484125) | 3.38503 ± 0.000779232 (W 0.00535545) | 🔵 colmat 2.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.07888 ± 0.0392543 (W 0.0102187) | 1.1537 ± 0.0711349 (W 21.5044) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.39461 ± 0.026269 (W 0.0144439) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 2.81951 ± 0.0528845 (W 0.0542745) | 14.5504 ± 0.0153577 (W 0.060062) | 🔵 colmat 5.16× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.67738 ± 0.301904 (W 0.0720717) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 2.24647 ± 0.0206228 (W 0.0158923) | 12.2492 ± 1.01861 (W 0.00774035) | 🔵 colmat 5.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 6.10028 ± 0.0665953 (W 0.113341) | 30.4098 ± 1.82298 (W 1.1586) | 🔵 colmat 4.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.42493 ± 0.172485 (W 0.059222) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 3.98387 ± 0.0209268 (W 0.0577963) | 15.1304 ± 0.4406 (W 0.0301378) | 🔵 colmat 3.80× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.11321 ± 0.180483 (W 0.0220834) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.965221 ± 0.00724714 (W 0.0159444) | 1.84981 ± 0.517167 (W 0.0208002) | 🔵 colmat 1.92× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 0.977664 ± 0.0011837 (W 0.0170524) | 3.93623 ± 0.292297 (W 0.0131102) | 🔵 colmat 4.03× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 1.3005 ± 0.0234703 (W 0.00528696) | 1.4139 ± 0.0619822 (W 0.0197363) | 🔵 colmat 1.09× faster than `lapack-openblas` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.64199 ± 0.0122704 (W 0.0071465) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.11313 ± 0.036102 (W 0.0186805) | 16.0999 ± 0.509966 (W 0.110187) | 🔵 colmat 5.17× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.79197 ± 0.131656 (W 0.0400266) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.52583 ± 0.028104 (W 0.0339855) | 12.3754 ± 0.216361 (W 0.0435321) | 🔵 colmat 4.90× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 6.34047 ± 0.0613224 (W 0.04495) | 35.2622 ± 8.2683 (W 4.09273) | 🔵 colmat 5.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.57305 ± 0.00540583 (W 0.0771296) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.30398 ± 0.207525 (W 0.0370227) | 15.3453 ± 0.0408687 (W 0.0200511) | 🔵 colmat 3.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.33407 ± 0.196692 (W 0.0367828) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.50472 ± 0.0211616 (W 0.00573063) | 1.89512 ± 0.125161 (W 0.00899645) | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.54015 ± 0.117766 (W 0.00614362) | 4.9295 ± 0.14242 (W 0.030838) | 🔵 colmat 3.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.6034 ± 0.00275489 (W 0.00624494) | 1.73739 ± 0.0509654 (W 0.0662652) | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.92858 ± 0.0159248 (W 0.00437553) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 4.02346 ± 0.32175 (W 0.0246821) | 17.8303 ± 1.32851 (W 0.150076) | 🔵 colmat 4.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 5.69714 ± 0.450177 (W 0.0189882) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 3.01713 ± 0.087648 (W 0.0674629) | 12.8407 ± 0.32368 (W 0.19055) | 🔵 colmat 4.26× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 7.66682 ± 0.34153 (W 0.0359371) | 39.2545 ± 5.72854 (W 1.67973) | 🔵 colmat 5.12× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 7.85716 ± 0.274505 (W 0.0264225) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.95473 ± 0.0671419 (W 0.0120817) | 17.9568 ± 0.905063 (W 0.727904) | 🔵 colmat 3.62× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 5.0608 ± 0.0167804 (W 0.0180569) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.99562 ± 0.0298477 (W 0.108163) | 3.05397 ± 0.252086 (W 0.110759) | 🔴 colmat 1.31× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.95124 ± 0.0151307 (W 0.00645889) | 4.85201 ± 0.109481 (W 0.0151242) | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `lu/2048x128/b1` | 2.28332 ± 0.0741663 (W 0.0128536) | 2.11941 ± 0.179394 (W 0.0936608) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 2.62761 ± 0.0261849 (W 0.013859) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 7.18155 ± 0.123669 (W 0.0606657) | 64.1523 ± 62.0068 (W 0.35838) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 9.66603 ± 0.659978 (W 0.0207035) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 4.97099 ± 0.240781 (W 0.0119447) | 21.7803 ± 12.6755 (W 1.46488) | 🔵 colmat 4.38× faster than `lapack-openblas` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 11.488 ± 0.0770824 (W 0.0212701) | 45.357 ± 0.77533 (W 2.11485) | 🔵 colmat 3.95× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 12.2666 ± 0.0152417 (W 0.0279592) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 7.32104 ± 0.165208 (W 0.167254) | 23.6478 ± 11.0763 (W 0.787495) | 🔵 colmat 3.23× faster than `lapack-openblas` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.46429 ± 0.312607 (W 0.116319) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 1.53513 ± 0.0023879 (W 0.00305172) | 1.80745 ± 0.0195317 (W 0.00436164) | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/128x2048/b1 [api-inclusive]` | 1.61891 ± 0.0259855 (W 0.034891) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 3.29213 ± 0.00570918 (W 0.00210649) | 8.69286 ± 0.000591141 (W 0.0373798) | 🔵 colmat 2.64× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 3.31376 ± 0.00978919 (W 0.00494878) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 3.11439 ± 0.00284045 (W 0.00137239) | 8.35755 ± 0.00876035 (W 0.0458358) | 🔵 colmat 2.68× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 9.25793 ± 0.01316 (W 0.0689653) | 25.9718 ± 0.0247664 (W 0.0801707) | 🔵 colmat 2.81× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.29516 ± 0.035163 (W 0.0386304) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.36988 ± 0.010654 (W 0.0326394) | 12.6658 ± 0.121551 (W 0.0498894) | 🔵 colmat 2.90× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.36986 ± 0.0027068 (W 0.00515538) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.324218 ± 0.0120505 (W 0.0106261) | 1.67198 ± 0.0292297 (W 0.0236074) | 🔵 colmat 5.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.538138 ± 0.0198223 (W 0.00820379) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/128x2048/b1` | 0.650339 ± 0.00206829 (W 0.0271923) | 27.5755 ± 11.6566 (W 0.404697) | 🔵 colmat 42.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 0.977543 ± 0.0241229 (W 0.0102215) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.575854 ± 0.00754554 (W 0.0158879) | 17.6138 ± 0.0068653 (W 0.289903) | 🔵 colmat 30.59× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 6.04348 ± 0.115263 (W 0.0510832) | 52.7307 ± 11.2987 (W 5.70126) | 🔵 colmat 8.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.46411 ± 0.113647 (W 0.114602) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.18566 ± 0.110764 (W 0.0328252) | 23.2997 ± 0.508366 (W 0.542277) | 🔵 colmat 5.57× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.20313 ± 0.128004 (W 0.0433665) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.351089 ± 0.00279802 (W 0.00349764) | 1.38155 ± 0.0946272 (W 0.0662736) | 🔵 colmat 3.94× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.592205 ± 0.00286944 (W 0.00318361) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.644073 ± 0.000673166 (W 0.00642956) | 39.1098 ± 24.4046 (W 4.67542) | 🔵 colmat 60.72× faster than `lapack-openblas` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.02116 ± 0.015714 (W 0.00367241) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.575433 ± 0.000544472 (W 0.00683788) | 20.7145 ± 0.015108 (W 0.159918) | 🔵 colmat 36.00× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 6.34103 ± 0.0436836 (W 0.0441631) | 51.5856 ± 4.81141 (W 1.50677) | 🔵 colmat 8.14× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.6124 ± 0.048627 (W 0.023163) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.37024 ± 0.0606203 (W 0.0236146) | 24.4198 ± 0.0875745 (W 0.801405) | 🔵 colmat 5.59× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.4161 ± 0.0372426 (W 0.026259) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.482959 ± 0.000147785 (W 0.00438545) | 1.75642 ± 0.0653466 (W 0.0261813) | 🔵 colmat 3.64× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.847052 ± 0.00287722 (W 0.00561272) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.734765 ± 0.0122499 (W 0.00426116) | 37.5877 ± 17.4418 (W 0.87746) | 🔵 colmat 51.16× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.29302 ± 0.0070145 (W 0.0061297) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.643818 ± 0.00600899 (W 0.00314685) | 24.9156 ± 2.49754 (W 0.534449) | 🔵 colmat 38.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 7.53778 ± 0.0528209 (W 0.0155645) | 67.5867 ± 6.35673 (W 3.39808) | 🔵 colmat 8.97× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 7.87069 ± 0.113118 (W 0.037321) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 5.10243 ± 0.151235 (W 0.0263479) | 32.2762 ± 0.480617 (W 0.0248028) | 🔵 colmat 6.33× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 5.30748 ± 0.239783 (W 0.0370263) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.908073 ± 0.019304 (W 0.0922387) | 1.81873 ± 0.328267 (W 0.0147028) | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.39312 ± 0.000410122 (W 0.00630495) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 1.15271 ± 0.0969217 (W 0.00431069) | 41.9217 ± 12.6296 (W 0.979906) | 🔵 colmat 36.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.85953 ± 0.278163 (W 0.00680949) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/128x2048/b1` | 0.973582 ± 0.0187892 (W 0.00361841) | 31.7221 ± 0.170891 (W 0.740647) | 🔵 colmat 32.58× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 11.5617 ± 0.0286159 (W 0.0292806) | 76.5195 ± 3.41297 (W 541.381) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 12.3347 ± 0.0901872 (W 0.0390726) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 7.25902 ± 0.214991 (W 0.0166027) | 39.1188 ± 2.32717 (W 0.973215) | 🔵 colmat 5.39× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.54912 ± 0.0134683 (W 0.0138102) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 10.9727 ± 0.150501 (W 0.0516036) | 11.3408 ± 0.0379278 (W 0.0317709) | · |  |
| `cholesky/n1023/b1 [api-inclusive]` | 15.1091 ± 0.799746 (W 0.0721145) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 11.6776 ± 0.000801152 (W 0.0504219) | 10.9816 ± 0.0399628 (W 0.0717124) | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 10.495 ± 0.0189802 (W 0.0119281) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 249.191 ± 0.667621 (W 0.185409) | 204.168 ± 0.170501 (W 0.469256) | 🔴 colmat 1.22× slower than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 253.841 ± 0.717559 (W 0.432775) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 248.299 ± 0.179798 (W 0.491268) | 205.535 ± 0.784888 (W 0.653576) | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 253.123 ± 0.908174 (W 0.429761) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 106.723 ± 0.257948 (W 0.0740824) | 457.276 ± 6.71407 (W 0.0974912) | 🔵 colmat 4.28× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 102.606 ± 1.2802 (W 0.896081) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 108.116 ± 0.327533 (W 0.0549949) | 472.001 ± 0.174435 (W 0.115891) | 🔵 colmat 4.37× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 104.952 ± 0.314831 (W 0.591731) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 19.6944 ± 0.119554 (W 0.0444009) | 21.819 ± 0.299301 (W 0.0657489) | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 26.1595 ± 0.0714871 (W 0.116731) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.535 ± 0.00823638 (W 0.053551) | 21.4542 ± 0.0482636 (W 0.0575741) | · |  |
| `lu/n1025/b1 [api-inclusive]` | 25.7493 ± 0.13857 (W 0.150665) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 93.0196 ± 0.305122 (W 0.168498) | 129.658 ± 0.219724 (W 0.390559) | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 99.4662 ± 0.529174 (W 0.316804) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 99.3319 ± 0.0192694 (W 0.100939) | 129.24 ± 0.32311 (W 0.14187) | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 104.911 ± 0.101718 (W 0.551688) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 37.936 ± 0.288507 (W 0.0943381) | 50.9627 ± 0.0682549 (W 0.0946284) | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 40.185 ± 0.0629014 (W 0.0740665) | 51.388 ± 0.153723 (W 0.154919) | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n1023/b1` | 19.4349 ± 0.0130086 (W 0.0324396) | 20.6786 ± 0.226967 (W 0.087691) | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 26.3938 ± 0.0749229 (W 0.140214) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.4099 ± 0.0207055 (W 0.0567231) | 20.5379 ± 0.0211312 (W 0.055165) | · |  |
| `solve/n1025/b1 [api-inclusive]` | 25.6717 ± 0.132561 (W 0.17326) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 441.439 ± 0.702105 (W 0.785581) | 446.353 ± 0.313663 (W 1.21371) | · |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 455.297 ± 1.11056 (W 1.66584) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 440.492 ± 3.02714 (W 0.731734) | 448.627 ± 0.0766879 (W 1.09969) | · |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 453.976 ± 3.61101 (W 1.15259) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 189.94 ± 0.0922138 (W 0.267893) | 183.073 ± 0.0256347 (W 0.513342) | · |  |
| `svd_values/n1023/b1 [api-inclusive]` | 191.518 ± 1.95881 (W 0.489913) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 181.601 ± 0.060768 (W 0.431724) | 188.774 ± 0.110407 (W 0.668479) | · |  |
| `svd_values/n1025/b1 [api-inclusive]` | 181.582 ± 0.596757 (W 0.4117) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.112262 ± 0.000254558 (W 0.00119915) | 0.284559 ± 0.00784959 (W 0.001936) | 🔵 colmat 2.53× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.112979 ± 0.00485217 (W 0.00585023) | 0.289152 ± 0.00254276 (W 0.00331664) | 🔵 colmat 2.56× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka-boundary, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.06253 ± 0.00642548 (W 0.145149) | 4.54847 ± 0.47429 (W 0.0434174) | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 5.01949 ± 0.00218284 (W 0.064465) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 2.98871 ± 0.0399416 (W 0.0586543) | 4.10125 ± 0.00454811 (W 0.131852) | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 4.42559 ± 0.0400491 (W 0.0420905) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 60.181 ± 0.0935891 (W 0.84275) | 104.379 ± 0.302308 (W 0.907994) | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 63.1219 ± 0.28703 (W 1.6264) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 59.667 ± 0.206112 (W 0.360949) | 105.666 ± 0.109335 (W 0.689321) | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 63.1715 ± 0.246917 (W 1.82579) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 19.6887 ± 0.148398 (W 0.0732487) | 1757.88 ± 5.56391 (W 0.462378) | 🔵 colmat 89.28× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 24.518 ± 0.0322794 (W 0.24826) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 16.6806 ± 0.266574 (W 0.0627525) | 1783.72 ± 5.16927 (W 0.350877) | 🔵 colmat 106.93× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 22.0935 ± 0.135567 (W 0.120082) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 7.27026 ± 0.0947467 (W 0.139953) | 9.26102 ± 0.264681 (W 0.268491) | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 14.8379 ± 0.265244 (W 0.26995) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 7.56844 ± 0.0208151 (W 0.201909) | 10.1801 ± 0.0656648 (W 0.289923) | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 14.6968 ± 0.151786 (W 0.675626) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 16.567 ± 1.33202 (W 0.850674) | 60.2049 ± 0.801667 (W 0.566105) | 🔵 colmat 3.63× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 25.2825 ± 0.104606 (W 0.305816) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 17.0216 ± 0.0900076 (W 0.593325) | 60.5959 ± 0.825633 (W 0.905529) | 🔵 colmat 3.56× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 25.2816 ± 0.25848 (W 0.376608) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 9.47356 ± 0.0428782 (W 0.446157) | 28.1464 ± 0.164265 (W 0.54094) | 🔵 colmat 2.97× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 9.88064 ± 0.630697 (W 0.479683) | 28.0438 ± 0.47936 (W 0.310588) | 🔵 colmat 2.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 6.47832 ± 0.00336583 (W 0.135167) | 9.50749 ± 0.151471 (W 0.241137) | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.644 ± 0.6632 (W 0.351472) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 6.49897 ± 0.0400618 (W 0.120478) | 9.4693 ± 0.0825971 (W 0.173409) | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `solve/n1025/b1 [api-inclusive]` | 14.9299 ± 0.115039 (W 0.147572) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 145.002 ± 1.0168 (W 1.80626) | 277.027 ± 0.205806 (W 1.17438) | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 156.954 ± 1.49927 (W 1.70565) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 145.837 ± 0.495064 (W 1.29507) | 279.098 ± 2.89868 (W 0.612549) | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 159.14 ± 0.475886 (W 1.46034) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 75.3514 ± 0.0112635 (W 0.309261) | 127.999 ± 0.681254 (W 0.212713) | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 77.7666 ± 2.0124 (W 5.09799) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 74.3354 ± 0.147949 (W 0.457336) | 131.759 ± 0.171887 (W 0.312327) | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 78.3401 ± 1.01838 (W 2.44915) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.0983715 ± 0.000191626 (W 0.00188124) | 0.285745 ± 0.00148139 (W 0.00394398) | 🔵 colmat 2.90× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.09794 ± 0.000659024 (W 0.00218068) | 0.293535 ± 0.000354968 (W 0.0067659) | 🔵 colmat 3.00× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.82755 ± 0.296854 (W 0.143546) | 5.42188 ± 1.98461 (W 0.0530791) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 5.819 ± 0.58447 (W 0.326999) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 3.36189 ± 0.0277271 (W 0.0438924) | 4.13539 ± 0.0785829 (W 0.057689) | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 6.47889 ± 2.12485 (W 1.07522) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 60.928 ± 3.68026 (W 2.62486) | 107.149 ± 14.7711 (W 2.88707) | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 69.406 ± 2.53734 (W 2.30263) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1025/b1` | 63.2045 ± 1.41685 (W 2.36582) | 107.639 ± 13.8526 (W 2.18617) | 🔵 colmat 1.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 71.7833 ± 2.79963 (W 2.32217) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1023/b1` | 22.3711 ± 0.0207175 (W 0.0363027) | 1429.07 ± 848.727 (W 2.3285) | 🔵 colmat 63.88× faster than `lapack-openblas` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 26.7876 ± 0.110153 (W 0.104544) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 18.9777 ± 0.473155 (W 0.0582656) | 1340.67 ± 1019.94 (W 0.958708) | 🔵 colmat 70.64× faster than `lapack-openblas` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 24.1817 ± 0.272423 (W 0.126588) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 8.63261 ± 0.282503 (W 0.0782658) | 11.6604 ± 1.96461 (W 0.439471) | 🔵 colmat 1.35× faster than `lapack-openblas` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 14.3225 ± 0.280405 (W 0.0810938) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 8.73745 ± 0.164526 (W 0.0507076) | 12.683 ± 0.322714 (W 0.226946) | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 13.037 ± 0.743056 (W 0.0895151) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1023/b1` | 15.3518 ± 1.19263 (W 0.320616) | 83.1494 ± 13.9022 (W 6.25361) | 🔵 colmat 5.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 24.4799 ± 0.552901 (W 0.196809) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 14.7314 ± 1.29943 (W 0.336916) | 82.405 ± 10.6463 (W 5.80766) | 🔵 colmat 5.59× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 23.4327 ± 0.281503 (W 0.212261) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 10.7426 ± 0.723261 (W 0.223619) | 36.7723 ± 3.28797 (W 2.29299) | 🔵 colmat 3.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 9.9942 ± 0.203126 (W 0.263411) | 40.8235 ± 4.35218 (W 1.11312) | 🔵 colmat 4.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 7.48409 ± 0.0250606 (W 0.038392) | 11.9602 ± 0.683859 (W 0.20309) | 🔵 colmat 1.60× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 14.7948 ± 0.736934 (W 0.0839251) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 8.05514 ± 0.160551 (W 0.186816) | 12.2174 ± 0.749016 (W 0.209199) | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 15.1756 ± 0.702582 (W 0.0946105) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1023/b1` | 163.756 ± 6.1526 (W 1.45913) | 295.319 ± 1.3548 (W 4.70272) | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 170.626 ± 3.83228 (W 2.39462) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 165.153 ± 5.48394 (W 1.42407) | 273.859 ± 12.7155 (W 6.37117) | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 169.138 ± 5.12536 (W 1.69449) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 95.738 ± 1.6099 (W 2.03128) | 133.097 ± 0.514236 (W 0.866512) | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 95.0833 ± 0.229069 (W 2.28214) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 95.2878 ± 0.309381 (W 2.12238) | 135.82 ± 0.182514 (W 0.553722) | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 95.7564 ± 1.9326 (W 0.87899) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.119837 ± 0.00592202 (W 0.00451745) | 0.283952 ± 0.0120505 (W 0.0038811) | 🔵 colmat 2.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.121204 ± 0.00105571 (W 0.00392317) | 0.288185 ± 0.00136047 (W 0.00440694) | 🔵 colmat 2.38× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 4.79989 ± 0.0552378 (W 0.0351018) | 4.59804 ± 0.660392 (W 0.125062) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 6.6088 ± 0.161334 (W 0.0135743) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 4.35927 ± 0.049407 (W 0.0342451) | 4.36129 ± 0.470464 (W 0.295338) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 5.89037 ± 0.0530627 (W 0.0340844) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 95.836 ± 3.1973 (W 0.296607) | 154.098 ± 1.81905 (W 4.84484) | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 94.5169 ± 2.34018 (W 6.20609) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 94.5927 ± 4.04543 (W 0.669527) | 153.014 ± 1.12473 (W 3.31275) | 🔵 colmat 1.62× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 108.489 ± 0.646955 (W 6.06893) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 34.4951 ± 0.978901 (W 0.153643) | 2381.57 ± 3.06103 (W 42.9982) | 🔵 colmat 69.04× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 39.3857 ± 3.25698 (W 0.0804105) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1025/b1` | 30.0892 ± 0.684998 (W 0.0739197) | 2661.18 ± 365.906 (W 1514.13) | 🔵 colmat 88.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 34.1309 ± 1.48528 (W 0.140874) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1023/b1` | 10.77 ± 0.468814 (W 0.0942052) | 30.0636 ± 1.40159 (W 2.09695) | 🔵 colmat 2.79× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 14.7367 ± 0.667299 (W 0.0917985) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1025/b1` | 11.4862 ± 0.94778 (W 0.302283) | 34.1956 ± 1.37948 (W 0.650933) | 🔵 colmat 2.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.0003 ± 0.426301 (W 0.114219) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 19.5695 ± 0.62839 (W 0.643916) | 111.834 ± 0.462781 (W 3.04734) | 🔵 colmat 5.71× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 28.1859 ± 0.325131 (W 0.247867) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 22.6926 ± 2.27499 (W 1.37858) | 112.534 ± 0.212756 (W 5.2265) | 🔵 colmat 4.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 26.6906 ± 0.0424533 (W 0.205107) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 16.0445 ± 2.59446 (W 0.56378) | 55.2044 ± 0.243558 (W 3.69216) | 🔵 colmat 3.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 15.3034 ± 2.40819 (W 0.570438) | 57.7701 ± 2.48685 (W 3.37677) | 🔵 colmat 3.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 9.56212 ± 0.333431 (W 0.069597) | 40.6484 ± 0.570095 (W 3.46206) | 🔵 colmat 4.25× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 16.9149 ± 0.035274 (W 0.0993233) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 9.30749 ± 0.15843 (W 0.0209291) | 37.8567 ± 1.64565 (W 3.09158) | 🔵 colmat 4.07× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 17.0004 ± 0.310838 (W 0.218942) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 211.695 ± 0.306932 (W 4.07794) | 349.003 ± 11.7327 (W 4.48138) | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 211.396 ± 5.41621 (W 2.39974) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 220.232 ± 3.305 (W 5.48448) | 364.274 ± 1.28255 (W 1.70624) | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 220.309 ± 5.75806 (W 2.30829) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 145.597 ± 7.70738 (W 5.06605) | 162.819 ± 13.7163 (W 3.6183) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1023/b1 [api-inclusive]` | 149.544 ± 5.76544 (W 12.3623) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 157.542 ± 10.3605 (W 9.83486) | 155.278 ± 1.18101 (W 3.81783) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 138.361 ± 7.38515 (W 7.45441) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.167556 ± 0.00429285 (W 0.00839554) | 0.281577 ± 0.00339341 (W 0.0043125) | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.159988 ± 0.0108746 (W 0.0131554) | 0.290249 ± 0.00165817 (W 0.00421409) | 🔵 colmat 1.81× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 6.46103 ± 0.416275 (W 0.0436213) | 6.70088 ± 0.477862 (W 0.0499531) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 9.21268 ± 0.179252 (W 0.0667012) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 6.30432 ± 0.12197 (W 0.0335007) | 6.98285 ± 0.0450363 (W 0.0262392) | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 8.16819 ± 0.187489 (W 0.267804) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 164.843 ± 5.09471 (W 0.967421) | 233.177 ± 3.7778 (W 7.00911) | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 188.117 ± 0.573395 (W 4.3285) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 164.823 ± 6.04121 (W 0.68238) | 251.997 ± 28.0339 (W 11.8772) | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 187.727 ± 1.47333 (W 3.19705) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 60.5303 ± 0.136008 (W 1.95982) | 4428.74 ± 1346.01 (W 1280.91) | 🔵 colmat 73.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 59.8921 ± 0.499973 (W 0.8899) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 54.3809 ± 6.3862 (W 0.81528) | 1639.35 ± 528.514 (W 1100.79) | 🔵 colmat 30.15× faster than `lapack-openblas` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 52.528 ± 0.136081 (W 0.56049) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 18.2144 ± 0.199586 (W 0.791068) | 77.8426 ± 4.30501 (W 1.95347) | 🔵 colmat 4.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1023/b1 [api-inclusive]` | 20.8606 ± 0.018587 (W 0.343907) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 19.1891 ± 0.345172 (W 0.284464) | 76.1622 ± 0.512367 (W 0.390279) | 🔵 colmat 3.97× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 20.749 ± 1.48229 (W 0.273013) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1023/b1` | 28.4213 ± 0.309363 (W 1.44999) | 135.015 ± 16.1297 (W 3.13599) | 🔵 colmat 4.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 31.5883 ± 0.126642 (W 0.932626) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 24.3759 ± 0.122008 (W 0.35981) | 152.32 ± 5.26363 (W 10.2556) | 🔵 colmat 6.25× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 29.9727 ± 0.649504 (W 0.915836) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 25.799 ± 2.6532 (W 0.750505) | 79.1205 ± 1.33682 (W 2.9319) | 🔵 colmat 3.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 27.2045 ± 0.662001 (W 2.05712) | 80.0956 ± 1.54041 (W 2.66694) | 🔵 colmat 2.94× faster than `lapack-openblas` |  |
| `solve/n1023/b1` | 17.2178 ± 0.620207 (W 0.511604) | 107.01 ± 6.8178 (W 6.08099) | 🔵 colmat 6.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 22.1656 ± 0.0966085 (W 0.464458) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 17.5596 ± 0.287407 (W 0.0905421) | 121.358 ± 8.27935 (W 8.36176) | 🔵 colmat 6.91× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 21.3447 ± 0.122645 (W 0.336008) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 299.941 ± 5.65777 (W 3.42959) | 9576.72 ± 8154.39 (W 8015.33) | 🔵 colmat 31.93× faster than `lapack-openblas` (marginal: spread 0.88 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 316.788 ± 10.7056 (W 8.29717) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 315.507 ± 1.24259 (W 6.04464) | 4050.04 ± 5072.86 (W 6358.97) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 330.014 ± 1.03093 (W 12.7284) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 201.967 ± 0.313381 (W 1.34036) | 222.312 ± 1.56113 (W 847.701) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) |  |
| `svd_values/n1023/b1 [api-inclusive]` | 195.523 ± 8.7075 (W 4.00049) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 226.972 ± 25.2561 (W 11.1633) | 210.781 ± 16.2598 (W 18.6961) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 196.905 ± 0.903091 (W 3.75414) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.202447 ± 0.02153 (W 0.013794) | 0.278466 ± 0.0042087 (W 0.00465117) | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.191141 ± 0.000849942 (W 0.0126591) | 0.287864 ± 0.00320178 (W 0.00138743) | 🔵 colmat 1.51× faster than `lapack-openblas` |  |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.
