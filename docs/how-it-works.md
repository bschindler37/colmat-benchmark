# How the campaign works

Moved here from the README (#129), which now only points at the site and at `docs/`. The landing
page's own "How the numbers are made" section states how the published shares are computed; this
page is how a run is recorded and how a page maps to its raw data.

What the campaign measures (hosts, vendor arms, suites) and when it is done is defined in
[`docs/benchmark-set.md`](benchmark-set.md); this page is how a run is recorded.

## Status (moved from the README)

> **Provisional dataset:** this development host records provisional pages (`host.role: development`);
> a dedicated measurement host will re-record the suite periodically and replace them - see
> [`docs/provisional-and-clean-datasets.md`](provisional-and-clean-datasets.md). Acceptance runs are
> separate, local and never published.

> **Provenance note (2026-10-16, historical):** the runs recorded on 2026-10-15/16 linked the
> crates.io release `t4a-faer 0.24.5` (the measured library's name before its 2026-11 rename to
> `colmat`) for the measured row, not the pinned checkout — see
> [`docs/reviews/20261016-linked-crate-provenance.md`](reviews/20261016-linked-crate-provenance.md).
> The build now refuses such a mismatch instead of warning.

`fbench` exists and records runs: the timing-v2 baseline is in
[`result/INDEX.md`](../result/INDEX.md) (daily suite, both vendor arms), the harness
owns the workloads and the numerical checks, and the timing protocol lives in
`benchmarks/scripts/`. The frozen settings, the enforced machine preconditions and
the candidate-mode procedure for optimization iterations are in
[`docs/protocol-v2-baseline.md`](protocol-v2-baseline.md); the per-run audit of
the baseline is in [`docs/reviews/`](reviews/).

## How it works

The harness lives **here**, not in `colmat`: colmat has no `benchmarks/` directory
and its `AGENTS.md` forbids adding one, because campaign infrastructure would be
a rebase cost. So `fbench` links the measured library *by path* from a
checkout, and it owns the timing protocol
(`benchmarks/scripts/{pinned.sh,idle_cpus.py}`) as well.

A result therefore depends on **three** independently moving revisions, and all
three are recorded in `run.yaml`:

| identity | what it is | pinned by |
|---|---|---|
| `library` | the measured `colmat` checkout (package and library `colmat`) | `pins/colmat.rev` |
| `upstream` | the upstream `faer` release `colmat` is based on | `pins/upstream-faer.rev` |
| `harness` | this repository, whose commit and dirty state can move a number | per run (`harness.commit`) |

```bash
# one vendor arm, build + verify + measure + validate + publish + reindex.
# One binary links one vendor library, so an arm is a run of its own: `colmat-kernels` declares
# ['openblas', 'mkl', 'aocl'], and `record_run.py` refuses a call without `--vendor`.
python3 scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas \
    --checkout /path/to/colmat-rs --upstream /path/to/upstream-faer
python3 scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl \
    --checkout /path/to/colmat-rs --upstream /path/to/upstream-faer
python3 scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl \
    --checkout /path/to/colmat-rs --upstream /path/to/upstream-faer
```

Four arms are compared at the library's own API: `colmat` (CSV engine `colmat`),
upstream `faer` (`faer`), OpenBLAS and Intel oneAPI MKL; the AOCL arm is described below. The Rust
libraries are separate dependencies named `colmat` and `faer_upstream`; the
upstream dependency selects package `faer`. Each vendor arm has its own binary.
Runs recorded before #113 used the older names (suites `faer-kernels*`, engines `faer-fork` /
`faer-upstream`, `pins/t4a-faer.rev`, `extern/t4a-faer`). They are not rewritten: the
descriptor's `aliases:` maps them to the current names when the index, the site and the charts
load data, so an old run and a new run of one suite share a cell.

