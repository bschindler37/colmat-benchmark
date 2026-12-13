#!/usr/bin/env bash
# Build the campaign harness (`fbench`) with both faer libraries linked *by path*.
#
#   build_for_faer_rev.sh --checkout <fork-dir> --upstream <upstream-dir> \
#                         --vendor <openblas|mkl|aocl|none> --out <var-file> [--bin fbench]... \
#                         [--target-profile <profile>] [--target-cpu <cpu>] [--target-features <list>]
#
# Writes shell assignments to <var-file>:
#   FAER_FORK_REV, FAER_FORK_DIRTY, FAER_FORK_DIR, FAER_FORK_VERSION, FAER_FORK_FEATURES,
#   FAER_UPSTREAM_REV, FAER_UPSTREAM_DIRTY, FAER_UPSTREAM_DIR,
#   FAER_UPSTREAM_VERSION, FAER_UPSTREAM_REF, FAER_UPSTREAM_FEATURES,
#   BIN_DIR, BUILD_FEATURES, BUILD_ENV, BUILD_VENDOR,
#   BUILD_TARGET_CPU, BUILD_TARGET_FEATURES, BUILD_TARGET_SOURCE
#
# The measured library is the fork checkout named by `--checkout`; the baseline is
# the upstream checkout named by `--upstream`. Neither is fetched from a registry:
# the harness links both by path, so a run's manifest can name the two revisions
# it actually measured. `fbench` is built from *this* repository, because the
# harness is not part of the fork (the fork's `AGENTS.md` forbids keeping campaign
# infrastructure there, since it would be a rebase cost).
#
# Three things this deliberately does *not* do.
#
# It does not let the compiler target be an accident (#153). One target-cpu is one kernel: the same
# `mul_add` vectorises to `zmm` with six accumulators under `-C target-cpu=znver5` and to YMM code
# with 129 stack accesses at the toolchain's baseline, so a build that does not say which one it is
# records a kernel nobody can state. The target therefore comes from the build's hardware profile
# (`targets.<profile>` in `benchmarks/profiles.yaml`) or from `--target-cpu`, and a build that
# would otherwise fall back to the toolchain's own baseline is refused with the flag to pass.
# `scripts/build_target.py` holds that rule, including the refusal of a `-C target-cpu` in an
# inherited RUSTFLAGS that contradicts the declaration; the three values the build used are written
# back as `BUILD_TARGET_CPU`, `BUILD_TARGET_FEATURES` and `BUILD_TARGET_SOURCE`, so the run's
# build record names them beside the binary hash (`default` when the toolchain's baseline was
# chosen on purpose).
#
# It does not let baseline and candidate share a target directory, and it clears
# the compiler cache for the build: a cache keyed on inputs that do not include
# the sibling checkout can mix revisions. The target directory is keyed by the
# fork revision *and* the vendor arm, because the two arms are different feature
# sets and a shared directory would have the second build replace the first
# binary while the manifest still named the first.
#
# It does not let the environment decide the vendor's thread count. The build is
# asked for the vendor statically where it can be (`link-openblas-static` is the
# sibling's choice; this harness declares `link-openblas`), so the recorder can
# execute the binary directly instead of arranging a loader search path;
# `OPENBLAS_NUM_THREADS` is dropped because `openblas-src` folds it into the built
# library, and the thread budget belongs to the measurement, not to the build.
# `OPENBLAS_DYNAMIC_ARCH` is *set* below, because that is the declaration of how
# the vendor was built.
#
# It does not guess which MKL either. `--vendor` names the arm -- one binary links
# one vendor library, so an arm is a separate build into a separate target
# directory -- and the MKL arm's `MKLROOT` and `MKL_THREADING_LIB` are resolved to
# *versioned* paths and reported back in `BUILD_ENV`. Nothing here follows
# `/opt/intel/oneapi/mkl/latest`: a moving symlink let a build record a version it
# never read back.
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

usage() {
    echo "usage: build_for_faer_rev.sh --checkout <fork-dir> --upstream <upstream-dir>" >&2
    echo "                            --vendor <openblas|mkl|aocl|none> --out <var-file> [--bin <name>]..." >&2
    echo "                            [--target-profile <profile>] [--target-cpu <cpu>] [--target-features <list>]" >&2
}

