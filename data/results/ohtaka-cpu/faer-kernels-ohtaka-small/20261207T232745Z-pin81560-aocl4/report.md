# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `188607d4183a25762141f2a5ff514aec46109195`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `4569fbf2ee62ac33f4c65ae948bdfd60574f29e3f398a3ad460aeffdd4dd3716`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-08T00:50:38.175431Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor aocl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-aocl4 --reps 5 --aa 2 --prime-ms 250 --threads 16,32,64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261207T232745Z-pin81560-aocl4/`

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
  - `lapack-aocl` — The same calls against AMD's AOCL, linked from a tree this profile resolves itself (`scripts/resolve_aocl_root.sh`). One binary links one vendor library, so this row is measured by its own build of the harness and recorded as its own run.
    Identity: the AOCL build recorded in this run's manifest (`providers[aocl]`)
    Caveat: The site's AOCL modules ship BLIS and libflame but not the `utils` component, which the resolver requires, so this row uses AOCL 4.2.0 (GCC build) installed under the account's home with `install.sh -t <prefix> -l blis libflame utils -i lp64` (#207). That is a 4.2.0 tree from 2024, not the version another host's AOCL arm may have used, so these vendor ratios are quotable only against AOCL builds of the same tree.
    As measured: linked shared; aocl 5.1.0; kernel dispatched to `blis=zen2, flame=avx2`; openmp threading; config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`

## Hardware

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c17u11n3`
- CPU sets: 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.33%, worst 76.36% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 143 of 488 engine cells exceed 5% and carry `!`; median within-process relative SD 1.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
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
two rows (combined between-start SD, floored at 5%), larger than the sum of the two rows' `±`,
larger than each compared row's `W` and between-start range (max - min of the per-start
medians in the run CSVs, the magnitude behind `!` and `p`), always with the measured
library as the subject:
`🔵 <row> X faster than <row>` / `🔴 <row> X slower than <row>` (the subject is the first column of the table, the compared row is named in
the cell, not only in the column header), `·` inside the band, within the rows' `±` or
either compared row's between-start range, `?` a row's `W` is as large as the difference
(not evidence either way; rerun the cell), `(marginal: …)` a verdict whose largest
spread is at least 60% of its difference, `-` that row is not
measured in this arm. `notes` carries the cell warnings (`*` a declared row has no measurement,
`!` between-start range over 5%, `p` position effect over 5%, dispatch-dominated means the
row is under 20 us so 4T/8T pay thread-region start-up). Per-start ratios and every
chronological sample are in the run directory named at the top of this page (`run*.csv`).
These describe the recorded revisions; they are not a regression claim.

## gemm-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 48.1015 ± 0.181193 (W 0.189912) | 39.2151 ± 0.362676 (W 0.492911) | 🔴 colmat 1.23× slower than `lapack-aocl` |  |

## gemm-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 34.2731 ± 1.62984 (W 0.0674699) | 25.7006 ± 0.103981 (W 1.11983) | 🔴 colmat 1.33× slower than `lapack-aocl` | `!` between-start range over 5% |

## gemm-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 36.5512 ± 2.09962 (W 0.166723) | 21.8237 ± 0.120426 (W 0.959935) | 🔴 colmat 1.67× slower than `lapack-aocl` | `!` between-start range over 5% |

