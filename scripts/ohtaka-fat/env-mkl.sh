#!/bin/bash
# colmat-benchmark#101: MKL arm on ohtaka-fat. Sourced by the build job and by every record_run, so the
# recorder's own build inside a job resolves to the same cargo fingerprint. Mirrors the #143 env-openblas.sh.
type module >/dev/null 2>&1 || source /usr/share/Modules/init/bash
module purge >/dev/null 2>&1
module load oneapi_mkl/2025.2.0
export PATH=$HOME/venv-cb101/bin:$HOME/.local/bin:$HOME/.cargo/bin:/usr/bin:/bin:$PATH
export CB101=${CB101:-$HOME/work/cb101-main}
# The observing side of every ohtaka-fat row below 112T: NUMA node 3 (profile thread_rows).
export CB101_OBS=3,7,11,15,19,23,27,31,35,39,43,47,51,55,59,63,67,71,75,79,83,87,91,95,99,103,107,111
