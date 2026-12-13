#!/usr/bin/env python3
"""Stage 1 tuning-harness runner: declared-grid per-primitive sweep (colmat-benchmark#152).

Measures ONE BLAS-like primitive across DECLARED candidates from a YAML grid (for example
`benchmarks/tuning/gemm-f64.yaml`) and writes:

  - `manifest.json`: the declared grid + sha256, host record (`campaign_toolkit.hostinfo`),
    profile/placement/CPU sets (`scripts/cpu_sets.py`), source revisions (colmat + harness,
    checked against `pins/colmat.rev`), compiler target, binary sha256 hashes, dropped
    candidates, and counts.
  - `samples.jsonl`: one JSONL record per timed sample (`schema: "colmat-tune/1"`).
  - `dropped.jsonl`: one JSONL record per candidate dropped by the pre-timing correctness gate.

Reuses the repository's existing tooling rather than adding a parallel stack:
`pins/colmat.rev`, `benchmarks/campaign.yaml`, `benchmarks/profiles.yaml`, `scripts/cpu_sets.py`,
`benchmarks/scripts/pinned.sh`, `scripts/build_for_faer_rev.sh`, and `campaign_toolkit`.

Output defaults to `target/tuning/<grid-id>/<UTC-timestamp>/` (gitignored; never touches
`data/` or `result/`).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import platform
import shlex
import socket
import subprocess
import sys
import tempfile
from typing import Any

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import cpu_sets  # noqa: E402

SCHEMA_SAMPLE = "colmat-tune/1"
SCHEMA_DROP = "colmat-tune-drop/1"
SCHEMA_MANIFEST = "colmat-tune-manifest/1"

SUPPORTED_PRIMITIVES = ("gemm",)
SUPPORTED_DTYPES = ("f64",)
SUPPORTED_CANDIDATE_KINDS = ("forced_width",)
UNSUPPORTED_STAGE1_CANDIDATE_KEYS = ("checkout", "extra_features")
SUPPORTED_INTERLEAVE = ("rotate", "abba", "fixed")
SUPPORTED_NOISE_RULES = ("pair_feature_arms_v1",)
SUPPORTED_SET_STATS = ("median", "min")
SUPPORTED_NOISE_SPREADS = ("range_over_median",)
SUPPORTED_CORRECTNESS_REFERENCES = ("naive_f64_gemm",)
SUPPORTED_TOLERANCE_FORMULAS = ("tol * max(m, n, k) * max(frob(c_ref), 1.0)",)
SUPPORTED_ON_FAILURE = ("drop_candidate_from_cell",)
UNKNOWN_REVISION = "unknown"


class GridError(ValueError):
    """Raised when a declared tuning grid YAML is malformed or inconsistent."""


def read_pin_rev(path: pathlib.Path) -> str:
    """Read a non-comment revision/ref line from a `pins/*.rev` file."""
    lines = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if not lines:
        raise GridError(f"pin file {path} contains no revision")
    return lines[0]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_shape(entry: Any, group: str) -> dict[str, Any]:
    """Parse one declared shape entry (`{m, n, k}`, integer `N`, or `'MxKxN'` string)."""
    if isinstance(entry, int) and not isinstance(entry, bool):
        m = n = k = entry
    elif isinstance(entry, str):
        parts = entry.lower().split("x")
        if len(parts) == 1:
            m = n = k = int(parts[0])
        elif len(parts) == 3:
            # Matches fbench/suites convention: MxKxN.
            m, k, n = (int(p) for p in parts)
        else:
            raise GridError(f"shape {entry!r} in group {group!r}: expected N or MxKxN")
    elif isinstance(entry, dict):
        missing = [dim for dim in ("m", "n", "k") if dim not in entry]
        if missing:
            raise GridError(f"shape {entry!r} in group {group!r}: missing keys {missing}")
        m, n, k = int(entry["m"]), int(entry["n"]), int(entry["k"])
    else:
        raise GridError(f"shape {entry!r} in group {group!r}: unsupported type {type(entry).__name__}")
    if m <= 0 or n <= 0 or k <= 0:
        raise GridError(f"shape {(m, n, k)} in group {group!r}: dimensions must be positive")
    return {"m": m, "n": n, "k": k, "group": group}


def parse_order(entry: Any) -> dict[str, Any]:
    """Parse one declared order/stride entry (`'f'`, `'c'`, or `{name, order, ld_pad}`)."""
    if isinstance(entry, str):
        order = entry.strip().lower()
        name = order
        ld_pad = 0
    elif isinstance(entry, dict):
        if "order" not in entry:
            raise GridError(f"order entry {entry!r}: missing 'order'")
        order = str(entry["order"]).strip().lower()
        name = str(entry.get("name", order))
        ld_pad = int(entry.get("ld_pad", 0))
    else:
        raise GridError(f"order entry {entry!r}: expected string or mapping")
    if order not in ("f", "c"):
        raise GridError(f"order {order!r}: expected 'f' or 'c'")
    if ld_pad < 0:
        raise GridError(f"order entry {name!r}: ld_pad must be >= 0, got {ld_pad}")
    return {"name": name, "order": order, "ld_pad": ld_pad}


def _require_supported_str(
    mapping: dict[str, Any],
    key: str,
    supported: tuple[str, ...],
    *,
    default: str,
    ctx: str,
) -> str:
    """Validate a declared string key against exact supported values (surrounding whitespace only)."""
    raw_val = mapping.get(key, default)
    if not isinstance(raw_val, str):
        raise GridError(f"{ctx}: {key} must be a string in {supported}, got {raw_val!r}")
    val = raw_val.strip()
    if val not in supported:
        raise GridError(f"{ctx}: unsupported {key} {val!r} (supported: {supported})")
    return val


def _validate_noise_rule(nr_raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(nr_raw, dict):
        raise GridError(f"{ctx}: 'noise_rule' must be a mapping")
    rule = _require_supported_str(
        nr_raw, "rule", SUPPORTED_NOISE_RULES, default=SUPPORTED_NOISE_RULES[0], ctx=ctx
    )
    set_stat = _require_supported_str(
        nr_raw, "set_statistic", SUPPORTED_SET_STATS, default="median", ctx=ctx
    )
    spread = _require_supported_str(
        nr_raw, "spread", SUPPORTED_NOISE_SPREADS, default=SUPPORTED_NOISE_SPREADS[0], ctx=ctx
    )
    raw_no_overlap = nr_raw.get("require_non_overlapping_ranges", True)
    if not isinstance(raw_no_overlap, bool):
        raise GridError(
            f"{ctx}: noise_rule.require_non_overlapping_ranges must be a boolean, got {raw_no_overlap!r}"
        )
    raw_min_sets = nr_raw.get("min_sets", 2)
    if isinstance(raw_min_sets, bool) or not isinstance(raw_min_sets, int) or raw_min_sets < 1:
        raise GridError(
            f"{ctx}: noise_rule.min_sets must be an integer >= 1, got {raw_min_sets!r}"
        )
    raw_margin = nr_raw.get("min_ratio_margin", 0.0)
    if (
        isinstance(raw_margin, bool)
        or not isinstance(raw_margin, (int, float))
        or not math.isfinite(float(raw_margin))
        or float(raw_margin) < 0.0
    ):
        raise GridError(
            f"{ctx}: noise_rule.min_ratio_margin must be a finite number >= 0.0, got {raw_margin!r}"
        )
    return {
        "rule": rule,
        "set_statistic": set_stat,
        "spread": spread,
        "require_non_overlapping_ranges": raw_no_overlap,
        "min_sets": raw_min_sets,
        "min_ratio_margin": float(raw_margin),
    }


def _validate_correctness(corr_raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(corr_raw, dict):
        raise GridError(f"{ctx}: 'correctness' must be a mapping")
    reference = _require_supported_str(
        corr_raw,
        "reference",
        SUPPORTED_CORRECTNESS_REFERENCES,
        default=SUPPORTED_CORRECTNESS_REFERENCES[0],
        ctx=ctx,
    )
    tolerance_formula = _require_supported_str(
        corr_raw,
        "tolerance_formula",
        SUPPORTED_TOLERANCE_FORMULAS,
        default=SUPPORTED_TOLERANCE_FORMULAS[0],
        ctx=ctx,
    )
    raw_tol = corr_raw.get("tol", -1.0)
    if (
        isinstance(raw_tol, bool)
        or not isinstance(raw_tol, (int, float))
        or not math.isfinite(float(raw_tol))
        or float(raw_tol) <= 0.0
    ):
        raise GridError(f"{ctx}: correctness.tol must be a finite number > 0, got {raw_tol!r}")
    on_failure = _require_supported_str(
        corr_raw,
        "on_failure",
        SUPPORTED_ON_FAILURE,
        default=SUPPORTED_ON_FAILURE[0],
        ctx=ctx,
    )
    return {
        "reference": reference,
        "tolerance_formula": tolerance_formula,
        "tol": float(raw_tol),
        "on_failure": on_failure,
    }


def strides_for(m: int, n: int, k: int, order: str, ld_pad: int = 0) -> dict[str, list[int]]:
    """Concrete `(row_stride, col_stride)` pairs for A(m,k), B(k,n), C(m,n)."""
    if order == "f":
        return {"a": [1, m + ld_pad], "b": [1, k + ld_pad], "c": [1, m + ld_pad]}
    if order == "c":
        return {"a": [k + ld_pad, 1], "b": [n + ld_pad, 1], "c": [n + ld_pad, 1]}
    raise GridError(f"unknown order {order!r}")


def load_grid(path: pathlib.Path) -> dict[str, Any]:
    """Load, validate, and normalize a declared tuning grid YAML file."""
    path = pathlib.Path(path)
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise GridError(f"{path}: top-level YAML must be a mapping")

    required = (
        "schema_version",
        "id",
        "primitive",
        "dtype",
        "orders",
        "team_widths",
        "shapes",
        "candidates",
        "repetitions",
        "noise_rule",
        "correctness",
    )
    missing = [key for key in required if key not in raw]
    if missing:
        raise GridError(f"{path}: missing required top-level key(s): {', '.join(missing)}")

    if raw["schema_version"] != 1:
        raise GridError(f"{path}: unsupported schema_version {raw['schema_version']!r} (expected 1)")

    grid_id = str(raw["id"]).strip()
    if not grid_id:
        raise GridError(f"{path}: 'id' must be non-empty")

    primitive = str(raw["primitive"]).strip().lower()
    if primitive not in SUPPORTED_PRIMITIVES:
        raise GridError(f"{path}: unsupported primitive {primitive!r} (supported: {SUPPORTED_PRIMITIVES})")

    dtype = str(raw["dtype"]).strip().lower()
    if dtype not in SUPPORTED_DTYPES:
        raise GridError(f"{path}: unsupported dtype {dtype!r} (supported: {SUPPORTED_DTYPES})")

    raw_orders = raw["orders"]
    if not isinstance(raw_orders, list) or not raw_orders:
        raise GridError(f"{path}: 'orders' must be a non-empty list")
    orders = [parse_order(o) for o in raw_orders]
    order_keys = [(o["order"], o["ld_pad"]) for o in orders]
    if len(set(order_keys)) != len(order_keys):
        raise GridError(f"{path}: duplicate (order, ld_pad) entries in 'orders'")

    raw_widths = raw["team_widths"]
    if not isinstance(raw_widths, list) or not raw_widths:
        raise GridError(f"{path}: 'team_widths' must be a non-empty list")
    widths: list[int] = []
    for w in raw_widths:
        if isinstance(w, bool) or not isinstance(w, int) or w <= 0:
            raise GridError(f"{path}: invalid team_width {w!r}; expected positive integer")
        widths.append(w)
    if len(set(widths)) != len(widths):
        raise GridError(f"{path}: duplicate values in 'team_widths': {widths}")

    raw_shapes = raw["shapes"]
    shapes: list[dict[str, Any]] = []
    if isinstance(raw_shapes, dict):
        for group, entries in raw_shapes.items():
            if not isinstance(entries, list) or not entries:
                raise GridError(f"{path}: shape group {group!r} must be a non-empty list")
            for entry in entries:
                shapes.append(parse_shape(entry, str(group)))
    elif isinstance(raw_shapes, list):
        for entry in raw_shapes:
            shapes.append(parse_shape(entry, "default"))
    else:
        raise GridError(f"{path}: 'shapes' must be a mapping of groups or a list")
    if not shapes:
        raise GridError(f"{path}: 'shapes' must declare at least one shape")
    seen_shapes: set[tuple[int, int, int]] = set()
    for s in shapes:
        key = (s["m"], s["n"], s["k"])
        if key in seen_shapes:
            raise GridError(f"{path}: duplicate shape {key} declared in 'shapes'")
        seen_shapes.add(key)

    raw_candidates = raw["candidates"]
    if not isinstance(raw_candidates, list) or not raw_candidates:
        raise GridError(f"{path}: 'candidates' must be a non-empty list")
    candidates: list[dict[str, Any]] = []
    seen_cands: set[str] = set()
    for entry in raw_candidates:
        if not isinstance(entry, dict) or not entry.get("name"):
            raise GridError(f"{path}: candidate {entry!r} must be a mapping with 'name'")
        name = str(entry["name"]).strip()
        if name in seen_cands:
            raise GridError(f"{path}: duplicate candidate name {name!r}")
        seen_cands.add(name)
        raw_kind = entry.get("kind", "forced_width")
        if not isinstance(raw_kind, str):
            raise GridError(
                f"{path}: candidate {name!r} has invalid kind {raw_kind!r} "
                f"(supported: {SUPPORTED_CANDIDATE_KINDS})"
            )
        kind = raw_kind.strip()
        if kind not in SUPPORTED_CANDIDATE_KINDS:
            raise GridError(
                f"{path}: candidate {name!r} has unsupported kind {kind!r}; "
                f"stage 1 accepts only {SUPPORTED_CANDIDATE_KINDS}"
            )
        bad_keys = [k for k in UNSUPPORTED_STAGE1_CANDIDATE_KEYS if k in entry]
        if bad_keys:
            raise GridError(
                f"{path}: candidate {name!r} declares unsupported stage-1 key(s) {bad_keys}; "
                f"stage 1 accepts only {SUPPORTED_CANDIDATE_KINDS}"
            )
        fw = entry.get("forced_width")
        if isinstance(fw, bool) or not isinstance(fw, int) or fw <= 0:
            raise GridError(f"{path}: forced_width candidate {name!r} must declare positive integer 'forced_width'")
        candidates.append(
            {
                "name": name,
                "kind": kind,
                "forced_width": fw,
                "description": str(entry.get("description", "")),
            }
        )

    rep_raw = raw["repetitions"]
    if not isinstance(rep_raw, dict):
        raise GridError(f"{path}: 'repetitions' must be a mapping")
    sets = int(rep_raw.get("sets", 0))
    prime_ms = int(rep_raw.get("prime_ms", -1))
    samples = int(rep_raw.get("samples", 0))
    min_sample_ms = int(rep_raw.get("min_sample_ms", 0))
    max_samples = int(rep_raw.get("max_samples", samples))
    interleave = str(rep_raw.get("interleave", "rotate")).strip().lower()
    if sets <= 0:
        raise GridError(f"{path}: repetitions.sets must be >= 1")
    if prime_ms < 0:
        raise GridError(f"{path}: repetitions.prime_ms must be >= 0")
    if samples <= 0 or max_samples < samples:
        raise GridError(f"{path}: repetitions.samples must be >= 1 and <= max_samples")
    if min_sample_ms < 0:
        raise GridError(f"{path}: repetitions.min_sample_ms must be >= 0")
    if interleave not in SUPPORTED_INTERLEAVE:
        raise GridError(f"{path}: repetitions.interleave {interleave!r} not in {SUPPORTED_INTERLEAVE}")
    repetitions = {
        "sets": sets,
        "prime_ms": prime_ms,
        "samples": samples,
        "min_sample_ms": min_sample_ms,
        "max_samples": max_samples,
        "interleave": interleave,
    }

    noise_rule = _validate_noise_rule(raw["noise_rule"], str(path))
    correctness = _validate_correctness(raw["correctness"], str(path))

    return {
        "schema_version": 1,
        "id": grid_id,
        "description": str(raw.get("description", "")),
        "primitive": primitive,
        "dtype": dtype,
        "default_profile": raw.get("default_profile"),
        "orders": orders,
        "team_widths": widths,
        "shapes": shapes,
        "candidates": candidates,
        "repetitions": repetitions,
        "noise_rule": noise_rule,
        "correctness": correctness,
        "cpu_sets": raw.get("cpu_sets") or {},
    }


def eligible_candidates_for_width(candidates: list[dict[str, Any]], width_requested: int) -> list[dict[str, Any]]:
    """Return declared candidates eligible at `width_requested` (never oversubscribing)."""
    out = []
    for cand in candidates:
        fw = cand["forced_width"]
        if isinstance(fw, bool) or not isinstance(fw, int) or fw <= 0:
            raise GridError(f"candidate {cand.get('name')!r} must declare positive integer 'forced_width'")
        if fw <= width_requested:
            out.append(dict(cand, width_effective=fw))
    return out


def expand_cells(
    grid: dict[str, Any],
    *,
    widths: list[int] | None = None,
    groups: list[str] | None = None,
    orders: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Expand the declared grid into concrete cells. Refuses any filter not declared in the grid."""
    declared_widths = grid["team_widths"]
    if widths is not None:
        unknown_w = [w for w in widths if w not in declared_widths]
        if unknown_w:
            raise GridError(f"requested width(s) {unknown_w} are not declared in grid team_widths {declared_widths}")
        use_widths = list(widths)
    else:
        use_widths = list(declared_widths)

    declared_groups = {s["group"] for s in grid["shapes"]}
    if groups is not None:
        unknown_g = [g for g in groups if g not in declared_groups]
        if unknown_g:
            raise GridError(f"requested shape group(s) {unknown_g} are not declared in grid ({sorted(declared_groups)})")
        use_shapes = [s for s in grid["shapes"] if s["group"] in set(groups)]
    else:
        use_shapes = list(grid["shapes"])

    declared_order_names = {o["name"] for o in grid["orders"]} | {o["order"] for o in grid["orders"]}
    if orders is not None:
        unknown_o = [o for o in orders if o not in declared_order_names]
        if unknown_o:
            raise GridError(f"requested order(s) {unknown_o} are not declared in grid ({sorted(declared_order_names)})")
        want_o = set(orders)
        use_orders = [o for o in grid["orders"] if o["name"] in want_o or o["order"] in want_o]
    else:
        use_orders = list(grid["orders"])

    cells = []
    for width in use_widths:
        cands = eligible_candidates_for_width(grid["candidates"], width)
        if not cands:
            raise GridError(f"no declared candidate is eligible for width_requested={width}")
        for order_spec in use_orders:
            for shape in use_shapes:
                cells.append(
                    {
                        "primitive": grid["primitive"],
                        "dtype": grid["dtype"],
                        "m": shape["m"],
                        "n": shape["n"],
                        "k": shape["k"],
                        "group": shape["group"],
                        "order": order_spec["order"],
                        "order_name": order_spec["name"],
                        "ld_pad": order_spec["ld_pad"],
                        "strides": strides_for(shape["m"], shape["n"], shape["k"], order_spec["order"], order_spec["ld_pad"]),
                        "width_requested": width,
                        "candidates": cands,
                    }
                )
    return cells


