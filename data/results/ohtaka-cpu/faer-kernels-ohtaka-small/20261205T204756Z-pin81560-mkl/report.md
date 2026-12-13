# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `7ffcea81a0e385f9b3136590c579daeae7567b7c`
- toolkit commit: `33bf3a3c8677992558c1a7a99e5b98b6a8553172`
- measured binary SHA-256: `e130f02902d99defb2b93494470cb82411ba9967b712325b20feb8f891208ccd`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-05T21:54:15.142913Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-mkl --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261205T204756Z-pin81560-mkl/`

## What was measured

- **Workload** — Direct calls into one faer revision: square and rectangular dense matrices, C (row-major) and F (column-major) order, `f64` and `c64`. A shape is `N` for square, `MxN` for rectangular, or `MxKxN` for `gemm`, which is a three-index operation and cannot be written as two. Sizes are the matrix dimensions, not a memory budget, so a case name says exactly what was factored. `gemm` measures `linalg::matmul::matmul` into a caller-prepared destination with `Accum::Replace`; there is no operator path, so one shape is one work.
  Source: The fork's own public API (`faer/src/linalg`): `matmul`, the QR factor and composite, `upgrade_householder_factor`, the block/sequence Householder apply, LU and full-pivot LU, Cholesky, triangular solve, solve, thin SVD, singular values and the symmetric/nonsymmetric eigensolvers. Inputs are seeded from the case, so `verify` and `run` measure the same matrices and a rerun is reproducible.
  Known blind spot: ohtaka-cpu only. NOT L3-LOCAL: on the ohtaka-cpu profile the L3 domains are 4 CPUs each (32 of them), so no thread row above 1T sits in one L3 domain, unlike the evo2 profile's one-domain cells. 16T spans 4 L3 domains (the fewest that give 16 CPUs; NUMA node 0), 32T 8, 64T 16 and 128T 32, each whole, with the recorder pinned outside them for the rows below 128T. Read these cells as N threads over N/4 private 16 MiB caches, not as a shared-L3 measurement; the sets can be checked against the node's cache topology with `python3 scripts/cpu_sets.py check ohtaka-cpu` on a compute node (#143; it was run there and agreed with these sets; CI runs it only against a synthetic 32x4 topology, so on a real node it is run by hand).
  Known blind spot: ohtaka-fat L3 layout (colmat-benchmark#101, #156): 4 sockets of 28 cores, one 39424 KiB L3 per socket (4 domains of 28 CPUs, one per NUMA node; node k = CPUs that are k mod 4). Rows below 112T are NUMA-symmetric over nodes 0-2 (colmat-benchmark#170): 16T is 6/5/5 cores of nodes 0/1/2, 32T 11/11/10, 64T 22/21/21, 112T every core (28 per node), so every row below 112T spans three L3 domains and none is L3-local. Pages recorded before #170 used a different definition (16T 16/0/0/0, 32T 28/4/0/0, 64T 28/28/8/0) and are not comparable at 32T and 64T. The CPUs are named one by one in the profile's thread_rows because the numbering interleaves the sockets. The observing side runs in NUMA node 3, which no row below 112T measures.
  Known blind spot: ohtaka-fat machine state and arm: the node exposes cpufreq, so turbo and governor are recorded by the run instead of declared. BOOST IS ON for ohtaka-fat runs and they are not comparable with a boost-off run: the node exposes `intel_pstate/no_turbo` = 0, an unprivileged job cannot switch it off, and the recorder is started with `FBENCH_ALLOW_BOOST=1`, which prints the warning, keeps the raw switch in `host.power` and records the deviation instead of refusing (the same condition the 2026-11-22 ohtaka-fat pages were recorded under; docs/benchmark-set.md requires no power state). A boost-off comparison needs the operator to turn the switch off and another run. MKL is the only arm on this profile (an Intel host is compared with the library an Intel user links; #156), so a run on it measures the colmat fork and MKL only, again without the upstream faer row. The 112T row measures every core and has no observer CPU; it is declared per row (observer empty) and the run records observer unavailable for the whole invocation, which says nothing about the rows below 112T that did have one.
  Known blind spot: Only the faer entry points are measured. tlinalg's packing, batch loop and lane policy, tenferro's tensor construction and dtype dispatch, and the small-`m` decode-projection shapes are other repositories' rows (tlinalg-benchmark, tenferro-benchmark).
  Known blind spot: Vendor C-order cells use CBLAS/LAPACKE row-major entry points. Workspace allocation or layout conversion internal to those APIs remains timed; these are not prepared-column-major or transpose measurements.
  Known blind spot: `gemm` covers the tall class's two Householder legs (a 16-wide basis and a 240-column target over 4096 rows: the reduction and the write-back) beside a vendor `?gemm` on the same leg. A single leg beside a vendor gemm is a diagnostic reference, not the equivalent implementation of the whole update, and the row is labelled accordingly.
  Known blind spot: `householder_apply` measures block apply and the one-block sequence form as two distinct rows, labelled with basis width min(m,n) and target width n. QR fixture preparation is outside timing. Independently varied basis/target widths and multi-panel sequences are not covered.
  Known blind spot: Allocation performed inside the measured call stays inside the clock. The fork's two row splits allocate their partial buffers inside the public call, and the public scratch function does not expose them; the campaign reports that as it is instead of changing faer's API to make the boundary look cleaner.
  Known blind spot: `cholesky`, `eigh`, `solve` and `triangular_solve` are measured on square shapes only: the matrix they factor or solve with is square by definition (self-adjoint for the first two, a triangular factor for the last). `lu` and `full_piv_lu` are not gated that way -- they take the declared rectangular shapes too, with `min(m, n)` pivots and a trapezoidal `L` or `U`, which is what `dgetrf` does as well -- so a rectangular LU cell is measured in both orders beside its square one.
  Known blind spot: BLIS, sparse, iterative and GPU arms are later declarations, not machinery built now.
  Known blind spot: A vendor arm records the library it linked. Only OpenBLAS reports the kernel its runtime dispatched to; MKL names no kernel and no processor count, so its manifest leaves both empty rather than inferring them.
  Known blind spot: The upstream faer row is not measured on this profile: the 2-process-set budget (`--aa 2`) needs a 2-row arm, so only the colmat fork and the host's one vendor arm (OpenBLAS on ohtaka-cpu, MKL on ohtaka-fat) are measured. The upstream faer revision printed in the page header is the pinned baseline of the campaign, not a measured column.
  Known blind spot: Machine state on ohtaka-cpu (ohtaka-fat is in its own note): the ISSP ohtaka F1cpu compute node exposes no cpufreq interface, so boost and governor are unrecorded; the layout is 2 sockets, 8 NUMA nodes of 16 cores (node k = CPUs 16k..16k+15), SMT off, 16 MiB L3 per 4-core CCX.
  Known blind spot: ohtaka-cpu has no MKL arm (OpenBLAS only, a node-time budget decision, #156) and no SMT: this suite is measured there on one ISSP ohtaka F1cpu node with SMT off; at 128T every CPU is measured and no observer CPU exists (the run is recorded with an observer-unavailable caveat that covers the whole run, although the recorder was pinned to CPUs 64-127 for the rows up to 64T).
  Known blind spot: Coverage is the declared grid only (see `runs`): the twelve families the landing page compares (gemm, lu, cholesky, solve, qr_factor, qr, eigh, svd_thin, svd_values, full_piv_lu, triangular_solve, householder_apply) at the sizes and thread budgets of the ohtaka-cpu profile, f64 and F order only. `eig` (the non-symmetric eigensolver) and `upgrade_factor` are not declared: the harness implements neither for any row. Runs recorded before this declaration widened (colmat-benchmark#129) measured gemm, lu, cholesky and qr_factor only; their pages stay what they measured and are not a coverage claim for the other families.
  Known blind spot: `full_piv_lu` is declared on square shapes only, because its vendor route is LAPACK `?getc2`, which is square only (#133); the faer rows would take a rectangular shape, but a rectangular cell would have no vendor opponent. `?getc2` is also the unblocked, level-2 routine against colmat's blocked `full_piv_lu`, with no vendor-blocked alternative, so the vendor row does not scale with the thread budget the way the faer row does: that row measures the route, not a like-for-like algorithm (`fbench info` prints it as `route_difference.full_piv_lu`).
  Known blind spot: Rectangular shapes (the tall and wide populations) carry only the families defined on them: `lu`, `qr_factor`, `qr`, `svd_values`, `svd_thin`, and `householder_apply` on the tall shape. `cholesky`, `solve`, `triangular_solve`, `eigh` and `full_piv_lu` are square-only here and appear in the square populations alone; `householder_apply` is not declared on the wide shape, as in the zen5 suites. The `cholesky`/`eigh`/`solve`/`triangular_solve` sentence above describes the harness's gate; on this profile the declaration never reaches it.
  Known blind spot: `householder_apply`, `triangular_solve` and `full_piv_lu` vendor routes (`?larfb`/`?ormqr`, `?trsm`, `?getc2`) take the operands the faer rows built: reflectors, `T` (`?larft`) and the triangular factor are prepared outside timing, so the vendor row times the apply or solve alone, as the faer rows do (`docs/reliable-measurement.md`).
  Known blind spot: The boundary population is 1023 and 1025, the zen5 suites' 255/257 and 511/513 block-boundary diagnostic moved up to this suite's tier; it stays at or below 2048, which is this suite's ceiling. The 2047/2049 pair is not declared: 2049 would cross into the large suite's tier.
- **Rows** — one row per engine in every table below:
  - `colmat` — (undocumented in the suite declaration)
  - `lapack-mkl` — The same calls against Intel oneAPI MKL, linked from the installation `MKLROOT` names. One binary links one vendor library, so this row is measured by its own build of the harness and recorded as its own run; no page carries two vendor arms. The LP64 interface layer and the threading layer are pinned by the harness before the first MKL call, because MKL otherwise lets the environment choose them and the interface layer is an ABI.
    Identity: the MKL build recorded in this run's manifest (`providers[mkl]`)
    Caveat: MKL reports no dispatched-kernel name and no processor count, so its manifest records neither rather than inferring them. Its threading is vendor-owned, as for OpenBLAS.
    As measured: linked shared; mkl 2025.2; kernel not reported by the vendor

## Hardware

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u04n2`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16/0/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 32T: **allocated**, process allowed `0-31` (32 CPUs, per NUMA node 16/16/0/0/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 15 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.

Every timed cell matches a successful verification census, including operation variants.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.33%, worst 128.29% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 130 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 1.08%. A cell whose `±`, `!` or `p` is as large as the difference you are reading is not evidence of a regression.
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

## gemm-ohtaka, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 493.594 ± 0.529496 (W 1.0494) | 419.487 ± 5.15974 (W 0.897209) | 🔴 colmat 1.18× slower than `lapack-mkl` |  |

## gemm-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 47.8665 ± 0.0979074 (W 0.172879) | 80.6601 ± 0.455071 (W 1.46743) | 🔵 colmat 1.69× faster than `lapack-mkl` |  |

## gemm-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 30.2633 ± 0.217285 (W 0.150634) | 44.7331 ± 6.18466 (W 0.924038) | 🔵 colmat 1.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 30.5914 ± 1.97306 (W 0.125177) | 36.5981 ± 0.400746 (W 2.64185) | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 42.8953 ± 0.280407 (W 0.290666) | 56.3551 ± 6.31308 (W 3.50372) | 🔵 colmat 1.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 162.858 ± 0.972117 (W 1.44892) | 117.14 ± 0.936071 (W 0.6893) | 🔴 colmat 1.39× slower than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 138.072 ± 1.34432 (W 0.540687) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 2656.6 ± 10.8923 (W 10.9197) | 3044.76 ± 32.8999 (W 14.3303) | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `eigh/n2048/b1 [api-inclusive]` | 2698.67 ± 2.67075 (W 13.4592) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 3254.07 ± 23.688 (W 14.0609) | 6809.47 ± 33.0398 (W 14.988) | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3232.25 ± 8.07483 (W 13.1224) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 952.447 ± 1.25341 (W 2.60237) | 1471.69 ± 8.34051 (W 11.9734) | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 941.657 ± 10.3319 (W 2.47843) | 959.854 ± 3.53303 (W 6.3109) | · |  |
| `lu/n2048/b1` | 174.615 ± 0.291923 (W 0.274321) | 197.363 ± 0.276198 (W 2.59366) | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 202.02 ± 1.42328 (W 0.548162) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 1015.52 ± 12.3078 (W 7.99946) | 1615.51 ± 7.7984 (W 13.0006) | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `qr/n2048/b1 [api-inclusive]` | 1026.78 ± 17.64 (W 9.82364) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 381.816 ± 2.16364 (W 3.57375) | 622.543 ± 7.69226 (W 3.26481) | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `solve/n2048/b1` | 166.885 ± 1.79941 (W 0.576487) | 188.22 ± 1.56189 (W 0.812302) | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `solve/n2048/b1 [api-inclusive]` | 189.192 ± 1.38462 (W 0.304834) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 7076.76 ± 18.0219 (W 9.51263) | 8996.76 ± 282.514 (W 25.8287) | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_thin/n2048/b1 [api-inclusive]` | 6535.71 ± 263.465 (W 417.593) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 4999.62 ± 79.8265 (W 9.31953) | 6270.17 ± 57.5611 (W 26.9268) | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 5026.34 ± 1.79717 (W 8.51707) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 1.92352 ± 0.0253342 (W 0.0129958) | 1.69954 ± 0.0287906 (W 0.0217264) | 🔴 colmat 1.13× slower than `lapack-mkl` |  |

## linalg-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.1896 ± 0.664743 (W 0.331617) | 14.1578 ± 0.238801 (W 0.607252) | 🔴 colmat 1.14× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 28.5397 ± 1.51399 (W 0.898722) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n2048/b1` | 261.28 ± 0.0286873 (W 1.73513) | 538.191 ± 1.70632 (W 7.10619) | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `eigh/n2048/b1 [api-inclusive]` | 272.657 ± 4.24162 (W 2.35569) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 146.604 ± 38.3606 (W 28.9127) | 6495.47 ± 193.953 (W 13.9269) | 🔵 colmat 44.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 165.406 ± 36.1389 (W 17.1272) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 98.5625 ± 1.73324 (W 1.98739) | 693.381 ± 1.27441 (W 2.98953) | 🔵 colmat 7.03× faster than `lapack-mkl` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 94.9199 ± 1.15682 (W 1.44748) | 68.5045 ± 0.155952 (W 0.96023) | 🔴 colmat 1.39× slower than `lapack-mkl` |  |
| `lu/n2048/b1` | 39.288 ± 1.01987 (W 0.848165) | 28.2231 ± 0.851653 (W 0.68537) | 🔴 colmat 1.39× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 63.601 ± 2.37461 (W 1.84177) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 76.1002 ± 0.391988 (W 1.47008) | 124.547 ± 3.57267 (W 0.802324) | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `qr/n2048/b1 [api-inclusive]` | 105.8 ± 0.334265 (W 0.58432) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 36.8582 ± 0.311819 (W 0.331813) | 54.2161 ± 1.02502 (W 1.39211) | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `solve/n2048/b1` | 38.8627 ± 0.201347 (W 0.747372) | 29.965 ± 2.70873 (W 1.00588) | 🔴 colmat 1.30× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1 [api-inclusive]` | 67.1543 ± 0.510006 (W 1.31007) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 683.324 ± 29.7466 (W 14.6961) | 1933.94 ± 123.347 (W 5.57797) | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 747.315 ± 59.5981 (W 30.6591) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 356.699 ± 13.6506 (W 14.445) | 995.772 ± 26.5629 (W 7.77259) | 🔵 colmat 2.79× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 389.882 ± 28.6212 (W 22.3327) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.284862 ± 0.00519299 (W 0.00659063) | 1.63333 ± 0.0152184 (W 0.0126568) | 🔵 colmat 5.73× faster than `lapack-mkl` |  |

## linalg-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.8751 ± 0.10283 (W 0.725128) | 16.0139 ± 0.393979 (W 1.06014) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  |
| `cholesky/n2048/b1 [api-inclusive]` | 26.4932 ± 0.309489 (W 0.776106) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 266.349 ± 1.78188 (W 2.53198) | 625.245 ± 6.46207 (W 67.3857) | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `eigh/n2048/b1 [api-inclusive]` | 271.348 ± 1.67602 (W 1.46474) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 111.034 ± 1.30588 (W 11.0518) | 6638.54 ± 118.287 (W 10.4558) | 🔵 colmat 59.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 137.667 ± 5.68203 (W 19.0964) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 71.3764 ± 5.1465 (W 1.12765) | 648.367 ± 33.4783 (W 3.06174) | 🔵 colmat 9.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 67.5401 ± 0.945422 (W 2.47628) | 37.2568 ± 1.4982 (W 0.623747) | 🔴 colmat 1.81× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n2048/b1` | 44.9598 ± 0.0682224 (W 1.44933) | 34.5058 ± 0.834465 (W 2.70251) | 🔴 colmat 1.30× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 62.1151 ± 2.23931 (W 1.17952) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 74.4992 ± 2.21357 (W 2.53024) | 101.519 ± 1.3664 (W 1.04329) | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `qr/n2048/b1 [api-inclusive]` | 99.3135 ± 0.950801 (W 1.4883) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 38.9074 ± 0.449158 (W 1.11481) | 58.1871 ± 4.15883 (W 1.99016) | 🔵 colmat 1.50× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 39.6412 ± 0.332175 (W 0.549505) | 34.3134 ± 0.823835 (W 2.62208) | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `solve/n2048/b1 [api-inclusive]` | 63.9534 ± 1.90662 (W 1.42953) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 895.358 ± 165.686 (W 76.973) | 1748.53 ± 30.2824 (W 13.812) | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 891.739 ± 66.4768 (W 130.963) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 548.661 ± 1.93459 (W 45.3829) | 783.146 ± 26.6475 (W 43.9479) | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 548.152 ± 2.42038 (W 59.3434) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 0.34188 ± 0.0127456 (W 0.0115318) | 1.43769 ± 0.0423705 (W 0.0128677) | 🔵 colmat 4.21× faster than `lapack-mkl` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 18.6773 ± 0.0523075 (W 0.891889) | 32.3819 ± 0.23073 (W 2.04938) | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 34.3145 ± 0.198985 (W 1.09984) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 407.818 ± 4.90607 (W 8.80937) | 929.419 ± 178.707 (W 24.7243) | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 467.713 ± 10.292 (W 74.6523) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 98.5243 ± 4.14626 (W 4.94507) | 5840.85 ± 264.165 (W 8.68886) | 🔵 colmat 59.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 115.548 ± 4.2345 (W 1.47119) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 63.9403 ± 4.15568 (W 0.385236) | 634.449 ± 3.56556 (W 5.73825) | 🔵 colmat 9.92× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 62.3145 ± 6.86876 (W 0.600622) | 36.2755 ± 9.52952 (W 0.756269) | 🔴 colmat 1.72× slower than `lapack-mkl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 47.8428 ± 1.19482 (W 2.01563) | 38.5262 ± 1.6009 (W 1.72864) | 🔴 colmat 1.24× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 69.6467 ± 1.78667 (W 1.31393) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 86.6663 ± 2.15124 (W 3.56954) | 106.505 ± 12.3058 (W 1.89041) | 🔵 colmat 1.23× faster than `lapack-mkl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n2048/b1 [api-inclusive]` | 124.737 ± 8.65038 (W 3.46804) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 61.2678 ± 5.91296 (W 1.79174) | 71.4312 ± 5.84063 (W 1.58064) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 47.1471 ± 1.82645 (W 1.34849) | 43.1355 ± 0.433688 (W 3.01224) | 🔴 colmat 1.09× slower than `lapack-mkl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |
| `solve/n2048/b1 [api-inclusive]` | 72.5425 ± 0.410548 (W 3.12816) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1077.03 ± 73.7464 (W 46.3298) | 1888.89 ± 49.5103 (W 38.3396) | 🔵 colmat 1.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1201.72 ± 50.835 (W 112.661) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 912.47 ± 73.9218 (W 90.6062) | 914.937 ± 57.4452 (W 31.5783) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 982.933 ± 41.7299 (W 157.366) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.483236 ± 0.0264472 (W 0.0105799) | 1.31034 ± 0.121407 (W 0.0225246) | 🔵 colmat 2.71× faster than `lapack-mkl` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 33.6511 ± 0.1356 (W 0.162686) | 39.2353 ± 3.45063 (W 2.40205) | 🔵 colmat 1.17× faster than `lapack-mkl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 46.0499 ± 0.303188 (W 0.148397) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 893.003 ± 159.799 (W 20.7883) | 1742.28 ± 468.464 (W 268.586) | 🔵 colmat 1.95× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 1347.6 ± 41.0026 (W 512.531) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 187.909 ± 1.34657 (W 0.525097) | 6040.45 ± 261.624 (W 10.9159) | 🔵 colmat 32.15× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 198.741 ± 4.12106 (W 2.45037) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 99.2406 ± 6.37303 (W 2.48875) | 729.452 ± 83.9326 (W 15.0911) | 🔵 colmat 7.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 133.038 ± 16.5058 (W 5.36909) | 26.3374 ± 0.806472 (W 1.04539) | 🔴 colmat 5.05× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 73.9748 ± 0.499313 (W 55.6491) | 60.5075 ± 3.20357 (W 0.837369) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 264.115 ± 239.599 (W 44.8138) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 111.018 ± 0.0909368 (W 3.32148) | 122.243 ± 0.0577954 (W 2.60498) | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `qr/n2048/b1 [api-inclusive]` | 145.473 ± 5.06714 (W 4.93516) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 95.7037 ± 4.86039 (W 7.06331) | 89.1741 ± 2.05227 (W 1.46498) | · | `!` between-start range over 5% |
| `solve/n2048/b1` | 69.752 ± 0.877297 (W 0.230686) | 63.0339 ± 0.825392 (W 5.2669) | 🔴 colmat 1.11× slower than `lapack-mkl` (marginal: spread 0.78 of the difference) |  |
| `solve/n2048/b1 [api-inclusive]` | 92.9765 ± 0.177682 (W 1.2971) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1622.34 ± 257.799 (W 95.9809) | 2463.29 ± 49.6363 (W 78.3193) | 🔵 colmat 1.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 2583.16 ± 296.073 (W 174.786) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 1236.49 ± 5.43039 (W 106.403) | 1235.7 ± 40.9097 (W 84.8349) | · |  |
| `svd_values/n2048/b1 [api-inclusive]` | 1755.2 ± 72.5681 (W 228.095) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.671632 ± 0.00659589 (W 0.0161096) | 1.5147 ± 0.0189144 (W 0.0122737) | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

## linalg-ohtaka-tall, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.16266 ± 0.00741331 (W 0.0156791) | 4.18968 ± 0.0245154 (W 0.00737734) | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.20035 ± 0.0035023 (W 0.0093446) | 5.28387 ± 0.0411494 (W 0.007287) | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `lu/2048x128/b1` | 1.20346 ± 0.011733 (W 0.01035) | 1.14538 ± 0.00518592 (W 0.00198151) | · |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.24539 ± 0.00491793 (W 0.0105081) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 6.27105 ± 0.000277893 (W 0.0175862) | 8.57034 ± 0.0142899 (W 0.0249885) | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `qr/2048x128/b1 [api-inclusive]` | 7.00222 ± 0.0428203 (W 0.0267019) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.03887 ± 0.00182363 (W 0.00490339) | 3.3092 ± 0.00595384 (W 0.0201464) | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1` | 8.91427 ± 0.0736006 (W 0.0248107) | 13.6737 ± 0.128941 (W 0.129324) | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.91661 ± 0.0743869 (W 0.0409885) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 3.96562 ± 0.00817203 (W 0.0467109) | 5.56072 ± 0.141346 (W 0.0696984) | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 3.93276 ± 0.00903612 (W 0.0121764) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.12711 ± 0.0106405 (W 0.0391026) | 1.7143 ± 0.0416154 (W 0.0209485) | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.24443 ± 0.0656598 (W 0.029943) | 0.887876 ± 0.00835871 (W 0.0202526) | 🔴 colmat 1.40× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.06693 ± 0.00133855 (W 0.0136567) | 0.980991 ± 0.00779373 (W 0.00763975) | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.36806 ± 0.00532593 (W 0.0145702) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 2.98942 ± 0.0059602 (W 0.031031) | 3.00172 ± 0.0286117 (W 0.0901129) | · |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.47939 ± 0.0391723 (W 0.090278) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.25636 ± 0.036766 (W 0.0272386) | 1.848 ± 0.111401 (W 0.0274605) | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 6.21544 ± 0.0617813 (W 0.0439302) | 9.63377 ± 0.131177 (W 0.115035) | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.57301 ± 0.281272 (W 0.0797773) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/2048x128/b1` | 4.03649 ± 0.0333719 (W 0.0212162) | 4.1289 ± 0.0304169 (W 0.0233568) | · |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.23579 ± 0.158355 (W 0.0535273) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.913332 ± 0.000284964 (W 0.0195434) | 1.8277 ± 0.060348 (W 0.00925037) | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 0.95724 ± 0.0329943 (W 0.0182075) | 0.633515 ± 0.00294864 (W 0.0066988) | 🔴 colmat 1.51× slower than `lapack-mkl` |  |
| `lu/2048x128/b1` | 1.31009 ± 0.0017317 (W 0.00817308) | 0.976101 ± 0.012764 (W 0.00521847) | 🔴 colmat 1.34× slower than `lapack-mkl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.63854 ± 0.0223269 (W 0.00956418) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.15617 ± 0.0822217 (W 0.0197783) | 3.92185 ± 0.185245 (W 0.0930061) | 🔵 colmat 1.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 4.74379 ± 0.0389397 (W 0.035472) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.66009 ± 0.116739 (W 0.022293) | 2.76124 ± 0.0883438 (W 0.0526587) | · | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 6.3739 ± 0.0309585 (W 0.045299) | 10.747 ± 0.105389 (W 0.108277) | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.73461 ± 0.0244489 (W 0.0401972) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.39491 ± 0.0196045 (W 0.0406666) | 5.40418 ± 0.510372 (W 0.0431785) | 🔵 colmat 1.23× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.49079 ± 0.0884584 (W 0.0377069) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.52645 ± 0.0123779 (W 0.00502208) | 2.69033 ± 0.0340302 (W 0.0234029) | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.58588 ± 0.0284922 (W 0.0118575) | 0.529347 ± 0.00167089 (W 0.00196255) | 🔴 colmat 3.00× slower than `lapack-mkl` |  |
| `lu/2048x128/b1` | 1.59816 ± 0.00145805 (W 0.0123956) | 0.967159 ± 0.000843578 (W 0.00709484) | 🔴 colmat 1.65× slower than `lapack-mkl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.93001 ± 0.0193952 (W 0.00731326) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.87105 ± 0.0528188 (W 0.0389588) | 4.26861 ± 0.0193429 (W 0.0142258) | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `qr/2048x128/b1 [api-inclusive]` | 5.40835 ± 0.00737371 (W 0.0195241) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.09687 ± 0.072605 (W 0.0106574) | 2.70614 ± 0.0596692 (W 0.0738035) | 🔴 colmat 1.14× slower than `lapack-mkl` |  |
| `svd_thin/2048x128/b1` | 7.36368 ± 0.0279145 (W 0.0409405) | 12.4706 ± 0.045397 (W 0.0898934) | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 7.68143 ± 0.0304438 (W 0.0201347) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.97034 ± 0.00768554 (W 0.0234135) | 5.31585 ± 0.00641204 (W 0.0324409) | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.96648 ± 0.0267421 (W 0.0147128) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 4.31023 ± 0.145755 (W 0.0340548) | 6.24113 ± 0.00196222 (W 0.0595581) | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 4.19083 ± 0.21531 (W 0.04158) | 0.563969 ± 0.0503347 (W 0.00781385) | 🔴 colmat 7.43× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 2.21445 ± 0.00933735 (W 0.020637) | 0.982128 ± 0.00152382 (W 0.0042612) | 🔴 colmat 2.25× slower than `lapack-mkl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 2.62532 ± 0.0193761 (W 0.0127865) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 7.25816 ± 0.538191 (W 0.0689882) | 7.8301 ± 0.34482 (W 0.929206) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 9.31482 ± 0.320486 (W 0.0251012) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 5.06674 ± 0.0695546 (W 0.119658) | 3.11824 ± 0.035897 (W 0.0525506) | 🔴 colmat 1.62× slower than `lapack-mkl` |  |
| `svd_thin/2048x128/b1` | 11.459 ± 0.0280835 (W 0.0245778) | 18.7397 ± 2.44615 (W 0.392512) | 🔵 colmat 1.64× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 12.0618 ± 0.0129287 (W 0.015771) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 7.12425 ± 0.128427 (W 0.188923) | 5.92422 ± 0.0234137 (W 0.0551977) | 🔴 colmat 1.20× slower than `lapack-mkl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.18436 ± 0.197769 (W 0.120391) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 1.53793 ± 0.00896187 (W 0.0049352) | 6.39884 ± 0.0140764 (W 0.0473496) | 🔵 colmat 4.16× faster than `lapack-mkl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 1.5643 ± 0.0130065 (W 0.0049292) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 3.32829 ± 0.0163865 (W 0.0282865) | 7.67018 ± 0.117141 (W 0.0353872) | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 3.36955 ± 0.00308864 (W 0.024272) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 3.12339 ± 0.0136868 (W 0.00634765) | 7.30256 ± 0.0416847 (W 0.0558336) | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1` | 9.33207 ± 0.0587818 (W 0.0504133) | 25.7139 ± 0.0782576 (W 0.0812926) | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.34339 ± 0.00285388 (W 0.0730946) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.39359 ± 0.0195593 (W 0.0273824) | 19.1198 ± 0.46804 (W 0.100107) | 🔵 colmat 4.35× faster than `lapack-mkl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.4056 ± 0.00669418 (W 0.0438765) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.317904 ± 0.0044279 (W 0.00761584) | 0.44847 ± 0.00469731 (W 0.0111509) | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.534453 ± 0.00061589 (W 0.00954792) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.652932 ± 0.0058803 (W 0.0250154) | 2.26889 ± 0.0123694 (W 0.00835261) | 🔵 colmat 3.47× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 0.986531 ± 0.0203746 (W 0.0142835) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.598238 ± 0.0135453 (W 0.0153602) | 2.03876 ± 0.00559604 (W 0.0099026) | 🔵 colmat 3.41× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1` | 6.26364 ± 0.284084 (W 0.0997292) | 18.5618 ± 0.131293 (W 0.0636452) | 🔵 colmat 2.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.60695 ± 0.252375 (W 0.0505014) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/128x2048/b1` | 4.39081 ± 0.609269 (W 0.091526) | 12.8862 ± 0.0535754 (W 0.0345602) | 🔵 colmat 2.93× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.56948 ± 0.409303 (W 0.078696) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.352795 ± 0.00323006 (W 0.00508923) | 0.742445 ± 0.00505157 (W 0.0110914) | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.59427 ± 0.00170059 (W 0.00830135) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.64635 ± 0.00143048 (W 0.00857713) | 2.24533 ± 0.00755261 (W 0.0241517) | 🔵 colmat 3.47× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.0316 ± 0.00685894 (W 0.00634893) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.587738 ± 0.000496389 (W 0.0111117) | 2.28521 ± 0.0267937 (W 0.0255057) | 🔵 colmat 3.89× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1` | 6.72301 ± 0.361491 (W 0.0397903) | 21.909 ± 0.7824 (W 0.248319) | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 7.15266 ± 0.34563 (W 0.0247127) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/128x2048/b1` | 4.45911 ± 0.11586 (W 0.0282542) | 13.7327 ± 0.0366508 (W 0.0297782) | 🔵 colmat 3.08× faster than `lapack-mkl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.43449 ± 0.112353 (W 0.029907) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.490355 ± 0.00328734 (W 0.00332093) | 0.927695 ± 0.0047956 (W 0.0186872) | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.84008 ± 0.00176423 (W 0.00475433) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.732572 ± 0.00213971 (W 0.00216765) | 2.58935 ± 0.00697844 (W 0.02226) | 🔵 colmat 3.53× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.30523 ± 0.00279873 (W 0.00781043) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.658757 ± 0.000347189 (W 0.00163342) | 2.68508 ± 0.00252296 (W 0.0594745) | 🔵 colmat 4.08× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1` | 8.02363 ± 0.732232 (W 0.019067) | 25.4725 ± 0.113659 (W 0.219601) | 🔵 colmat 3.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 8.46331 ± 0.866474 (W 0.0144606) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/128x2048/b1` | 4.91843 ± 0.00399515 (W 0.0133695) | 15.0506 ± 0.0301779 (W 0.0174876) | 🔵 colmat 3.06× faster than `lapack-mkl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.96698 ± 0.0417702 (W 0.005093) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.882735 ± 0.00481823 (W 0.00582366) | 1.43971 ± 0.0180517 (W 0.0358082) | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 1.47942 ± 0.0219613 (W 0.00741042) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 1.13359 ± 0.0139491 (W 0.0479295) | 4.39128 ± 0.0038608 (W 0.103575) | 🔵 colmat 3.87× faster than `lapack-mkl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.87064 ± 0.00376888 (W 0.00755219) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 1.02308 ± 0.019864 (W 0.00465106) | 4.16476 ± 0.111162 (W 0.0534012) | 🔵 colmat 4.07× faster than `lapack-mkl` |  |
| `svd_thin/128x2048/b1` | 11.8397 ± 0.515571 (W 0.0964497) | 40.0361 ± 2.05172 (W 1.36415) | 🔵 colmat 3.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 12.4298 ± 0.55117 (W 0.109641) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/128x2048/b1` | 6.99661 ± 0.0224443 (W 0.0183041) | 19.9114 ± 0.107658 (W 0.268705) | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.25844 ± 0.136926 (W 0.0424209) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 10.9973 ± 0.280812 (W 0.0545873) | 13.9409 ± 0.00508551 (W 0.0772901) | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 16.1101 ± 0.648078 (W 0.113277) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 11.7048 ± 0.0235544 (W 0.0961716) | 14.0534 ± 0.0403086 (W 0.0926755) | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 10.5826 ± 0.0142524 (W 0.0487702) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 251.781 ± 0.672403 (W 0.899945) | 245.652 ± 1.24679 (W 0.753805) | · |  |
| `eigh/n1023/b1 [api-inclusive]` | 257.137 ± 1.02653 (W 1.312) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 252.427 ± 0.188573 (W 1.1659) | 245.1 ± 0.776854 (W 1.26862) | · |  |
| `eigh/n1025/b1 [api-inclusive]` | 258.992 ± 2.17843 (W 1.96233) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 105.97 ± 0.459214 (W 0.179553) | 305.945 ± 0.768066 (W 0.932725) | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 102.18 ± 0.463356 (W 0.528801) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 108.316 ± 0.221556 (W 0.0886767) | 307.869 ± 0.52526 (W 0.334054) | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 105.191 ± 0.00779373 (W 0.657783) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 19.7301 ± 0.186111 (W 0.0420953) | 24.7092 ± 0.0854701 (W 0.0887908) | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `lu/n1023/b1 [api-inclusive]` | 26.0432 ± 0.136165 (W 0.168886) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.6633 ± 0.0154764 (W 0.231443) | 24.6269 ± 0.102133 (W 0.169804) | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `lu/n1025/b1 [api-inclusive]` | 25.5995 ± 0.0275552 (W 0.204378) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 94.0153 ± 1.41368 (W 1.2739) | 127.192 ± 0.710202 (W 0.735141) | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `qr/n1023/b1 [api-inclusive]` | 99.1844 ± 0.34169 (W 0.575623) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 99.9728 ± 0.254812 (W 0.761216) | 126.87 ± 0.244545 (W 0.284405) | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `qr/n1025/b1 [api-inclusive]` | 105.638 ± 0.00784818 (W 0.908808) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 37.7991 ± 0.121364 (W 0.242092) | 48.1155 ± 0.987481 (W 0.280903) | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `qr_factor/n1025/b1` | 40.5312 ± 0.0561231 (W 0.122905) | 46.7231 ± 0.0402917 (W 0.120714) | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `solve/n1023/b1` | 19.5113 ± 0.0220342 (W 0.0666625) | 24.5735 ± 0.21598 (W 0.128446) | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `solve/n1023/b1 [api-inclusive]` | 26.3773 ± 0.0987743 (W 0.0915947) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.3715 ± 0.0893995 (W 0.0751646) | 24.622 ± 0.0557497 (W 0.0813229) | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `solve/n1025/b1 [api-inclusive]` | 26.3423 ± 0.0760345 (W 0.155183) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 444.236 ± 3.06099 (W 2.29768) | 481.81 ± 2.35545 (W 3.13762) | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 458.659 ± 0.0763336 (W 3.63193) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 444.869 ± 3.54601 (W 3.45014) | 484.025 ± 2.51531 (W 3.74968) | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 455.516 ± 1.58069 (W 4.12407) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 191.045 ± 2.64516 (W 1.29313) | 204.624 ± 0.118471 (W 1.44484) | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 191.401 ± 2.11233 (W 1.3531) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 180.9 ± 0.694013 (W 1.34545) | 206.501 ± 0.912364 (W 1.40445) | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 182.744 ± 3.63263 (W 1.19365) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.120267 ± 9.89949e-05 (W 0.00207059) | 0.102298 ± 7.77817e-05 (W 0.00123767) | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `triangular_solve/n1025/b1` | 0.127075 ± 0.00201879 (W 0.0021925) | 0.107463 ± 0.000170413 (W 0.00108501) | 🔴 colmat 1.18× slower than `lapack-mkl` |  |

## linalg-ohtaka-boundary, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 2.78249 ± 0.00389687 (W 0.162672) | 2.53282 ± 0.0100169 (W 0.137484) | 🔴 colmat 1.10× slower than `lapack-mkl` (marginal: spread 0.65 of the difference) |  |
| `cholesky/n1023/b1 [api-inclusive]` | 5.09143 ± 0.0179945 (W 0.0574218) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 2.83792 ± 0.063576 (W 0.182225) | 2.70152 ± 0.141739 (W 0.190566) | · | `!` between-start range over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 4.4646 ± 0.0415015 (W 0.0581209) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 60.9269 ± 0.501517 (W 0.55634) | 89.8648 ± 3.79157 (W 3.27801) | 🔵 colmat 1.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 64.2103 ± 0.497471 (W 1.66083) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 60.6734 ± 0.208103 (W 0.67226) | 94.4351 ± 1.35843 (W 4.33797) | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `eigh/n1025/b1 [api-inclusive]` | 64.1363 ± 0.519612 (W 1.7124) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 19.7773 ± 0.0723759 (W 0.150107) | 307.686 ± 0.886136 (W 1.48691) | 🔵 colmat 15.56× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 25.2171 ± 0.316848 (W 0.19406) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 17.1785 ± 0.196634 (W 0.0595249) | 307.427 ± 0.676803 (W 0.513405) | 🔵 colmat 17.90× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 22.5253 ± 0.124641 (W 0.259886) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 7.28963 ± 0.0493582 (W 0.124433) | 4.53646 ± 0.00104793 (W 0.0619209) | 🔴 colmat 1.61× slower than `lapack-mkl` |  |
| `lu/n1023/b1 [api-inclusive]` | 14.7473 ± 0.141617 (W 0.276699) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 7.45499 ± 0.113592 (W 0.157586) | 4.69401 ± 0.0493355 (W 0.0776357) | 🔴 colmat 1.59× slower than `lapack-mkl` |  |
| `lu/n1025/b1 [api-inclusive]` | 13.5308 ± 0.775768 (W 0.602111) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1023/b1` | 18.0876 ± 1.71862 (W 1.19524) | 21.7933 ± 0.0614752 (W 0.266903) | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 24.2623 ± 0.115784 (W 0.22226) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 17.4771 ± 0.445096 (W 0.518521) | 22.2855 ± 0.198955 (W 0.280614) | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `qr/n1025/b1 [api-inclusive]` | 24.1821 ± 1.3733 (W 0.348445) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1023/b1` | 8.6382 ± 0.0966969 (W 0.133113) | 12.7307 ± 0.0635951 (W 0.108889) | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr_factor/n1025/b1` | 9.23358 ± 0.0547781 (W 0.27897) | 12.7598 ± 0.0903923 (W 0.255447) | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `solve/n1023/b1` | 6.43931 ± 0.00783616 (W 0.126203) | 5.00923 ± 0.0503425 (W 0.0727016) | 🔴 colmat 1.29× slower than `lapack-mkl` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.7175 ± 0.253716 (W 0.394262) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 6.47334 ± 0.0614999 (W 0.147077) | 5.00404 ± 0.0424717 (W 0.0905875) | 🔴 colmat 1.29× slower than `lapack-mkl` |  |
| `solve/n1025/b1 [api-inclusive]` | 14.0749 ± 0.779374 (W 0.25605) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1023/b1` | 143.832 ± 0.878455 (W 0.607922) | 203.575 ± 0.822844 (W 1.49193) | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 155.155 ± 0.725064 (W 2.38609) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 144.354 ± 0.818202 (W 1.1927) | 206.897 ± 0.726928 (W 1.29904) | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 158.016 ± 0.0548524 (W 1.73702) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 75.0659 ± 0.483615 (W 0.546049) | 94.0481 ± 0.579662 (W 0.564909) | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 78.0032 ± 0.320363 (W 1.47206) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 74.6148 ± 0.011523 (W 0.526037) | 97.6977 ± 1.49992 (W 0.629072) | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 77.1507 ± 2.79143 (W 3.34989) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.10389 ± 0.00136684 (W 0.00295114) | 0.10344 ± 0.000956008 (W 0.00163435) | · |  |
| `triangular_solve/n1025/b1` | 0.098245 ± 0.00273509 (W 0.00284706) | 0.10605 ± 2.82843e-05 (W 0.000735021) | 🔵 colmat 1.08× faster than `lapack-mkl` |  |

## linalg-ohtaka-boundary, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.82075 ± 0.0276648 (W 0.144199) | 4.28071 ± 0.0917216 (W 0.233376) | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 6.77949 ± 0.241769 (W 0.85187) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 3.44775 ± 0.0542181 (W 0.0606746) | 4.4226 ± 0.135871 (W 0.248542) | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 7.38181 ± 0.423053 (W 0.892367) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 64.5639 ± 0.0335473 (W 2.0127) | 97.4643 ± 0.394828 (W 1.52879) | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `eigh/n1023/b1 [api-inclusive]` | 69.2141 ± 4.06724 (W 3.08988) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1025/b1` | 65.3427 ± 0.200174 (W 2.60649) | 101.041 ± 0.0758916 (W 5.60308) | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `eigh/n1025/b1 [api-inclusive]` | 70.4533 ± 1.92778 (W 2.748) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 22.1816 ± 0.177398 (W 0.0678612) | 306.542 ± 0.981275 (W 0.757112) | 🔵 colmat 13.82× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 26.9201 ± 0.0363474 (W 0.0678057) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 19.3137 ± 0.276452 (W 0.0699286) | 307.357 ± 0.0119268 (W 0.384311) | 🔵 colmat 15.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 23.5177 ± 1.08116 (W 0.0722417) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1023/b1` | 9.12546 ± 0.137559 (W 0.171781) | 6.7186 ± 0.00167301 (W 0.0880494) | 🔴 colmat 1.36× slower than `lapack-mkl` |  |
| `lu/n1023/b1 [api-inclusive]` | 14.5405 ± 0.0525409 (W 0.118262) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 9.19628 ± 0.143734 (W 0.172985) | 6.68694 ± 0.0385663 (W 0.105943) | 🔴 colmat 1.38× slower than `lapack-mkl` |  |
| `lu/n1025/b1 [api-inclusive]` | 14.7716 ± 0.405249 (W 0.183452) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 17.9682 ± 0.873613 (W 0.712689) | 20.9504 ± 0.015207 (W 0.418614) | 🔵 colmat 1.17× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 23.7214 ± 0.0901667 (W 0.152615) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 16.4805 ± 0.317429 (W 1.06473) | 22.3102 ± 0.264932 (W 0.521305) | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `qr/n1025/b1 [api-inclusive]` | 22.913 ± 0.0973502 (W 0.314601) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 10.6872 ± 0.529385 (W 0.593471) | 14.4475 ± 0.294654 (W 0.448983) | 🔵 colmat 1.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 11.9552 ± 0.947725 (W 0.528044) | 13.8854 ± 1.30953 (W 0.759344) | · | `!` between-start range over 5% |
| `solve/n1023/b1` | 8.06767 ± 0.214806 (W 0.125312) | 7.2199 ± 0.0248746 (W 0.106045) | 🔴 colmat 1.12× slower than `lapack-mkl` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.9257 ± 0.566695 (W 0.107524) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 7.88728 ± 0.321797 (W 0.194686) | 7.21512 ± 0.0276443 (W 0.0889911) | 🔴 colmat 1.09× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 14.7252 ± 0.105865 (W 0.119926) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 168.218 ± 0.746111 (W 2.98911) | 214.842 ± 16.0332 (W 24.3931) | 🔵 colmat 1.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 171.208 ± 0.135851 (W 1.72005) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 171.276 ± 0.417837 (W 2.3544) | 208.024 ± 1.72485 (W 7.89963) | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 171.501 ± 1.964 (W 1.52435) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 95.0228 ± 0.969822 (W 1.94971) | 99.0682 ± 0.16186 (W 1.25202) | · |  |
| `svd_values/n1023/b1 [api-inclusive]` | 99.1743 ± 0.987964 (W 2.93121) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 95.5244 ± 1.98055 (W 2.36592) | 106.278 ± 2.76256 (W 1.88665) | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 99.6852 ± 1.90006 (W 2.61146) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.121274 ± 0.0035921 (W 0.00596147) | 0.103606 ± 0.000226274 (W 0.000370907) | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `triangular_solve/n1025/b1` | 0.122506 ± 0.0089046 (W 0.00428217) | 0.105559 ± 9.89949e-05 (W 0.0014912) | 🔴 colmat 1.16× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-boundary, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 4.65655 ± 0.0621653 (W 0.0335303) | 6.57495 ± 0.565535 (W 0.380763) | 🔵 colmat 1.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 6.71114 ± 0.0906087 (W 0.017744) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 4.61537 ± 0.0420891 (W 0.0591031) | 6.70233 ± 0.0645539 (W 0.461792) | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 5.99239 ± 0.0686205 (W 0.0298821) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 93.9842 ± 0.685341 (W 0.916906) | 183.703 ± 0.658186 (W 7.87553) | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `eigh/n1023/b1 [api-inclusive]` | 95.4288 ± 0.573441 (W 5.48654) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 96.8839 ± 0.507358 (W 1.06406) | 209.861 ± 18.7318 (W 26.8448) | 🔵 colmat 2.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 106.059 ± 0.0427587 (W 5.21549) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 34.2383 ± 0.257927 (W 0.452386) | 307.828 ± 2.83439 (W 1.2501) | 🔵 colmat 8.99× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 37.3067 ± 0.0409726 (W 0.103426) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 30.055 ± 0.525787 (W 0.0546143) | 309.487 ± 1.6618 (W 1.99331) | 🔵 colmat 10.30× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 33.2501 ± 1.28162 (W 0.131322) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1023/b1` | 11.0305 ± 0.504958 (W 0.147508) | 9.30394 ± 0.0313708 (W 0.44637) | 🔴 colmat 1.19× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1023/b1 [api-inclusive]` | 16.6349 ± 0.159876 (W 0.15443) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 11.0375 ± 0.0658719 (W 0.0998896) | 10.2854 ± 0.790954 (W 0.439334) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.1632 ± 0.0612015 (W 0.223047) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 21.9589 ± 0.129174 (W 1.27686) | 21.6499 ± 2.8757 (W 0.958009) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 27.1847 ± 0.687506 (W 0.22926) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 20.9096 ± 2.23267 (W 1.12431) | 26.429 ± 0.319696 (W 0.685262) | 🔵 colmat 1.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 27.0173 ± 0.111683 (W 0.194353) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 17.7242 ± 1.06937 (W 0.565249) | 17.8716 ± 0.240399 (W 0.646498) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 17.9939 ± 0.557065 (W 0.930317) | 19.3496 ± 1.04876 (W 0.724739) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 10.3786 ± 0.426354 (W 0.0976976) | 10.4506 ± 1.10717 (W 0.367661) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1 [api-inclusive]` | 16.4484 ± 0.386727 (W 0.0403009) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 9.92019 ± 0.159506 (W 0.104845) | 11.5275 ± 0.140221 (W 0.674725) | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `solve/n1025/b1 [api-inclusive]` | 16.3117 ± 0.446848 (W 0.102707) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 221.726 ± 1.89086 (W 2.8203) | 263.599 ± 2.67065 (W 9.09899) | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 213.903 ± 0.955898 (W 4.11881) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 225.711 ± 2.72035 (W 3.5459) | 261.095 ± 1.95294 (W 7.57193) | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 222.388 ± 1.30049 (W 3.88478) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 153.569 ± 0.793863 (W 17.7835) | 136.114 ± 0.599909 (W 0.931218) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  |
| `svd_values/n1023/b1 [api-inclusive]` | 140.474 ± 7.7578 (W 5.52284) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 159.35 ± 12.0008 (W 15.0566) | 142.178 ± 0.619648 (W 1.97445) | 🔴 colmat 1.12× slower than `lapack-mkl` (marginal: spread 0.88 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 147.113 ± 9.87715 (W 10.229) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.16423 ± 0.000934795 (W 0.00821277) | 0.103665 ± 0.000127986 (W 0.000651159) | 🔴 colmat 1.58× slower than `lapack-mkl` |  |
| `triangular_solve/n1025/b1` | 0.158088 ± 0.0195388 (W 0.0142653) | 0.105419 ± 0.00107622 (W 0.000594701) | 🔴 colmat 1.50× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 7.01646 ± 0.00700601 (W 0.0242747) | 8.33746 ± 0.545224 (W 0.5982) | 🔵 colmat 1.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 9.31908 ± 0.188071 (W 0.140577) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 6.32472 ± 0.0360327 (W 0.0337446) | 8.86508 ± 1.31282 (W 0.684076) | 🔵 colmat 1.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 8.30191 ± 0.193822 (W 0.175021) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 173.518 ± 2.0506 (W 1.24374) | 311.656 ± 89.7792 (W 23.8182) | 🔵 colmat 1.80× faster than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 190.006 ± 0.503623 (W 4.44626) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 173.714 ± 2.54036 (W 2.75208) | 409.423 ± 21.4271 (W 24.315) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 192.089 ± 0.0932356 (W 3.33073) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 60.049 ± 0.492763 (W 0.413483) | 305.198 ± 0.755872 (W 0.428307) | 🔵 colmat 5.08× faster than `lapack-mkl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 59.8226 ± 1.39551 (W 0.974725) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 52.4248 ± 0.765752 (W 1.76933) | 306.988 ± 0.169103 (W 0.444296) | 🔵 colmat 5.86× faster than `lapack-mkl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 53.2041 ± 0.338151 (W 0.426924) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 19.119 ± 0.0914254 (W 0.048241) | 14.4329 ± 0.455367 (W 0.464724) | 🔴 colmat 1.32× slower than `lapack-mkl` |  |
| `lu/n1023/b1 [api-inclusive]` | 20.7098 ± 0.075618 (W 0.0550818) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 19.3327 ± 0.361179 (W 0.0405984) | 14.5761 ± 0.144934 (W 0.206511) | 🔴 colmat 1.33× slower than `lapack-mkl` |  |
| `lu/n1025/b1 [api-inclusive]` | 19.9663 ± 0.0385515 (W 0.0419778) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 26.2728 ± 0.769435 (W 0.555081) | 29.9757 ± 0.202109 (W 3.62273) | 🔵 colmat 1.14× faster than `lapack-mkl` (marginal: spread 0.98 of the difference) |  |
| `qr/n1023/b1 [api-inclusive]` | 34.499 ± 0.258287 (W 0.340362) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 22.9377 ± 0.597555 (W 0.213683) | 30.0335 ± 0.43564 (W 2.15552) | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `qr/n1025/b1 [api-inclusive]` | 30.5708 ± 0.431532 (W 0.741491) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 23.2976 ± 0.455045 (W 0.350399) | 27.9915 ± 2.87965 (W 3.86189) | 🔵 colmat 1.20× faster than `lapack-mkl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 25.0225 ± 2.12727 (W 2.82365) | 30.1925 ± 2.80138 (W 2.11171) | 🔵 colmat 1.21× faster than `lapack-mkl` (marginal: spread 0.95 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 17.5743 ± 0.108974 (W 0.0368991) | 14.5242 ± 0.97008 (W 0.285151) | 🔴 colmat 1.21× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 22.2784 ± 0.0984858 (W 0.199735) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 17.5869 ± 0.111465 (W 0.058696) | 14.3224 ± 0.0665147 (W 0.123487) | 🔴 colmat 1.23× slower than `lapack-mkl` |  |
| `solve/n1025/b1 [api-inclusive]` | 21.7398 ± 0.0745863 (W 0.190517) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 300.712 ± 0.443101 (W 4.58122) | 342.876 ± 1.28769 (W 5.87931) | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 311.872 ± 0.201102 (W 7.41275) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 311.679 ± 1.97941 (W 25.1084) | 356.304 ± 19.405 (W 9.55923) | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 323.592 ± 0.466075 (W 5.96283) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 228.594 ± 25.5095 (W 14.0188) | 192.676 ± 1.02495 (W 15.2961) | 🔴 colmat 1.19× slower than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1023/b1 [api-inclusive]` | 220.18 ± 35.7193 (W 15.4523) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 232.669 ± 4.35324 (W 22.4643) | 221.454 ± 32.1427 (W 19.1032) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 211.451 ± 7.70876 (W 11.358) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.199601 ± 0.00129683 (W 0.0110528) | 0.10371 ± 7.84889e-05 (W 0.000644195) | 🔴 colmat 1.92× slower than `lapack-mkl` |  |
| `triangular_solve/n1025/b1` | 0.190219 ± 0.0128368 (W 0.0111501) | 0.104898 ± 0.000453255 (W 0.00154373) | 🔴 colmat 1.81× slower than `lapack-mkl` | `!` between-start range over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.
