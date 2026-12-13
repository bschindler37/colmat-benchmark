#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.publish_report.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.

The one addition is the failed-cell guard (#163, #185): a run with a failed cell is recorded, not
published. Every spelling of the run directory is guarded - the positional one, `--run-dir DIR` and
`--run-dir=DIR` - and so is an evidence directory a failure was archived in when the caller
declared no CSV (`--evidence`, else `pinned.sh`'s own fallback). `--run-dir` is also accepted as
the run directory by the toolkit below, which spells it positionally.
"""
import pathlib
import sys

from campaign_toolkit.publish_report import main

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import failed_cells  # noqa: E402


def guarded(argv=None):
    """Publication refuses a run that has a failed cell (#163): marked, never published."""
    positional, runs, evidence = failed_cells.split_args(
        sys.argv[1:] if argv is None else argv)
    extra = [f'--evidence={e}' for e in evidence]
    for run_dir in failed_cells.unique(positional + runs):
        if failed_cells.main(['guard', str(run_dir), *extra]):
            return 1
    return None


def toolkit_argv(argv):
    """The toolkit takes the run directory positionally; a human may write `--run-dir=DIR`.

    `--evidence` is the guard's own option, not the toolkit's, so it is removed before the call.
    """
    argv = failed_cells.strip_evidence(argv)
    positional, runs, _ = failed_cells.split_args(argv)
    if runs and not positional:
        return [str(runs[-1])]
    return argv


if __name__ == '__main__':
    refused = guarded()
    if refused:
        sys.exit(refused)
    sys.exit(main(toolkit_argv(sys.argv[1:]),
                  root=pathlib.Path(__file__).resolve().parent.parent))