def candidate_order_for_rep(candidates: list[dict[str, Any]], rep: int, interleave: str = "rotate") -> list[dict[str, Any]]:
    """Order candidates for outer set `rep` to cancel thermal/system drift."""
    if not candidates or interleave == "fixed":
        return list(candidates)
    if interleave == "abba":
        return list(candidates) if rep % 2 == 0 else list(reversed(candidates))
    shift = rep % len(candidates)
    return list(candidates[shift:]) + list(candidates[:shift])


def resolve_profile(profile_name: str, root: pathlib.Path = ROOT) -> dict[str, Any]:
    """Load a hardware profile from `benchmarks/profiles.yaml` or `campaign_toolkit`."""
    from campaign_toolkit import descriptor

    desc = descriptor.set_root(root)
    by_name = {p["name"]: p for p in desc.profiles()}
    if profile_name not in by_name:
        raise GridError(
            f"unknown hardware profile {profile_name!r}; declared profiles: {sorted(by_name)}"
        )
    return by_name[profile_name]


def resolve_profile_cpu_sets(
    profile_name: str,
    widths: list[int],
    grid: dict[str, Any] | None = None,
    root: pathlib.Path = ROOT,
) -> tuple[dict[str, dict[str, Any]], str, dict[str, Any]]:
    """Resolve `{str(width): {measured, observer, source}}` and `placement` for `profile_name`.

    Reuses `benchmarks/profiles.yaml` (via `campaign_toolkit.descriptor`) and `scripts/cpu_sets.py`.
    When a requested width (for example 2T) is not explicitly listed in `profile.thread_rows`,
    takes the first `width` CPUs of the smallest declared row with `threads >= width`, keeping
    every core inside that row's L3 domain / core-type boundary.
    """
    profile = resolve_profile(profile_name, root=root)
    placement = str(profile.get("placement") or "allocated")
    rows = {int(r["threads"]): r for r in (profile.get("thread_rows") or [])}
    grid_sets = ((grid or {}).get("cpu_sets") or {}).get(profile_name) or {}

    resolved: dict[str, dict[str, Any]] = {}
    for w in widths:
        if str(w) in grid_sets or w in grid_sets:
            raw = grid_sets.get(str(w), grid_sets.get(w))
            measured_str = raw["measured"] if isinstance(raw, dict) else str(raw)
            observer_str = raw.get("observer", "") if isinstance(raw, dict) else ""
            cpus = cpu_sets.parse_cpu_list(measured_str)
            if len(cpus) != w or len(set(cpus)) != w:
                raise GridError(
                    f"grid cpu_sets[{profile_name}][{w}]={measured_str!r} must name {w} distinct CPUs"
                )
            resolved[str(w)] = {
                "measured": cpu_sets.fmt_cpu_list(cpus),
                "observer": observer_str,
                "source": "grid",
            }
        elif w in rows:
            resolved[str(w)] = {
                "measured": rows[w]["measured"],
                "observer": rows[w].get("observer", ""),
                "source": "profile_thread_row",
            }
        else:
            larger = sorted(t for t in rows if t >= w)
            if not larger:
                raise GridError(
                    f"profile {profile_name!r} has no thread_row covering {w}T "
                    f"(declared widths: {sorted(rows)})"
                )
            base_t = larger[0]
            base_cpus = cpu_sets.parse_cpu_list(rows[base_t]["measured"])
            derived = base_cpus[:w]
            resolved[str(w)] = {
                "measured": cpu_sets.fmt_cpu_list(derived),
                "observer": rows[base_t].get("observer", ""),
                "source": f"derived_prefix_of_{base_t}T",
            }
    return resolved, placement, profile


