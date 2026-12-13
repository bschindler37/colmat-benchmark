#!/usr/bin/env python3
"""Failed cells of a recorded run (#163).

`benchmarks/scripts/pinned.sh` archives a cell whose child exited non-zero as
`<csv>.failed.XXXXXX/` (command.stdout, command.stderr, guard.log, failure.json) beside the
cell's CSV, on the run's shared evidence directory, and exits 76. This lists those archives so the
report can name them, and decides the two bounds the issue asks for:

    failed_cells.py list RUN_DIR       # markdown section naming each failed cell; empty if none
    failed_cells.py guard RUN_DIR      # exit 1 if the run has a failed cell (publication refuses)
    failed_cells.py all-failed RUN_DIR  # exit 1 if no cell of the run succeeded (stop the suite)
    failed_cells.py clear RUN_DIR --reason TEXT [--cell STEM ...] [--archive-missing]
                                       # record an explicit re-run; the cell has its CSV again and
                                       # its archive no longer blocks publication (#185 item 4)

Every command takes `--evidence DIR` (repeatable), a directory `pinned.sh` may have archived a
failure in when the caller declared no CSV (it uses `$PINNED_EVIDENCE_DIR`, else inside a Slurm job
`${SLURM_SUBMIT_DIR:-$PWD}/failed-evidence/$SLURM_JOB_ID`, else `${TMPDIR:-/tmp}`). Those
directories are searched too, so an archive written outside the run directory is not invisible to
the guard (#185 item 2). The environment's own fallback is used only when `--evidence` names none,
in the same order and with the same defaults `pinned.sh` chooses them.

The manifest (`run.yaml`) is the run's own record: a cell it lists in `failed_cells` is a failed
cell even if its archive was moved away. `clear` is the only way past that. It refuses a cell whose
CSV is not in the run directory - so it can only follow a re-run that produced numbers, never hide
a failure - and it refuses a manifest cell whose archive is gone, unless `--archive-missing` is
given: that records the loss (`archive: null`, `archive_missing: true`) with the reason instead of
renaming evidence that is not there. An archive found nowhere means the evidence is gone and the
run must be re-recorded for the page to match. An archive `pinned.sh` wrote to an evidence
directory with no declared CSV (`pinned.failed.*`) is the one no-CSV exception: it is cleared only
when `--cell` names it and `--evidence` points at the directory holding it, so the caller - not the
environment fallback - asserts it is this run's evidence. A malformed manifest entry is named rather
than dropped, and has no CSV to re-run, so it must be re-recorded. What it cleared, why, and where
the archive went (an absolute path, independent of the CWD the clear ran in) is written to
`cleared-cells.json` beside the manifest; a present archive is renamed `.cleared.` and kept, not
deleted. A failed cell is still never retried silently (#163).
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

MANIFEST = "run.yaml"
CLEARED = "cleared-cells.json"


def manifest(run_dir: Path):
    """The run's manifest as a dict, or None when it is absent or unreadable."""
    path = Path(run_dir) / MANIFEST
    if not path.is_file():
        return None
    try:
        import yaml
        doc = yaml.safe_load(path.read_text())
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) else None


def stem_of(name: str) -> str:
    """`run0-small-4t.csv.failed.abc` -> `run0-small-4t`; a manifest's `cell` is already a stem.

    Also reads the recorder's own `<stem>.failed` fallback and the `.cleared.` name a clear keeps.
    """
    stem = str(name).split(".failed.")[0].split(".cleared.")[0]
    if stem.endswith(".failed"):
        stem = stem[:-len(".failed")]
    elif stem.endswith(".cleared"):
        stem = stem[:-len(".cleared")]
    return stem[:-4] if stem.endswith(".csv") else stem


def unique(paths):
    """The paths, in order, without repeats (resolved so `./run` and `run` are one directory)."""
    out, seen = [], set()
    for path in paths:
        key = Path(path).resolve()
        if key not in seen:
            seen.add(key)
            out.append(Path(path))
    return out