For library-only diagnostics on a host without a vendor toolchain, the build
script also accepts `--vendor none`. This links no vendor; use `--rows colmat`
when running `fbench` for a colmat-only measurement. This diagnostic build option
is separate from the recorder's vendor arms and does not publish a dataset.

## Which families each arm measures

MKL and AOCL measure the full family set of a suite. The OpenBLAS arm measures four families only:
`cholesky`, `lu`, `solve` and `gemm` (#111). The set is declared once, in each suite's `vendor_families`
(`benchmarks/suites/colmat-kernels.yaml` and `colmat-kernels-large.yaml`); nothing else restates it. The
recorder, the validator, the coverage check (`full` / `partial`) and the joined page all read it from the
suite through `campaign_toolkit.campaign.populations(suite, provider)`, so an OpenBLAS run of those four
families is `full`. On the joined page an OpenBLAS cell outside them reads `n/m` -- *not measured for this
arm* -- and a dash still means the arm was asked for the cell and did not carry it. The per-arm family list
needs `campaign_toolkit` with `vendor_families` (tensor4all/campaign-toolkit#83); `requirements.txt` pins it.

Why those four, and what was left out. Excluded for OpenBLAS: `eig`, `eigh`, `full_piv_lu`,
`householder_apply`, `qr`, `qr_factor`, `svd_thin`, `svd_values`, `triangular_solve` and `upgrade_factor`
in `colmat-kernels`; the same minus `eig`, `householder_apply` and `upgrade_factor` in
`colmat-kernels-large`. The evidence is the published zen5-cpu pair at colmat `93da6217`
(`data/results/zen5-cpu/faer-kernels/20261120T064812Z-pub-93da6217-20261120-mkl` with
`.../20261120T110410Z-pub-93da6217-20261120-openblas`), which has 720 cells with an OpenBLAS/colmat ratio:
444 in the four kept families and 276 in five of the excluded ones. OpenBLAS is faster than colmat (ratio
below 1) in 27 of those 276 cells (9.8%): `eigh` 8/36, `qr_factor` 15/60, `qr` 2/60, `svd_thin` 2/60,
`svd_values` 0/60. The median OpenBLAS/colmat ratio over the 276 is 1.55 (per family 1.35 to 1.85), against
1.16 to 1.32 in the kept families, so OpenBLAS is slower there overall, but it does lead in some cells. The
other five excluded families (`eig`, `full_piv_lu`, `householder_apply`, `triangular_solve`,
`upgrade_factor`) have no OpenBLAS ratio in that pair, so the data in that pair neither supports nor contradicts excluding them; they were excluded by the #111
decision, and removing a family from the exclusion is an edit to `vendor_families` alone.
The 276 / 27 figures are recomputed from the two run directories above with `scripts/gen_comparison.py`'s
loader (`vendor_arm`); they are not asserted by any test.

**Exception: `colmat-sylvester` keeps every family on the OpenBLAS arm.** Its suite declares no
`vendor_families`, so OpenBLAS measures `trsyl`, `sylvester` and `continuous_lyapunov` like MKL and AOCL.
OpenBLAS is the intended yardstick there: colmat's `?trsyl3` is a port of the reference `dtrsyl3.f`
as shipped in OpenBLAS's `lapack-netlib` (colmat-rs `trsyl3.rs` provenance: LAPACK 3.12.0, OpenBLAS
`791b02a1`), so OpenBLAS runs the algorithm itself and not just a tuned vendor's. The
`openblas-src` crate (0.10.16 in `Cargo.lock`) bundles OpenBLAS 0.3.32, whose built archive defines both
`LAPACKE_?trsyl3_work`; `xTRSYL3` and its LAPACKE wrappers are in LAPACK since 3.11.0. The #111 argument (a slower baseline costing run time) is made for the dense kernels and
does not carry over; the suite is small (kernel sizes to 1024, drivers to 512, f64/c64, column-major).
The suite is outside the seven required pages (`benchmark-set.md`), so the exception changes no page that
counts. **A `colmat-sylvester` OpenBLAS build needs `VENDOR_TRSYL3=yes`** (the build script defaults OpenBLAS to `no`, because it cannot probe an archive it has not built; run `nm` on the built archive for `LAPACKE_dtrsyl3_work` and `LAPACKE_ztrsyl3_work` first). **The operator checks `binding.trsyl3=bound` in the run's `binary-info.txt`**: a probe that wrongly said `no` on MKL or AOCL drops the vendor `blocked` row silently (absent, not `skipped`). `?trsyl3` is bound per arm only where the linked library defines it (`fbench info`,
`binding.trsyl3`; `scripts/build_for_faer_rev.sh` probes it for MKL and AOCL, OpenBLAS is set by hand as above), and a vendor `blocked` cell is absent where
it does not.
Each vendor `blocked` cell records what `?trsyl3`'s own `LDSWORK = -1` query returned for its `(m, n)` in the
CSV's last column, `vendor_workspace` (`ldswork=…;swork_cols=…`, plus `;iwork=…` for `dtrsyl3`), so a reader sees
the vendor's tile counts instead of inferring them. The column is empty on every other cell, and the note stays
`blocked`: the note is part of the join key (`KEY` in `scripts/gen_comparison.py`), so a widened note would drop the
pair from the page. It is not in `csv_columns` (`benchmarks/campaign.yaml`), which lists required columns and would
then refuse every run recorded before it.
Runs recorded before the column have none, and every reader treats a missing `vendor_workspace` as empty: the
comparison page reads its columns by name and never reads this one, and the pinned toolkit refuses only a missing
*required* column (`tests/test_comparison.py` pins both: old and new CSVs load to the same cells, and a page joining
an old arm with a new one is byte-identical to the page of two old arms). `fbench/tests/child_cells.rs` pins the writer:
the real binary's CSV ends in `vendor_workspace`, every row is as wide as the header, and a workspace a variant
reports lands on that variant's row only. The non-empty value from a *real* vendor `?trsyl3` op needs a vendor build,
so it is first seen on the recording host.