## gemm-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 44.9488 ± 3.95645 (W 0.243633) | 27.9134 ± 0.67683 (W 14.5574) | 🔴 colmat 1.61× slower than `lapack-aocl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.6169 ± 0.14078 (W 0.615366) | 26.4486 ± 0.283623 (W 0.51859) | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 29.486 ± 0.48737 (W 1.17494) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 263.913 ± 1.74199 (W 3.06657) | 1553.18 ± 10.8764 (W 46.3045) | 🔵 colmat 5.89× faster than `lapack-aocl` |  |
| `eigh/n2048/b1 [api-inclusive]` | 277.464 ± 2.15357 (W 1.52909) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 167.681 ± 17.678 (W 25.2582) | 46639.7 ± 62.0238 (W 45.928) | 🔵 colmat 278.15× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 179.054 ± 31.0472 (W 25.1485) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 115.128 ± 5.02921 (W 0.684062) | 354.779 ± 9.23278 (W 3.795) | 🔵 colmat 3.08× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 105.675 ± 9.58727 (W 1.08835) | 443.753 ± 29.345 (W 19.5409) | 🔵 colmat 4.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1` | 42.8854 ± 0.375764 (W 0.582575) | 62.9998 ± 0.238817 (W 0.474758) | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `lu/n2048/b1 [api-inclusive]` | 70.6063 ± 1.02149 (W 1.38563) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 77.5248 ± 0.177075 (W 1.49406) | 728.92 ± 21.2716 (W 8.072) | 🔵 colmat 9.40× faster than `lapack-aocl` |  |
| `qr/n2048/b1 [api-inclusive]` | 108.689 ± 0.781308 (W 0.794875) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 37.5884 ± 0.698037 (W 0.495136) | 272.051 ± 12.264 (W 6.17491) | 🔵 colmat 7.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n2048/b1` | 41.0761 ± 0.342552 (W 1.39564) | 52.6106 ± 0.401277 (W 16.7032) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `solve/n2048/b1 [api-inclusive]` | 71.3783 ± 0.409444 (W 1.36935) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 729.618 ± 14.2161 (W 29.3064) | 3194.94 ± 959.489 (W 11.282) | 🔵 colmat 4.38× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 735.719 ± 24.4548 (W 35.6681) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 380.841 ± 19.9384 (W 18.4337) | 2837.67 ± 50.1383 (W 11.9655) | 🔵 colmat 7.45× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 417.38 ± 14.3096 (W 30.902) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 0.327122 ± 0.0259784 (W 0.0208491) | 1.60746 ± 0.0114063 (W 0.0153219) | 🔵 colmat 4.91× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.8798 ± 1.52568 (W 1.32861) | 44.2382 ± 23.3171 (W 9.45366) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 29.6136 ± 1.65747 (W 1.17231) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n2048/b1` | 264.29 ± 4.08185 (W 2.65579) | 3168.98 ± 307.486 (W 810.431) | 🔵 colmat 11.99× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 271.231 ± 2.32707 (W 3.81441) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 133.021 ± 29.8522 (W 15.0109) | 43801.3 ± 2908.11 (W 20.4002) | 🔵 colmat 329.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 161.243 ± 26.4671 (W 17.222) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 80.3291 ± 0.054839 (W 1.02976) | 323.724 ± 1.33884 (W 1.47342) | 🔵 colmat 4.03× faster than `lapack-aocl` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 75.7095 ± 2.19107 (W 1.74364) | 1593.24 ± 133.404 (W 289.611) | 🔵 colmat 21.04× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1` | 42.6099 ± 4.7877 (W 1.19164) | 55.833 ± 0.065244 (W 0.332832) | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 63.0228 ± 5.39675 (W 2.27187) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n2048/b1` | 76.333 ± 0.539358 (W 3.87906) | 3930.19 ± 992.917 (W 2033.7) | 🔵 colmat 51.49× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n2048/b1 [api-inclusive]` | 105.299 ± 1.30535 (W 3.75956) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 39.6238 ± 0.223828 (W 1.46716) | 457.084 ± 209.843 (W 744.022) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 40.7932 ± 1.91562 (W 0.926543) | 47.6257 ± 1.56574 (W 1.44059) | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n2048/b1 [api-inclusive]` | 67.0219 ± 2.88494 (W 0.943445) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n2048/b1` | 849.709 ± 0.78922 (W 32.5721) | 3899.25 ± 645.693 (W 173.17) | 🔵 colmat 4.59× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1010.88 ± 230.264 (W 130.761) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 592.825 ± 23.6818 (W 99.4037) | 2576.31 ± 354.796 (W 222.036) | 🔵 colmat 4.35× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 654.35 ± 163.095 (W 71.0066) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.345307 ± 0.00690773 (W 0.00933911) | 1.53826 ± 0.0336357 (W 0.0100548) | 🔵 colmat 4.45× faster than `lapack-aocl` |  |