def _is_pos_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def _is_nonneg_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _validate_strides_and_flags(
    rec: dict[str, Any],
    errors: list[str],
    *,
    require_top_level_strides: bool,
) -> None:
    """Validate `flags`, `strides`, and cross-check them against `(m, n, k, order, ld_pad)`."""
    if require_top_level_strides:
        for key in ("row_stride", "col_stride"):
            v = rec.get(key)
            if not _is_pos_int(v):
                errors.append(f"{key!r} must be a positive integer, got {v!r}")

    strides = rec.get("strides")
    strides_ok = True
    if not isinstance(strides, dict) or not all(k in strides for k in ("a", "b", "c")):
        errors.append("strides must be a mapping with keys 'a', 'b', 'c'")
        strides_ok = False
    else:
        for mat in ("a", "b", "c"):
            pair = strides[mat]
            if (
                not isinstance(pair, list)
                or len(pair) != 2
                or any(not _is_pos_int(x) for x in pair)
            ):
                errors.append(f"strides.{mat} must be [row_stride, col_stride] of positive ints")
                strides_ok = False

    flags = rec.get("flags")
    flags_ok = True
    order: str | None = None
    ld_pad: int | None = None
    if not isinstance(flags, dict) or flags.get("order") not in ("f", "c"):
        errors.append("flags must be a mapping with order in ('f', 'c')")
        flags_ok = False
    else:
        order = flags["order"]
        raw_pad = flags.get("ld_pad", 0)
        if not _is_nonneg_int(raw_pad):
            errors.append(f"flags.ld_pad must be a non-negative integer, got {raw_pad!r}")
            flags_ok = False
        else:
            ld_pad = raw_pad

    m, n, k = rec.get("m"), rec.get("n"), rec.get("k")
    if flags_ok and order is not None and ld_pad is not None and _is_pos_int(m) and _is_pos_int(n) and _is_pos_int(k):
        expected = strides_for(m, n, k, order, ld_pad)
        if strides_ok:
            for mat in ("a", "b", "c"):
                if strides[mat] != expected[mat]:
                    errors.append(
                        f"strides.{mat}={strides[mat]} disagrees with expected {expected[mat]} "
                        f"for m={m}, n={n}, k={k}, order={order!r}, ld_pad={ld_pad}"
                    )
        if require_top_level_strides:
            rs, cs = rec.get("row_stride"), rec.get("col_stride")
            if _is_pos_int(rs) and rs != expected["c"][0]:
                errors.append(
                    f"row_stride={rs} disagrees with expected {expected['c'][0]} "
                    f"for m={m}, n={n}, k={k}, order={order!r}, ld_pad={ld_pad}"
                )
            if _is_pos_int(cs) and cs != expected["c"][1]:
                errors.append(
                    f"col_stride={cs} disagrees with expected {expected['c'][1]} "
                    f"for m={m}, n={n}, k={k}, order={order!r}, ld_pad={ld_pad}"
                )


