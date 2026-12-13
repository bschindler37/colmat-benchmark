#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.record_run.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.

It refuses a host the named hardware profile does not describe, before the
recorder builds, times or writes anything: `campaign_toolkit.record_run` compares
a profile with the CPU sets and the NUMA layout it declares, but never with the
machine, so a run taken on the 64-logical SMT-off host was recorded under
`zen2-cpu`, which declares 128 logical cores with SMT on (faer-benchmark#55).
The material is the one `idle_cpus.py check` reads -- the host's logical CPUs,
its SMT state and its sibling map against the profile's declaration -- and the
refusal prints both values. It also hands the profile name to the harness
(`FBENCH_PROFILE`), which writes it into the CSV's `profile` column, and a suite's
single declared layout (`order: [f]`) as `FBENCH_ORDER`: the recorder calls the
harness with no layout argument, so without it the harness measures both layouts and
the run is refused against the declared axis after the allocation (#109). The
descriptor's `measured.recorded_env` writes both values into the manifest.

It also judges boost from per-CPU evidence rather than the global `cpufreq/boost`
switch alone (`require_boost_disabled`): on evo2 with BIOS CPB disabled the global
switch reads 1 and cannot be written while every CPU's own switch reads 0 and its CPPC
feedback counters show no delivery above nominal. Every online CPU must have both, or the
global switch stands.

All of these live here, not in the shared package: the package is pinned by revision in
`requirements.txt`, so a package fix could not be pinned without merging it
first. The entry point is this script; `python -m campaign_toolkit.record_run`
still bypasses the check, and inherits any exported `FBENCH_CELL_CAPS`/`FBENCH_CELL_OMIT`; the
manifest's `harness_env` then records them, so the bypass is visible, not silent.

Two more refusals live here, both of them "the recorder would have published a caveat instead":

* A **sub-frozen timing budget** (#151). The campaign froze `--prime-ms 250 --reps 5` for v2
  (docs/protocol-v2-baseline.md); a run below either still publishes, and its page and index row
  say it is not comparable with the pages that met them. So the recorder refuses it unless the
  operator says `--allow-sub-frozen`, and the refusal names both numbers -- the values the run
  would use: the flag if given, else the toolkit's own default for it. The frozen values
  themselves are the descriptor's (`timing.baseline`), never repeated here.
* An **unstated compiler target** (#153). One `-C target-cpu` is one kernel -- the same `mul_add`
  vectorises to `zmm` with six accumulators under `znver5` and to YMM with 129 stack accesses at
  the toolchain's baseline -- and nothing recorded which one a page was built with. The target now
  comes from the profile's `targets:` declaration in `benchmarks/profiles.yaml` and is exported to
  the build (and recorded in `build.toolchain`), or the run is refused with the flag to pass:
  `scripts/build_target.py` holds that rule, and the build script refuses it a second time.
"""
import argparse
import contextlib
import os
import pathlib
import shutil
import sys
import time

from campaign_toolkit import allocation, descriptor, hostinfo
from campaign_toolkit.campaign import load, run_spec
from campaign_toolkit import record_run as _toolkit_record_run
from campaign_toolkit.record_run import main as record_run_main

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_target  # noqa: E402

CPU = "sys/devices/system/cpu"

#: The recorder's own flag: record a budget below the frozen settings anyway (#151).
SUB_FROZEN = "--allow-sub-frozen"

#: Options handled by this shim before `campaign_toolkit.record_run` parses argv (#151, #153).
SHIM_FLAGS = (
    ((SUB_FROZEN,), dict(
        action="store_true",
        help="record a timing budget below the campaign's frozen v2 settings anyway "
             "(marks the run `sub-frozen` in result/INDEX.md; #151)",
    )),
    (("--target-cpu",), dict(
        metavar="CPU",
        help="override the compiler `-C target-cpu` for this build (e.g. `default`, `znver5`); "
             "otherwise taken from `targets:` in benchmarks/profiles.yaml (#153)",
    )),
    (("--target-features",), dict(
        metavar="LIST",
        help="override the compiler `-C target-feature` list for this build (e.g. `+avx512f`, "
             "`default`); otherwise taken from `targets:` in benchmarks/profiles.yaml (#153)",
    )),
)


class _ShimArgumentParser(argparse.ArgumentParser):
    """`ArgumentParser` that adds the shim's own flags so `--help` lists them (#151, #153)."""

    def parse_args(self, args=None, namespace=None):
        if not getattr(self, "_shim_flags_added", False):
            missing = [(flags, kwargs) for flags, kwargs in SHIM_FLAGS
                       if not any(f in self._option_string_actions for f in flags)]
            if missing:
                group = self.add_argument_group("campaign shim options")
                for flags, kwargs in missing:
                    group.add_argument(*flags, default=argparse.SUPPRESS, **kwargs)
            self._shim_flags_added = True
        return super().parse_args(args, namespace)


class _ShimArgparse:
    """Module proxy over `argparse` substituting `_ShimArgumentParser` for `ArgumentParser`."""

    ArgumentParser = _ShimArgumentParser

    def __getattr__(self, name):
        return getattr(argparse, name)


@contextlib.contextmanager
def _shim_help():
    """Let `campaign_toolkit.record_run` show the shim's flags in `--help` and usage lines."""
    original = _toolkit_record_run.argparse
    _toolkit_record_run.argparse = _ShimArgparse()
    try:
        yield
    finally:
        _toolkit_record_run.argparse = original


def declared(profile):
    """(logical CPUs, SMT state, sibling offset) as the profile declares them.

    `undeclared` is not `off`: a profile without an `smt` block makes no claim
    about SMT (the toolkit's own default for thread rows), so there is nothing to
    compare it with.
    """
    smt = profile.get("smt") or {}
    per_core = smt.get("threads_per_core")
    return (profile["logical_cpus"], ("on" if per_core > 1 else "off") if per_core else "undeclared",
            smt.get("sibling_offset"))


def measured(root="/"):
    """(online logical CPUs, SMT state, {cpu: its live sibling set}) as this host reports them."""
    online = hostinfo.read(root, f"{CPU}/online")
    logical = (len(hostinfo.parse_cpu_list(online)) if online
               else len(hostinfo.logical_cpu_ids(root)))
    siblings = {}
    for cpu in hostinfo.logical_cpu_ids(root):
        text = hostinfo.read(root, f"{CPU}/cpu{cpu}/topology/thread_siblings_list")
        if text is not None:
            siblings[cpu] = hostinfo.parse_cpu_list(text)
    active = hostinfo.read(root, f"{CPU}/smt/active")
    if active in ("0", "1"):
        return logical, ("on" if active == "1" else "off"), siblings
    # No kernel SMT switch (an old kernel, a container, macOS): the sibling map says it.
    if siblings:
        return logical, ("on" if max(len(s) for s in siblings.values()) > 1 else "off"), siblings
    return logical, "unknown", siblings


def profile_siblings(profile, cpu):
    """CPU `cpu` and its siblings by the profile's `smt: {threads_per_core, sibling_offset}`."""
    smt = profile["smt"]
    return [cpu % smt["sibling_offset"] + k * smt["sibling_offset"]
            for k in range(smt["threads_per_core"])]


def require_host(profile, root="/"):
    """Exit non-zero unless this host is the machine `profile` declares."""
    logical, smt, siblings = measured(root)
    declared_logical, declared_smt, _ = declared(profile)
    if logical == 0:
        sys.exit(f"ERROR: cannot check this host against profile {profile['name']!r}: it reports no "
                 f"logical CPUs under {CPU}, so there is nothing to compare with the profile's "
                 f"declared {declared_logical} logical / smt {declared_smt}. Nothing was written.")
    if logical != declared_logical or (declared_smt != "undeclared" and smt != declared_smt):
        sys.exit(f"ERROR: this host is not the machine profile {profile['name']!r} declares: "
                 f"declared {declared_logical} logical / smt {declared_smt}, measured {logical} "
                 f"logical / smt {smt}. Recording here would file this machine's numbers under "
                 f"another machine; declare this host in benchmarks/profiles.yaml and record with "
                 f"that name. Nothing was written.")
    if declared_smt == "undeclared":
        return
    # Same comparison `idle_cpus.py check --profile` makes (its exit 4): the sibling map is
    # what makes one machine's CPU sets another machine's numbers.
    bad = [cpu for cpu, live in sorted(siblings.items())
           if cpu < declared_logical and sorted(live) != sorted(profile_siblings(profile, cpu))]
    if bad:
        cpu = bad[0]
        sys.exit(f"ERROR: this host's SMT layout is not the one profile {profile['name']!r} "
                 f"declares: cpu{cpu} has siblings "
                 f"{hostinfo.format_cpu_list(siblings[cpu])} here, the profile "
                 f"{hostinfo.format_cpu_list(profile_siblings(profile, cpu))} "
                 f"({len(bad)} of {len(siblings)} CPUs disagree). Nothing was written.")


def flag_value(argv, name):
    """The value of `--name <v>` or `--name=<v>` in `argv`, or None when argv gives no such flag."""
    for index, token in enumerate(argv):
        if token == name:
            return argv[index + 1] if index + 1 < len(argv) else None
        if token.startswith(f"{name}="):
            return token.split("=", 1)[1]
    return None


def timing_defaults(desc=None):
    """`(--reps, --prime-ms)` defaults `campaign_toolkit.record_run` uses for this campaign.

    Derived from the descriptor's `timing:` block (`timing.get('reps', 5)`,
    `timing.get('prime_ms', 500)`), matching `campaign_toolkit.record_run.main` so the numbers are
    never restated in two places.
    """
    if desc is None:
        try:
            desc = descriptor.current()
        except descriptor.DescriptorError:
            desc = None
    timing = (desc.get("timing") or {}) if desc is not None else {}
    return timing.get("reps", 5), timing.get("prime_ms", 500)


def frozen_gate(argv, baseline=None, defaults=None):
    """Refuse a sub-frozen timing budget unless `--allow-sub-frozen` says it is deliberate (#151).

    Returns `argv` without the recorder's own flag, which the toolkit would refuse as unknown. The
    budget judged is the one the run will be recorded with: the flag if given, else the toolkit's
    own default derived from the descriptor's `timing:` block, so a run cannot fall below the
    frozen settings by omitting the flag either. The numbers compared are the descriptor's
    `timing.baseline`; this module holds none of them.
    """
    allowed = SUB_FROZEN in argv
    argv = [token for token in argv if token != SUB_FROZEN]
    desc = None
    if baseline is None:
        desc = descriptor.current()
        frozen = desc.timing_baseline or {}
    else:
        frozen = baseline
    defaults = timing_defaults(desc) if defaults is None else defaults
    used = []
    for name, default, key in (("--reps", defaults[0], "reps"),
                               ("--prime-ms", defaults[1], "prime_ms")):
        if not frozen.get(key):
            continue                          # this knob is not frozen
        text = flag_value(argv, name)
        try:
            value = default if text is None else int(text)
        except ValueError:
            return argv                       # the recorder's own argparse reports a bad value
        if value < frozen[key]:
            used.append((name, value, frozen[key]))
    if not used:
        return argv
    numbers = "; ".join(f"{name} {value} < {frozen}" for name, value, frozen in used)
    if allowed:
        print(f"warning: sub-frozen timing budget recorded on purpose ({numbers}): the run is not "
              f"comparable with the pages at the frozen v2 settings, and result/INDEX.md says so",
              file=sys.stderr)
        return argv
    sys.exit(f"ERROR: the timing budget is below the campaign's frozen v2 settings: {numbers} "
             f"(docs/protocol-v2-baseline.md). A run recorded that way reads a few percent fast, so "
             f"its cells are not comparable with the pages that met the frozen settings -- which is "
             f"how the 2026-11-22 ohtaka-fat pages were published (#151). Record with "
             f"{' '.join(f'{name} {frozen}' for name, _, frozen in used)}, or pass {SUB_FROZEN} "
             f"to record it anyway: the run then carries `sub-frozen` in result/INDEX.md and its "
             f"timing line names the priming, the reps and the statistic. Nothing was written.")


def pop_target_flags(argv):
    """Strip `--target-cpu` and `--target-features` from `argv`, returning `(cpu, features, rest)`.

    `campaign_toolkit.record_run` does not know these flags (#153): this shim parses them, passes
    them to `apply_target()` (which also exports `FBENCH_TARGET_CPU` / `FBENCH_TARGET_FEATURES` for
    `scripts/build_for_faer_rev.sh`), and hands the remaining tokens to the toolkit.
    """
    cpu = features = None
    rest, i = [], 0
    while i < len(argv):
        token = argv[i]
        if token in ("--target-cpu", "--target-features"):
            if i + 1 >= len(argv) or not argv[i + 1].strip():
                sys.exit(f"ERROR: {token} requires a non-empty value. Nothing was written.")
            if token == "--target-cpu":
                cpu = argv[i + 1]
            else:
                features = argv[i + 1]
            i += 2
            continue
        if token.startswith("--target-cpu="):
            value = token.split("=", 1)[1]
            if not value.strip():
                sys.exit("ERROR: --target-cpu requires a non-empty value. Nothing was written.")
            cpu = value
            i += 1
            continue
        if token.startswith("--target-features="):
            value = token.split("=", 1)[1]
            if not value.strip():
                sys.exit("ERROR: --target-features requires a non-empty value. Nothing was written.")
            features = value
            i += 1
            continue
        rest.append(token)
        i += 1
    return cpu, features, rest


def apply_target(profile, root, environ=None, target_cpu=None, target_features=None):
    """Give the build the compiler target the profile declares (or CLI overrides), or refuse (#153).

    The build inherits this process's environment, so the target is fixed here for a recorded run:
    `RUSTFLAGS` (and `CARGO_ENCODED_RUSTFLAGS`, when non-empty; an empty one is removed so cargo
    does not drop `RUSTFLAGS`) carry the declared `-C target-cpu` and `-C target-feature`, nothing
    for `default`, and the toolkit records them as `build.toolchain` beside the manifest's binary
    hash. Explicit `--target-cpu` / `--target-features` overrides are forwarded through
    `FBENCH_TARGET_CPU` / `FBENCH_TARGET_FEATURES` so `scripts/build_for_faer_rev.sh` resolves the
    same target. A `-C target-cpu` already in the environment that contradicts the declaration is
    refused here rather than in the build, which is after the allocation;
    `scripts/build_for_faer_rev.sh` refuses it a second time, for a build started by hand.
    """
    environ = os.environ if environ is None else environ
    try:
        target = build_target.resolve(
            profile["name"], target_cpu=target_cpu, target_features=target_features,
            path=pathlib.Path(root) / "benchmarks" / "profiles.yaml",
            rustflags=environ.get("RUSTFLAGS", ""),
            encoded_rustflags=environ.get("CARGO_ENCODED_RUSTFLAGS"))
    except build_target.Refusal as refusal:
        sys.exit(f"{refusal} Nothing was written.")
    environ["RUSTFLAGS"] = target["rustflags"]
    if target["encoded_rustflags"] is not None:
        environ["CARGO_ENCODED_RUSTFLAGS"] = target["encoded_rustflags"]
    else:
        environ.pop("CARGO_ENCODED_RUSTFLAGS", None)
    for name, value in (("FBENCH_TARGET_CPU", target_cpu),
                        ("FBENCH_TARGET_FEATURES", target_features)):
        if value:
            environ[name] = value
        else:
            environ.pop(name, None)
    environ.setdefault("FBENCH_PYTHON", sys.executable)
    print(f"compiler target: target-cpu {target['target_cpu']}, target-features "
          f"{target['target_features']} (from {target['source']})", file=sys.stderr)
    return target


def harness_order(suite, ambient):
    """The `FBENCH_ORDER` the harness gets for `suite`: its one declared order, or None for both.

    Derived from the declaration, never taken from the caller's shell: an exported value the
    suite does not declare would measure a grid the declaration does not describe, so it is
    refused here, before the build, rather than by the evidence check after the timing.
    """
    order = [str(o) for o in run_spec(suite).get("order") or []]
    wanted = order[0] if len(order) == 1 else None
    if ambient not in (None, "") and ambient != (wanted or "both"):
        sys.exit(f"ERROR: FBENCH_ORDER={ambient} is set in this shell, but suite {suite['id']!r} "
                 f"declares order {order or 'unset (both)'}; scripts/record_run.py sets the "
                 f"variable from the declaration, so unset it. Nothing was written.")
    return wanted


def cell_policy_env(suite_id, path):
    """The `(FBENCH_CELL_CAPS, FBENCH_CELL_OMIT)` text for `suite_id` from `benchmarks/cell_policy.yaml`.

    Both are empty strings for a suite with no entry. A malformed entry stops the recorder before
    the build (#189, #190), not after the allocation.
    """
    import yaml
    try:
        doc = yaml.safe_load(pathlib.Path(path).read_text()) if pathlib.Path(path).is_file() else {}
    except yaml.YAMLError as error:
        sys.exit(f"ERROR: {path} is not valid YAML ({error}). Nothing was written.")
    entry = (doc or {}).get(suite_id) or {}

    def key(item, what):
        parts = [str(item.get(k, "")) for k in ("family", "shape", "threads")]
        if not all(parts) or any(c in "".join(parts) for c in "|;="):
            sys.exit(f"ERROR: cell_policy.yaml {suite_id!r} {what} entry {item!r} needs a family, a shape "
                     f"and threads without `|`, `;` or `=`. Nothing was written.")
        if "row" in item:
            row = str(item["row"])
            if not row or any(c in row for c in "|;="):
                sys.exit(f"ERROR: cell_policy.yaml {suite_id!r} {what} entry {item!r}: `row` is an engine "
                         f"row name without `|`, `;` or `=`. Nothing was written.")
            parts.append(row)
        return "|".join(parts)

    caps = []
    for item in entry.get("caps") or []:
        seconds = item.get("seconds")
        if not isinstance(seconds, int) or isinstance(seconds, bool) or seconds < 0:
            sys.exit(f"ERROR: cell_policy.yaml {suite_id!r} cap {item!r}: `seconds` must be a "
                     f"non-negative integer (0 is no limit). Nothing was written.")
        caps.append(f"{key(item, 'cap')}={seconds}")
    omitted = []
    for item in entry.get("omitted") or []:
        reason = str(item.get("reason", "")).strip()
        if not reason or ";" in reason:
            sys.exit(f"ERROR: cell_policy.yaml {suite_id!r} omission {item!r} needs a `reason` without `;`. "
                     f"Nothing was written.")
        omitted.append(f"{key(item, 'omission')}={reason}")
    return ";".join(caps), ";".join(omitted)


def apply_cell_policy(suite_id, root):
    """Export the suite's declared caps and omissions to the harness, and drop anything ambient.

    Like `harness_order`, the values come from the declaration only. `main` has already dropped the
    ambient ones; they are dropped again here for a caller that does not go through it. Both names
    are in `measured.recorded_env`, so the manifest records what was exported.
    """
    caps, omit = cell_policy_env(suite_id, pathlib.Path(root) / "benchmarks" / "cell_policy.yaml")
    for name, value in (("FBENCH_CELL_CAPS", caps), ("FBENCH_CELL_OMIT", omit)):
        if value:
            os.environ[name] = value
        else:
            os.environ.pop(name, None)


def allow_os_shared(profile):
    """Explicit override for a profile that declares `os_shared: true` (keyaki-64-os-shared).

    A row that measures every core leaves no CPU for the observing side, so the toolkit's two
    observer refusals can never pass. Only those two are skipped, only for a profile that says
    `os_shared: true`, and the skip is printed; the boost gate, the idle guard, the host check
    above and every other refusal stay in force. The profile's description carries the caveat
    onto the page, and the recording notes it beside the run.
    """
    def skipped(name):
        def override(cpu_sets, *args, **kwargs):
            print(f"warning: os-shared override ({profile['name']}): {name} skipped; the observing "
                  f"side shares the measured CPUs {', '.join(cpu_sets.values())}", file=sys.stderr)
        return override
    for name in ("require_observer_off_measured_cpus", "require_quiet_observing_side"):
        setattr(_toolkit_record_run, name, skipped(name))


def apply_placement(profile, environ=None, which=None):
    """Hand the profile's `placement` to `pinned.sh` as `PINNED_PLACEMENT` (#178).

    The toolkit's recorder also does this (campaign_toolkit/record_run.py @6f2135c): it snapshots `os.environ`
    and then sets `PINNED_PLACEMENT` from the profile when the field exists, and passes that environment to
    both the verify and the timing steps. For a profile that declares `placement` the shim therefore adds only
    the contradiction refusal below, which the toolkit would otherwise overwrite silently. For a profile
    **without** the field the toolkit leaves the ambient value alone and `pinned.sh`'s own default would say
    `declared`, so the export into `os.environ` here is what makes both the verify and the timing cells follow
    `allocated` - the case #178 is about. An absent field means `allocated`, as in the toolkit
    (profile.schema.json, `profile.get("placement", "allocated")`), never pinned.sh's own `declared` default.
    An ambient value that contradicts the profile is refused, not overridden silently, because the operator
    believes the run is placed as they exported. `allocated` needs a Slurm job and `srun`; that is refused
    here, before the build, and not at pinned.sh's exit 2 after it."""
    environ = os.environ if environ is None else environ
    which = shutil.which if which is None else which
    wanted = profile.get("placement", "allocated")
    ambient = environ.get("PINNED_PLACEMENT")
    if wanted not in allocation.PLACEMENTS:
        sys.exit(f"ERROR: profile {profile['name']!r} declares placement {wanted!r}; it must be one of "
                 f"{', '.join(allocation.PLACEMENTS)}. Nothing was written.")
    if ambient not in (None, "", wanted):
        sys.exit(f"ERROR: PINNED_PLACEMENT={ambient} in the environment contradicts profile "
                 f"{profile['name']!r}, which declares placement: {wanted}"
                 f"{'' if 'placement' in profile else ' (absent means allocated, the toolkit default)'}. "
                 f"Unset it. Nothing was written.")
    if wanted == "allocated" and not (environ.get("SLURM_JOB_ID") and which("srun")):
        sys.exit(f"ERROR: profile {profile['name']!r} has placement: allocated"
                 f"{'' if 'placement' in profile else ' (absent means allocated, the toolkit default)'}, "
                 f"which launches each row with srun inside a Slurm job; SLURM_JOB_ID or srun is missing "
                 f"here. Run it in an allocation, or declare `placement: declared` for the profile. "
                 f"Nothing was written.")
    environ["PINNED_PLACEMENT"] = wanted
    return wanted


_TOOLKIT_REQUIRE_BOOST_DISABLED = _toolkit_record_run.require_boost_disabled


def cppc_ratio(root, cpu):
    """CPU `cpu`'s delivered performance over nominal since boot, or why there is none.

    `(ratio, None)` when the ACPI CPPC feedback counters read cleanly
    (`delivered/reference * reference_perf / nominal_perf`); `(None, reason)` otherwise, with
    `reason` "absent" when the CPU has no `acpi_cppc/feedback_ctrs` and "unreadable" when it has
    one that yields no ratio (a changed format, a missing or zero `reference_perf`/`nominal_perf`,
    a zero reference count).
    """
    cppc = f"{CPU}/cpu{cpu}/acpi_cppc"
    feedback = hostinfo.read(root, f"{cppc}/feedback_ctrs")
    if feedback is None:
        return None, "absent"
    try:
        counters = dict(part.split(":", 1) for part in feedback.split())
        delivered, reference_count = int(counters["del"]), int(counters["ref"])
        reference = int(hostinfo.read(root, f"{cppc}/reference_perf"))
        nominal = int(hostinfo.read(root, f"{cppc}/nominal_perf"))
    except (KeyError, TypeError, ValueError):
        return None, "unreadable"
    if delivered < 0 or reference_count <= 0 or reference <= 0 or nominal <= 0:
        return None, "unreadable"
    return delivered / reference_count * reference / nominal, None


def boost_evidence(root="/"):
    """What this host says about boost beyond the global switch, read-only from sysfs.

    `{cpu: (per-policy boost, ratio, reason)}` for every online CPU. The per-policy
    `cpuN/cpufreq/boost` is the switch the kernel applies to that CPU (None when the policy
    exposes none). `ratio, reason` are `cppc_ratio`'s: the delivered-over-nominal performance
    since boot, or None and why the counters gave none.
    """
    online = hostinfo.read(root, f"{CPU}/online")
    cpus = hostinfo.parse_cpu_list(online) if online else hostinfo.logical_cpu_ids(root)
    return {cpu: (hostinfo.read(root, f"{CPU}/cpu{cpu}/cpufreq/boost"), *cppc_ratio(root, cpu))
            for cpu in cpus}


def require_boost_disabled(root="/", state=None):
    """The toolkit's boost gate, with boost judged from the per-CPU evidence, not the global switch.

    The toolkit refuses when the global `cpufreq/boost` reads 1. On evo2 with BIOS CPB disabled
    that switch reads 1 and cannot be written (the kernel logs `Cannot disable BOOST`), while every
    online CPU's own `cpufreq/boost` reads 0. The global switch is then a request the kernel does
    not apply to any CPU, so it alone is no evidence of boost. It is set aside only when both of
    these hold for **every** online CPU: its per-policy switch exists and reads 0, and its CPPC
    feedback counters are readable and show it has not delivered more than its nominal
    performance since boot. The switches are software state, the state this gate does not trust
    on its own, so the counters must corroborate them on every CPU: a CPU whose counters are
    absent or yield no ratio is not evidence, and leaves the global switch standing. Anything
    else - a missing per-policy switch, one that reads 1, a CPU without readable counters, a CPU
    that has run above nominal - leaves the toolkit's judgement (and its `FBENCH_ALLOW_BOOST=1`
    deviation) as it is. `intel_pstate/no_turbo` is always judged by the toolkit. The manifest's
    `host.power` still records the raw global switch: its schema has no field for the evidence.
    """
    if state is None:
        state = {name: value for name, value in
                 (("cpufreq_boost", hostinfo.read(root, f"{CPU}/cpufreq/boost")),
                  ("intel_pstate_no_turbo", hostinfo.read(root, f"{CPU}/intel_pstate/no_turbo")))
                 if value is not None}
    if state.get("cpufreq_boost") != "1":
        return _TOOLKIT_REQUIRE_BOOST_DISABLED(state)
    evidence = boost_evidence(root)
    on = sorted(cpu for cpu, (policy, _, _) in evidence.items() if policy != "0")
    uncounted = {reason: sorted(cpu for cpu, (_, _, why) in evidence.items() if why == reason)
                 for reason in ("absent", "unreadable")}
    above = sorted(cpu for cpu, (_, ratio, _) in evidence.items() if ratio is not None and ratio > 1.0)
    if not evidence:
        print("boost gate: no online CPU could be listed, so there is no per-CPU evidence",
              file=sys.stderr)
        return _TOOLKIT_REQUIRE_BOOST_DISABLED(state)
    if on or above or any(uncounted.values()):
        if on:
            print(f"boost gate: per-policy boost is not 0 (or absent) on CPU(s) "
                  f"{hostinfo.format_cpu_list(on)}", file=sys.stderr)
        if uncounted["absent"]:
            print(f"boost gate: CPU(s) {hostinfo.format_cpu_list(uncounted['absent'])} expose no "
                  f"CPPC feedback counters (acpi_cppc/feedback_ctrs), so nothing corroborates "
                  f"their per-policy switch", file=sys.stderr)
        if uncounted["unreadable"]:
            print(f"boost gate: the CPPC feedback counters of CPU(s) "
                  f"{hostinfo.format_cpu_list(uncounted['unreadable'])} exist but yield no "
                  f"delivered/nominal ratio (format, reference_perf or nominal_perf not as "
                  f"expected), so nothing corroborates their per-policy switch", file=sys.stderr)
        if above:
            print(f"boost gate: CPU(s) {hostinfo.format_cpu_list(above)} have delivered more than "
                  f"nominal performance since boot (CPPC feedback counters, highest "
                  f"{max(evidence[cpu][1] for cpu in above):.3f}x)", file=sys.stderr)
        return _TOOLKIT_REQUIRE_BOOST_DISABLED(state)
    print(f"boost gate: the global cpufreq/boost reads 1, but on every online CPU "
          f"({hostinfo.format_cpu_list(evidence)}) the per-policy boost reads 0 and the CPPC "
          f"feedback counters show at most {max(r for _, r, _ in evidence.values()):.3f}x nominal "
          f"delivered since boot; boost is judged off. The manifest's host.power still records "
          f"the global switch (cpufreq_boost '1').", file=sys.stderr)
    return _TOOLKIT_REQUIRE_BOOST_DISABLED({k: v for k, v in state.items() if k != "cpufreq_boost"})


def apply_boost_judgement(host_root="/"):
    """Replace the toolkit's switch-only boost gate with the evidence-based one above."""
    _toolkit_record_run.require_boost_disabled = (
        lambda state=None: require_boost_disabled(host_root, state))


def failed_cell_summary(data_dir, since):
    """The runs written since `since` that lost a timing cell (#163): [(run_dir, failed_cells)].

    The recorder itself continues past a failed cell, records it and carries it on the page. It
    still has to end non-zero when one is there - a probe (`--no-publish`) would otherwise report
    success for a run that measured something and broke. The manifests are read back rather than
    the recorder's return value: publication refuses a failed run, but a probe never gets that far.
    """
    import yaml
    out = []
    for path in sorted(pathlib.Path(data_dir).rglob("run.yaml")):
        try:
            # `since` is taken on the node that starts the recording and the mtime is stamped by
            # the node that writes the manifest, so the `-2 s` skew slack is gone and a node whose
            # clock is whole seconds behind can still hide this run's own failure here.
            # A manifest written by this recording is written after `since` was taken. Compare
            # whole seconds (`< int(since)`) rather than the exact float: a manifest written in
            # `since`'s own second can carry a whole-second mtime just below it, and the exact
            # comparison would drop the run's own failed cell and report success (#163). An
            # immediately preceding run is still a whole second earlier and stays out.
            if path.stat().st_mtime < int(since):
                continue
            doc = yaml.safe_load(path.read_text())
        except (OSError, ValueError):
            continue
        cells = doc.get("failed_cells") if isinstance(doc, dict) else None
        if cells:
            out.append((path.parent, cells))
    return out


def main(argv=None, root=None, host_root="/"):
    argv = list(sys.argv[1:] if argv is None else argv)
    root = pathlib.Path(root or pathlib.Path(__file__).resolve().parent.parent)
    before_dd = argv[:argv.index("--")] if "--" in argv else argv
    if "-h" in before_dd or "--help" in before_dd:
        with _shim_help():
            return record_run_main(["--help"], root=root)
    profiles = descriptor.set_root(root).profiles()
    # A sub-frozen timing budget is the operator's command line, so it is judged first (#151).
    argv = frozen_gate(argv)
    # Strip the recorder's own compiler-target overrides before matching profile/suite tokens (#153).
    target_cpu, target_features, argv = pop_target_flags(argv)
    # The profile is the recorder's first positional argument. Every declared profile named
    # anywhere in the arguments is a candidate, and two different ones are refused rather than
    # resolved: an option value (`--label`) that happens to name a profile would otherwise be
    # checked and exported in place of the profile the run records under.
    named = [token for token in argv if token in [p["name"] for p in profiles]]
    if len(set(named)) > 1:
        sys.exit(f"ERROR: the arguments name more than one hardware profile "
                 f"({', '.join(dict.fromkeys(named))}); a run is one profile, and an option value "
                 f"that matches a profile name makes the check ambiguous - rename it. Nothing was "
                 f"written.")
    profile = next((p for p in profiles if p["name"] == named[0]), None) if named else None
    # The suite is the recorder's second positional argument; the same rule as for the profile.
    d = descriptor.current()
    suites = [token for token in argv if not token.startswith("-")
              and (d.suites_dir / f"{d.canonical_suite(token)}.yaml").is_file()]
    if len(set(suites)) > 1:
        sys.exit(f"ERROR: the arguments name more than one suite ({', '.join(dict.fromkeys(suites))}); "
                 f"a run is one suite. Nothing was written.")
    # The policy reaches the harness only from the declaration: whatever the shell exported is dropped
    # first, unconditionally, so an argv this shim cannot resolve to a suite (a path, an unknown alias)
    # runs with no policy rather than with an ambient one. The manifest records both names
    # (`measured.recorded_env`), so what ran is on the page either way (#189, #190).
    for name in ("FBENCH_CELL_CAPS", "FBENCH_CELL_OMIT",
                 "FBENCH_TARGET_CPU", "FBENCH_TARGET_FEATURES"):
        os.environ.pop(name, None)
    if suites:
        order = harness_order(load(d.suite_path(suites[0])), os.environ.get("FBENCH_ORDER"))
        if order:
            os.environ["FBENCH_ORDER"] = order
        else:
            os.environ.pop("FBENCH_ORDER", None)
        apply_cell_policy(d.canonical_suite(suites[0]), root)
    if profile is not None:
        require_host(profile, host_root)
        # The recorder calls the harness with the static argv its descriptor declares, so the
        # profile reaches the harness through the environment it inherits.
        os.environ["FBENCH_PROFILE"] = profile["name"]
        apply_target(profile, root, target_cpu=target_cpu, target_features=target_features)
        apply_placement(profile)
        if profile.get("os_shared"):
            allow_os_shared(profile)
    apply_boost_judgement(host_root)
    started = time.time()
    with _shim_help():
        code = record_run_main(argv, root=root)
    if code == 0:
        lost = failed_cell_summary(descriptor.current().data_dir, started)
        for run_dir, cells in lost:
            print(f"ERROR: {run_dir} recorded {len(cells)} failed timing cell(s); the run is kept "
                  f"and is not published:", file=sys.stderr)
            for cell in cells:
                print(f"  {cell.get('cell')}: status {cell.get('status')} "
                      f"({cell.get('kind', '?')}); evidence {cell.get('archive')}", file=sys.stderr)
        if lost:
            return 1
    return code


if __name__ == "__main__":
    sys.exit(main(root=pathlib.Path(__file__).resolve().parent.parent))