## linalg-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 18.9089 ± 1.31809 (W 0.433691) | 78.2906 ± 26.5152 (W 20.4631) | 🔵 colmat 4.14× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 33.8252 ± 0.246179 (W 1.16165) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 411.782 ± 4.16793 (W 8.9875) | 3174.19 ± 253.465 (W 946.721) | 🔵 colmat 7.71× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 552.625 ± 13.9742 (W 158.993) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 101.052 ± 9.36072 (W 4.51762) | 43868.1 ± 3580.07 (W 37.6005) | 🔵 colmat 434.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 124.742 ± 10.8792 (W 1.99619) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 70.2218 ± 9.45506 (W 1.10273) | 293.108 ± 16.9063 (W 7.76557) | 🔵 colmat 4.17× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 75.2693 ± 15.5997 (W 3.32303) | 1134.89 ± 294.95 (W 494.962) | 🔵 colmat 15.08× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 49.0639 ± 2.87117 (W 1.55885) | 56.2638 ± 0.462976 (W 1.28155) | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 73.201 ± 1.06941 (W 3.28222) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 83.1199 ± 3.8732 (W 3.56312) | 1271.25 ± 14.4978 (W 689.628) | 🔵 colmat 15.29× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 125.322 ± 7.19408 (W 7.10493) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 65.754 ± 1.41673 (W 4.73104) | 524.865 ± 108.592 (W 81.5294) | 🔵 colmat 7.98× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 45.6279 ± 0.331721 (W 0.59222) | 50.8847 ± 3.90452 (W 1.53039) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1 [api-inclusive]` | 71.195 ± 0.469099 (W 1.72773) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1477.58 ± 307.896 (W 185.786) | 8016.84 ± 1537.28 (W 2773.77) | 🔵 colmat 5.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1370.83 ± 63.7175 (W 244.976) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 986.163 ± 21.0111 (W 62.5623) | 6469.48 ± 2676.99 (W 1773.66) | 🔵 colmat 6.56× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 1020.23 ± 92.8014 (W 73.6917) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.472321 ± 0.00119077 (W 0.0126122) | 1.12687 ± 0.426 (W 0.0172162) | 🔵 colmat 2.39× faster than `lapack-aocl` (marginal: spread 0.92 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 33.845 ± 0.0678158 (W 0.139794) | 552.284 ± 23.7118 (W 26.2528) | 🔵 colmat 16.32× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 45.7497 ± 0.222659 (W 0.115972) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 787.878 ± 5.57473 (W 6.51015) | 4858.99 ± 382.473 (W 1272.46) | 🔵 colmat 6.17× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 1217.25 ± 207.447 (W 373.186) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 199.358 ± 5.38705 (W 4.37378) | 45934.8 ± 966.333 (W 2437.06) | 🔵 colmat 230.41× faster than `lapack-aocl` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 204.402 ± 5.61272 (W 5.43141) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 106.706 ± 6.07252 (W 7.92959) | 328.089 ± 39.7507 (W 5.94091) | 🔵 colmat 3.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 136.594 ± 19.0993 (W 15.7212) | 943.789 ± 198.234 (W 226.441) | 🔵 colmat 6.91× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 75.4063 ± 0.815531 (W 1.32361) | 60.222 ± 2.95839 (W 0.784043) | 🔴 colmat 1.25× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 94.4537 ± 0.297756 (W 0.694575) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 113.335 ± 0.0702327 (W 2.53784) | 1304.07 ± 23.4759 (W 171.193) | 🔵 colmat 11.51× faster than `lapack-aocl` |  |
| `qr/n2048/b1 [api-inclusive]` | 146.756 ± 0.495549 (W 8.20814) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 93.0547 ± 1.57194 (W 5.88049) | 570.205 ± 14.486 (W 27.3461) | 🔵 colmat 6.13× faster than `lapack-aocl` |  |
| `solve/n2048/b1` | 69.0679 ± 1.43412 (W 0.550135) | 48.2118 ± 1.19947 (W 1.54276) | 🔴 colmat 1.43× slower than `lapack-aocl` |  |
| `solve/n2048/b1 [api-inclusive]` | 93.8585 ± 0.593878 (W 2.0713) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1546.04 ± 101.573 (W 258.522) | 8807.73 ± 133.322 (W 1457.75) | 🔵 colmat 5.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 2403.29 ± 82.9322 (W 265.416) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 1244.49 ± 3.41523 (W 109.83) | 3771.92 ± 1078.32 (W 1093.58) | 🔵 colmat 3.03× faster than `lapack-aocl` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 2049.19 ± 147.934 (W 259.198) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.695237 ± 0.00638305 (W 0.0345652) | 1.43376 ± 0.0363149 (W 0.00819112) | 🔵 colmat 2.06× faster than `lapack-aocl` |  |

