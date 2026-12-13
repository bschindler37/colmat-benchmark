# Timing policies

## Version 2: reliable re-record

The revised contract is in [reliable-measurement.md](reliable-measurement.md).
It retains actual outputs for checks, aligns the factor-only QR boundary, owns
and observes the Rayon pool, retains chronological samples and separate process
sets, and reports median-of-process-medians with distinct within/between SD.
Representative controls must freeze the budgets before the full re-record; the
old GEMM pilot alone does not establish a universal priming duration.

**Fair comparison (rule 7 of the 2026-11-06 audit).** A ratio between two engine
rows compares the same contract on both sides. The primary rows exclude allocation
and layout conversion on **both** sides: the vendor row calls LAPACKE's `_work`
entry points with a workspace and outputs prepared before the clock, and the faer
rows call their in-place/`*_into` routes on a prepared matrix, prepared rights and
a `MemStack` sized by the library's own `*_scratch`. A faer row that times only the
own-in-the-API call (`PartialPivLu::new`, `Llt::new`, owning `qr`, the `gesdd`/`syevd`
wrappers) carries the `api-inclusive` note: those rows are API cost, they are
published as a labelled secondary table, and they are never divided against a
vendor row. The joined page keys cells on `note`, so a note mismatch is a
different cell and not a ratio. LAPACKE's row-major path allocates a transposed copy inside the call, so a
vendored driver family is measured column-major only and its
C-order cell is `skipped` with the reason; `gemm` keeps both orders. `fbench`
enforces the harness half with `no_row_allocates_inside_run` (a counting
allocator armed around `Op::run`) and the vendor half with
`vendor_drivers_are_column_major_only`; the declarations of what those cannot see
(a library's own C-level `malloc`) are in
[reliable-measurement.md](reliable-measurement.md) and the suite's
`known_blind_spots`.

Historical numerical pages remain version 1. The new policy does not retroactively
repair those measurements or support comparing ratios across timing versions.

## Historical version 1

Recorded in every `run.yaml` as `timing_policy`. A run carries the version in
force when it was taken; do not compare ratios across versions, and do not use an
earlier version's numbers to assess a later library revision.

## What is timed

The common loop clocks `Op::run`; `Op::prepare`, fixture construction, and
`Op::check` are outside it. GEMM uses preallocated input/output buffers and restores
the output outside timing. From timing version 2 on, no primary row allocates or
converts layout inside `run` (see the fair-comparison rule above); before it, the
vendor `qr_factor` copied its input and allocated `tau`, `ipiv` and LAPACKE's
workspace inside `run` while faer's low-level route prepared those buffers outside
it: those were not equivalent factorization-only measurements. The owning faer
routes still allocate inside `run`, by design of their API, and are labelled
`api-inclusive` for that reason. A timed call that returns an owning result does not
destroy its previous outputs either: `prepare` moves them to a retained stash before
the clock, so no deallocation is timed on any row.
Common timer code alone is not evidence of equivalent work or steady state.
Several composite checks refactor input instead of inspecting the timed result;
a successful check there does not validate the exact result that was timed.
Upstream faer's own bench page (`faer/examples/bench.rs` + `bench.toml`) restores
inputs inside the clock. Compare only after auditing the actual API boundary.

**Allocation performed inside the measured call stays inside the clock**, and the
rows that do it are the `api-inclusive` ones. The fork's two row splits allocate
their partial buffers inside the public call and the public scratch function does
not expose them; the campaign reports that as it is instead of changing faer's
API to make the boundary look cleaner, and keeps those rows out of the primary
ratios.

Tensor construction, dtype dispatch, tlinalg batching/packing and tenferro
session entry are other repositories' work and are not in any number here.

## Priming

At least 0.5 s of untimed, time-based priming per row, and the same amount of
time on every row. A fixed call count is not equivalent. Startup/order sensitivity
has been observed, but neither its hardware cause nor a sufficient priming duration
has been established by the current controls. The sibling harness in `tlinalg-rs` records
`minimum_untimed_priming_ms: 500` while `tprims-rs`'s timer performed a single
warm-up call; `fbench` measures the priming time instead, and the recorder records
the value it was asked for.

A v2 run recorded with less than the frozen v2 settings (`--prime-ms 250 --reps 5`,
[protocol-v2-baseline.md](protocol-v2-baseline.md) section 1) is refused by
`scripts/record_run.py`, which names both numbers: such a run is recorded only when the operator
passes `--allow-sub-frozen`, and then `benchmarks/campaign.yaml` `timing.baseline` marks it: its page
header and its `result/INDEX.md` status say it is not comparable with the v2 pages that met them (the
status reads `sub-frozen` and names the priming and the reps it used), and a
verdict on its page also needs a ratio beyond 1.10x, because too little priming reads a few
percent fast (the ohtaka-fat runs of #101 used 100 ms / 3 reps to fit a 30-minute queue; #109,
colmat-benchmark#151).
The 1.10x is a judgement (about three times the ~3% measured at 150 ms; the bias at 100 ms
was never measured), so the marking, not the margin, is what keeps such cells apart.

The marking also keeps such a run out of the landing page's win share across pins: **a pin recorded
below the frozen timing baseline does not contribute to the across-pin win share.** The line has no
point for that pin and the section names the reasons, because its cells read a few percent fast and
a point beside a v2 pin would compare two measurements taken differently (`family_matrix.pin_point`).

## Thread budget

`--threads N` is required. At `N=1` both faer adapters select `Par::Seq`. At larger
budgets the fork row owns a `threadteam` team of `N` members for the whole measured loop
(`faer::team::with_team` since tensor4all/faer#85, where a team token is the only parallel
route and cannot be built from a number), and the upstream row holds the spindle worker group
as it always has. A fork checkout from before the team API still selects `Par::rayon(N)`,
which was a splitting hint rather than a host-owned pool, so its threaded labels are not
verified worker counts.
The vendor budget is set and read back once at startup (`openblas_*num_threads`
for OpenBLAS, OpenMP setter plus `mkl_get_max_threads` for MKL); a mismatch is an
error. This is the reported maximum budget, not a trace of active worker usage. The ambient `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`,
`RAYON_NUM_THREADS`, the MKL budget/domain and interface/threading-layer variables
and the OpenMP limit/placement variables are removed from the measured process,
and their absence is recorded. The harness pins MKL's LP64 interface and its
threading layer before the first MKL call, because MKL otherwise lets the
environment choose them and the interface layer is an ABI.

## Statistic and repetitions

`best` wall time per engine row and case, over 5 timed repetitions, with the
complete set repeated for A/A when a comparison is being made. The harness
reports the best time per row; the report aggregates repeats and prints the A/A
spread. A single scan flags suspects; a complete-set repeat alone also does not
remove systematic order or process-state effects.

The intermediate v1 harness additionally retained `samples_ms`, an optional JSON array of
**all** timed calls in chronological order, for each successful row. It is empty
for skipped/failed rows. Historical CSVs have no such array; its absence is not a
measurement of zero variance. Existing `total_ms`/`per_item_us` remain best-of,
and the legacy report still aggregates those minima, not sample distributions.

Use `python3 scripts/summarize_samples.py run*.csv > distributions.csv` to obtain
per-file, per-record sample count, mean, median, sample variance, SD and range.
Duplicate case occurrences remain separate. Sequential calls are not independent
process trials; do not pool them to manufacture confidence intervals.
`--rotate-rows K` is an explicit row-order probe, not an automatic recorder policy
or a guarantee of fairness. No new repetitions, priming or estimator default is
adopted until the pilot extends to representative cases. The bounded GEMM pilot
and its source/binary identities live under `data/probes/20261015-reliability-gemm/`.

**The noise floor is measured here, not inherited.** The sibling's measured floor
includes tlinalg's lane policy, which this campaign removes, so the direct-faer
pooled spread is a property of this harness and this host and is measured here
before any pooled number is quoted as a value. The sibling's own result stands
for its rows only: a per-cell claim there is made on the 1T rows (a complete set
reproduces to about 3%), the pooled 8T rows move by up to 2.5x between complete
sets of identical code, and the vendor's threaded rows sit in between. Until this
campaign has its own A/A pair, a table here is a scan. 8T kernel-scaling claims
are made from complete-set A/A pairs, not excluded by a 1T-only rule, because the
fork's row splits are exactly a threaded-kernel change.

## Guarding the host

## What runs when: the gate and the publication are two different runs

The two suites answer different questions, so they run on different triggers.

| | `colmat-kernels` (small) | `colmat-kernels-large`, 1024 tier |
| --- | --- | --- |
| question | *has anything regressed* - the whole family list at every thread budget | *does the result hold at scale* - the first size whose working set leaves the cache |
| shapes | squares 32-512, tall/wide up to `4096x256` | `1024`, `1024^3`, and the boundary shapes `255/257/511/513` |
| thread budgets | 1T, 4T, 8T, 16T (evo2) | 4T, 8T, 16T (evo2) |
| families | 14 declared (`upgrade_factor` is skipped on every arm, so a record measures 13 — the `thirteen-family` count in `pins/colmat.rev`) | the 10 factor/decompose families plus `gemm` |
| working set | 2 MB at 512, resident in L2/L3 | 8 MB at 1024, which fills the Zen5c 8 MiB L3 domain, so bandwidth and reuse dominate |
| cost, both arms | 5h17 (measured 2026-10-19) | 5h37 (measured 2026-10-19) |

On the landing page, the `evo2` tile counts `1–8` threads (`1–8T`); the 16T row measures every core (no observing CPU left) and is `listed, not counted` (the same rule as `ohtaka-fat`'s 112T row).

The regime/family rows for the colmat perf issues are not part of this grid: they are their own
suites, `colmat-kernels-regimes` (f64/c64, order f, 728 family x shape x dtype x order x thread
cells at evo2's four thread rows) and `colmat-kernels-products` (f64/c64, orders c and f, 112), so
the small suite's grid and the measured cost above are unchanged by them, and neither is gated.
Their own cost is not measured yet.

**A candidate pair is gated on the small suite only.** That is where the control rule and the
per-cell tails live, and it is what a merge decision is made on.

**A publication records both, at the same revision, back to back**: the small suite for the whole
declared grid, then the 1024 tier. A publication is the event that moves the pin, and its pages are
what a reader quotes. About eleven hours of wall time, which is the largest thing this machine does
on a schedule.

**The 1024 tier is also required when a diff touches the paths whose behaviour only shows at
scale**: `faer/src/linalg/matmul/**` (kernels, packing, blocking), the panel and blocking code of
`lu`, `qr`, `cholesky`, or anything that changes how work is split across threads. A diff that
touches docs, a dependency, or a dtype-only fix does not need it. The candidate branch that made
this split (`faer#18`, the row-major copy floor) is an example of a change that did *not*: above the
floor it runs the baseline's code path, so the small grid was sufficient and the 1024 tier was not
run for it.

**Anything above 1024 — the 1536 tier and the 2048/3072/4096 squares — runs on demand only**, when a
question needs it, and its page says it was recorded out of cadence. The estimate in
`faer-benchmark#22` is what that decision is made on: 1536 is roughly 3.8x the work of 1024 per cell
and the 2048+ squares 8x to 64x, which is days of wall time rather than hours.

The frozen settings and preconditions for the current baseline are in
[protocol-v2-baseline.md](protocol-v2-baseline.md).

Every measurement runs through `benchmarks/scripts/pinned.sh` in this repository
(the harness owns the protocol, because faer has no `benchmarks/` directory and
the fork's `AGENTS.md` forbids adding one): `taskset` to the declared CPU set, a
3-second `/proc/stat` idle window covering those CPUs **and every CPU sharing
their last-level cache** (SMT siblings included - a measured set that fills only
part of its domain would otherwise leave cache contention invisible), at most 5%
busy before and after, 3 attempts. A spoiled run is discarded, not
published. The recorder holds one campaign-level lock across build, verify and
timing, so no second recorder builds another revision while a measurement runs;
unrelated workloads remain an operator precondition, and that includes the observing side itself.
The guard does not count the run's **own tree** as that load (#231): `pinned.sh` tells the checker
which pids are this run's own (itself and the recorder that launched it), and the checker subtracts
that tree's CPU time from the busy time it judges, per CPU and never more than that CPU was busy.
That is what lets a row whose measured set is every online CPU - where the observing side has nowhere
else to go - pass its own idle gate; everything still above the threshold afterwards rejects the row,
so a foreign process on a measured CPU is unaffected.
Where the machine has an L3 group large enough, a cell's measured threads share one L3 domain; the
agent, the recorder and the guard checker belong on the CPUs outside it. `record_run.py` derives both
sets from the machine topology, refuses to start when its own affinity overlaps the measured set (SMT
siblings included), warns when a declared CPU set spans more than one L3 domain, and prints the derived
free CPUs. `ohtaka-cpu` has only 4-CPU L3 domains, so none of its rows above 1T can be L3-local: the
profile and the suites say so (`NOT L3-LOCAL`), and `scripts/cpu_sets.py check <profile>` verifies the
declared sets against a node's cache topology (#143; contiguous rows only, an interleaved profile such as `ohtaka-fat` is refused with exit 2). It also walks the ancestor chain: an
ancestor that still owns a measured CPU and was using at least 1% of a core over a half-second
sample is refused by name,
because pinning the recorder cannot move the agent that launched it - that is how two runs of this
campaign were spoiled. The pin therefore fails the run
instead of publishing a contaminated number, and no CPU list is hardcoded per machine - the profile
for each host carries its own sets. Before any of that it refuses a host the named profile does not
describe: the profile's declared logical CPU count and SMT state against the host's (`smt/active`,
or the sibling map where the kernel exposes no switch), both sides printed, nothing written. One
profile name describes one machine.

The refusal leaves no trace once it passes, so an admitted run also *states* the pin: the manifest's
`threads.observer` carries the recording process's own `sched_getaffinity` and the CPUs that were
free of every measured L3 domain (`affinity`, `free_cpus`, and the `source` of both), both derived
from this host's topology. A run recorded before that field existed is still valid - the refusal
that admitted it was the same rule - but its observer pin is not visible in its provenance, and the
agent's own pin has to be re-established after a restart because affinity lives in the process.

### Per-cell frequency and temperature sampling

`host.power` records the static power controls once before timing; it does not prove that the
measured CPUs held their clock under load. Under `campaign-toolkit` `20a2d845` (`requirements.txt`,
`campaign_toolkit.frequency`), `scripts/record_run.py` automatically runs a background sampler
(`DEFAULT_INTERVAL_S = 10.0` s) on every pinned profile cell, reading
`/sys/devices/system/cpu/cpuN/cpufreq/scaling_cur_freq` for each measured CPU and the highest
`/sys/class/hwmon/hwmon*/temp*_input`.

- **Sidecar and manifest:** each timed cell writes `<csv>.freq.csv` beside `<csv>` (columns
  `timestamp_unix,sample,cpu,freq_khz,temp_max_c`), and `run.yaml` summarises every thread row under
  `threads.frequency` (`interval_s`, `source`, `ok`, and per-row `freq_khz.{min,mean}`,
  `temp_max_c`, `sample_count`, `samples`, `observer_cpus`, `unobserved`, `min_freq_khz`, `status`,
  `problems`). `scripts/validate_run.py` checks that every named `<csv>.freq.csv` sidecar exists and
  agrees with `threads.frequency`.
- **Observer placement:** `campaign_toolkit.record_run.frequency_observer` pins the sampling thread
  to the row's declared `observer` CPUs in `benchmarks/profiles.yaml` (`8-15` for `1T`/`4T`/`8T` on
  `evo2-zen5-16c-smt-off`, off the measured cores `0`, `0-3`, `0-7`). Samples are taken by the
  observing side off the measured CPUs — evidence about the host run, not per-thread frequency. On
  rows whose declared `observer` is empty (`16T` = `0-15` on `evo2`, `128T` on `ohtaka-cpu`, `112T`
  on `ohtaka-fat`), there is no free CPU on the host, so the sampler records `unobserved: true` and
  samples from the recorder's CPUs.
- **Acceptance floor (`min_freq_khz`):** a profile may declare `min_freq_khz` in
  `benchmarks/profiles.yaml`; `evo2-zen5-16c-smt-off` sets `min_freq_khz: 2850000` (no sample below
  2.85 GHz under the 3.0 GHz OS cap; its six recorded cells held at least 2.965 GHz). Any row with
  a sample below `min_freq_khz` (or with no readable frequency sample when `min_freq_khz` is
  declared and `cells > 0`) sets `threads.frequency.ok: false`, causes `record_run.py` to exit
  non-zero, and is refused by `scripts/publish_report.py`. A profile with no floor and a host that
  exposes no `cpufreq` sysfs (such as `ohtaka-cpu` compute nodes) stays allowed and reports
  frequency as not observable — a floor is never inferred.
- **Historical runs:** runs recorded under `campaign-toolkit` `0a2ff1bf` or earlier (including the
  2026-12-11 `evo2-zen5-16c-smt-off` 0.35.0 record) predate `campaign_toolkit.frequency` and carry
  neither `<csv>.freq.csv` nor `threads.frequency`; they are not retrofitted, `validate_run.py`
  admits an absent `threads.frequency`, and the generated site pages state `not recorded`.
- **On the generated pages:** the site's provenance block (`scripts/gen_site.py`) and the joined
  comparison page (`scripts/gen_comparison.py`) print this in one wording, from
  `gen_comparison.frequency_text`: the sampling caveat, the per-thread reading, the row's declared
  `min_freq_khz` or `no floor declared` (never left to be inferred), and the record's own verdict
  taken from each row's `status` — `below declared floor` for `below_min_freq`, `unmeasured` for a
  row with no readable sample under a declared floor — so `ok: false` is never printed as a floor
  breach it did not record. A run whose `threads.frequency.ok` is false is refused publication, so
  that verdict describes a record's own state, not a claim about a number on a page. The item is
  printed per group of arms that share a record: the arms of a publication are separate runs, and
  an arm whose record differs (or is absent) is never described by another arm's.

## What a report may and may not claim

A report states the fork revision, the upstream revision, the harness, the host,
the vendor and its kernel, the coverage and the guards, and it is a claim about
*that* cell. It is not evidence about a population the run did not contain: a grid
whose large regime has unit batch extent says nothing about per-batch-element
cost at that size, and the index's `coverage` column plus
`run_spec.populations[].skipped` are the mechanisms that keep that visible. C and
F order are separate cells, and a C-order cell may not be read as the F-order one.
