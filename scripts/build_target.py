#!/usr/bin/env python3
"""The compiler target a build must name, resolved from the declared profile (#153).

`cargo` compiles for the toolchain's own x86-64 baseline when the flags name no `-C target-cpu`,
and no record said which one a page was built with: two pages behind the same binary hash can be
different kernels of the same library, and a ratio between them is not a ratio between the
libraries (colmat-benchmark#153). So a build names its target or it is refused.

* `benchmarks/profiles.yaml` declares it, per hardware profile, under `targets:` -- the
  `target_cpu` and `target_features` a build recorded under that profile must use. `default` is a
  declaration like any other: it says "the toolchain's own baseline", so a build that falls back
  to it does so on purpose and says so, instead of falling back by omission.
* `--target-cpu`/`--target-features` override the declaration, for a build that is not a profile's
  (a probe, an ad-hoc build) -- but one of them has to name the target: there is no silent default.
* A `-C target-cpu`/`-C target-feature` already in `RUSTFLAGS` (or `CARGO_ENCODED_RUSTFLAGS`) that
  contradicts the declaration is refused rather than appended to: two targets in one command line
  is a build whose kernel nobody can state.

What comes back is the final flag string (the declared target added, the other flags kept) and the
three values a build record carries: `BUILD_TARGET_CPU`, `BUILD_TARGET_FEATURES` and
`BUILD_TARGET_SOURCE` (where the target came from: a profile, or a flag).

    scripts/build_target.py --target-profile evo2-zen5-16c            # shell assignments
    scripts/build_target.py --target-cpu default --rustflags '-C foo'

called from `scripts/build_for_faer_rev.sh` (which evals the output) and from the recorder
(`apply_target` in `scripts/record_run.py`, which exports it for the build it then runs).
"""
import argparse
import os
import pathlib
import shlex
import sys

try:
    import yaml
except ImportError:
    yaml = None

DEFAULT = "default"
# The two codegen keys a kernel is named by: `-C target-cpu=` and `-C target-feature=`.
KEYS = {"target-cpu": "cpu", "target-feature": "features"}


class Refusal(Exception):
    """A build whose compiler target cannot be stated. The message is the refusal text."""


def profiles_file(root=None):
    """`benchmarks/profiles.yaml` of the campaign this script lies in."""
    if root is not None:
        return pathlib.Path(root) / "benchmarks" / "profiles.yaml"
    return pathlib.Path(__file__).resolve().parent.parent / "benchmarks" / "profiles.yaml"


def declared(profile, path=None):
    """`(target_cpu, target_features)` the profile declares, `(None, None)` when it declares none.

    The `targets:` section is keyed by profile name and holds the two values; a profile listed by
    bare name in `profiles:` (resolved from the toolkit's shared library) is declared here too,
    because the machine's ISA is not part of the shared profile schema.
    """
    path = pathlib.Path(path or profiles_file())
    if not profile:
        return None, None
    if yaml is None:
        raise Refusal(
            f"ERROR: {sys.executable} has no PyYAML (`yaml`), required to read {path} "
            f"(colmat-benchmark#153); activate the campaign venv (requirements.txt) or set "
            f"FBENCH_PYTHON to an interpreter with PyYAML")
    try:
        doc = yaml.safe_load(path.read_text()) or {}
    except OSError as error:
        raise Refusal(f"ERROR: cannot read {path} ({error}), so this build cannot be given the "
                      f"compiler target its profile declares (colmat-benchmark#153)")
    except yaml.YAMLError as error:
        raise Refusal(f"ERROR: {path} is not valid YAML ({error}), so this build cannot be given "
                      f"the compiler target its profile declares (colmat-benchmark#153)")
    targets = doc.get("targets") or {}
    entry = targets.get(profile) if isinstance(targets, dict) else None
    if entry is None:
        return None, None
    if not isinstance(entry, dict):
        raise Refusal(f"ERROR: {path} declares `targets.{profile}` as {entry!r}; it must be a "
                      f"mapping with `target_cpu` and (optionally) `target_features`")
    unknown = set(entry) - {"target_cpu", "target_features", "notes"}
    if unknown:
        raise Refusal(f"ERROR: {path} declares unknown key(s) {sorted(unknown)} under "
                      f"`targets.{profile}`; only `target_cpu`, `target_features` and `notes` are read")
    cpu, features = entry.get("target_cpu"), entry.get("target_features")
    for key, value in (("target_cpu", cpu), ("target_features", features)):
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise Refusal(f"ERROR: {path} declares `targets.{profile}.{key}` as {value!r}; it must "
                          f"be a non-empty string, `default` for the toolchain's own choice")
    return cpu, features