## linalg-ohtaka-tall, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.18883 ± 0.126911 (W 0.0632589) | 1.87141 ± 0.0570303 (W 0.048071) | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.15236 ± 0.0168751 (W 0.0385956) | 4.35962 ± 0.0875144 (W 0.0449109) | 🔵 colmat 3.78× faster than `lapack-aocl` |  |
| `lu/2048x128/b1` | 1.09619 ± 0.0212394 (W 0.018668) | 1.85573 ± 0.00787717 (W 0.0222097) | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.39634 ± 0.00845912 (W 0.0249845) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 2.93831 ± 0.0938755 (W 0.0606787) | 11.1101 ± 0.181425 (W 0.120024) | 🔵 colmat 3.78× faster than `lapack-aocl` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.58521 ± 0.0715451 (W 0.0403523) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.37644 ± 0.138693 (W 0.0216114) | 6.53887 ± 0.014268 (W 0.060254) | 🔵 colmat 2.75× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 6.08516 ± 0.218809 (W 0.144685) | 17.4311 ± 0.0167966 (W 0.101111) | 🔵 colmat 2.86× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.64844 ± 0.0283451 (W 0.054111) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.20563 ± 0.0361657 (W 0.0687202) | 7.82579 ± 0.0231726 (W 0.0636519) | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.26993 ± 0.0371938 (W 0.0708274) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.992953 ± 0.0132618 (W 0.0136823) | 3.56562 ± 0.122795 (W 0.0708286) | 🔵 colmat 3.59× faster than `lapack-aocl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.00985 ± 0.00540512 (W 0.0238461) | 7.62784 ± 0.493354 (W 0.0435188) | 🔵 colmat 7.55× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.29337 ± 0.00903965 (W 0.014311) | 1.91721 ± 0.0448235 (W 0.0273306) | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.63381 ± 0.0100812 (W 0.0143643) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.24721 ± 0.0284801 (W 0.0133477) | 14.3285 ± 0.462741 (W 0.114278) | 🔵 colmat 4.41× faster than `lapack-aocl` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.73441 ± 0.0669842 (W 0.0443204) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.7846 ± 0.358275 (W 0.0337896) | 6.54481 ± 0.133499 (W 0.0453455) | 🔵 colmat 2.35× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 6.54492 ± 0.0523464 (W 0.0642819) | 18.6997 ± 0.0646734 (W 0.178418) | 🔵 colmat 2.86× faster than `lapack-aocl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.8035 ± 0.106961 (W 0.0547667) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.56979 ± 0.2676 (W 0.0671626) | 7.83053 ± 0.0280262 (W 0.0410893) | 🔵 colmat 1.71× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.8004 ± 0.359075 (W 0.0495522) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.64957 ± 0.0152283 (W 0.00979858) | 7.76567 ± 0.342103 (W 4.61249) | 🔵 colmat 4.71× faster than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.66404 ± 0.0344552 (W 0.00924345) | 7.81438 ± 0.349011 (W 0.0659762) | 🔵 colmat 4.70× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.59094 ± 0.0233062 (W 0.00914589) | 1.94462 ± 0.0578541 (W 0.0144103) | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.93611 ± 0.00190141 (W 0.0290243) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.9507 ± 0.0541934 (W 0.0359627) | 15.4635 ± 0.710559 (W 0.124897) | 🔵 colmat 3.91× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 5.49922 ± 0.107385 (W 0.0250247) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.03777 ± 0.0771461 (W 0.0143929) | 6.51151 ± 0.132905 (W 0.0553082) | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `svd_thin/2048x128/b1` | 7.39528 ± 0.0811433 (W 0.0251851) | 20.8145 ± 0.301537 (W 0.111181) | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 7.67215 ± 0.0204502 (W 0.0366653) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 5.00415 ± 0.00620203 (W 0.0169618) | 7.92288 ± 0.132283 (W 0.096405) | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.9948 ± 0.0358645 (W 0.0214034) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 4.06008 ± 0.0119536 (W 0.0217754) | 10.1538 ± 0.253329 (W 0.228082) | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 4.03882 ± 0.0389835 (W 0.0122891) | 9.8364 ± 0.0861009 (W 0.133185) | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `lu/2048x128/b1` | 2.36656 ± 0.0754935 (W 0.0153636) | 2.01844 ± 0.0958787 (W 0.0127994) | 🔴 colmat 1.17× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 2.68146 ± 0.0199835 (W 0.0111835) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 7.29793 ± 0.31017 (W 0.0191416) | 17.0915 ± 0.326027 (W 0.176431) | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 9.45029 ± 0.0275595 (W 0.0332413) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 4.94252 ± 0.377611 (W 0.00991978) | 6.51739 ± 0.0328861 (W 0.0373961) | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 11.3862 ± 0.0522304 (W 0.0223774) | 23.0337 ± 0.132529 (W 0.294358) | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 12.0234 ± 0.0444028 (W 0.151788) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 6.99048 ± 0.0387869 (W 0.201463) | 7.9325 ± 0.108274 (W 0.040994) | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.06858 ± 0.0125674 (W 0.143383) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.312644 ± 0.00116885 (W 0.00968499) | 0.530978 ± 0.00383181 (W 0.014661) | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.539704 ± 0.000702157 (W 0.0139654) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.662401 ± 0.0204326 (W 0.028176) | 9.3074 ± 0.148798 (W 0.195287) | 🔵 colmat 14.05× faster than `lapack-aocl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 0.957762 ± 0.00785525 (W 0.0334531) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.586397 ± 0.00834669 (W 0.0198665) | 8.20214 ± 0.00858357 (W 0.123155) | 🔵 colmat 13.99× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1` | 6.12169 ± 0.0361169 (W 0.159765) | 23.9215 ± 0.0127612 (W 0.186822) | 🔵 colmat 3.91× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.39744 ± 0.113309 (W 0.104556) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.10519 ± 0.13672 (W 0.0551556) | 10.9845 ± 0.0204997 (W 0.149979) | 🔵 colmat 2.68× faster than `lapack-aocl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.10726 ± 9.47523e-05 (W 0.0794796) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.36336 ± 0.0029253 (W 0.00866286) | 0.579739 ± 0.0343371 (W 0.033582) | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.628021 ± 0.0375269 (W 0.00488747) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/128x2048/b1` | 0.675114 ± 0.0022387 (W 0.011935) | 9.51055 ± 0.167284 (W 0.143649) | 🔵 colmat 14.09× faster than `lapack-aocl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.0928 ± 0.00652377 (W 0.0134579) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.598033 ± 0.0107756 (W 0.010994) | 8.32405 ± 0.165654 (W 0.0560714) | 🔵 colmat 13.92× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1` | 6.4218 ± 0.0726086 (W 0.0371408) | 24.7334 ± 0.357712 (W 0.220304) | 🔵 colmat 3.85× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.72715 ± 0.0949729 (W 0.129392) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.5088 ± 0.0818321 (W 0.0564323) | 10.9284 ± 0.42384 (W 0.090938) | 🔵 colmat 2.42× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.46383 ± 0.161227 (W 0.0232472) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.493937 ± 0.00736098 (W 0.00378541) | 0.538726 ± 0.0062487 (W 0.0261307) | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.854772 ± 0.00538462 (W 0.00401246) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.743358 ± 0.00914572 (W 0.00486467) | 9.3125 ± 0.0935283 (W 0.0764847) | 🔵 colmat 12.53× faster than `lapack-aocl` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.32889 ± 0.026269 (W 0.00663879) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.6708 ± 0.0130709 (W 0.00459867) | 8.26517 ± 0.059735 (W 0.105215) | 🔵 colmat 12.32× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1` | 7.39863 ± 0.0501452 (W 0.0356467) | 25.1278 ± 0.157482 (W 0.148954) | 🔵 colmat 3.40× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 7.74328 ± 0.0253201 (W 0.0353388) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 5.00772 ± 0.0599414 (W 0.00992395) | 10.7592 ± 0.215149 (W 0.0513568) | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.98407 ± 0.0576257 (W 0.0225751) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.932474 ± 0.103341 (W 0.00645218) | 0.603879 ± 0.0246398 (W 0.0452074) | 🔴 colmat 1.54× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.39166 ± 0.00485994 (W 1.54416) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 1.19444 ± 0.0494572 (W 0.00994977) | 9.61187 ± 0.34941 (W 0.105979) | 🔵 colmat 8.05× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.92871 ± 0.0984377 (W 0.00886716) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/128x2048/b1` | 1.06492 ± 0.0810528 (W 0.00435518) | 8.28503 ± 0.0146569 (W 0.0957998) | 🔵 colmat 7.78× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 11.3617 ± 0.0572431 (W 0.038286) | 25.3759 ± 0.100836 (W 0.13953) | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 11.9545 ± 0.0074027 (W 0.225676) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 6.99795 ± 0.0311862 (W 0.143257) | 10.6314 ± 0.0723243 (W 0.0752131) | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.08702 ± 0.0489877 (W 0.110141) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 2.94668 ± 0.0872386 (W 0.161376) | 4.28013 ± 0.0072832 (W 0.0384769) | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 5.15564 ± 0.0241972 (W 0.0513619) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 2.98807 ± 0.0137377 (W 0.132516) | 4.31631 ± 0.0386745 (W 0.0830555) | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 4.52907 ± 0.00336583 (W 0.0982418) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 60.022 ± 0.450735 (W 0.683913) | 126.951 ± 1.08785 (W 1.64697) | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `eigh/n1023/b1 [api-inclusive]` | 64.6134 ± 1.65602 (W 3.30006) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 60.7115 ± 0.649871 (W 0.734633) | 129.896 ± 0.705506 (W 5.2101) | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `eigh/n1025/b1 [api-inclusive]` | 63.986 ± 0.981068 (W 2.50111) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 19.729 ± 0.0729614 (W 0.098022) | 492.143 ± 10.13 (W 0.634733) | 🔵 colmat 24.95× faster than `lapack-aocl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 25.2888 ± 0.0935828 (W 0.244791) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 17.3376 ± 0.127922 (W 0.13885) | 520.072 ± 0.457616 (W 0.509) | 🔵 colmat 30.00× faster than `lapack-aocl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 22.6169 ± 0.106849 (W 0.215276) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 7.18318 ± 0.195955 (W 0.160824) | 8.75301 ± 0.0274944 (W 0.432227) | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/n1023/b1 [api-inclusive]` | 14.7765 ± 0.316712 (W 0.220752) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 7.5435 ± 0.240824 (W 0.227082) | 9.73117 ± 0.213599 (W 0.391675) | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `lu/n1025/b1 [api-inclusive]` | 15.4189 ± 1.3604 (W 0.322161) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1023/b1` | 17.0203 ± 0.0908059 (W 0.826238) | 56.8703 ± 0.0143125 (W 1.25303) | 🔵 colmat 3.34× faster than `lapack-aocl` |  |
| `qr/n1023/b1 [api-inclusive]` | 25.0568 ± 0.768332 (W 0.373436) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 17.4387 ± 0.469767 (W 0.94664) | 57.6605 ± 1.06944 (W 3.56283) | 🔵 colmat 3.31× faster than `lapack-aocl` |  |
| `qr/n1025/b1 [api-inclusive]` | 25.1331 ± 0.664773 (W 0.429764) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 8.91436 ± 0.893574 (W 0.261035) | 27.2222 ± 0.868589 (W 0.692551) | 🔵 colmat 3.05× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 9.44146 ± 1.02964 (W 0.407282) | 27.5655 ± 0.571893 (W 1.30067) | 🔵 colmat 2.92× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 6.47385 ± 0.0393293 (W 0.119951) | 7.3583 ± 0.199966 (W 0.352402) | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.9084 ± 0.79803 (W 0.327864) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 6.57164 ± 0.0821898 (W 0.134502) | 8.8899 ± 0.194221 (W 0.248594) | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `solve/n1025/b1 [api-inclusive]` | 14.5382 ± 0.72724 (W 0.187265) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1023/b1` | 145.558 ± 0.314236 (W 0.396075) | 258.71 ± 0.451036 (W 4.66383) | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 157.58 ± 0.319373 (W 1.73099) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 146.918 ± 1.17856 (W 0.782451) | 266.141 ± 0.199311 (W 1.07043) | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 160.995 ± 1.84226 (W 0.934509) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 75.4967 ± 0.2062 (W 0.413951) | 152.266 ± 0.631272 (W 0.607444) | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 76.6582 ± 0.189104 (W 1.87421) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 75.5033 ± 0.0765973 (W 0.513307) | 158.848 ± 0.47696 (W 0.959837) | 🔵 colmat 2.10× faster than `lapack-aocl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 74.8181 ± 0.0904962 (W 0.306593) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.101522 ± 0.00298965 (W 0.00187548) | 0.069201 ± 0.000722663 (W 0.00219195) | 🔴 colmat 1.47× slower than `lapack-aocl` |  |
| `triangular_solve/n1025/b1` | 0.104703 ± 0.0017211 (W 0.00635888) | 0.070238 ± 3.53553e-05 (W 0.000596464) | 🔴 colmat 1.49× slower than `lapack-aocl` |  |