def evidence_dirs(extra=(), environ=None):
    """The directories `pinned.sh` may have archived a failure in (#185 item 2).

    `pinned.sh` picks exactly one evidence directory, in this order: `$PINNED_EVIDENCE_DIR`, else
    (inside a Slurm job) `${SLURM_SUBMIT_DIR:-$PWD}/failed-evidence/$SLURM_JOB_ID`, else
    `${TMPDIR:-/tmp}`. The same order is used here, and the last resort - which can hold another
    run's archive on a shared host - is only added when the caller named no directory of its own.
    """
    out = [Path(p) for p in extra]
    if out:
        return unique(out)
    env = os.environ if environ is None else environ
    if env.get("PINNED_EVIDENCE_DIR"):
        out.append(Path(env["PINNED_EVIDENCE_DIR"]))
    elif env.get("SLURM_JOB_ID"):
        # `${SLURM_SUBMIT_DIR:-$PWD}`: a Slurm job whose submit dir is unset wrote to the CWD.
        out.append(Path(env.get("SLURM_SUBMIT_DIR") or os.getcwd())
                   / "failed-evidence" / env["SLURM_JOB_ID"])
    else:
        out.append(Path(env.get("TMPDIR") or "/tmp"))
    return unique(out)


def _archives(directory, recursive):
    """Failure archive directories under `directory` (`*.failed.*`, plus the recorder's `*.failed`)."""
    base = Path(directory)
    if not base.is_dir():
        return []
    found = base.rglob("*.failed.*") if recursive else base.glob("*.failed.*")
    out = [p for p in found if p.is_dir() and ".cleared." not in p.name]
    # campaign_toolkit.record_run's own fallback when the protocol left no marker.
    out += [p for p in (base.rglob("*.failed") if recursive else base.glob("*.failed"))
            if p.is_dir()]
    return sorted(set(out))


def records_in(directory, recursive=True):
    """One record per failure archive in `directory`, read from its `failure.json` when present."""
    out = []
    for archive in _archives(directory, recursive):
        try:
            rec = json.loads((archive / "failure.json").read_text())
            if not isinstance(rec, dict):
                rec = {"status": "unreadable"}
        except (OSError, ValueError):
            rec = {"status": "unreadable"}
        rec["archive"] = str(archive)
        rec["stem"] = stem_of(archive.name)
        rec["cell"] = rec["stem"]   # one spelling: the manifest's `cell` is a stem too
        out.append(rec)
    return out


def cleared(run_dir: Path) -> dict:
    """Cell stem -> the `clear` entry that recorded its explicit re-run."""
    try:
        doc = json.loads((Path(run_dir) / CLEARED).read_text())
    except (OSError, ValueError):
        return {}
    entries = doc.get("cleared") if isinstance(doc, dict) else None
    return {e["cell"]: e for e in entries or []
            if isinstance(e, dict) and isinstance(e.get("cell"), str) and e["cell"]}


def _manifest_archive(run_dir: Path, archive) -> str:
    """A manifest `archive` joined to `run_dir` once, or `""` when the manifest names none.

    The recorder stores `failed_cells[].archive` relative to the run directory
    (`record_run.py`'s `relative_to(run_dir)`), unlike a scan, which yields a path relative to the
    CWD (or absolute). Joining a scan path here is what doubled it (#163 review).
    """
    if not archive:
        return ""
    path = Path(str(archive))
    return str(path if path.is_absolute() else Path(run_dir) / path)


def failed(run_dir: Path, evidence=()) -> list[dict]:
    """Every failed cell of the run: its archives, and the cells its manifest records.

    Archives are read from the run directory and from the evidence directories above; a cell whose
    archive is gone is still failed if the manifest lists it, unless `clear` recorded a re-run.
    """
    run_dir = Path(run_dir)
    done = cleared(run_dir)
    out, seen = [], set()
    evidence = tuple(evidence)
    places = [(run_dir, True)] + [(d, False) for d in evidence_dirs(evidence)]
    run_key = run_dir.resolve()
    # Only a directory the caller named with `--evidence` is this run's assertion; the environment
    # fallback (`$TMPDIR` on a shared host) is not (#238 review).
    named = {Path(p).resolve() for p in evidence}
    for directory, recursive in places:
        key = Path(directory).resolve()
        external = key != run_key
        for rec in records_in(directory, recursive):
            if rec["stem"] in done or rec["stem"] in seen:
                continue
            rec["external"] = external
            rec["named"] = key in named
            seen.add(rec["stem"])
            out.append(rec)
    for index, cell in enumerate((manifest(run_dir) or {}).get("failed_cells") or [], 1):
        rec = dict(cell) if isinstance(cell, dict) else {}
        # `external` and `named` are the scan's own notes about where it found an archive; a
        # manifest that writes them must not be able to claim the CSV exemption (#238 review).
        rec.pop("external", None)
        rec.pop("named", None)
        stem = stem_of(rec.get("cell", "")) if isinstance(rec.get("cell"), str) else ""
        if not stem:
            # A malformed entry is still a failed cell: name it rather than dropping it and
            # letting the cell it was about look unflagged. It has no CSV to re-run, so `clear`
            # refuses it and the run must be re-recorded.
            rec = {"status": "malformed", "cell": f"manifest-entry-{index}",
                   "malformed": True}
            stem = rec["cell"]
        if stem in seen or stem in done:
            continue
        # The recorder writes this archive relative to the run directory (#163), while a scan's
        # path is already CWD-relative. Compose the manifest one exactly once, here, so no caller
        # has to know which kind of record it holds.
        rec["archive"] = _manifest_archive(run_dir, rec.get("archive"))
        rec["cell"] = stem
        rec["stem"] = stem
        seen.add(stem)
        out.append(rec)
    return sorted(out, key=lambda rec: rec["stem"])


