# The benchmark set

This file is the definition of what the campaign measures and of when it is done. It is the source of
truth; [#156](https://github.com/tensor4all/colmat-benchmark/issues/156) is its history. A change to the
set is a change to this file, in a PR.

## The set

Two vendors, three hosts. The vendor arms follow the host's CPU.

| host (profile) | CPU | vendor arm | thread rows | suites (`suite_id`) |
|---|---|---|---|---|
| `evo2` (`evo2-zen5-16c-smt-off`) | Ryzen AI MAX+ 395 (Zen 5) | OpenBLAS, MKL, AOCL | 1, 4, 8, 16† | `small` (`colmat-kernels`) only |
| `ohtaka-cpu` | 2× EPYC 7702 (Zen 2) | OpenBLAS 0.3.15 (the system package; see rule 1) | 1, 16, 32, 64, 128† | `small` (`faer-kernels-ohtaka-small`), `large` (`faer-kernels-ohtaka-large`), `c64` (`faer-kernels-ohtaka-c64`) |
| `ohtaka-fat` | 4× Xeon Platinum 8280 (Cascade Lake) | **MKL only** | 16, 32, 64, 112† | `small` (`faer-kernels-ohtaka-fat-small`), `large` (`faer-kernels-ohtaka-fat-large`), `c64` (`faer-kernels-ohtaka-fat-c64`): the `ohtaka-cpu` shape grids at fat's own rows, in their own files |

† The top thread row has no observing CPU: `ohtaka-cpu`'s 128T and `ohtaka-fat`'s 112T measure every core
(declared in `benchmarks/profiles.yaml`); `evo2`'s 16T (`0-15`) measures every physical core with SMT off
(declared in `benchmarks/profiles.yaml` under `evo2-zen5-16c-smt-off`, and in `campaign_toolkit/profiles/evo2-zen5-16c.yaml`).
Each is recorded as "observer unavailable". On the landing page, the `evo2` tile counts 1–8 threads (`1–8T`), while the 16T row measures every core and is `listed, not counted` (the same rule as `ohtaka-fat`'s 112T row). Because the six `evo2-zen5-16c-smt-off` runs included 16T (`0-15`) in the same invocation, `observer_cpus` took the union `0-15`, so observer unavailability applied to the whole invocation: 1T–8T also ran unobserved (recorder sharing measured cores, weaker guard evidence) even though CPUs `8-15` were free (already stated in each page header).

Not in the set: `colmat-kernels-large` on `evo2` (its pages exist at the current pin; they neither complete
nor block the set), `colmat-sylvester` (colmat-rs#325: to be recorded at the pin on `evo2`, whose colmat 0.35.0 has the solvers; **not yet recorded**, no run exists; moving it into the set is a PR to this file), the four chunk suites `faer-kernels-ohtaka-fat-gemm`, `-qr`, `-factor` and `-xlarge`
(`gemm`, `qr` and `factor` were recorded as 30-minute debug-queue runs; `xlarge` is sized for a 12 h limit; they stay in the repository as documentation of the 4096/8192 tier and are
not campaign pages), `keyaki-64` and `keyaki-64-os-shared` (retired, [`keyaki-retired.md`](keyaki-retired.md)), `zen5-cpu`
(retired, [`zen5-cpu-retired.md`](zen5-cpu-retired.md)), and the declared-but-unmeasured `zen2-cpu`,
`zen2-64-smt-off` and `minisforum-p-core`. Thread rows and suite membership live in the profile and suite
declarations; this table says which of them count.

## Rules

1. **Vendor arms follow the CPU.** On AMD, all three libraries are ones a user may link: AOCL is AMD's own build,
   MKL is what downstream stacks pull in, OpenBLAS is the reference. `evo2` therefore runs all three, each a
   binary and an arm page of its own. On Intel, MKL is what a user links, so `ohtaka-fat` is **MKL only**.
   A page recorded with an arm the table does not list for a host is outside the set.
   Known exception to clean up: `faer-kernels-ohtaka-large` still declares `lapack-mkl`, which is why `result/INDEX.md`
   carries an `ohtaka-cpu`/`mkl` cell; that cell is outside the set.
   **`ohtaka-cpu` is OpenBLAS-only as a budget decision** (128 cores × three arms × three suites), **not a
   principle**. Adding MKL and AOCL there is revisitable; it is a change to this table.
   **`ohtaka-cpu` links the system OpenBLAS, 0.3.15, not a from-source build** (`openblas-src`'s `system`
   feature, `fbench/link-openblas-system`, selected by `FBENCH_OPENBLAS_SYSTEM`; [#143](https://github.com/tensor4all/colmat-benchmark/issues/143)).
   Why: the from-source `openblas-src` build downloads the OpenBLAS tarball and the compute nodes have no DNS,
   so it cannot build there. The library is the EL8 package `openblas-threads-0.3.15-4.el8`,
   `/usr/lib64/libopenblasp.so.0` (`DYNAMIC_ARCH`, dispatching a Zen kernel, `MAX_THREADS=128`). It is **old**: the
   other OpenBLAS arms in the set are 0.3.32, so an `ohtaka-cpu` OpenBLAS ratio is against a 2021 library and
   is not comparable with the `evo2` OpenBLAS arm; the page says so in one line. **The threaded `libopenblasp`,
   not `libopenblas.so.0`**: that one is the sequential build and would time every multi-thread vendor row on
   one thread (the build script refuses it). **`ohtaka-fat` stays MKL (module `oneapi_mkl/2025.2.0`); only
   `ohtaka-cpu` uses the system OpenBLAS; neither uses AOCL.** AOCL on `ohtaka-cpu` was considered and not
   taken: the module `aocl/4.0-aocc` has no `libaoclutils` and is built on LLVM OpenMP, which the harness's
   AOCL arm (written for 5.x/6.x on GNU OpenMP) does not support.
2. **No cross-vendor ratio is published.** A page compares colmat with one library on one host. A figure
   that divides an Intel-host result by an AMD-host result is not a measurement.
3. **Thread rows are the profile's declared rows.** A suite does not invent its own: it may restate or re-scope a
   profile's rows (`profile_threads`, `cpu_sets`), and every row it records is one the profile declares.
4. **Completeness is per host, and each vendor needs one complete host.** A host's suite is complete when its pages
   cover the families the suite declares for each of the host's arms (`vendor_families` narrows them per arm, e.g.
   evo2's OpenBLAS arm) at every thread row the suite declares for that host (`threads`, `profile_threads`; the
   `large` and `c64` suites declare fewer rows than the ohtaka-cpu profile does). The `coverage` column of
   `result/INDEX.md` is the same test over the suite's whole declared spec (grid, dtypes, orders and engines) per arm. Families the harness records as `skipped` for every arm
   (`upgrade_factor`) do not count. A cell is complete in one run: a page is one run, and a later 16T-only run
   would replace, not complete, an earlier 1/4/8 page in the index. Across hosts, AMD needs at least one complete
   host (`evo2` or `ohtaka-cpu`), Intel needs `ohtaka-fat`.
5. **`evo2` is the one host where the full rotation, colmat / faer / vendor, is answerable on one machine.** All three
   arms (`openblas`, `mkl`, `aocl`) run `--engines colmat,faer,lapack-<vendor>` and carry the upstream `faer` row
   across every declared thread row (1/4/8/16T on `small`, 4/8/16T on `large`). The one-arm hosts (`ohtaka-cpu`,
   `ohtaka-fat`) do not measure faer at all (their suites' run `engines` omit `faer`), so they answer "colmat versus
   the vendor" only.

## Done

Seven pages, each under `result/<profile>/<suite>/` (for `evo2`, `result/evo2-zen5-16c-smt-off/`) **at the current pins** (`pins/colmat.rev` and `pins/upstream-faer.rev`: a page at older pins is in `result/HISTORY.md`, not in the index cells), each with a
`timing policy` line reading the frozen v2 settings (`median of 5 reps, priming 250 ms`,
[`protocol-v2-baseline.md`](protocol-v2-baseline.md)), and each with a `result/INDEX.md` row that is not `missing`.
`evo2` `small` counts as one page and is complete only when every arm of the table (three) has its row.
Status of `evo2` at the pin: all three `evo2-zen5-16c-smt-off` arms ran `--engines colmat,faer,lapack-<vendor>` through
16T (`1/4/8/16T` on `colmat-kernels`, `4/8/16T` on `colmat-kernels-large`), and `result/INDEX.md` reports `small` as
`full`, meeting both "Done" and rule 4. (On the landing page, the `evo2` tile counts `1–8` threads; the 16T row measures
every core and is `listed, not counted`, matching `ohtaka-fat`'s 112T row.)

1. `evo2` · `small` (OpenBLAS, MKL, AOCL)
2. `ohtaka-cpu` · `small`
3. `ohtaka-cpu` · `large`
4. `ohtaka-cpu` · `c64`
5. `ohtaka-fat` · `small` (MKL)
6. `ohtaka-fat` · `large` (MKL)
7. `ohtaka-fat` · `c64` (MKL)

### Frequency, per cell

Source: `~/work/evo2-0.35.0-r3/summary.txt` on `evo2` (read-only; not committed to this repository).

Open item: commit a byte-identical copy of `~/work/evo2-0.35.0-r3/summary.txt` at `docs/frequency/evo2-0.35.0-r3-summary.txt` from a host with SSH access to `evo2` so the table below is re-derivable from the repository alone.

| cell | suite / vendor | samples | min | mean | max | samples below 2.85 GHz |
|---|---|---|---|---|---|---|
| 1 | `colmat-kernels` mkl | 1625 | 2.969 | 2.988 | 3.012 | 0 |
| 2 | `colmat-kernels` openblas | 577 | 2.965 | 2.988 | 3.012 | 0 |
| 3 | `colmat-kernels` aocl | 1524 | 2.967 | 2.989 | 3.023 | 0 |
| 4 | `colmat-kernels-large` mkl | 819 | 2.969 | 2.993 | 3.016 | 0 |
| 5 | `colmat-kernels-large` openblas | 225 | 2.970 | 2.990 | 3.008 | 0 |
| 6 | `colmat-kernels-large` aocl | 1217 | 2.969 | 2.991 | 3.015 | 0 |

Minimum over the six cells: 2.965 GHz, 0 samples below 2.85 GHz in any cell, max temperature 57.6 °C.

All six `run.yaml` manifests in this record were recorded with `campaign-toolkit` `0a2ff1bf` (before `campaign_toolkit/frequency.py` existed), so they carry neither `threads.frequency` nor `<csv>.freq.csv` sidecars; the table above comes from the measurement host's summary rather than from committed run artifacts. Recordings taken with `requirements.txt`'s pin (`20a2d845`, which carries `campaign_toolkit/frequency.py` and `docs/measurement-scope.md`) emit `<csv>.freq.csv` sidecars and `threads.frequency` in `run.yaml`, and `evo2-zen5-16c-smt-off` now declares `min_freq_khz: 2850000` in `benchmarks/profiles.yaml` (see [`timing-policy.md`](timing-policy.md#per-cell-frequency-and-temperature-sampling)).

## What does not count

Cells recorded below the frozen timing baseline, however many there are. This covers the `ohtaka-fat`
runs of 2026-11-22 (`gemm`, `qr`, `factor`; `median of 3 reps, priming 100 ms`; chunk suites, so also outside the set) and every other page at an
earlier pin. They stay as history in `result/HISTORY.md` and are not re-labelled to fit. A page that is
merely at the frozen settings but at an older pin does not count either.

## Work this implies

Six of the seven pages are not done at the pin today. `ohtaka-cpu` `small`, `large` and `c64` exist only at the older
pin `93da6217` with `priming 100 ms; 3 reps`, so they do not count (above) and are `missing` in `result/INDEX.md`:
they are to be re-recorded at `pins/colmat.rev` with `--reps 5 --prime-ms 250`. The three `ohtaka-fat` suites exist
(`faer-kernels-ohtaka-fat-small`, `-large`, `-c64`: the `ohtaka-cpu` shape grids with fat's thread rows, MKL as the
only arm), but nothing has been recorded on the profile at the pin yet, so their cells are `missing` in
`result/INDEX.md`.

- **The three `-fat-` suites are separate files, not `profile_threads` entries of the `ohtaka-cpu` suites.** A suite
  can list several profiles and give each its own `profile_threads` and `cpu_sets`, but `engines` and
  `family_groups` belong to the suite, not to a profile: a shared file that declares `lapack-mkl` for fat also
  declares that arm for `ohtaka-cpu`, and a file declaring the `ohtaka-cpu` OpenBLAS arm also declares it for fat,
  where rule 1 says the cell does not exist. The arm would appear in the declared spec, in the coverage column and
  in `result/INDEX.md` as a permanent `missing` cell on a machine where that arm is not measured. A page is a suite,
  so separate files are also what give fat the three pages of "Done" (5-7) instead of a second column on the
  `ohtaka-cpu` pages. The toolkit pin `0a2ff1bf` does resolve `profile_threads` in `validate_run` (`threads_for`),
  so the thread-count gate is no longer an argument either way; the arm crossing is.
- **Host-correct prose is required either way.** The `ohtaka-cpu` suites carried Zen 2 prose that is false on four
  28-core Cascade Lake sockets (one 39424 KiB L3 per socket, 28 CPUs): "NOT L3-LOCAL ... 4 CPUs each, 32 of them",
  the "2 sockets, 8 NUMA nodes" layout, "exposes no cpufreq" (fat does expose it), and "No MKL arm". The `-fat-`
  files carry the fat layout, the boost and observer declarations and the MKL-only arm themselves, and the
  `ohtaka-cpu` files no longer list `ohtaka-fat`, so neither page carries the other machine's prose.
