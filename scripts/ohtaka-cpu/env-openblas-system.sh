#!/bin/bash
# colmat-benchmark#143: OpenBLAS arm on ohtaka-cpu, against the distribution's OpenBLAS. Sourced by the
# build job and by every record_run, so the recorder's own build inside a job resolves to the same cargo
# fingerprint. Mirrors scripts/ohtaka-fat/env-mkl.sh.
#
# No module is loaded: the library is the EL8 package `openblas-threads` (0.3.15, DYNAMIC_ARCH), at
# /usr/lib64. It is `libopenblasp.so.0` that is wanted, not `libopenblas.so.0`: the latter is the
# SINGLE_THREADED build (openblas_get_parallel() == 0), which would run every multi-thread row of the
# vendor on one thread. `scripts/build_for_faer_rev.sh` refuses a sequential build.
type module >/dev/null 2>&1 || source /usr/share/Modules/init/bash
module purge >/dev/null 2>&1
export PATH=$HOME/venv-cb143/bin:$HOME/.local/bin:$HOME/.cargo/bin:/usr/bin:/bin:$PATH
export CB143=${CB143:-$HOME/work/cb143-main}
export FBENCH_OPENBLAS_SYSTEM=/usr/lib64/libopenblasp.so.0
# The compute nodes have no DNS: crates must already be in ~/.cargo/registry (fetched on the login node).
export CARGO_NET_OFFLINE=true