FORK_DIR=""
UPSTREAM_DIR=""
OUT_FILE=""
VENDOR="${BENCH_VENDOR:-}"
PROFILE="${BENCH_BUILD_PROFILE:-release}"
HW_PROFILE="${FBENCH_PROFILE:-}"
TARGET_CPU="${FBENCH_TARGET_CPU:-}"
TARGET_FEATURES="${FBENCH_TARGET_FEATURES:-}"
BINS=()
while [[ $# -gt 0 ]]; do
    case "$1" in
        --checkout) FORK_DIR="${2:?--checkout needs a path}"; shift 2 ;;
        --upstream) UPSTREAM_DIR="${2:?--upstream needs a path}"; shift 2 ;;
        --vendor) VENDOR="${2:?--vendor needs a name}"; shift 2 ;;
        --out) OUT_FILE="${2:?--out needs a file}"; shift 2 ;;
        --bin) BINS+=("${2:?--bin needs a name}"); shift 2 ;;
        --profile) PROFILE="${2:?--profile needs a name}"; shift 2 ;;
        --target-profile) HW_PROFILE="${2:?--target-profile needs a name}"; shift 2 ;;
        --target-cpu) TARGET_CPU="${2:?--target-cpu needs a cpu}"; shift 2 ;;
        --target-features) TARGET_FEATURES="${2:?--target-features needs a list}"; shift 2 ;;
        -h|--help) usage; exit 0 ;;
        *) echo "ERROR: unknown argument '$1'" >&2; usage; exit 2 ;;
    esac
done
if [[ -z "$FORK_DIR" || -z "$UPSTREAM_DIR" || -z "$OUT_FILE" || -z "$VENDOR" ]]; then
    echo "ERROR: --checkout, --upstream, --vendor and --out are all required" >&2
    usage
    exit 2
