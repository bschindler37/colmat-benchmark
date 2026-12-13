#!/usr/bin/env bash
# Refuse a fork checkout the harness cannot link (colmat-benchmark#61).
#
#   check_fork_generation.sh <fork-dir>
#
# `fbench` names the measured library `colmat` and its default features (`fork-par-shape`,
# `fork-team`) are the API of the committed lock: `ParShape` workspace queries and the threadteam
# team route. A checkout from before that (the pre-ParShape / pre-team generations, tagged
# `faer-v0.24.x`..`v0.26`) cannot be linked, for two reasons that no feature flag removes:
#   * its package is still named `t4a-faer`, so the `[patch.crates-io.colmat]` path entry does not
#     match it and cargo links the registry crate instead (the preflight would refuse it), and
#   * `fork-team` names the feature `colmat/threadteam`, which cargo checks at resolution time even
#     with the feature off, so a manifest that lacks it does not resolve at all.
# Supporting that generation would mean linking a `t4a-faer` crate, which is not wanted in new work,
# so the old path is retired: it fails here, before any build, saying why. Exit 0 = buildable.
set -u
fork_dir="${1:?usage: check_fork_generation.sh <fork-dir>}"
manifest="$fork_dir/faer/Cargo.toml"
lib="$fork_dir/faer/src/lib.rs"
team="$fork_dir/faer/src/utils/team.rs"
fail=()
[[ -f "$manifest" ]] || { echo "ERROR: $manifest not found: not a fork checkout" >&2; exit 1; }
name="$(python3 -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb")).get("package", {}).get("name", ""))' "$manifest")"
[[ "$name" == colmat ]] || fail+=("its package is named '$name', not 'colmat'")
grep -qs '^pub enum ParShape' "$lib" || fail+=("it has no ParShape workspace-query API")
grep -qs 'pub fn with_team' "$team" || fail+=("it has no threadteam team API (utils/team.rs with_team)")
if [[ ${#fail[@]} -gt 0 ]]; then
    {
        echo "ERROR: the fork checkout $fork_dir is an older generation that fbench can no longer build:"
        for f in "${fail[@]}"; do echo "  - $f"; done
        echo "The pre-ParShape / pre-team build path was retired (colmat-benchmark#61): such a checkout"
        echo "cannot be linked as 'colmat'. Measure it with the harness revision that was current for it."
    } >&2
    exit 1
fi
