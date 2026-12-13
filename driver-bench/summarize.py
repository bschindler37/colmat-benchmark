#!/usr/bin/env python3
"""driver-bench: summarize a run directory (samples.jsonl, manifest.json) as a Markdown table.

    python3 driver-bench/summarize.py <run dir>

Per cell (primitive, dtype, n) and candidate: the median, the interquartile range and the minimum
over all samples of all reps, in microseconds, and the median of each rep (so that a drift between
reps shows). `ratio` is colmat-next's median over colmat-rs's. Reads the saved data only.
"""
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def quantile(xs, q):
    xs = sorted(xs)
    i = q * (len(xs) - 1)
    lo, hi = int(i), min(int(i) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def main(run):
    run = Path(run)
    manifest = json.loads((run / "manifest.json").read_text())
    cells = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    revisions = {}
    for line in (run / "samples.jsonl").read_text().splitlines():
        r = json.loads(line)
        cells[(r["primitive"], r["dtype"], r["n"])][r["candidate"]][r["rep"]].append(r["ns"] / 1e3)
        revisions.update(r["revisions"])
        toolchain, isa = r["toolchain"], r["isa"]
    print(f"Host: {manifest['host']['model']} ({manifest['host']['machine']}, {isa}), "
          f"placement: {manifest['placement']}. {toolchain}.")
    print("Revisions: " + ", ".join(f"{k} `{v[:12]}`" for k, v in sorted(revisions.items()))
          + f"; harness `{manifest['harness']['commit'][:12]}`"
          + (" (dirty)" if manifest["harness"]["dirty"] else "") + ".")
    print()
    print("| primitive | dtype | n | candidate | median µs | IQR µs | min µs | rep medians µs | ratio |")
    print("|---|---|---:|---|---:|---:|---:|---|---:|")
    for key in sorted(cells):
        meds = {}
        for cand in sorted(cells[key]):
            reps = cells[key][cand]
            xs = [x for rep in reps.values() for x in rep]
            meds[cand] = statistics.median(xs)
        for cand in sorted(cells[key]):
            reps = cells[key][cand]
            xs = [x for rep in reps.values() for x in rep]
            per_rep = " / ".join(f"{statistics.median(reps[r]):.3g}" for r in sorted(reps))
            ratio = ""
            if cand == "colmat-next" and "colmat-rs" in meds:
                ratio = f"{meds['colmat-next'] / meds['colmat-rs']:.2f}"
            print(f"| {key[0]} | {key[1]} | {key[2]} | {cand} | {meds[cand]:.4g} | "
                  f"{quantile(xs, 0.25):.4g}–{quantile(xs, 0.75):.4g} | {min(xs):.4g} | "
                  f"{per_rep} | {ratio} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