fi
[[ ${#BINS[@]} -gt 0 ]] || BINS=(fbench)

# ----------------------------------------------------------- compiler target (#153)
# Before anything is read or built: which kernel this build is for, from the declaration or from the
# flags, never from an unsaid fall-back. `build_target.py` requires Python 3 with PyYAML (from
# `requirements.txt`) to read `benchmarks/profiles.yaml`; set `FBENCH_PYTHON` if the campaign
# interpreter is not `python3` on PATH. It prints the assignments read back here, among them the
# final RUSTFLAGS (the declared target added to the ambient ones, or refused when the two contradict
# each other) and the three values the build record carries.
PYTHON_BIN="${FBENCH_PYTHON:-python3}"
if ! PYTHON_PATH="$(command -v "$PYTHON_BIN" 2>/dev/null)"; then
    echo "ERROR: scripts/build_target.py requires python3 with PyYAML, but '$PYTHON_BIN' was not found on PATH (activate the campaign venv or set FBENCH_PYTHON). Nothing was built." >&2
    exit 1
fi
if ! "$PYTHON_PATH" -c "import yaml" 2>/dev/null; then
    echo "ERROR: $PYTHON_PATH has no PyYAML ('import yaml' failed), required by scripts/build_target.py to read benchmarks/profiles.yaml (activate the campaign venv or set FBENCH_PYTHON). Nothing was built." >&2
    exit 1
fi
encoded_args=()
if [[ -n "${CARGO_ENCODED_RUSTFLAGS+x}" ]]; then
    encoded_args=(--encoded-rustflags "$CARGO_ENCODED_RUSTFLAGS")
fi
if ! target_values="$("$PYTHON_PATH" "$PROJECT_DIR/scripts/build_target.py" \
        --target-profile "$HW_PROFILE" \
        --target-cpu "$TARGET_CPU" --target-features "$TARGET_FEATURES" \
        --rustflags "${RUSTFLAGS:-}" "${encoded_args[@]}")"; then
    exit 1
fi
eval "$target_values"
export RUSTFLAGS
if [[ -n "${BUILD_TARGET_ENCODED_RUSTFLAGS:-}" ]]; then
    export CARGO_ENCODED_RUSTFLAGS="$BUILD_TARGET_ENCODED_RUSTFLAGS"
else
    unset CARGO_ENCODED_RUSTFLAGS
fi

real="$(cd "$FORK_DIR" 2>/dev/null && pwd -P)" || { echo "ERROR: --checkout '$FORK_DIR' is not a directory" >&2; exit 1; }
FORK_DIR="$real"
real="$(cd "$UPSTREAM_DIR" 2>/dev/null && pwd -P)" || { echo "ERROR: --upstream '$UPSTREAM_DIR' is not a directory" >&2; exit 1; }
UPSTREAM_DIR="$real"
[[ -d "$FORK_DIR/.git" ]] || { echo "ERROR: $FORK_DIR is not a git checkout" >&2; exit 1; }
[[ -d "$UPSTREAM_DIR/.git" ]] || { echo "ERROR: $UPSTREAM_DIR is not a git checkout" >&2; exit 1; }
# The fork publishes the crate as `colmat` and upstream calls it `faer`, but both carry the
# package in their `faer/` workspace member. A checkout without it is not a faer tree.
[[ -f "$FORK_DIR/faer/Cargo.toml" ]] || { echo "ERROR: $FORK_DIR/faer/Cargo.toml not found; not a faer checkout" >&2; exit 1; }
[[ -f "$UPSTREAM_DIR/faer/Cargo.toml" ]] || { echo "ERROR: $UPSTREAM_DIR/faer/Cargo.toml not found; not an upstream faer checkout" >&2; exit 1; }
[[ -f "$PROJECT_DIR/fbench/Cargo.toml" ]] || { echo "ERROR: $PROJECT_DIR/fbench/Cargo.toml not found; the harness crate has not been written yet" >&2; exit 1; }

fork_rev="$(git -C "$FORK_DIR" rev-parse HEAD)"
up_rev="$(git -C "$UPSTREAM_DIR" rev-parse HEAD)"
fork_dirty=false
[[ -z "$(git -C "$FORK_DIR" status --porcelain --untracked-files=no)" ]] || fork_dirty=true
up_dirty=false
[[ -z "$(git -C "$UPSTREAM_DIR" status --porcelain --untracked-files=no)" ]] || up_dirty=true
suffix=""
[[ $fork_dirty == true || $up_dirty == true ]] && suffix="-dirty"

# The package version of each crate, read from its own manifest rather than assumed from a pin.
version_of() {
    "$PYTHON_PATH" -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb")).get("package", {}).get("version", ""))' "$1"
}
# Library feature requests are not the harness's vendor-link feature selector.
features_of() {
    "$PYTHON_PATH" -c 'import sys, tomllib; print(",".join(tomllib.load(open(sys.argv[1], "rb"))["dependencies"][sys.argv[2]].get("features", [])))' "$PROJECT_DIR/fbench/Cargo.toml" "$1"
}
fork_version="$(version_of "$FORK_DIR/faer/Cargo.toml")"
up_version="$(version_of "$UPSTREAM_DIR/faer/Cargo.toml")"
# The tag the upstream checkout sits on, when it sits on one; informational, so a pin is readable
# as a release and not only as a hash.
up_ref="$(git -C "$UPSTREAM_DIR" describe --tags --exact-match 2>/dev/null || git -C "$UPSTREAM_DIR" describe --tags --abbrev=0 2>/dev/null || true)"

# Keyed by the fork revision and the vendor as well as the dirty state: the two arms are different
# feature sets, and a shared target directory would have the second build replace the first binary
# while the manifest still named the first.
# Extra features of the measured library, for a paired comparison of one fork revision with and
# without a compile-time feature (colmat-rs#39: `x86-v4`, AVX-512 for pulp's dispatch). Comma
# separated colmat feature names; empty by default, so an ordinary run is unchanged. The features
# are part of the build's identity: they key the target directory and are recorded in
# `FAER_FORK_FEATURES`, so the manifest of each arm says which one it is.
FORK_EXTRA="${FBENCH_FORK_EXTRA_FEATURES:-}"
[[ "$FORK_EXTRA" =~ ^[A-Za-z0-9_,-]*$ ]] || { echo "ERROR: FBENCH_FORK_EXTRA_FEATURES='$FORK_EXTRA' is not a comma-separated feature list" >&2; exit 2; }
extra_key=""
[[ -n "$FORK_EXTRA" ]] && extra_key="-${FORK_EXTRA//,/+}"
# `FBENCH_OPENBLAS_SYSTEM` (the OpenBLAS arm against the distribution's shared library, see the
# `openblas)` case) is a different feature set from the from-source arm, so it keys the directory too.
[[ "$VENDOR" == openblas && -n "${FBENCH_OPENBLAS_SYSTEM:-}" ]] && extra_key="${extra_key}-system"
target="$PROJECT_DIR/target/faer-rev/${fork_rev:0:12}-${VENDOR}${extra_key}${suffix}"
profile_flag=(); subdir=debug
if [[ "$PROFILE" == release ]]; then profile_flag=(--release); subdir=release; fi

# The glob is passed quoted, so the shell does not expand it to many arguments and this
# function sees only the first: with two installations the newest must still win.
newest_dir() { ls -d $1 2>/dev/null | sort -V | tail -1; }

case "$VENDOR" in
  none)
    # Library-only diagnostics: no vendor is linked or advertised.
    FEATURES=""
    VENDOR_BUILD_ENV="vendor=none"
    ;;
  openblas)
    if [[ -n "${FBENCH_OPENBLAS_SYSTEM:-}" ]]; then
    # The distribution's OpenBLAS, named by `FBENCH_OPENBLAS_SYSTEM` (the shared library, e.g.
    # /usr/lib64/libopenblasp.so.0 on ohtaka-cpu), instead of the from-source static build
    # (colmat-benchmark#143: `openblas-src` downloads its tarball and the compute nodes have no
    # DNS). The runtime-only package has neither `libopenblas.so` nor an `openblas.pc`, so a shim
    # directory under the target holds a `libopenblas.so` link to the named file and an `openblas.pc`
    # pointing at it; `openblas-src`'s `system` feature finds it through pkg-config and fetches or
    # builds nothing. The library must be the *threaded* build: the serial one (`libopenblas.so.0`
    # on EL8, `SINGLE_THREADED`) would run every multi-thread row of the vendor on one thread.
    OPENBLAS_SYS_LIB="$(readlink -f "$FBENCH_OPENBLAS_SYSTEM")"
    [[ -f "$OPENBLAS_SYS_LIB" ]] || { echo "ERROR: FBENCH_OPENBLAS_SYSTEM=$FBENCH_OPENBLAS_SYSTEM is not a file" >&2; exit 1; }
    # exit 3: loaded, but sequential; any other failure is the probe's own (load error, no python3)
    set +e
    OPENBLAS_SYS_CFG="$("$PYTHON_PATH" -I - "$OPENBLAS_SYS_LIB" <<'PY'
import ctypes, sys
try:
    lib = ctypes.CDLL(sys.argv[1])
    lib.openblas_get_config.restype = ctypes.c_char_p
    parallel = lib.openblas_get_parallel()
    config = lib.openblas_get_config().decode()
except Exception as e:
    sys.stderr.write(f"cannot probe {sys.argv[1]}: {e}\n")
    sys.exit(2)
if parallel == 0:
    sys.exit(3)
print(config)
PY
)"
    probe_rc=$?
    set -e
    case "$probe_rc" in
      0) ;;
      3) echo "ERROR: $OPENBLAS_SYS_LIB is a sequential OpenBLAS build (openblas_get_parallel() == 0); name the threaded one (EL8: libopenblasp.so.0)" >&2; exit 1 ;;
      *) echo "ERROR: could not probe $OPENBLAS_SYS_LIB (rc $probe_rc, see above)" >&2; exit 1 ;;
    esac
    # `rpm -qf` prints "file X is not owned by any package" on stdout when it fails: keep only a real answer.
    OPENBLAS_SYS_RPM="$(rpm -qf --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n' "$OPENBLAS_SYS_LIB" 2>/dev/null | head -1)" || OPENBLAS_SYS_RPM=""
    [[ "$OPENBLAS_SYS_RPM" == *"not owned"* ]] && OPENBLAS_SYS_RPM=""
    OPENBLAS_SHIM="$target/openblas-system"
    mkdir -p "$OPENBLAS_SHIM"
    ln -sfn "$OPENBLAS_SYS_LIB" "$OPENBLAS_SHIM/libopenblas.so"
    cat > "$OPENBLAS_SHIM/openblas.pc" <<PC