## linalg-ohtaka-boundary, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.95087 ± 0.0537005 (W 0.183077) | 9.36235 ± 0.0223884 (W 39.0453) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `cholesky/n1023/b1 [api-inclusive]` | 6.43478 ± 0.484632 (W 0.740675) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 3.45585 ± 0.0712205 (W 0.0483212) | 8.80216 ± 0.107583 (W 6.82555) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `cholesky/n1025/b1 [api-inclusive]` | 8.28296 ± 4.47228 (W 0.499098) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 64.9794 ± 0.0936259 (W 0.514851) | 186.345 ± 28.9624 (W 64.1487) | 🔵 colmat 2.87× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 70.1454 ± 0.339087 (W 2.71661) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 67.3763 ± 0.793337 (W 0.520929) | 150.928 ± 0.639246 (W 8.15904) | 🔵 colmat 2.24× faster than `lapack-aocl` |  |
| `eigh/n1025/b1 [api-inclusive]` | 72.1819 ± 0.380714 (W 3.08148) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 22.9301 ± 0.206468 (W 0.0417462) | 498.603 ± 6.76461 (W 0.57778) | 🔵 colmat 21.74× faster than `lapack-aocl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 28.3066 ± 0.258074 (W 0.144891) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 19.2294 ± 0.28261 (W 0.0529072) | 521.885 ± 4.07505 (W 0.501004) | 🔵 colmat 27.14× faster than `lapack-aocl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 24.879 ± 0.0709384 (W 0.151235) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 8.57817 ± 0.0478761 (W 0.164241) | 8.64409 ± 0.0059305 (W 0.107336) | · |  |
| `lu/n1023/b1 [api-inclusive]` | 14.7581 ± 0.199475 (W 0.143471) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 8.47517 ± 0.0173142 (W 0.364761) | 10.8553 ± 0.471258 (W 0.303424) | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 13.3875 ± 0.0259798 (W 0.343742) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 16.1586 ± 0.165534 (W 0.634977) | 117.271 ± 7.60532 (W 31.3665) | 🔵 colmat 7.26× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 25.2859 ± 0.094857 (W 0.140676) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 15.7187 ± 0.0183911 (W 0.502348) | 101.978 ± 0.476616 (W 11.3453) | 🔵 colmat 6.49× faster than `lapack-aocl` |  |
| `qr/n1025/b1 [api-inclusive]` | 24.9836 ± 0.0736982 (W 0.231545) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 10.9182 ± 0.766867 (W 0.163395) | 61.0218 ± 14.5217 (W 16.4725) | 🔵 colmat 5.59× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 10.9952 ± 0.986314 (W 0.149819) | 54.6286 ± 1.38894 (W 4.67245) | 🔵 colmat 4.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 7.54532 ± 0.377266 (W 0.0695636) | 7.55655 ± 0.0702567 (W 0.225034) | · | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 15.0843 ± 1.11865 (W 0.256662) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 8.00087 ± 0.692893 (W 0.17963) | 9.26804 ± 0.0136648 (W 0.282216) | 🔵 colmat 1.16× faster than `lapack-aocl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 15.3345 ± 0.187863 (W 0.199748) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 157.69 ± 0.267214 (W 0.865648) | 266.227 ± 0.325396 (W 33.8059) | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 174.043 ± 1.96051 (W 3.20406) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 165.542 ± 1.35626 (W 5.06217) | 272.392 ± 1.33707 (W 1.99219) | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 176.204 ± 0.579311 (W 2.06299) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 95.2936 ± 0.604182 (W 0.520463) | 154.764 ± 0.160469 (W 1.15873) | 🔵 colmat 1.62× faster than `lapack-aocl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 97.3999 ± 2.01299 (W 2.81749) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 95.7893 ± 0.801343 (W 0.661568) | 161.446 ± 0.0228473 (W 0.680919) | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 99.0793 ± 2.09863 (W 1.90899) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.129489 ± 0.00931684 (W 0.00289775) | 0.069566 ± 0.00189222 (W 0.00157202) | 🔴 colmat 1.86× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.125416 ± 0.000453255 (W 0.00431929) | 0.07174 ± 0.000162635 (W 0.000973763) | 🔴 colmat 1.75× slower than `lapack-aocl` |  |