def cell_stems(run_dir: Path, manifest_record) -> list[str] | None:
    """The cells `run.yaml` declares (`run<rep>-<regime>-<t>t`), or None when it does not say."""
    if not manifest_record:
        return None
    try:
        aa = int(manifest_record["run_spec"]["aa"])
        regimes = [str(p["regime"]) for p in manifest_record["run_spec"]["populations"]]
        counts = [str(t) for t in manifest_record["threads"]["counts"]]
    except (KeyError, TypeError, ValueError, AttributeError):
        return None
    if aa < 1 or not regimes or not counts:
        return None
    return [f"run{rep}-{regime}-{t}t" for rep in range(aa) for regime in regimes for t in counts]


def succeeded(run_dir: Path, manifest_record=None, evidence=()) -> list[Path]:
    """The run's cell CSVs that are not a failed cell.

    With a manifest the cells are its declared `run<rep>-<regime>-<t>t` set, so a stray CSV (a
    verification grid, a throughput table) cannot stand in for a timing cell the run lost (#185
    item 3). Without one, the recorder's own naming is unavailable, so every CSV that is not a
    verification grid counts.
    """
    run_dir = Path(run_dir)
    record = manifest(run_dir) if manifest_record is None else manifest_record
    bad = {rec["stem"] for rec in failed(run_dir, evidence)}
    stems = cell_stems(run_dir, record)
    if stems is not None:
        return [run_dir / f"{stem}.csv" for stem in stems
                if stem not in bad and (run_dir / f"{stem}.csv").is_file()]
    return [c for c in sorted(run_dir.glob("*.csv"))
            if not c.name.startswith("verify-") and c.stem not in bad]


def all_failed(run_dir: Path, evidence=()) -> bool:
    """Whether no cell of the run succeeded - the bound that stops a suite (#163)."""
    run_dir = Path(run_dir)
    record = manifest(run_dir)
    # `record or {}` keeps `succeeded()` from reading the manifest a second time when it is absent.
    if succeeded(run_dir, record or {}, evidence=evidence):
        return False
    # A manifest that declares no cells (`cell_stems` None) must not fail open: fall back to the
    # same archive/`.guard` test as a run with no manifest at all.
    stems = cell_stems(run_dir, record)
    if stems:
        return True
    return bool(failed(run_dir, evidence)) or any(run_dir.glob("*.guard"))


def section(run_dir: Path, evidence=()) -> str:
    bad = failed(run_dir, evidence)
    # `failed()` already drops a cleared cell, so a cell cleared with --archive-missing is named
    # here: the lost evidence stays visible instead of as a path that does not exist (#237).
    lost = [e for e in cleared(run_dir).values() if e.get("archive_missing")]
    if not bad and not lost:
        return ""
    lines = ["## Failed cells", "",
             f"{len(bad) + len(lost)} cell(s) exited non-zero: measured and broke, not 'n/a'. "
             "Not retried; archived:", ""]
    for r in bad:
        archive = r.get("archive")
        evidence_text = f"`{archive}`" if archive else "no evidence named"
        lines.append(f"- `{r['cell']}`: status {r.get('status')} ({r.get('kind', '?')}"
                     f"{', ' + r['signal_name'] if r.get('signal_name') else ''}); "
                     f"evidence {evidence_text}"
                     + (f"; re-run cleared at {r['cleared_at']}" if r.get("cleared_at") else ""))
    for entry in sorted(lost, key=lambda e: e["cell"]):
        lines.append(f"- `{entry['cell']}`: evidence missing (cleared with --archive-missing)"
                     + (f"; re-run cleared at {entry['cleared_at']}"
                        if entry.get("cleared_at") else ""))
    return "\n".join(lines) + "\n"