def validate_sample_record(rec: dict[str, Any]) -> list[str]:
    """Validate one JSONL sample record against the `colmat-tune/1` contract."""
    errors: list[str] = []
    if not isinstance(rec, dict):
        return ["record must be a JSON object"]
    if rec.get("schema") != SCHEMA_SAMPLE:
        errors.append(f"schema={rec.get('schema')!r}, expected {SCHEMA_SAMPLE!r}")
    for key in ("primitive", "dtype", "candidate", "isa", "toolchain"):
        if not isinstance(rec.get(key), str) or not rec[key]:
            errors.append(f"{key!r} must be a non-empty string")
    for key in ("m", "n", "k", "width_requested", "width_effective"):
        v = rec.get(key)
        if not _is_pos_int(v):
            errors.append(f"{key!r} must be a positive integer, got {v!r}")
    if (
        _is_pos_int(rec.get("width_effective"))
        and _is_pos_int(rec.get("width_requested"))
        and rec["width_effective"] > rec["width_requested"]
    ):
        errors.append(
            f"width_effective ({rec['width_effective']}) > width_requested ({rec['width_requested']})"
        )
    _validate_strides_and_flags(rec, errors, require_top_level_strides=True)
    revs = rec.get("revisions")
    if (
        not isinstance(revs, dict)
        or not isinstance(revs.get("colmat"), str)
        or not revs.get("colmat")
        or not isinstance(revs.get("harness"), str)
        or not revs.get("harness")
    ):
        errors.append("revisions must be a mapping naming non-empty strings 'colmat' and 'harness'")
    sb = rec.get("scratch_bytes")
    if sb is not None and not _is_nonneg_int(sb):
        errors.append(f"scratch_bytes must be null or non-negative int, got {sb!r}")
    bsha = rec.get("binary_sha256")
    if bsha is not None and (
        not isinstance(bsha, str) or len(bsha) != 64 or any(c not in "0123456789abcdefABCDEF" for c in bsha)
    ):
        errors.append(f"binary_sha256 must be null or a 64-char hex sha256, got {bsha!r}")
    for key in ("rep", "sample", "ns"):
        v = rec.get(key)
        if not _is_nonneg_int(v):
            errors.append(f"{key!r} must be a non-negative integer, got {v!r}")
    res = rec.get("residual")
    if isinstance(res, bool) or not isinstance(res, (int, float)) or not math.isfinite(float(res)) or res < 0:
        errors.append(f"residual must be a finite non-negative number, got {res!r}")
    return errors