Name: openblas
Description: system OpenBLAS named by FBENCH_OPENBLAS_SYSTEM
Version: 0
Libs: -L$OPENBLAS_SHIM -lopenblas
Cflags:
PC
    export PKG_CONFIG_PATH="$OPENBLAS_SHIM${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
    export PKG_CONFIG_ALLOW_SYSTEM_LIBS=1
    FEATURES="fbench/link-openblas-system"
    VENDOR_BUILD_ENV="OPENBLAS_SYSTEM_LIB=$OPENBLAS_SYS_LIB package=${OPENBLAS_SYS_RPM:-not-packaged} config=\"$OPENBLAS_SYS_CFG\""
    else
    FEATURES="fbench/link-openblas"
    # Declared, not inherited. `openblas-src` reads `OPENBLAS_DYNAMIC_ARCH` at build time; without
    # it the from-source OpenBLAS guesses a target from the build host (here `COOPERLAKE`, an
    # Intel AVX-512 target), and a guessed target is not one the run-time CPU is obliged to
    # execute -- the sibling campaign's linked tests died with SIGILL on CI exactly that way.
    # `DYNAMIC_ARCH=1` compiles several cores and dispatches on CPUID with the required features
    # checked per core; on this host that dispatcher still selects COOPERLAKE, and the manifest
    # records the kernel it dispatched to.
    #
    # OpenBLAS's LAPACK is Fortran, so the build needs a Fortran compiler, and which one built
    # the vendor library is part of its identity. `gfortran` is the first choice; where it is not
    # installed the oneAPI Fortran compiler is, at a versioned path, and OpenBLAS builds against
    # Intel Fortran as well. Whichever is used is put on `PATH` for the build and recorded in
    # `BUILD_ENV`, because a page that names a vendor library has to say what compiled it.
    if command -v gfortran >/dev/null; then
      OPENBLAS_FC="$(command -v gfortran)"
    else
      OPENBLAS_FC="$(newest_dir "/opt/intel/oneapi/compiler/*/bin/ifx")"
      [[ -n "$OPENBLAS_FC" ]] || {
        echo "ERROR: no Fortran compiler for the OpenBLAS source build: neither gfortran nor" \
             "oneAPI ifx was found; install one or record the MKL arm only" >&2; exit 1; }
    fi
    export FC="$OPENBLAS_FC"
    # `FC` alone is not enough for an Intel front end: OpenBLAS's own Makefile picks its
    # `F_COMPILER` from `FC`'s basename, and the oneAPI runtime has to be reachable at run time
    # for the build's own test programs.
    OPENBLAS_FC="$(readlink -f "$OPENBLAS_FC")"
    # The build runs OpenBLAS's own test programs, and the Fortran runtime they link is loaded
    # dynamically: without the directory it lives in on the loader path they die with
    # "error while loading shared libraries: libimf.so" and the build is reported as failed
    # *after* it has compiled the whole library. The loader path is recorded beside the compiler
    # for the same reason the compiler is: that pair is what the vendor library's LAPACK was
    # built and checked with.
    OPENBLAS_FC_LIB="$(cd "$(dirname "$OPENBLAS_FC")/../lib" && pwd -P)"
    # The Fortran runtime is installed in two places under oneAPI -- beside the compiler and under
    # the oneAPI version directory -- and the binary needs both on its search path. Both are
    # derived from the compiler's own path rather than guessed from one installation's layout.
    OPENBLAS_FC_VER="$(basename "$(dirname "$(dirname "$OPENBLAS_FC")")")"
    OPENBLAS_ONEAPI_ROOT="$(cd "$(dirname "$(dirname "$OPENBLAS_FC")")/../.." && pwd -P)"
    OPENBLAS_RUNTIME_LIB="$OPENBLAS_ONEAPI_ROOT/$OPENBLAS_FC_VER/lib"
    OPENBLAS_LIBS="$OPENBLAS_FC_LIB"
    [[ -d "$OPENBLAS_RUNTIME_LIB" ]] && OPENBLAS_LIBS="$OPENBLAS_LIBS:$OPENBLAS_RUNTIME_LIB"
    export LD_LIBRARY_PATH="$OPENBLAS_LIBS${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    # The build needs that path to run OpenBLAS's own test programs, and the *harness* needs it
    # again at run time: an `ifx`-built OpenBLAS leaves Fortran-runtime references in the archive
    # it produces, so a binary linked against it will not start without `libifcoremt`/`libsvml` on
    # the loader path. An arm whose binary cannot be executed directly is not an arm this campaign
    # can record -- the recorder executes the harness itself, with the ambient thread variables
    # removed, not through a shell that arranges a search path. So the paths are burnt into the
    # binary as an rpath instead, and recorded with the compiler they belong to. `--disable-new-dtags`
    # matters: a `RUNPATH` is not consulted for a *transitive* dependency, and the runtime pieces
    # are exactly that (`libifcoremt` needs `libsvml`, which lives in the second directory), so the
    # link has to emit an inherited `RPATH` rather than a `RUNPATH`.
    OPENBLAS_RPATH="$(printf -- '-C link-arg=-Wl,--disable-new-dtags -C link-arg=-Wl,-rpath,%s ' $OPENBLAS_FC_LIB $OPENBLAS_RUNTIME_LIB)"
    export RUSTFLAGS="${RUSTFLAGS:-} ${OPENBLAS_RPATH% }"
    VENDOR_BUILD_ENV="OPENBLAS_DYNAMIC_ARCH=1 FC=$OPENBLAS_FC LD_LIBRARY_PATH=$OPENBLAS_LIBS rpath=$OPENBLAS_FC_LIB${OPENBLAS_RUNTIME_LIB:+:$OPENBLAS_RUNTIME_LIB}"
    fi
    ;;
  mkl)
    FEATURES="fbench/link-mkl"
    # The installed MKL, named by versioned path. The threading runtime is linked eagerly because
    # MKL's Intel OpenMP layer is loaded at run time with an undefined `omp_get_num_procs`, and
    # `--as-needed` would otherwise drop the library nothing references.
    MKLROOT="$(newest_dir "${MKLROOT:-/opt/intel/oneapi/mkl/*/}")"
    MKL_THREADING_LIB="${MKL_THREADING_LIB:-$(newest_dir "/opt/intel/oneapi/compiler/*/lib/libiomp5.so")}"
    [[ -n "$MKLROOT" && -n "$MKL_THREADING_LIB" ]] || {
      echo "ERROR: no installed MKL found; set MKLROOT and MKL_THREADING_LIB" >&2; exit 1; }
    # What is recorded has to name the tree that was used, not a symlink that can be moved under it:
    # `MKLROOT=.../latest` in a manifest records nothing a reader can act on.
    MKLROOT="$(cd "$MKLROOT" && pwd -P)"
    MKL_THREADING_LIB="$(readlink -f "$MKL_THREADING_LIB")"
    export MKLROOT MKL_THREADING_LIB
    VENDOR_BUILD_ENV="MKLROOT=$MKLROOT MKL_THREADING_LIB=$MKL_THREADING_LIB"
    ;;
  aocl)
    FEATURES="fbench/link-aocl"
    # AMD AOCL (libflame + threaded BLIS + aocl-utils), named by its versioned install tree: 5.x
    # `<prefix>/<ver>/gcc`, 6.x `<prefix>/<ver>/gcc/MT`. The newest installed version wins, as for
    # MKL, `AOCL_ROOT` overrides, and the manifest records the resolved physical path; see
    # scripts/resolve_aocl_root.sh for the search order. The binary records the library directory
    # as an rpath (`fbench/build.rs`), because AOCL is not registered with `ldconfig`.
    AOCL_ROOT="$("$PROJECT_DIR/scripts/resolve_aocl_root.sh")" || {
      echo "ERROR: the AOCL arm has no AOCL to link (see above)" >&2; exit 1; }
    export AOCL_ROOT
    VENDOR_BUILD_ENV="AOCL_ROOT=$AOCL_ROOT rpath=$AOCL_ROOT/lib_LP64"
    ;;
  *)
    echo "ERROR: unknown --vendor '$VENDOR'; this harness knows openblas, mkl, aocl and none" >&2; exit 1 ;;
esac

# ------------------------------------------------------- vendor ?trsyl3 (LAPACK 3.12.0 per colmat-rs's port; first release not verified)
# The harness binds the vendor's `LAPACKE_?trsyl3_work` only when the library defines it
# (`fbench` feature `vendor-trsyl3`): a symbol the library lacks fails the link of the whole binary,
# not one cell, so it is probed here and not skipped at run time. MKL and AOCL are probed in the
# shared objects the harness links; the OpenBLAS arm is built from source (`openblas-src`) and is
# not probed: it defaults to `no` and `VENDOR_TRSYL3=yes` opts in (an OpenBLAS that lacks the symbol
# fails the link loudly with the undefined `LAPACKE_dtrsyl3_work`, it does not measure something else). `VENDOR_TRSYL3=yes|no` overrides the probe; the result is recorded in `BUILD_ENV`.
VENDOR_TRSYL3="${VENDOR_TRSYL3:-}"
probe_trsyl3() {
    # $@: shared objects; succeeds when any defines the symbol
    local lib
    for lib in "$@"; do
        [[ -f "$lib" ]] || continue
        local syms; syms="$(nm -D --defined-only "$lib" 2>/dev/null)"
        # both are bound by the `vendor-trsyl3` feature
        if grep -q ' T LAPACKE_dtrsyl3_work$' <<<"$syms" && grep -q ' T LAPACKE_ztrsyl3_work$' <<<"$syms"; then return 0; fi
    done
    return 1
}
if [[ -z "$VENDOR_TRSYL3" ]]; then
    case "$VENDOR" in
      mkl)     probe_trsyl3 "$MKLROOT"/lib/libmkl_intel_lp64.so* "$MKLROOT"/lib/libmkl_core.so* \
                   && VENDOR_TRSYL3=yes || VENDOR_TRSYL3=no ;;
      aocl)    probe_trsyl3 "$AOCL_ROOT"/lib_LP64/libflame.so* && VENDOR_TRSYL3=yes || VENDOR_TRSYL3=no ;;
      # the bundled OpenBLAS is not probeable before it is built, and this script serves every suite: a
      # guess of `yes` that is wrong would stop the colmat-kernels OpenBLAS build from linking. So the
      # default is `no`; set VENDOR_TRSYL3=yes for a colmat-sylvester build after `nm` on the built
      # archive shows both LAPACKE_?trsyl3_work (openblas-src 0.10.16 in Cargo.lock).
      openblas) VENDOR_TRSYL3=no ;;
      *)       VENDOR_TRSYL3=no ;;
    esac
fi
if [[ "$VENDOR_TRSYL3" == "yes" && "$VENDOR" != "none" ]]; then
    FEATURES="${FEATURES:+$FEATURES,}fbench/vendor-trsyl3"
fi
VENDOR_BUILD_ENV="$VENDOR_BUILD_ENV vendor_trsyl3=$VENDOR_TRSYL3"
# ------------------------------------------------------------------------------

# ------------------------------------------------------------ fork API generation
# Only the current generation is buildable (colmat-benchmark#61): `ParShape` workspace queries and
# the threadteam team route, which are the harness's default features. A checkout from before that
# (package still `t4a-faer`, no `ParShape`, no `with_team`) is refused here with its reasons, before
# anything is built; `scripts/check_fork_generation.sh` documents why no feature flag can fix it.
bash "$(dirname "${BASH_SOURCE[0]}")/check_fork_generation.sh" "$FORK_DIR" || exit 1
FORK_API="parshape"
TEAM_API="threadteam"
FEATURES="${FEATURES:+$FEATURES,}fbench/fork-par-shape,fbench/fork-team"
# The Sylvester solvers (colmat-rs#325). Read from the checkout like the generations above: a
# checkout that has `sylvester_from_schur_real` turns on `fork-sylvester`, so the `trsyl`,
# `sylvester` and `continuous_lyapunov` families have a colmat row; an earlier checkout (the
# `pins/colmat.rev` revision among them) leaves it off, builds exactly as before, and the colmat
# cells of those families are `skipped` in the run's own CSV.
if grep -rq 'pub fn sylvester_from_schur_real' "$FORK_DIR/faer/src/linalg/evd/" 2>/dev/null; then
    SYLVESTER_API="present"
    FEATURES="${FEATURES:+$FEATURES,}fbench/fork-sylvester"
else
    SYLVESTER_API="absent"
fi
if [[ -n "$FORK_EXTRA" ]]; then
    IFS=, read -ra extra_list <<< "$FORK_EXTRA"
    for f in "${extra_list[@]}"; do FEATURES="${FEATURES:+$FEATURES,}colmat/$f"; done
fi
# ------------------------------------------------------------------------------

# --------------------------------------------------------------- path injection
# The measured libraries are the checkouts the caller named, not registry downloads, and Cargo has
# no `--path` for a dependency. So the registry entries the harness declares are patched to those
# checkout paths here. `--config` keeps the tracked manifests untouched: a checkout path belongs to
# the measuring host and must not be committed. The crate directory inside each checkout is `faer/`
# -- the fork publishes package and library `colmat`, upstream publishes `faer`,
# so the two patches cannot collide. If the harness
# declares its dependencies another way (a `[patch]` section of its own, or a generated manifest),
# this is the one place that has to change; the build below is the same either way.
PATCH_ARGS=(
    --config "patch.crates-io.colmat.path=\"$FORK_DIR/faer\""
    --config "patch.crates-io.faer.path=\"$UPSTREAM_DIR/faer\""
)
# ------------------------------------------------------------------------------

# --------------------------------------------------------- patch resolution check
# A `[patch]` is silently ignored when the locked version is not the version the checkout provides:
# cargo warns and links the registry crate instead, so the build would record a revision it did not
# use. Resolve the graph first and refuse unless both measured crates come from the named checkouts.
# The committed `Cargo.lock` is the harness's own resolution; a path-patched fork whose version or
# dependency set differs from the one the lock names (0.24.x against 0.25.0 are different lock
# entries) makes cargo rewrite it. That rewrite belongs to the build of *that checkout*, not to the
# harness source: the recorder's clean-tree rule would otherwise refuse the run after the build. So
# the lock the build resolved is kept beside the binary (`Cargo.lock.resolved`, hashed into
# `BUILD_LOCK_SHA256`) and the committed lock is put back byte for byte. Read the resolved lock's
# diff against the committed one unfiltered (`diff Cargo.lock <target>/Cargo.lock.resolved`): the
# only acceptable differences are the fork's own version and dependency lines.
lock_backup="$(mktemp)"
cp "$PROJECT_DIR/Cargo.lock" "$lock_backup"
restore_lock() { cp "$lock_backup" "$PROJECT_DIR/Cargo.lock"; rm -f "$lock_backup"; }
trap restore_lock EXIT

bash "$(dirname "${BASH_SOURCE[0]}")/faer_patch_preflight.sh" \
    --manifest "$PROJECT_DIR/Cargo.toml" \
    --fork-manifest "$FORK_DIR/faer/Cargo.toml" \
    --upstream-manifest "$UPSTREAM_DIR/faer/Cargo.toml" \
    "${PATCH_ARGS[@]}" || exit 1

bin_args=()
for bin in "${BINS[@]}"; do bin_args+=(--bin "$bin"); done


RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" \
    env -u OPENBLAS_NUM_THREADS -u OMP_NUM_THREADS -u RAYON_NUM_THREADS -u MKL_NUM_THREADS \
        -u MKL_DOMAIN_NUM_THREADS -u MKL_INTERFACE_LAYER -u MKL_THREADING_LAYER -u MKL_DYNAMIC \
        -u BLIS_NUM_THREADS -u FLA_NUM_THREADS \
        OPENBLAS_DYNAMIC_ARCH=1 \
    cargo build --manifest-path "$PROJECT_DIR/Cargo.toml" "${profile_flag[@]}" \
    -p fbench --features "$FEATURES" "${PATCH_ARGS[@]}" "${bin_args[@]}" >&2

bin_dir="$target/$subdir"
cp "$PROJECT_DIR/Cargo.lock" "$target/Cargo.lock.resolved"
lock_sha="$(sha256sum "$target/Cargo.lock.resolved" | cut -d' ' -f1)"
{
    printf 'FAER_FORK_REV=%q\n' "$fork_rev"
    printf 'FAER_FORK_DIRTY=%q\n' "$fork_dirty"
    printf 'FAER_FORK_DIR=%q\n' "$FORK_DIR"
    printf 'FAER_FORK_VERSION=%q\n' "$fork_version"
    printf 'FAER_FORK_FEATURES=%q\n' "$(features_of colmat)${FORK_EXTRA:+,$FORK_EXTRA}"
    printf 'FAER_UPSTREAM_REV=%q\n' "$up_rev"
    printf 'FAER_UPSTREAM_DIRTY=%q\n' "$up_dirty"
    printf 'FAER_UPSTREAM_DIR=%q\n' "$UPSTREAM_DIR"
    printf 'FAER_UPSTREAM_VERSION=%q\n' "$up_version"
    printf 'FAER_UPSTREAM_FEATURES=%q\n' "$(features_of faer_upstream)"
    printf 'FAER_UPSTREAM_REF=%q\n' "$up_ref"
    printf 'BIN_DIR=%q\n' "$bin_dir"
    printf 'BUILD_FEATURES=%q\n' "$FEATURES"
    printf 'BUILD_ENV=%q\n' "$VENDOR_BUILD_ENV"
    printf 'BUILD_VENDOR=%q\n' "$VENDOR"
    printf 'BUILD_FORK_API=%q\n' "$FORK_API"
    printf 'BUILD_TEAM_API=%q\n' "$TEAM_API"
    printf 'BUILD_SYLVESTER_API=%q\n' "$SYLVESTER_API"
    printf 'BUILD_LOCK_SHA256=%q\n' "$lock_sha"
    printf 'BUILD_TARGET_CPU=%q\n' "$BUILD_TARGET_CPU"
    printf 'BUILD_TARGET_FEATURES=%q\n' "$BUILD_TARGET_FEATURES"
    printf 'BUILD_TARGET_SOURCE=%q\n' "$BUILD_TARGET_SOURCE"
} > "$OUT_FILE"
echo "built ${BINS[*]} for fork $fork_rev and upstream $up_rev (dirty=$fork_dirty/$up_dirty) in $bin_dir" >&2
echo "compiler target: target-cpu=$BUILD_TARGET_CPU target-features=$BUILD_TARGET_FEATURES (from $BUILD_TARGET_SOURCE; 'default' is the compiler's own x86-64 baseline and adds no -C flag)" >&2