The regime/family rows for the colmat perf issues are two suites of their own, not runs of
`colmat-kernels` (the toolkit reads one run spec per suite, `runs[0]`, so a second `runs:` entry
would never be recorded): `colmat-kernels-regimes` (`svd-full`, `svd-thin-small`, `eig-schur`,
`eig-structured`, `qr-factor-small`, `tiny`, `width-regime`, `cholesky-upper`; order f) and
`colmat-kernels-products` (`gemm-rank1`, `triangular-product`; orders c and f). Neither declares
`vendor_families`, so OpenBLAS, MKL and AOCL each measure the whole grid of both and a recording is
`full` on every arm; the vendor row of `triangular_matmul` is `skipped` (no BLAS route). The four-family
OpenBLAS list above is `colmat-kernels`' alone. Cells `colmat-kernels-regimes` shares with
`colmat-kernels` (`svd_thin` 32..128, `qr`/`qr_factor` 32..256 but 192, `eig` 32..256; f64/c64,
order f) are the colmat vs OpenBLAS comparison the issues make, which `colmat-kernels` does not record:
the colmat/OpenBLAS ratio at those shapes is published from `colmat-kernels-regimes`, the gate cell and
the MKL/AOCL ratios from `colmat-kernels`, and the two suites' pages are never merged or averaged.

## The OpenBLAS arm on `ohtaka-cpu` (system library)

The `ohtaka-cpu` compute nodes have no DNS, and the default OpenBLAS arm (`fbench/link-openblas`) builds
OpenBLAS from source: `openblas-src` downloads the tarball in its build script. On `ohtaka-cpu` the arm links
the distribution's library instead (#143). `ohtaka-fat` is not affected (MKL, module `oneapi_mkl/2025.2.0`).

