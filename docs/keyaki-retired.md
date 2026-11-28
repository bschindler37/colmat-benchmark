# `keyaki-64` and `keyaki-64-os-shared` are retired (2026-11-29)

Maintainer decision, 2026-11-29: the keyaki host (AMD EPYC 7702P, Zen 2, measured in Docker) is out
of benchmarking. Both profiles are marked `retired: true` in `benchmarks/profiles.yaml`.

## Why two profiles, and what each would have been compared with

- `keyaki-64`: the 16/32/60T rows, with CPUs 0-3 left to the observing side. It would have been
  compared with the other Zen 2 profiles, `ohtaka-cpu` and `ohtaka-fat`.
- `keyaki-64-os-shared`: the 64T row, which measures every core and so cannot meet the observer
  rule; it was kept in a profile of its own so it was never read next to the 60T row of `keyaki-64`.

## What replaces them

`ohtaka-cpu` and `ohtaka-fat` are the Zen 2 figures now, and `evo2-zen5-16c` is the Zen 5 one.
Nothing replaces `keyaki-64-os-shared` specifically: no remaining profile records a Zen 2
full-machine row on a host that also runs its own tooling.

## What changed

- `benchmarks/profiles.yaml`: both profiles kept, marked retired (their two manifests name them).
- Suites `colmat-kernels-keyaki` and `colmat-kernels-keyaki-os-shared` are **removed**
  (recoverable from git history), with their `aliases.suites` and `suite_sha256` entries. Removing
  a suite declaration is `gen_index.py`'s own retirement convention: the recorded pages are
  indexed as `suite-removed` / `retired` rows (`result/INDEX.md`, history, never a cell) instead of
  `missing` rows that look like work owed. Emptying `required_profiles` instead was tried and
  fails `campaign_toolkit.declarations` (the suite's `cpu_sets` names a profile it no longer lists).
- CI: the validator reports `suite_id '...' has no benchmarks/suites/*.yaml declaration` for the
  two frozen manifests (`benchmarks/keyaki-frozen.txt`); only that message (and the zen5-style
  `does not list profile`) is tolerated, only for them. A new keyaki recording fails CI.

## What does not change

`result/keyaki-64*/**` and `data/results/keyaki-64*/**` stay. Nothing is re-recorded.
