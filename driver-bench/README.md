# driver-bench: LLT and LU drivers, colmat-next against colmat-rs

A standalone Rust benchmark of two factorization drivers on one thread: the Cholesky factorization
(`llt`) and the LU factorization with partial pivoting (`lu`) of colmat-next-rs (`colmat-lapack` on
`NativeBackend`), against the same factorizations in colmat-rs. It is the benchmark behind
tensor4all/colmat-next-rs#83's serial check, added here so that its numbers can be reproduced.

It is separate from the publication suites and from the tuning-harness runner of #152. A
factorization's input has to be built and restored outside the timed region, and it needs its own
residual check, so it is not a cell of #152's grid. Its records reuse #152's raw-data fields, so a
later stage of that runner can ingest these samples without a second schema (maintainer's direction
on tensor4all/colmat-next-rs#83).

## Layout

| Path | What |
|---|---|
| `colmat-next/` | the colmat-next-rs side: one crate, its own workspace and `Cargo.lock`. The measured revision is the `rev` of its `colmat-*` dependencies. |
| `colmat-rs/` | the colmat-rs side, the same way (`colmat` at its `rev`). |
| `common.rs` | shared by both (`include!`): the inputs, the residual checks, priming, the timing loop and the JSONL record. |
| `build.rs` | shared by both: puts the candidate name, the library revision (from `Cargo.lock`) and `rustc -V` into the binary. |
| `run.sh` | builds both with `--locked`, then times every cell with the two candidates interleaved. |
| `summarize.py` | turns a run directory into a Markdown table. It reads only the saved data. |

Each side is a crate of its own because the two libraries do not build in one dependency graph:
colmat-next-rs patches `t4a-gemm` to a git revision (repeated in `colmat-next/Cargo.toml`, since a
workspace's `[patch]` does not reach a dependent), and colmat-rs builds with the dependencies it ships
with. Neither crate is a member of this repository's `fbench` workspace.

## What is timed

For each primitive (`llt`, `lu`), dtype (`f64`, `c64`) and order `n` (16 to 4096 by default), on
`Par::Seq`:

1. **Input.** An `n x n` column-major matrix is built from a hash of `(i, j)`, the same on both sides:
   - LU: entries in [-1, 1];
   - LLT: Hermitian with diagonal `n + 1`.
2. **Residual check.** One factorization is checked before anything is timed. The check is
   `‖P·A·x − L·(U·x)‖∞` (or `‖A·x − L·(Lᴴ·x)‖∞`) over `n · ‖A‖∞ · ‖x‖∞ · ε`, with a fixed vector
   `x`, and a cell above 100 stops the run. This is an O(n²) check, so it catches a wrong factor or
   permutation; it does not compare rounding.
3. **Priming.** A spin for `BENCH_PRIME_MS` (default 1000) of wall time before every cell, whatever
   its size.
4. **Timing.** Samples of one factorization each. The input is copied back outside the timed
   region, and the scratch is allocated once per cell, so it is not timed. Sampling continues until
   `BENCH_MS` (default 400) of timed calls and at least `BENCH_MIN_SAMPLES` (11, so that a 4096 LU stays within minutes), and stops at
   `BENCH_MAX_SAMPLES` (1001).

`run.sh` runs every `(primitive, dtype)` as an ABBA pair by default: colmat-next, colmat-rs,
colmat-rs, colmat-next (`BENCH_REPS`, default 2). It removes the ambient thread variables from the
measured process.

## Running

```bash
driver-bench/run.sh                       # all cells, into driver-bench/target/runs/<UTC time>/
BENCH_SIZES=16,32,64 BENCH_PRIMITIVES=lu BENCH_DTYPES=f64 driver-bench/run.sh /path/to/out
python3 driver-bench/summarize.py /path/to/out    # again, from the saved data
```

A run directory holds:

- `manifest.json`: the host (model, OS, architecture, CPU count; no hostname), the harness commit
  and dirty state (`results/` aside), the binaries (relative to the repository), the `BENCH_*`
  settings and the placement;
- `samples.jsonl`: one record per sample;
- `summary.md`: per cell, the median, the IQR, the minimum, the median of each rep, and the
  colmat-next / colmat-rs ratio of the medians.

**Published runs.** A published run keeps its `summary.md` and its `manifest.json`, as `run.sh`
wrote them, under `driver-bench/results/<host>/<UTC time>-<colmat-next rev8>/`. `<host>` is a short
machine label, not a profile of `benchmarks/profiles.yaml`. These runs sit outside the suites:
`data/results/`, `result/`, `validate_run` and `gen_index` do not see them. `samples.jsonl` (about
64 MB for all cells) is not committed, so a published table cannot be recomputed from the tree; to
check one, rerun at the revisions its summary names.

**Placement.** On Linux, `BENCH_CPU=<list>` runs the measured process under `taskset -c`. Choose the
CPU set and the idle check as the shared measurement rules say (`tensor4all-agent-rules`,
`rules/benchmark/measurement.md`): the observer off the measured cores, and one measurement at a
time. macOS has no affinity control, so a run there is recorded as `unpinned`. On an Apple host the
timer ticks in 41.7 ns steps, which is coarse against the sub-microsecond `llt` at `n = 16`.

**Moving a revision.** Edit the `rev` in the side's `Cargo.toml`, then run
`cargo update -p colmat-core --precise <sha>` (or `-p colmat`) in that directory, and commit both
files. Every record carries the revision it was built at.

## Record (`samples.jsonl`, schema `driver-bench/1`)

| Field | Value |
|---|---|
| `primitive` | `llt` or `lu` |
| `dtype` | `f64` or `c64` |
| `m`, `n`, `k` | `n`, `n`, `null` |
| `row_stride`, `col_stride` | the input's strides, in elements |
| `flags` | `{"layout": "col-major"}` |
| `candidate` | `colmat-next` or `colmat-rs` |
| `width_requested`, `width_effective` | 1 and 1 (`Par::Seq`) |
| `isa` | the target architecture and the features the host offers, for example `aarch64+neon` or `x86_64+avx512f+avx2+fma` |
| `toolchain` | `rustc -V` of the build |
| `revisions` | `{candidate: commit}`, from `Cargo.lock` |
| `scratch_bytes` | the stack the call was given: the library's scratch query for this call |
| `residual` | the residual of step 2, in units of `n · ‖A‖ · ‖x‖ · ε` |
| `rep` | the rep of `run.sh` (`BENCH_REP`) |
| `sample`, `ns` | the sample's index in its cell and its time in nanoseconds |
