# Tuning harness (stage 1): per-primitive candidate sweep

Stage 1 of the tuning harness ([`colmat-benchmark#152`](https://github.com/tensor4all/colmat-benchmark/issues/152)) measures **one BLAS-like primitive across declared candidates** and saves every raw sample so that an offline analysis script can derive per-CPU kernel/schedule crossovers from saved data alone.

This is separate from the publication suites under `benchmarks/suites/` and never writes to `data/` or `result/`. It reuses the repository's existing infrastructure: `pins/colmat.rev`, `benchmarks/campaign.yaml`, `benchmarks/profiles.yaml`, `scripts/cpu_sets.py`, `benchmarks/scripts/pinned.sh`, `scripts/build_for_faer_rev.sh`, `scripts/pair_feature_arms.py`'s pairing rule, and `campaign_toolkit`.

## Files

| Path | Role |
|---|---|
| `benchmarks/tuning/gemm-f64.yaml` | Declared stage 1 grid for `colmat` `f64` GEMM |
| `fbench/src/bin/tune_gemm.rs` | Measurement binary (`colmat::linalg::matmul::matmul` with held team, pre-timing reference check, JSONL emitter) |
| `scripts/tune_sweep.py` | Sweep runner: parses the YAML grid, resolves CPU sets, builds via `build_for_faer_rev.sh`, runs through `pinned.sh`, writes `manifest.json` + `samples.jsonl` + `dropped.jsonl` |
| `scripts/tune_analyze.py` | Offline analyzer: computes per-cell winners under the pairing rule and prints crossovers per axis with deciding cells |

Stage 1 candidates are forced team widths (`kind: forced_width` only — `team-1`, `team-2`, `team-4`, `team-8`) through public `colmat::linalg::matmul::matmul` with a held `threadteam` team at `pins/colmat.rev`. Any other candidate `kind` (including `candidate_build`, or candidate-level `checkout`/`extra_features` keys) is refused by the stage 1 validator; a candidate build with `colmat-rs`'s tile-split ceiling disabled requires a `colmat-rs` revision and is a follow-up.

## Declared grid YAML format

Declared grids live under `benchmarks/tuning/<id>.yaml` (outside `benchmarks/suites/`, which is reserved for publication suites). A cell that is not declared is never timed.

Top-level keys:

- `schema_version`: `1`
- `id`: grid identifier (e.g. `gemm-f64`)
- `primitive`: primitive name (`gemm`)
- `dtype`: scalar type (`f64`)
- `default_profile`: hardware profile name from `benchmarks/profiles.yaml` (e.g. `evo2-zen5-16c`)
- `orders`: list of layout/stride specs (`f`/`c`, or `{name, order, ld_pad}` where `ld_pad` pads the leading dimension)
- `team_widths`: requested thread budgets (e.g. `[1, 2, 4, 8]`)
- `shapes`: mapping of group name -> list of `{m, n, k}` entries (`C[m,n] = A[m,k] * B[k,n]`)
- `candidates`: list of `{name, kind, forced_width, description}`. Stage 1 accepts only `kind: forced_width` (built from the single pinned binary); `kind: candidate_build` and candidate-level `checkout`/`extra_features` keys are refused until a candidate-build path is implemented as a follow-up. For a cell with `width_requested = W`, only candidates with `forced_width <= W` run (never oversubscribing the pinned CPU set)
- `repetitions`: `{sets, prime_ms, samples, min_sample_ms, max_samples, interleave}` (`rotate`, `abba`, or `fixed`)
- `noise_rule`: validated against the implemented pairing rule — `rule` must be `pair_feature_arms_v1`, `set_statistic` must be `median` or `min`, `spread` must be `range_over_median`, `require_non_overlapping_ranges` must be a boolean, `min_sets` must be an integer >= 1, and `min_ratio_margin` must be a finite number >= 0.0 (any other value is refused)
- `correctness`: validated against the implemented correctness gate — `reference` must be `naive_f64_gemm`, `tolerance_formula` must be `"tol * max(m, n, k) * max(frob(c_ref), 1.0)"`, `tol` must be a finite number > 0, and `on_failure` must be `drop_candidate_from_cell` (any other value is refused)

## How to run

Validate the grid and inspect the resolved CPU sets without building or measuring:

```bash
python3 scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile evo2-zen5-16c --dry-run
```

Run a sweep on the target measurement host (after `./scripts/setup_extern_deps.sh`):

```bash
python3 scripts/tune_sweep.py \
  --grid benchmarks/tuning/gemm-f64.yaml \
  --profile evo2-zen5-16c
```

Optional filters (every filter value must be declared in the grid; overrides are recorded in `manifest.json`):

```bash
python3 scripts/tune_sweep.py \
  --grid benchmarks/tuning/gemm-f64.yaml \
  --profile evo2-zen5-16c \
  --widths 4,8 --groups square-small --orders f \
  --out /path/to/run-dir
```

Analyze saved data alone (no re-measurement):

```bash
python3 scripts/tune_analyze.py target/tuning/gemm-f64/<timestamp>
python3 scripts/tune_analyze.py target/tuning/gemm-f64/<timestamp> --json /tmp/analysis.json
```

Validate a saved run directory:

```bash
python3 scripts/tune_sweep.py --validate target/tuning/gemm-f64/<timestamp>
```

## Where data goes and raw schema

By default, runs are written to `target/tuning/<grid-id>/<UTC-timestamp>/` (under `target/`, which is gitignored; `data/` and `result/` are never modified):

- `manifest.json` (`colmat-tune-manifest/1`): the full declared grid and its sha256, host record (`campaign_toolkit.hostinfo.collect()`), profile/placement/CPU sets and observed affinity, `colmat` + harness revisions (and whether `colmat` matches `pins/colmat.rev`), compiler target, binary sha256 hashes, overrides, counts, and any dropped candidates. When `--binary` is supplied without `--colmat-rev` or a git `--checkout`, `revisions.colmat.commit` (and every sample's `revisions.colmat`) is recorded as `"unknown"` with `matches_pin: false` rather than attributing the prebuilt binary to `pins/colmat.rev`.
- `samples.jsonl` (`colmat-tune/1`): one JSON object per timed sample containing `primitive`, `dtype`, `m`, `n`, `k`, `shape_group`, `row_stride`, `col_stride`, `strides` (`a`/`b`/`c`), `flags`, `candidate`, `width_requested`, `width_effective`, `isa`, `toolchain`, `binary_sha256`, `revisions` (`colmat`, `harness`, dirty flags), `scratch_bytes` (`null` when not exposed by the public API), `residual`, `rep`, `sample`, and `ns`.
- `dropped.jsonl` (`colmat-tune-drop/1`): one JSON object per candidate dropped by the pre-timing correctness gate, carrying cell/stride/flag/candidate metadata plus `isa`, `toolchain`, `binary_sha256`, `revisions` (`colmat`, `harness`, dirty flags — used by the analyser's mixed-run refusal), `rep`, `residual`, `tolerance`, `non_finite`, and `reason`. A failing candidate is never primed or timed on that cell.
- `guard-<W>T-rep<R>.log` and `affinity-<W>T-rep<R>.txt`: `pinned.sh` idle-guard logs and `/proc/self/status` `Cpus_allowed_list` sidecars.

## Pairing rule and crossovers

`scripts/tune_analyze.py` keeps sample loading (`load_run_data`) separate from manifest provenance (`load_run_provenance` / `RunProvenance`):

- Every sample and drop record is validated through `validate_sample_record` / `validate_drop_record`, including cross-checking `row_stride`, `col_stride`, and `strides.{a,b,c}` against `(m, n, k, order, ld_pad)`.
- Cell identity keys include `(revisions.colmat, isa, toolchain, binary_sha256)` (folding `binaries.pinned.sha256` from provenance), and inputs mixing records from different runs, multiple binaries in provenance, or `revisions.colmat == "unknown"` without a binary sha256 are refused so different revisions/ISAs/toolchains/binaries cannot silently produce a winner.
- Provenance (`manifest.json`: grid, host, revisions, binary hashes) is loaded only from `manifest.json` and never inferred from sample records; a missing or invalid manifest is reported explicitly in both the text report and the structured JSON output.

For each valid cell, `scripts/tune_analyze.py` reduces each `(cell, candidate, rep)` to one per-set time (`set_statistic`, `median` or `min`, default `median`) and applies `scripts/pair_feature_arms.py`'s rule across outer sets:

- `spread = (max - min) / median`
- Candidate A decisively beats B only when their `[min, max]` set ranges do not overlap and `median(B) / median(A) - 1 > max(spread(A), spread(B))`.
- A candidate wins a cell only if it decisively beats every other surviving candidate; otherwise the cell is `flat` (or `single` / `insufficient` / `all_dropped`).

Crossovers are reported along every applicable axis (`square_n`, `m`, `n`, `k`, `width_requested`, `order`), listing the deciding cells immediately before and after each winner transition plus any intervening flat cells.
