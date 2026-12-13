# `colmat-benchmark`

> ## 📈 Results: **<https://tensor4all.org/colmat-benchmark/>**
>
> colmat against MKL, OpenBLAS and AOCL, one section per vendor, per machine and per family, with
> the strictest view ("vs the fastest of all") folded underneath. Generated from `data/` on every
> deploy; the page's own "How the numbers are made" states the cell rule and the verdict.

The benchmark campaign for [colmat](https://github.com/tensor4all/colmat-rs) (`tensor4all/colmat-rs`,
the tensor4all fork of `faer`): results keyed by **library commit × hardware profile × vendor arm**,
measured at colmat's own API, with upstream `faer` as the baseline row. It has the same shape as
[`tlinalg-benchmark`](https://github.com/tensor4all/tlinalg-benchmark) and
[`tcontract-benchmark`](https://github.com/tensor4all/tcontract-benchmark), one layer down.

| | |
|---|---|
| Current pages | [`result/INDEX.md`](result/INDEX.md) (generated); older ones in [`result/HISTORY.md`](result/HISTORY.md); read [`docs/dataset-status.md`](docs/dataset-status.md) first (pages recorded before #49 carry withdrawn cells; the provisional-dataset and provenance notes are in [`docs/how-it-works.md`](docs/how-it-works.md#status-moved-from-the-readme)) |
| What the campaign measures, and when it is done | [`docs/benchmark-set.md`](docs/benchmark-set.md): the hosts, vendor arms and suites, and the pages that count |
| How a run is recorded, the vendor arms, tooling, page → raw data | [`docs/how-it-works.md`](docs/how-it-works.md), including [Which families each arm measures](docs/how-it-works.md#which-families-each-arm-measures) and [the AOCL arm](docs/how-it-works.md#the-aocl-arm-lapack-aocl) |
| Result layout | [`docs/results.md`](docs/results.md) |
| Rules and runbook | [`docs/rules.md`](docs/rules.md), [`docs/merge-procedure.md`](docs/merge-procedure.md), [`AGENTS.md`](AGENTS.md) |
| Measurement audit | [`docs/measurement-audit-2026-11-06.md`](docs/measurement-audit-2026-11-06.md): what each timed call includes, per family and arm |
| Timing policy and protocol | [`docs/timing-policy.md`](docs/timing-policy.md), [`docs/protocol-v2-baseline.md`](docs/protocol-v2-baseline.md), [`docs/reliable-measurement.md`](docs/reliable-measurement.md) |
| Provisional vs clean datasets | [`docs/provisional-and-clean-datasets.md`](docs/provisional-and-clean-datasets.md) |
| Design record | [`docs/worklog.md`](docs/worklog.md), [`docs/reviews/`](docs/reviews/) |
| Reference revisions | [`pins/colmat.rev`](pins/colmat.rev), [`pins/upstream-faer.rev`](pins/upstream-faer.rev) |
| Provenance | [`docs/provenance.md`](docs/provenance.md) |
| colmat-next's LLT and LU drivers against colmat-rs, one thread (standalone, not a suite) | [`driver-bench/README.md`](driver-bench/README.md) (tensor4all/colmat-next-rs#83) |
| Stage 1 tuning harness: per-primitive candidate sweep (`f64` GEMM, not a publication suite) | [`docs/tuning-harness.md`](docs/tuning-harness.md) (`benchmarks/tuning/gemm-f64.yaml`, `scripts/tune_sweep.py`, `scripts/tune_analyze.py`; #152) |

It is not colmat's per-PR gate, not tlinalg/tenferro marshalling (their own benchmarks' rows), and
not upstream's website bench page. No API change to `colmat` follows from it.

## Families

One row of the table is one `fbench --family` name. The suite that declares a family's shapes, thread
budgets and arms is `benchmarks/suites/colmat-kernels.yaml` (and `colmat-kernels-large.yaml` for the large
tiers); a family a provider cannot take is recorded `skipped`, never dropped. **New** marks the rows added
for the colmat perf issues (`tensor4all/colmat-rs`), which are declared and not yet measured; they are the
suites `colmat-kernels-regimes.yaml` (LAPACK-driver families, column-major) and
`colmat-kernels-products.yaml` (`gemm` K = 1 and `triangular_matmul`, both orders), not part of the per-PR gate.

| Family | Call | colmat / faer / vendor | Issue |
| --- | --- | --- | --- |
| `gemm` | `matmul` into a prepared destination | all three; K = 1 shapes (`MxKxN`, K = 1) are the rank-update route | colmat-rs#44 (partial; **new** shapes) |
| `lu`, `full_piv_lu`, `cholesky`, `solve`, `triangular_solve` | factor / solve | all three (`full_piv_lu` vendor: square `?getc2`) | |
| `qr_factor`, `qr` | compact QR, QR with explicit Q | all three | colmat-rs#286, #275 (**new** OpenBLAS cells at n = 32..256) |
| `svd_values`, `svd_thin` | `gesdd` JOBZ='N' / 'S' | all three | colmat-rs#271 (**new** OpenBLAS cells at n = 32..128) |
| `svd_full` | `gesdd` JOBZ='A' (whole `U`, `V`) | all three | colmat-rs#288 (**new**) |
| `eigh` | self-adjoint EVD | all three | |
| `eig`, `eig_diag`, `eig_triu` | non-symmetric EVD, right vectors; dense, diagonal, upper triangular input; f64, c64 | colmat and vendor; faer is `skipped` | colmat-rs#285, #345 (#345 partial; **new**) |
| `schur`, `schur_diag`, `schur_triu` | Schur iteration alone on an upper Hessenberg input (`hseqr` JOB='S') | colmat and vendor; faer is `skipped` | colmat-rs#285, #345 (#345 partial; **new**) |
| `cholesky_upper` | UPLO='U' on a column-major matrix (colmat: LLT of the transposed view) | all three, column-major only | colmat-rs#272 (**new**) |
| `triangular_matmul` | product into the lower triangle of the destination | colmat and faer (faer c64 is `skipped`: wrong on hosts without AVX-512); no vendor route | colmat-rs#44 (**new**) |
| `upgrade_factor`, `householder_apply` | Householder factor upgrade / block apply | colmat and faer | |

The regimes `tiny` (n = 4/8/16, colmat-rs#69) and `width-regime` (colmat-rs#280, partial) reuse the families above
at the sizes those issues name.

## Tuning harness (stage 1)

Separate from the publication suites above, the stage 1 tuning harness (`colmat-benchmark#152`) sweeps a single BLAS-like primitive (`colmat` `f64` GEMM) across declared forced-team-width candidates (`team-1`, `team-2`, `team-4`, `team-8`) with a held team, checks correctness against a naive reference before timing (dropping failing candidates from that cell), and derives per-axis crossovers from saved data alone.

- **Declared grid YAML:** [`benchmarks/tuning/gemm-f64.yaml`](benchmarks/tuning/gemm-f64.yaml) declares `primitive`, `dtype`, `orders` (and `ld_pad` strides), `team_widths` (`1/2/4/8`), grouped `shapes`, `candidates`, `repetitions`, `noise_rule`, and `correctness`. Undeclared cells are never timed.
- **How to run:**
  ```bash
  python3 scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile evo2-zen5-16c --dry-run
  python3 scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile evo2-zen5-16c
  python3 scripts/tune_analyze.py target/tuning/gemm-f64/<timestamp>
  ```
- **Where data goes:** `target/tuning/<grid-id>/<UTC-timestamp>/` (`manifest.json`, `samples.jsonl`, `dropped.jsonl`, guard logs), under gitignored `target/`; `data/` and `result/` are never modified. See [`docs/tuning-harness.md`](docs/tuning-harness.md) for the full schema and options.