def clear(run_dir: Path, reason: str, cells=(), evidence=(), now=None,
          archive_missing=False) -> list[dict]:
    """Record an explicit re-run of failed cell(s): keep the archive, stop the guard blocking.

    A cell is only clearable when its CSV is in the run directory, so a clear cannot hide a
    failure that was never re-measured. The one exception is an evidence archive outside the run
    directory with no CSV at all (`pinned.failed.*`): it is cleared only when `--cell` names it and
    `--evidence` points at the directory holding it, so the caller asserts the re-run and the
    reason instead of the CSV. A present archive is renamed `.cleared.` (still there to read) and
    an entry naming the cell, the reason and the archive is added to `cleared-cells.json`. An
    archive that is not where the record says it is refuses the whole clear, before anything is
    renamed or written, rather than recording a path that does not exist; `--archive-missing` is
    the explicit route past a manifest cell whose archive is gone: it renames nothing for that
    cell and records `archive: null`, `archive_missing: true` and the reason, because the evidence
    is gone and the run must be re-recorded for the page to match.
    """
    run_dir = Path(run_dir)
    reason = (reason or "").strip()
    if not reason or "\n" in reason:
        raise SystemExit("ERROR: clear needs a one-line --reason: why this cell was re-run")
    records = failed(run_dir, evidence)
    if cells:
        wanted = {stem_of(c) for c in cells}
        known = {rec["stem"] for rec in records}
        missing = sorted(wanted - known)
        if missing:
            raise SystemExit(f"ERROR: no failed cell {', '.join(missing)} in {run_dir}")
        records = [rec for rec in records if rec["stem"] in wanted]
    if not records:
        raise SystemExit(f"ERROR: {run_dir} has no failed cell to clear")
    for rec in records:
        if (run_dir / f"{rec['stem']}.csv").is_file():
            continue
        if rec.get("malformed"):
            raise SystemExit(
                f"ERROR: refusing to clear {rec['stem']}: the manifest entry is malformed, so "
                f"there is no CSV to re-run. Re-record the run. Nothing was cleared.")
        if rec.get("external"):
            if cells and rec.get("named"):
                # An evidence-directory archive (#185 item 2) is named `pinned.failed.*` when no
                # CSV was declared; there is no run-dir CSV to check, so the explicit `--cell`
                # name, the explicit `--evidence` directory and the reason are the operator's
                # assertion. The environment fallback alone is not enough (#238 review).
                continue
            raise SystemExit(
                f"ERROR: refusing to clear {rec['stem']}: it is an evidence archive outside "
                f"the run directory, so it has no run-dir CSV to check. Name it with --cell "
                f"{rec['stem']} and pass --evidence DIR to clear it explicitly. Nothing was cleared.")
        raise SystemExit(
            f"ERROR: refusing to clear {rec['stem']}: {run_dir / (rec['stem'] + '.csv')} "
            f"does not exist, so the cell has not been re-run. Re-run it first; a clear must "
            f"not hide a failure that produced no numbers.")
    # The record's path is used as it comes from `failed()` - a scan's path is CWD-relative and a
    # manifest's was joined to `run_dir` there - so it is never composed a second time (#163 review).
    # Every refusal is decided here, before the rename loop, so a collision on the second of
    # several records renames nothing either (#237).
    prepared, targets = [], set()
    for rec in records:
        source = Path(rec["archive"]) if rec.get("archive") else None
        if source is None or not source.is_dir():
            if not archive_missing:
                if source is None:
                    detail = "the manifest names no archive for it."
                else:
                    detail = f"its archive {source} is not a directory."
                raise SystemExit(
                    f"ERROR: refusing to clear {rec['stem']}: {detail} The evidence cannot be "
                    f"renamed and kept, so nothing was cleared. Pass --evidence DIR when the "
                    f"archive is in an evidence directory, or re-record the run; --archive-missing "
                    f"records the loss and clears it anyway.")
            prepared.append((rec, None, None))
            continue
        name = source.name.replace(".failed.", ".cleared.")
        if name == source.name and name.endswith(".failed"):
            name = name[:-len(".failed")] + ".cleared"
        kept = source.with_name(name)
        if kept.exists() or kept in targets:
            raise SystemExit(f"ERROR: {kept} already exists; refusing to overwrite evidence")
        targets.add(kept)
        prepared.append((rec, source, kept))
    entries = [e for e in cleared(run_dir).values()
               if e["cell"] not in {rec["stem"] for rec in records}]
    stamped = (now or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    for rec, source, kept in prepared:
        if source is None:
            entries.append({"cell": rec["stem"], "archive": None, "archive_missing": True,
                            "cleared_at": stamped, "reason": reason})
            continue
        source.rename(kept)
        entries.append({"cell": rec["stem"], "archive": str(kept.resolve()),
                        "cleared_at": stamped, "reason": reason})
    (run_dir / CLEARED).write_text(
        json.dumps({"cleared": sorted(entries, key=lambda e: e["cell"])}, indent=2) + "\n")
    return entries


def strip_evidence(argv):
    """The arguments without the shim-only `--evidence DIR` / `--evidence=DIR` pairs."""
    out = []
    i = 0
    while i < len(argv):
        name, sep, _ = str(argv[i]).partition("=")
        if name == "--evidence":
            if not sep:
                i += 1
        else:
            out.append(argv[i])
        i += 1
    return out


def split_args(argv):
    """(positional directories, `--run-dir` values, `--evidence` values) from a shim's arguments.

    Both the two-argument and the `--opt=value` forms are read (#185 item 1). A value that is not
    a directory is still returned: the caller decides whether that is an error.
    """
    positional, runs, evidence = [], [], []
    i = 0
    while i < len(argv):
        arg = str(argv[i])
        name, sep, value = arg.partition("=")
        if name in ("--run-dir", "--evidence"):
            if not sep:
                value = str(argv[i + 1]) if i + 1 < len(argv) else ""
                i += 1
            if value:
                (runs if name == "--run-dir" else evidence).append(Path(value))
        elif not arg.startswith("-") and Path(arg).is_dir():
            positional.append(Path(arg))
        i += 1
    return positional, runs, evidence


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("list", "guard", "all-failed", "clear"):
        p = sub.add_parser(name)
        p.add_argument("run_dir", type=Path)
        p.add_argument("--evidence", type=Path, action="append", default=[],
                       help="a directory pinned.sh may have archived a failure in")
        if name == "clear":
            p.add_argument("--cell", action="append", default=[], metavar="STEM",
                           help="clear only this cell (default: every failed cell)")
            p.add_argument("--reason", required=True,
                           help="one line saying why the cell was re-run; kept with the archive")
            p.add_argument("--archive-missing", action="store_true",
                           help="clear a manifest cell whose archive is gone, recording the loss "
                                "(archive: null, archive_missing: true) instead of refusing")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        sys.stdout.write(section(a.run_dir, a.evidence))
        return 0
    if a.cmd == "clear":
        for entry in clear(a.run_dir, a.reason, a.cell, a.evidence,
                           archive_missing=a.archive_missing):
            if entry.get("archive_missing"):
                print(f"cleared {entry['cell']}: evidence missing, recorded as archive: null")
            else:
                print(f"cleared {entry['cell']}: archive kept at {entry['archive']}")
        print("the manifest still records the cell in failed_cells; re-record the run for the "
              "page to match, or publish on the strength of this explicit clear.")
        return 0
    bad = failed(a.run_dir, a.evidence)
    if a.cmd == "guard":
        if bad:
            print(f"ERROR: {a.run_dir} has {len(bad)} failed cell(s); refusing to publish it:",
                  file=sys.stderr)
            for r in bad:
                print(f"  {r['cell']}: status {r.get('status')}, evidence "
                      f"{r.get('archive') or 'no evidence named'}", file=sys.stderr)
            return 1
        return 0
    if all_failed(a.run_dir, a.evidence):
        print(f"ERROR: no cell of {a.run_dir} succeeded ({len(bad)} failed); a build or "
              f"environment problem, stop.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