```bash
source scripts/ohtaka-cpu/env-openblas-system.sh   # no module; sets FBENCH_OPENBLAS_SYSTEM and CARGO_NET_OFFLINE
python3 scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas \
    --checkout "$CB143/extern/colmat" --upstream "$CB143/extern/upstream-faer"
```

- **What is linked.** `FBENCH_OPENBLAS_SYSTEM` names the shared library: `/usr/lib64/libopenblasp.so.0`
  (package `openblas-threads-0.3.15-4.el8.x86_64`). `scripts/build_for_faer_rev.sh` resolves it, refuses a
  sequential build (`openblas_get_parallel() == 0`; `libopenblas.so.0` is one), writes a shim directory under
  the arm's target (`libopenblas.so` link and `openblas.pc`; the runtime-only package ships neither), and
  builds with `fbench/link-openblas-system`, i.e. `openblas-src` with only its `system` feature. No download,
  no OpenBLAS build, no Fortran compiler needed. Crates must already be in `~/.cargo/registry`
  (`CARGO_NET_OFFLINE=true` makes a missing one an error instead of a hang).
- **What the page records.** The manifest's `BUILD_ENV` carries `OPENBLAS_SYSTEM_LIB=<resolved file>`,
  `package=<rpm>` and the library's own config string; at run time the harness records
  `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`
  (the file the loader actually mapped) and the dispatched core name.
- **Not the same as the other OpenBLAS arms.** 0.3.15 against 0.3.32 elsewhere; an `ohtaka-cpu` page carries
  a line saying so.

## The AOCL arm (`lapack-aocl`)

A third vendor arm runs the same LAPACK row body against AMD AOCL: LAPACKE from
AOCL-LAPACK (`libflame`), CBLAS from the threaded AOCL-BLAS (`libblis-mt`), plus
`libaoclutils`, which libflame needs for its CPU-feature dispatch. It is its own
binary like the other two, recorded by `record_run.py --vendor aocl` with engine `lapack-aocl`
(feature `link-aocl`) on AMD profiles; its smoke cell is
[`docs/aocl-smoke-20261119.md`](aocl-smoke-20261119.md). What a reader needs to
reproduce a number from it:

- **`AOCL_ROOT`**: the versioned threaded install tree, e.g.
  `/opt/AMD/aocl/6.0.0/gcc/MT` (AOCL 6.x installs `ST` and `MT` trees side by
  side) or `/opt/AMD/aocl/5.2.0/gcc` (5.x). Install with
  `./install.sh -t <prefix> -l blis libflame utils -i lp64`; without `utils`
  libflame cannot load. Both `benchmarks/link-preflight.yaml` (before the build)
  and `scripts/build_for_faer_rev.sh --vendor aocl` (via
  `scripts/resolve_aocl_root.sh`) accept either layout: the newest complete tree
  under `/opt/AMD/aocl` (and for `resolve_aocl_root.sh`, then under the per-user
  `$HOME/opt/AMD/aocl`) is chosen and recorded in `BUILD_ENV`; set `AOCL_ROOT` to
  choose one explicitly.
- **No loader path is needed at run time.** The recorder executes the harness
  directly, so the binary carries the tree's `lib_LP64` as an inherited
  `DT_RPATH` (`--disable-new-dtags`): a `DT_RUNPATH` would not cover libflame's
  own `NEEDED libaoclutils.so`. An inherited `LD_LIBRARY_PATH` is still searched
  first, so the harness records the files the loader actually mapped.
- **The AOCL tree must not be registered with `ldconfig`.** Otherwise AMD's
  `libblas`/`liblapack` stand in for the system ones in every process on the
  host, and no other arm on that machine measures the library it names.