def split_flags(tokens):
    """`(the tokens without a target key, {'cpu': value, 'features': value})`.

    Reads `-C target-cpu=X`, `-C target-cpu X`, `-Ctarget-cpu=X`, `-Ctarget-cpu X`,
    `--codegen target-cpu=X`, `--codegen=target-cpu=X`, and `--codegen target-cpu X`
    (and the same spellings for `target-feature`); anything else is left untouched.
    """
    kept, found, i = [], {}, 0
    while i < len(tokens):
        token, pair, width = tokens[i], None, 1
        if token in ("-C", "--codegen") and i + 1 < len(tokens):
            pair, width = tokens[i + 1], 2
        elif token.startswith("--codegen="):
            pair = token.split("=", 1)[1]
        elif token.startswith("-C") and token != "-C":
            pair = token[2:]
        if pair:
            key, sep, value = pair.partition("=")
            if sep and key in KEYS:
                found[KEYS[key]] = value
                i += width
                continue
            if not sep and key in KEYS and i + width < len(tokens):
                found[KEYS[key]] = tokens[i + width]
                i += width + 1
                continue
        kept.append(token)
        i += 1
    return kept, found


def resolve(profile=None, target_cpu=None, target_features=None, rustflags="",
            encoded_rustflags=None, path=None):
    """The build's target and the flags that make it one, or `Refusal`.

    `profile` is the hardware profile the build is for (None for a build that is nobody's), and
    the two `target_*` arguments override its declaration. Returns `target_cpu`,
    `target_features`, `source`, `flags` (the tokens added to the ambient ones), `rustflags` and
    `encoded_rustflags` (the final strings; the latter is None when the caller had none or when
    it would be empty, so callers unset `CARGO_ENCODED_RUSTFLAGS` instead of leaving an empty
    value that would make cargo ignore `RUSTFLAGS`).
    """
    path = pathlib.Path(path or profiles_file())
    declared_cpu, declared_features = declared(profile, path)
    cpu = target_cpu or declared_cpu
    features = target_features or declared_features or DEFAULT
    if not cpu:
        if profile:
            where = f"profile {profile!r} declares no `targets.{profile}.target_cpu` in {path}"
            how = (f"Pass `--target-cpu default` to build for that baseline (or `--target-cpu <cpu>` "
                   f"with `--target-features <list>`), or declare `targets.{profile}` in {path}.")
        else:
            where = "no hardware profile was named (neither `--target-profile` nor `$FBENCH_PROFILE`)"
            how = (f"Pass `--target-profile <profile>` (e.g. `--target-profile ohtaka-fat`) to use "
                   f"the target declared in {path}, or `--target-cpu default` (or `--target-cpu <cpu>` "
                   f"with `--target-features <list>`) for a one-off build.")
        raise Refusal(
            f"ERROR: this build does not name its compiler target: {where}, and no --target-cpu "
            f"was given. cargo would compile for the toolchain's own baseline without saying so, "
            f"and two pages behind the same binary hash would then be different kernels "
            f"(colmat-benchmark#153). {how}")
    source = "flag" if (target_cpu or target_features) else f"profile:{profile}"
    # The same thing for a sentence: `profile:ohtaka-fat` is a record value, not prose.
    origin = "the flags" if source == "flag" else f"profile {profile!r}"
    ambient = shlex.split(rustflags or "")
    kept, found = split_flags(ambient)
    for key, have, want in (("target-cpu", found.get("cpu"), cpu),
                            ("target-feature", found.get("features"), features)):
        if have is not None and have != want:
            raise Refusal(
                f"ERROR: RUSTFLAGS asks for `-C {key}={have}` while {origin} names `{want}`: one "
                f"build cannot be for two compiler targets, and appending one to the other would "
                f"record a kernel nobody can state (colmat-benchmark#153). Unset the `-C {key}` in "
                f"RUSTFLAGS, or name the target you mean with "
                f"`--target-cpu`/`--target-features`.")
    flags = []
    if cpu != DEFAULT:
        flags.append(f"-C target-cpu={cpu}")
    if features != DEFAULT:
        flags.append(f"-C target-feature={features}")
    final = kept + flags
    encoded = None
    if encoded_rustflags:
        encoded_kept, encoded_found = split_flags(encoded_rustflags.split("\x1f"))
        for key, have, want in (("target-cpu", encoded_found.get("cpu"), cpu),
                                ("target-feature", encoded_found.get("features"), features)):
            if have is not None and have != want:
                raise Refusal(
                    f"ERROR: CARGO_ENCODED_RUSTFLAGS asks for `-C {key}={have}` while {origin} "
                    f"names `{want}`: one build cannot be for two compiler targets "
                    f"(colmat-benchmark#153). Unset the `-C {key}` in CARGO_ENCODED_RUSTFLAGS, or "
                    f"name the target you mean with `--target-cpu`/`--target-features`.")
        # `-C target-cpu=X` is the same two codegen tokens the encoded form separates by \x1f.
        added = [part for flag in flags for part in flag.split(" ", 1)]
        encoded_final = encoded_kept + added
        encoded = "\x1f".join(encoded_final) if encoded_final else None
    return {"target_cpu": cpu, "target_features": features, "source": source, "flags": flags,
            "rustflags": " ".join(final), "encoded_rustflags": encoded}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--target-profile", default=os.environ.get("FBENCH_PROFILE") or None,
                    help="the hardware profile this build is for (default: $FBENCH_PROFILE)")
    ap.add_argument("--target-cpu", default=None, help=f"override the profile's target-cpu (`{DEFAULT}` "
                    f"for the toolchain's own baseline)")
    ap.add_argument("--target-features", default=None, help="override the profile's target-features")
    ap.add_argument("--rustflags", default="", help="the ambient RUSTFLAGS to keep and check")
    ap.add_argument("--encoded-rustflags", default=None,
                    help="the ambient CARGO_ENCODED_RUSTFLAGS, when one is set")
    ap.add_argument("--profiles-file", default=None, help="default: this campaign's profiles.yaml")
    args = ap.parse_args(argv)
    profile = args.target_profile or None
    try:
        resolved = resolve(profile, args.target_cpu, args.target_features, args.rustflags or "",
                           args.encoded_rustflags, args.profiles_file)
    except Refusal as refusal:
        print(f"{refusal} Nothing was built.", file=sys.stderr)
        return 1
    print(f"BUILD_TARGET_CPU={shlex.quote(resolved['target_cpu'])}")
    print(f"BUILD_TARGET_FEATURES={shlex.quote(resolved['target_features'])}")
    print(f"BUILD_TARGET_SOURCE={shlex.quote(resolved['source'])}")
    print(f"RUSTFLAGS={shlex.quote(resolved['rustflags'])}")
    if resolved["encoded_rustflags"] is not None:
        print(f"BUILD_TARGET_ENCODED_RUSTFLAGS="
              f"{shlex.quote(resolved['encoded_rustflags'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