## linalg-ohtaka-boundary, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 4.83966 ± 0.0561011 (W 0.0185167) | 45.6756 ± 11.6264 (W 14.7762) | 🔵 colmat 9.44× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 6.8176 ± 0.0649004 (W 0.0136633) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 4.55142 ± 0.247247 (W 0.0458064) | 38.2599 ± 1.06295 (W 8.84079) | 🔵 colmat 8.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 6.46357 ± 0.348674 (W 0.115694) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 97.6506 ± 1.22097 (W 0.505816) | 1029.06 ± 26.0719 (W 504.954) | 🔵 colmat 10.54× faster than `lapack-aocl` |  |
| `eigh/n1023/b1 [api-inclusive]` | 100.269 ± 4.42958 (W 5.30796) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1025/b1` | 98.8853 ± 0.064218 (W 1.66802) | 775.323 ± 152.095 (W 348.634) | 🔵 colmat 7.84× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 99.2599 ± 0.989363 (W 6.0182) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 34.3692 ± 0.814761 (W 1.86601) | 499.67 ± 13.4662 (W 1.50804) | 🔵 colmat 14.54× faster than `lapack-aocl` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 40.3974 ± 0.448991 (W 0.136898) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 30.4393 ± 0.279142 (W 0.0639162) | 525.324 ± 0.376639 (W 1.20916) | 🔵 colmat 17.26× faster than `lapack-aocl` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 36.2769 ± 0.0789852 (W 0.139041) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 11.5484 ± 2.13861 (W 0.342855) | 8.39614 ± 0.226581 (W 0.298142) | 🔴 colmat 1.38× slower than `lapack-aocl` (marginal: spread 0.96 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 17.122 ± 0.3639 (W 0.121001) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 10.9638 ± 1.39152 (W 0.265619) | 11.1121 ± 0.0242927 (W 0.825535) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.4204 ± 0.253638 (W 0.16015) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 19.3415 ± 0.444917 (W 0.540348) | 611.852 ± 206.447 (W 325.09) | 🔵 colmat 31.63× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 27.8074 ± 0.715028 (W 0.327386) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 18.099 ± 0.654999 (W 0.662574) | 428.676 ± 6.73757 (W 117.414) | 🔵 colmat 23.69× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 26.6074 ± 0.545533 (W 0.448506) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 13.6814 ± 0.496631 (W 0.104263) | 196.32 ± 105.161 (W 210.659) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 15.6575 ± 0.198554 (W 0.0438294) | 328.67 ± 18.3307 (W 111.529) | 🔵 colmat 20.99× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1023/b1` | 9.88073 ± 0.636317 (W 0.0930693) | 7.58161 ± 0.0209912 (W 0.393019) | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 17.2162 ± 0.634688 (W 0.161444) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1025/b1` | 10.0047 ± 0.958403 (W 0.0743547) | 9.64015 ± 0.0873432 (W 0.124668) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 16.7186 ± 0.000452548 (W 0.0905994) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 208.356 ± 10.3337 (W 1.37528) | 283.86 ± 1.24504 (W 26.7128) | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 217.818 ± 0.516952 (W 2.86203) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 215.644 ± 11.6551 (W 7.04886) | 466.154 ± 9.34895 (W 144.215) | 🔵 colmat 2.16× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 227.344 ± 1.77802 (W 2.37432) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 132.705 ± 0.582488 (W 0.164406) | 158.013 ± 1.89492 (W 1.61017) | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 134.783 ± 0.451556 (W 6.04135) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 134.54 ± 2.4269 (W 0.138914) | 164.682 ± 5.45758 (W 5.41239) | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 137.766 ± 2.65763 (W 8.40943) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.160678 ± 0.00859418 (W 0.0105744) | 0.0705685 ± 0.000545179 (W 0.000947792) | 🔴 colmat 2.28× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1025/b1` | 0.155334 ± 0.00497308 (W 0.0101505) | 0.071309 ± 0.000190919 (W 0.00157623) | 🔴 colmat 2.18× slower than `lapack-aocl` |  |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 6.90967 ± 0.439049 (W 0.032812) | 381.774 ± 5.94161 (W 23.0025) | 🔵 colmat 55.25× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 9.38818 ± 0.221591 (W 0.0366809) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 6.48896 ± 0.208571 (W 0.0931836) | 389.292 ± 3.35266 (W 21.7062) | 🔵 colmat 59.99× faster than `lapack-aocl` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 7.94856 ± 0.435554 (W 0.180224) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 172.935 ± 0.901219 (W 1.07224) | 1244.39 ± 314.559 (W 511.01) | 🔵 colmat 7.20× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 190.33 ± 1.86954 (W 5.25369) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 175.54 ± 4.07884 (W 1.28674) | 1704.14 ± 561.376 (W 922.086) | 🔵 colmat 9.71× faster than `lapack-aocl` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 191.831 ± 2.03924 (W 5.36945) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 65.4553 ± 5.95791 (W 0.709546) | 489.183 ± 1.59586 (W 0.628861) | 🔵 colmat 7.47× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 60.7128 ± 1.02156 (W 0.416698) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 58.1888 ± 3.16137 (W 1.18854) | 524.66 ± 1.9896 (W 0.455514) | 🔵 colmat 9.02× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 53.6983 ± 0.0677734 (W 0.870324) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 19.3013 ± 0.124764 (W 0.710616) | 8.8223 ± 0.0751485 (W 0.231104) | 🔴 colmat 2.19× slower than `lapack-aocl` |  |
| `lu/n1023/b1 [api-inclusive]` | 21.0339 ± 0.0641487 (W 0.359647) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 18.8181 ± 0.872123 (W 0.630659) | 11.5882 ± 0.00345351 (W 0.409165) | 🔴 colmat 1.62× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 21.9262 ± 0.110703 (W 0.555584) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 28.2426 ± 2.28607 (W 0.951495) | 408.298 ± 39.9489 (W 78.1922) | 🔵 colmat 14.46× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 33.8429 ± 0.322894 (W 0.835987) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 24.4297 ± 0.876897 (W 0.51718) | 340.448 ± 91.0774 (W 76.491) | 🔵 colmat 13.94× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 31.2326 ± 0.220718 (W 0.650329) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 23.6286 ± 0.558785 (W 0.836451) | 234.225 ± 67.2747 (W 62.6961) | 🔵 colmat 9.91× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 26.2481 ± 0.548348 (W 2.5154) | 242.65 ± 22.8518 (W 67.4279) | 🔵 colmat 9.24× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 17.5765 ± 0.157736 (W 0.363142) | 7.695 ± 0.12697 (W 0.206928) | 🔴 colmat 2.28× slower than `lapack-aocl` |  |
| `solve/n1023/b1 [api-inclusive]` | 22.628 ± 0.181714 (W 0.85419) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 17.3964 ± 0.843268 (W 0.717249) | 10.1133 ± 0.144547 (W 0.292589) | 🔴 colmat 1.72× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 22.0057 ± 0.365472 (W 0.656628) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 307.345 ± 10.3357 (W 4.28635) | 819.061 ± 8.60086 (W 253.363) | 🔵 colmat 2.66× faster than `lapack-aocl` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 317.453 ± 2.06164 (W 8.17372) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 313.731 ± 5.6355 (W 3.81654) | 962.342 ± 39.4543 (W 157.912) | 🔵 colmat 3.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 326.533 ± 5.96039 (W 5.71744) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 220.315 ± 21.545 (W 13.0201) | 160.81 ± 1.07421 (W 2.92783) | 🔴 colmat 1.37× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1023/b1 [api-inclusive]` | 205.236 ± 11.4043 (W 14.785) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 214.836 ± 15.1609 (W 8.78875) | 172.066 ± 6.48629 (W 4.51081) | 🔴 colmat 1.25× slower than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 201.59 ± 7.13548 (W 2.20344) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.192323 ± 0.0119586 (W 0.0146708) | 0.069556 ± 0.00183423 (W 0.00410331) | 🔴 colmat 2.77× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1025/b1` | 0.200479 ± 0.0125533 (W 0.0151727) | 0.0713595 ± 0.000290621 (W 0.000702023) | 🔴 colmat 2.81× slower than `lapack-aocl` | `!` between-start range over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.