- **Thread budget**: one AOCL call is governed by three per-thread counts -
  OpenMP's, BLIS's (`BLIS_NUM_THREADS`) and libflame's (`FLA_NUM_THREADS`), the
  last two each overriding the OpenMP one. The harness sets the budget through
  OpenMP, as on the MKL arm, and refuses the cell (before each row and again after
  its timed loop) unless all three read back equal to it; `fbench info` prints
  them as `threads.vendor_detail=omp:N blis:N flame:N`. The recorder removes
  `BLIS_NUM_THREADS` and `FLA_NUM_THREADS` from the measured environment with the
  other vendor variables (`benchmarks/campaign.yaml` `vendor_env`), and a stray
  value that still arrives is refused by the read-back.
- **Identity**: `fbench info` records both libraries' version strings, the files
  the loader actually mapped, and the dispatched kernels (`blis=zen5,
  flame=avx512` on Zen 5). The `colmat`, upstream and harness revisions come from
  the build script's `--out` file, as for the other arms.

A `colmat` checkout may live inside this repository's tree, at `extern/colmat`:
the linked crate then inherits its package fields from this repository's
[`Cargo.toml`](../Cargo.toml), which declares them.

## Tooling

The seven `scripts/*.py` entry points are thin shims over
[`campaign-toolkit`](https://github.com/tensor4all/campaign-toolkit), the shared
package the campaigns now have in common. `requirements.txt` pins it by git
revision; `benchmarks/campaign.yaml` is this campaign's descriptor, naming the
measured library, the upstream baseline, the three vendor arms, the `order` case axis
and every other value the toolkit needs. The `schemas/` copies are gone: the
toolkit supplies them.

`scripts/setup_extern_deps.sh` materialises the measured `colmat` checkout at
`extern/colmat` and `extern/upstream-faer` from the
pins, which is what `gen_index.py --check` needs to say whether a recorded page is
current.

On a fresh checkout, install the pinned toolkit before running any script or test (this is what
CI does; the scripts and `tests/` import `campaign_toolkit`), then materialise the pins:

```bash
python3 -m pip install -r requirements.txt
./scripts/setup_extern_deps.sh
python3 -m unittest discover -s tests
python3 scripts/gen_site.py          # the site under result/ (not committed)
python3 scripts/family_matrix.py     # the counts the landing page shows, per vendor and fastest of all
```

For local development, install the toolkit from a checkout instead of from git:

```bash
pip install -e ../campaign-toolkit
```


## From a page to its raw data

Every published number comes from one recorded run directory; nothing is copied by
hand, and the mapping is the same for every page.

| artifact | where | what it is |
|---|---|---|
| raw run | `data/results/<profile>/<suite>/<timestamp>-<label>/` | one recorded run |
| `run.yaml` | in that directory | identities (library, upstream, harness, toolkit), host and `host.power`, CPU sets, timing policy, guard policy, and the exact result/verification file names |
| `run<N>-<regime>-<T>t.csv` | in that directory | one CSV per complete process set: every row of a run recorded with this harness revision or later carries its hardware profile, then its chronological `samples_ms`, the observed thread budgets, status and note |
| `verify-<regime>-<T>t.csv` | in that directory | the verification census the timing was gated on, including declared skips |
| `*.guard` | in that directory | that process's idle-guard log, including discarded attempts |
| `build-info.json` / `binary-info.txt` | in that directory | build metadata (pins, rustc/cargo, features) and the vendor/thread identity the binary reported |
| `report.md` | in that directory | the run's local rendering of the same numbers |
| page | `result/<profile>/<suite>/<fork12>-<upstream12>[-<vendor>][-timing-v<N>].md` | the published numbers, generated from those CSVs |
| index | `result/INDEX.md` | generated: which pages exist, and whether a page is `current`, `partial` or `declaration-changed` |

`-timing-v2` marks a page recorded under the timing-v2 contract
([`docs/reliable-measurement.md`](reliable-measurement.md)); historical v1
pages keep their original names and semantics. Spread is judged from the raw data:
within-process from each row's `samples_ms`, between process starts from the
`run0`/`run1`/`run2` files of the same cell, and admission history from the guard
logs.
