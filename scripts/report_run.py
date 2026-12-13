#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.report_run.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.

The addition is the failed-cell section (#163, #185): the page is rendered by the toolkit, and
the cells that were measured and broke are named beside it in the log. The run directory is read in
every spelling the toolkit takes (`--run-dir DIR`, `--run-dir=DIR`), and a failure archived outside
the run directory is found through `--evidence`.
"""
import pathlib
import sys

from campaign_toolkit.report_run import main

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import failed_cells  # noqa: E402


def failed_sections(argv):
    """The failed-cell markdown for every run directory the arguments name."""
    positional, runs, evidence = failed_cells.split_args(argv)
    return "".join(failed_cells.section(run_dir, evidence)
                   for run_dir in failed_cells.unique(positional + runs))


def toolkit_argv(argv):
    """The toolkit's own arguments: drop the shim-only `--evidence` before calling it."""
    return failed_cells.strip_evidence(argv)


if __name__ == '__main__':
    argv = sys.argv[1:]
    code = main(toolkit_argv(argv), root=pathlib.Path(__file__).resolve().parent.parent)
    sys.stdout.write(failed_sections(argv))
    sys.exit(code)