def validate_drop_record(rec: dict[str, Any]) -> list[str]:
    """Validate one JSONL drop record against the `colmat-tune-drop/1` contract."""
    errors: list[str] = []
    if not isinstance(rec, dict):
        return ["drop record must be a JSON object"]
    if rec.get("schema") != SCHEMA_DROP:
        errors.append(f"schema={rec.get('schema')!r}, expected {SCHEMA_DROP!r}")
    for key in ("primitive", "dtype", "candidate"):
        if not isinstance(rec.get(key), str) or not rec[key]:
            errors.append(f"{key!r} must be a non-empty string")
    for key in ("m", "n", "k", "width_requested", "width_effective"):
        v = rec.get(key)
        if not _is_pos_int(v):
            errors.append(f"{key!r} must be a positive integer, got {v!r}")
    if (
        _is_pos_int(rec.get("width_effective"))
        and _is_pos_int(rec.get("width_requested"))
        and rec["width_effective"] > rec["width_requested"]
    ):
        errors.append(
            f"width_effective ({rec['width_effective']}) > width_requested ({rec['width_requested']})"
        )
    _validate_strides_and_flags(rec, errors, require_top_level_strides=False)
    bsha = rec.get("binary_sha256")
    if bsha is not None and (
        not isinstance(bsha, str) or len(bsha) != 64 or any(c not in "0123456789abcdefABCDEF" for c in bsha)
    ):
        errors.append(f"binary_sha256 must be null or a 64-char hex sha256, got {bsha!r}")
    if not _is_nonneg_int(rec.get("rep")):
        errors.append(f"'rep' must be a non-negative integer, got {rec.get('rep')!r}")
    if not isinstance(rec.get("reason"), str) or not rec["reason"]:
        errors.append("'reason' must be a non-empty string")
    return errors


def validate_manifest(manifest: dict[str, Any]) -> list[str]:
    """Validate a tuning-sweep `manifest.json` mapping."""
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be a JSON object"]
    if manifest.get("schema") != SCHEMA_MANIFEST:
        errors.append(f"schema={manifest.get('schema')!r}, expected {SCHEMA_MANIFEST!r}")
    for key in ("timestamp_utc", "grid", "grid_sha256", "host", "binaries", "revisions", "counts"):
        if key not in manifest:
            errors.append(f"manifest missing required field {key!r}")
    if "host" in manifest and not isinstance(manifest.get("host"), dict):
        errors.append("manifest.host must be a mapping")
    gsha = manifest.get("grid_sha256")
    if "grid_sha256" in manifest and (not isinstance(gsha, str) or len(gsha) != 64):
        errors.append("manifest.grid_sha256 must be a 64-char hex sha256")
    bins = manifest.get("binaries")
    if not isinstance(bins, dict) or not bins:
        errors.append("manifest.binaries must be a non-empty mapping of build_id -> binary info")
    else:
        for bid, info in bins.items():
            sha = (info or {}).get("sha256", "")
            if not isinstance(sha, str) or len(sha) != 64:
                errors.append(f"manifest.binaries[{bid!r}].sha256 must be a 64-char hex sha256")
    revs = manifest.get("revisions") or {}
    colmat_rev_info = revs.get("colmat") if isinstance(revs, dict) else None
    harness_rev_info = revs.get("harness") if isinstance(revs, dict) else None
    colmat_commit = (colmat_rev_info or {}).get("commit") if isinstance(colmat_rev_info, dict) else None
    harness_commit = (harness_rev_info or {}).get("commit") if isinstance(harness_rev_info, dict) else None
    if not isinstance(colmat_commit, str) or not colmat_commit:
        errors.append("manifest.revisions.colmat.commit is required")
    elif colmat_commit == UNKNOWN_REVISION and (colmat_rev_info or {}).get("matches_pin") is True:
        errors.append("manifest.revisions.colmat.matches_pin cannot be true when commit is 'unknown'")
    if not isinstance(harness_commit, str) or not harness_commit:
        errors.append("manifest.revisions.harness.commit is required")
    grid = manifest.get("grid")
    if isinstance(grid, dict):
        if "noise_rule" in grid:
            try:
                _validate_noise_rule(grid["noise_rule"], "manifest.grid")
            except GridError as exc:
                errors.append(str(exc))
        if "correctness" in grid:
            try:
                _validate_correctness(grid["correctness"], "manifest.grid")
            except GridError as exc:
                errors.append(str(exc))
    cands = manifest.get("candidates")
    if cands is not None:
        if not isinstance(cands, list):
            errors.append("manifest.candidates must be a list")
        else:
            for c in cands:
                if not isinstance(c, dict):
                    errors.append("manifest.candidates entries must be mappings")
                    continue
                if c.get("kind") not in SUPPORTED_CANDIDATE_KINDS:
                    errors.append(
                        f"manifest.candidates[{c.get('name')!r}] has unsupported kind {c.get('kind')!r} "
                        f"(supported: {SUPPORTED_CANDIDATE_KINDS})"
                    )
                if c.get("build_id") != "pinned":
                    errors.append(
                        f"manifest.candidates[{c.get('name')!r}] has build_id={c.get('build_id')!r}; "
                        f"stage 1 supports only 'pinned'"
                    )
                elif isinstance(bins, dict) and "pinned" not in bins:
                    errors.append("manifest.binaries must contain 'pinned'")
    return errors


def validate_run_dir(run_dir: pathlib.Path, *, check_git: bool = False, root: pathlib.Path = ROOT) -> list[str]:
    """Validate a saved tuning run directory (`manifest.json`, `samples.jsonl`, `dropped.jsonl`)."""
    run_dir = pathlib.Path(run_dir)
    errors: list[str] = []
    mpath = run_dir / "manifest.json"
    spath = run_dir / "samples.jsonl"
    dpath = run_dir / "dropped.jsonl"
    if not mpath.exists():
        return [f"missing {mpath}"]
    try:
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid JSON in {mpath}: {exc}"]
    errors.extend(validate_manifest(manifest))
    if not spath.exists():
        errors.append(f"missing {spath}")
    else:
        count = 0
        with open(spath, encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                count += 1
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError as exc:
                    errors.append(f"samples.jsonl:{lineno}: invalid JSON: {exc}")
                    continue
                for err in validate_sample_record(rec):
                    errors.append(f"samples.jsonl:{lineno}: {err}")
        recorded_count = (manifest.get("counts") or {}).get("samples_written")
        if recorded_count is not None and recorded_count != count:
            errors.append(
                f"manifest.counts.samples_written={recorded_count} disagrees with {count} records in samples.jsonl"
            )
    if dpath.exists():
        drop_count = 0
        with open(dpath, encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                drop_count += 1
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError as exc:
                    errors.append(f"dropped.jsonl:{lineno}: invalid JSON: {exc}")
                    continue
                for err in validate_drop_record(rec):
                    errors.append(f"dropped.jsonl:{lineno}: {err}")
        recorded_drops = (manifest.get("counts") or {}).get("dropped_events")
        if recorded_drops is not None and recorded_drops != drop_count:
            errors.append(
                f"manifest.counts.dropped_events={recorded_drops} disagrees with {drop_count} records in dropped.jsonl"
            )
    if check_git:
        from campaign_toolkit import descriptor, validate_run

        descriptor.set_root(root)
        colmat_info = (manifest.get("revisions") or {}).get("colmat") or {}
        if colmat_info.get("commit"):
            validate_run.check_commit("library", colmat_info, errors)
    return errors


def _git_rev_and_dirty(repo: pathlib.Path) -> tuple[str, bool]:
    rev = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    dirty = bool(
        subprocess.run(
            ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=no"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    )
    return rev, dirty


def _rustc_version() -> str:
    try:
        out = subprocess.run(
            ["rustc", "-V"], check=True, capture_output=True, text=True
        ).stdout.strip()
        return out or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _parse_shell_vars(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or "=" not in line:
            continue
        key, val = line.split("=", 1)
        try:
            parsed = shlex.split(val)
            out[key] = parsed[0] if parsed else ""
        except ValueError:
            out[key] = val.strip("'\"")
    return out


def _collect_host_record() -> dict[str, Any]:
    from campaign_toolkit import hostinfo

    record = hostinfo.collect()
    record["hostname"] = socket.gethostname()
    record["system"] = platform.system()
    record["release"] = platform.release()
    record["machine"] = platform.machine()
    return record


def _parse_affinity_file(path: pathlib.Path) -> dict[str, str]:
    info: dict[str, str] = {}
    if not path.exists():
        return info
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info


def build_tune_binary(
    *,
    colmat_checkout: pathlib.Path,
    upstream_checkout: pathlib.Path,
    profile_name: str,
    target_cpu: str | None = None,
    target_features: str | None = None,
    build_profile: str = "release",
    root: pathlib.Path = ROOT,
) -> dict[str, Any]:
    """Build `tune_gemm` via `scripts/build_for_faer_rev.sh --vendor none --bin tune_gemm`."""
    build_script = root / "scripts" / "build_for_faer_rev.sh"
    with tempfile.NamedTemporaryFile(prefix="tune-build-", suffix=".env", delete=False) as tf:
        vars_path = pathlib.Path(tf.name)
    try:
        cmd = [
            "bash",
            str(build_script),
            "--checkout",
            str(colmat_checkout),
            "--upstream",
            str(upstream_checkout),
            "--vendor",
            "none",
            "--bin",
            "tune_gemm",
            "--profile",
            build_profile,
            "--target-profile",
            profile_name,
            "--out",
            str(vars_path),
        ]
        if target_cpu:
            cmd += ["--target-cpu", target_cpu]
        if target_features:
            cmd += ["--target-features", target_features]
        env = dict(os.environ)
        env["FBENCH_PYTHON"] = sys.executable
        subprocess.run(cmd, check=True, env=env)
        v = _parse_shell_vars(vars_path)
    finally:
        vars_path.unlink(missing_ok=True)

    binary = pathlib.Path(v["BIN_DIR"]) / "tune_gemm"
    if not binary.exists():
        raise RuntimeError(f"build script succeeded but binary {binary} does not exist")
    return {
        "path": str(binary),
        "sha256": sha256_file(binary),
        "colmat_commit": v.get("FAER_FORK_REV", "unknown"),
        "colmat_dirty": v.get("FAER_FORK_DIRTY", "false") == "true",
        "colmat_version": v.get("FAER_FORK_VERSION", ""),
        "colmat_features": v.get("FAER_FORK_FEATURES", ""),
        "colmat_checkout": v.get("FAER_FORK_DIR", str(colmat_checkout)),
        "lock_sha256": v.get("BUILD_LOCK_SHA256"),
        "target_cpu": v.get("BUILD_TARGET_CPU", "default"),
        "target_features": v.get("BUILD_TARGET_FEATURES", "default"),
        "target_source": v.get("BUILD_TARGET_SOURCE", ""),
    }


def _clean_measured_env(root: pathlib.Path, placement: str, pinned_idle_seconds: int | None) -> dict[str, str]:
    from campaign_toolkit import descriptor

    desc = descriptor.set_root(root)
    env = dict(os.environ)
    for var in desc.data.get("vendor_env", ()):
        env.pop(var, None)
    env["PINNED_PLACEMENT"] = placement
    if pinned_idle_seconds is not None:
        env["PINNED_IDLE_SECONDS"] = str(pinned_idle_seconds)
    return env


def run_sweep(args: argparse.Namespace, root: pathlib.Path = ROOT) -> int:
    grid_path = pathlib.Path(args.grid).resolve()
    grid = load_grid(grid_path)
    grid_sha = sha256_file(grid_path)

    profile_name = args.profile or grid.get("default_profile")
    if not profile_name:
        raise GridError("no --profile given and grid declares no default_profile")

    widths_filter = [int(x) for x in args.widths.split(",")] if args.widths else None
    groups_filter = [x.strip() for x in args.groups.split(",") if x.strip()] if args.groups else None
    orders_filter = [x.strip() for x in args.orders.split(",") if x.strip()] if args.orders else None

    cells = expand_cells(grid, widths=widths_filter, groups=groups_filter, orders=orders_filter)
    active_widths = sorted({c["width_requested"] for c in cells})
    resolved_cpu_sets, profile_placement, profile_obj = resolve_profile_cpu_sets(
        profile_name, active_widths, grid=grid, root=root
    )
    effective_placement = "unpinned" if args.unpinned else profile_placement

    sets = args.sets if args.sets is not None else grid["repetitions"]["sets"]
    prime_ms = args.prime_ms if args.prime_ms is not None else grid["repetitions"]["prime_ms"]
    samples = args.samples if args.samples is not None else grid["repetitions"]["samples"]
    min_sample_ms = (
        args.min_sample_ms if args.min_sample_ms is not None else grid["repetitions"]["min_sample_ms"]
    )
    max_samples = args.max_samples if args.max_samples is not None else grid["repetitions"]["max_samples"]
    interleave = grid["repetitions"]["interleave"]
    tol = grid["correctness"]["tol"]

    if args.dry_run:
        print(f"grid: {grid['id']} ({grid_path})")
        print(f"primitive={grid['primitive']} dtype={grid['dtype']} profile={profile_name} placement={effective_placement}")
        print(f"cells: {len(cells)} across widths={active_widths}, sets={sets}, prime_ms={prime_ms}, samples={samples}..{max_samples}")
        for w in active_widths:
            cs = resolved_cpu_sets[str(w)]
            cands = [c["name"] for c in eligible_candidates_for_width(grid["candidates"], w)]
            print(f"  {w}T: cpus={cs['measured']} observer={cs['observer'] or '(none)'} ({cs['source']}) candidates={cands}")
        return 0

    host_record = _collect_host_record()
    if not args.allow_host_mismatch:
        import record_run

        record_run.require_host(profile_obj)

    from campaign_toolkit import hostinfo

    boost = hostinfo.boost_decision(host_record.get("power"))
    if boost["disabled"] is False and not args.allow_boost:
        raise SystemExit(
            f"ERROR: CPU boost/turbo is ON ({', '.join(boost['on'])}); "
            f"disable boost before measuring or pass --allow-boost for a non-publication smoke run."
        )

    pin_commit = read_pin_rev(root / "pins" / "colmat.rev")
    harness_commit, harness_dirty = _git_rev_and_dirty(root)
    toolchain = _rustc_version()

    if args.binary:
        bin_path = pathlib.Path(args.binary).resolve()
        if not bin_path.exists():
            raise SystemExit(f"ERROR: --binary {bin_path} does not exist")
        if args.colmat_checkout and (pathlib.Path(args.colmat_checkout) / ".git").exists():
            colmat_commit, colmat_dirty = _git_rev_and_dirty(pathlib.Path(args.colmat_checkout))
            colmat_checkout_str = str(pathlib.Path(args.colmat_checkout).resolve())
        else:
            rev_arg = (args.colmat_rev or "").strip()
            colmat_commit = rev_arg if rev_arg else UNKNOWN_REVISION
            colmat_dirty = False
            colmat_checkout_str = str(args.colmat_checkout or "")
        build_info = {
            "path": str(bin_path),
            "sha256": sha256_file(bin_path),
            "colmat_commit": colmat_commit,
            "colmat_dirty": colmat_dirty,
            "colmat_version": "",
            "colmat_features": "",
            "colmat_checkout": colmat_checkout_str,
            "lock_sha256": None,
            "target_cpu": args.target_cpu or "prebuilt",
            "target_features": args.target_features or "prebuilt",
            "target_source": "cli:--binary",
        }
    else:
        colmat_checkout = pathlib.Path(args.colmat_checkout or (root / "extern" / "colmat"))
        upstream_checkout = pathlib.Path(args.upstream_checkout or (root / "extern" / "upstream-faer"))
        build_info = build_tune_binary(
            colmat_checkout=colmat_checkout,
            upstream_checkout=upstream_checkout,
            profile_name=profile_name,
            target_cpu=args.target_cpu,
            target_features=args.target_features,
            build_profile=args.build_profile,
            root=root,
        )

    now_utc = dt.datetime.now(dt.timezone.utc)
    stamp = now_utc.strftime("%Y%m%dT%H%M%SZ")
    out_dir = pathlib.Path(args.out).resolve() if args.out else (root / "target" / "tuning" / grid["id"] / stamp)
    out_dir.mkdir(parents=True, exist_ok=True)
    samples_path = out_dir / "samples.jsonl"
    dropped_path = out_dir / "dropped.jsonl"
    samples_path.write_text("", encoding="utf-8")
    dropped_path.write_text("", encoding="utf-8")

    pinned_sh = root / "benchmarks" / "scripts" / "pinned.sh"
    env = _clean_measured_env(root, effective_placement, args.pinned_idle_seconds)

    observed_affinity: dict[str, dict[str, str]] = {}
    cells_by_width: dict[int, list[dict[str, Any]]] = {}
    for cell in cells:
        cells_by_width.setdefault(cell["width_requested"], []).append(cell)

    for rep in range(sets):
        for width in active_widths:
            width_cells = cells_by_width[width]
            base_cands = eligible_candidates_for_width(grid["candidates"], width)
            ordered_cands = candidate_order_for_rep(base_cands, rep, interleave=interleave)
            cand_arg = ",".join(f"{c['name']}:{c['width_effective']}" for c in ordered_cands)

            cells_file = out_dir / f".cells-{width}T-rep{rep}.tsv"
            lines = [
                f"{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['ld_pad']}\t{c['group']}"
                for c in width_cells
            ]
            cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
            affinity_file = out_dir / f"affinity-{width}T-rep{rep}.txt"

            inner_cmd = [
                build_info["path"],
                "sweep",
                "--width-requested",
                str(width),
                "--candidates",
                cand_arg,
                "--cells-file",
                str(cells_file),
                "--rep",
                str(rep),
                "--prime-ms",
                str(prime_ms),
                "--samples",
                str(samples),
                "--min-sample-ms",
                str(min_sample_ms),
                "--max-samples",
                str(max_samples),
                "--tol",
                repr(tol),
                "--colmat-rev",
                build_info["colmat_commit"],
                "--colmat-dirty",
                "true" if build_info["colmat_dirty"] else "false",
                "--harness-rev",
                harness_commit,
                "--harness-dirty",
                "true" if harness_dirty else "false",
                "--toolchain",
                toolchain,
                "--binary-sha256",
                build_info["sha256"],
                "--out",
                str(samples_path),
                "--dropped-out",
                str(dropped_path),
                "--affinity-out",
                str(affinity_file),
            ]

            guard_log = out_dir / f"guard-{width}T-rep{rep}.log"
            if args.unpinned:
                cmd = inner_cmd
            else:
                cpus = resolved_cpu_sets[str(width)]["measured"]
                cmd = ["bash", str(pinned_sh), cpus, "--", *inner_cmd]

            proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
            guard_log.write_text(proc.stderr, encoding="utf-8")
            cells_file.unlink(missing_ok=True)
            if proc.returncode != 0:
                raise SystemExit(
                    f"ERROR: sweep failed for width={width}T rep={rep} (exit {proc.returncode}); "
                    f"see {guard_log}\n{proc.stderr}"
                )
            if str(width) not in observed_affinity:
                observed_affinity[str(width)] = _parse_affinity_file(affinity_file)

    dropped_records = [
        json.loads(line)
        for line in dropped_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    sample_count = sum(
        1 for line in samples_path.read_text(encoding="utf-8").splitlines() if line.strip()
    )

    try:
        rel_grid = str(grid_path.relative_to(root))
    except ValueError:
        rel_grid = str(grid_path)

    overrides: dict[str, Any] = {}
    for name, val in (
        ("widths", widths_filter),
        ("groups", groups_filter),
        ("orders", orders_filter),
        ("sets", args.sets),
        ("prime_ms", args.prime_ms),
        ("samples", args.samples),
        ("min_sample_ms", args.min_sample_ms),
        ("max_samples", args.max_samples),
        ("unpinned", True if args.unpinned else None),
        ("allow_host_mismatch", True if args.allow_host_mismatch else None),
        ("allow_boost", True if args.allow_boost else None),
    ):
        if val is not None:
            overrides[name] = val

    manifest = {
        "schema": SCHEMA_MANIFEST,
        "timestamp_utc": now_utc.isoformat().replace("+00:00", "Z"),
        "grid_path": rel_grid,
        "grid_sha256": grid_sha,
        "grid": grid,
        "profile": profile_name,
        "placement": effective_placement,
        "cpu_sets": resolved_cpu_sets,
        "observed_affinity": observed_affinity,
        "host": host_record,
        "boost_decision": boost,
        "toolchain": {
            "rustc": toolchain,
            "target_cpu": build_info["target_cpu"],
            "target_features": build_info["target_features"],
            "target_source": build_info["target_source"],
        },
        "revisions": {
            "colmat": {
                "commit": build_info["colmat_commit"],
                "dirty": build_info["colmat_dirty"],
                "version": build_info["colmat_version"],
                "features": build_info["colmat_features"],
                "checkout": build_info["colmat_checkout"],
                "pin_commit": pin_commit,
                "matches_pin": (
                    build_info["colmat_commit"] != UNKNOWN_REVISION
                    and build_info["colmat_commit"] == pin_commit
                ),
            },
            "harness": {
                "commit": harness_commit,
                "dirty": harness_dirty,
            },
        },
        "binaries": {
            "pinned": {
                "path": build_info["path"],
                "sha256": build_info["sha256"],
                "colmat_commit": build_info["colmat_commit"],
                "colmat_dirty": build_info["colmat_dirty"],
                "lock_sha256": build_info["lock_sha256"],
                "target_cpu": build_info["target_cpu"],
                "target_features": build_info["target_features"],
            }
        },
        "candidates": [
            {
                **c,
                "build_id": "pinned",
                "binary_sha256": build_info["sha256"],
            }
            for c in grid["candidates"]
        ],
        "overrides": overrides,
        "counts": {
            "cells_declared": len(cells),
            "sets": sets,
            "samples_written": sample_count,
            "dropped_events": len(dropped_records),
        },
        "dropped_candidates": dropped_records,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    val_errors = validate_run_dir(out_dir, check_git=False, root=root)
    if val_errors:
        raise SystemExit(
            "ERROR: generated run failed self-validation:\n  " + "\n  ".join(val_errors)
        )

    print(
        f"wrote {sample_count} sample(s) across {len(cells)} cell(s) x {sets} set(s) "
        f"(dropped={len(dropped_records)}) -> {out_dir}"
    )
    if dropped_records:
        print(
            f"WARNING: {len(dropped_records)} candidate drop event(s) recorded in {dropped_path}",
            file=sys.stderr,
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--grid",
        default=str(ROOT / "benchmarks" / "tuning" / "gemm-f64.yaml"),
        help="path to the declared tuning grid YAML",
    )
    ap.add_argument("--profile", default=None, help="hardware profile from benchmarks/profiles.yaml")
    ap.add_argument("--out", default=None, help="output run directory (default: target/tuning/<id>/<UTC>/)")
    ap.add_argument("--checkout", dest="colmat_checkout", default=None, help="colmat-rs checkout (default: extern/colmat)")
    ap.add_argument("--upstream", dest="upstream_checkout", default=None, help="upstream faer checkout (default: extern/upstream-faer)")
    ap.add_argument("--binary", default=None, help="use an already-built tune_gemm binary instead of building")
    ap.add_argument(
        "--colmat-rev",
        default=None,
        help="colmat revision label when --binary is used without --checkout (defaults to 'unknown', never the pin)",
    )
    ap.add_argument("--build-profile", default="release", choices=("release", "debug"))
    ap.add_argument("--target-cpu", default=None, help="override compiler -C target-cpu (passed to build_for_faer_rev.sh)")
    ap.add_argument("--target-features", default=None, help="override compiler -C target-feature")
    ap.add_argument("--widths", default=None, help="comma-separated subset of declared team_widths")
    ap.add_argument("--groups", default=None, help="comma-separated subset of declared shape groups")
    ap.add_argument("--orders", default=None, help="comma-separated subset of declared orders")
    ap.add_argument("--sets", type=int, default=None, help="override repetitions.sets")
    ap.add_argument("--prime-ms", type=int, default=None, help="override repetitions.prime_ms")
    ap.add_argument("--samples", type=int, default=None, help="override repetitions.samples")
    ap.add_argument("--min-sample-ms", type=int, default=None, help="override repetitions.min_sample_ms")
    ap.add_argument("--max-samples", type=int, default=None, help="override repetitions.max_samples")
    ap.add_argument("--pinned-idle-seconds", type=int, default=None, help="override PINNED_IDLE_SECONDS")
    ap.add_argument("--unpinned", action="store_true", help="skip pinned.sh (smoke/local testing only)")
    ap.add_argument("--allow-host-mismatch", action="store_true", help="skip host-vs-profile refusal (smoke testing only)")
    ap.add_argument("--allow-boost", action="store_true", help="allow boost-on host (smoke testing only)")
    ap.add_argument("--dry-run", action="store_true", help="validate grid, resolve CPU sets, print plan, and exit")
    ap.add_argument("--validate", default=None, metavar="RUN_DIR", help="validate an existing tuning run directory and exit")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.validate:
        errors = validate_run_dir(pathlib.Path(args.validate), check_git=False, root=ROOT)
        if errors:
            for e in errors:
                print(f"FAIL: {e}", file=sys.stderr)
            return 1
        print(f"OK: {args.validate}")
        return 0
    return run_sweep(args, root=ROOT)


if __name__ == "__main__":
    sys.exit(main())
