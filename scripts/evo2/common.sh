#!/usr/bin/env bash
# Shared fail-closed verification and runner for evo2 Slurm jobs (bench / perf).
# Sourced by scripts/evo2/run.sbatch and scripts/evo2/perf.sbatch.
#
# Design contract:
#   - One cell (small|large, mkl|openblas|aocl) per job; multi-cell requests fail closed (exit 2).
#   - Requires SLURM_JOB_ID; refuses runs outside Slurm (exit 2).
#   - Enforces the 30-minute walltime ceiling for partition `perf` (exit 2).
#   - Verifies host CPU (Ryzen AI MAX+ 395), boost=0 (same rule as pinned campaign_toolkit
#     hostinfo.boost_decision: per-CPU decides when present on every online CPU, else whole-host;
#     under global boost=1, scripts/record_run.py adds an additional per-CPU CPPC feedback check
#     on top, so passing this wrapper check is a strict subset of record_run.py's gate),
#     scaling_max_freq=3000000 and scaling_governor=performance on every online CPU before build,
#     before record_run.py, and after measurement (exit 2 on any mismatch).
#   - Exports PINNED_PLACEMENT=allocated (Slurm cgroup placement, never outer taskset).
#   - Runs an idle gate equivalent to pinned.sh against allocated CPUs (Cpus_allowed_list):
#     exits 75 when busy, refuses BENCHMARK_ALLOW_BUSY_HOST=1 (exit 2).
#   - Builds inside the allocation with CARGO_BUILD_JOBS derived from nproc, isolates one checkout
#     per cell (campaign.lock), and creates a per-job PINNED_EVIDENCE_DIR.
#
# Offline test hooks (all default to the real host / repo paths):
#   EVO2_HOST_ROOT        filesystem root for /proc and /sys (default: "/")
#   EVO2_CHECKOUT         explicit per-cell checkout path
#   EVO2_WORK_ROOT        parent directory of per-cell checkouts (<root>/<cell>-<vendor>)
#   EVO2_EVIDENCE_ROOT    parent directory of per-job PINNED_EVIDENCE_DIR
#   EVO2_IDLE_CPUS_SCRIPT path to idle_cpus.py (default: <checkout>/benchmarks/scripts/idle_cpus.py)
#   EVO2_PYTHON           Python interpreter (default: python3)
#   EVO2_PROFILE          hardware profile override (default: inferred from online CPUs / SMT)
#   EVO2_TIME_LIMIT       walltime override checked against perf's 30-minute ceiling
#   EVO2_DISABLE_SQUEUE   set to 1 in offline tests to avoid invoking squeue

EVO2_PERF_MAX_WALLTIME_SEC=1800
EVO2_EXPECTED_CPU_REGEX='^model name[[:space:]]*:.*Ryzen AI MAX\+ 395'
# 3000000 kHz cap observed on evo2-zen5-16c-smt-off (benchmarks/profiles.yaml:64-78);
# re-verify on live evo2 once Slurm is configured (docs/evo2-slurm.md).
EVO2_EXPECTED_MAX_FREQ="3000000"
EVO2_EXPECTED_GOVERNOR="performance"

evo2_die() {
    echo "ERROR: $*" >&2
    exit 2
}

evo2_trim() {
    local s=$1
    s=${s#"${s%%[![:space:]]*}"}
    s=${s%"${s##*[![:space:]]}"}
    printf '%s' "$s"
}

# Parse Slurm walltime string into positive integer seconds; return 1 on invalid / UNLIMITED.
# Supports: M, M:S, H:M:S, D-H, D-H:M, D-H:M:S.
evo2_parse_slurm_time_sec() {
    local raw upper d h m s total
    raw=$(evo2_trim "${1:-}")
    [[ -n "$raw" ]] || return 1
    upper=${raw^^}
    case "$upper" in
        UNLIMITED|INFINITE|NOT_SET|PARTITION_LIMIT) return 1 ;;
    esac

    if [[ "$raw" =~ ^([0-9]+)$ ]]; then
        m=${BASH_REMATCH[1]}
        total=$(( 10#$m * 60 ))
    elif [[ "$raw" =~ ^([0-9]+):([0-9]{1,2})$ ]]; then
        m=${BASH_REMATCH[1]}
        s=${BASH_REMATCH[2]}
        (( 10#$s < 60 )) || return 1
        total=$(( 10#$m * 60 + 10#$s ))
    elif [[ "$raw" =~ ^([0-9]+):([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        h=${BASH_REMATCH[1]}
        m=${BASH_REMATCH[2]}
        s=${BASH_REMATCH[3]}
        (( 10#$m < 60 && 10#$s < 60 )) || return 1
        total=$(( 10#$h * 3600 + 10#$m * 60 + 10#$s ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        (( 10#$h < 24 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        m=${BASH_REMATCH[3]}
        (( 10#$h < 24 && 10#$m < 60 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 + 10#$m * 60 ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2}):([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        m=${BASH_REMATCH[3]}
        s=${BASH_REMATCH[4]}
        (( 10#$h < 24 && 10#$m < 60 && 10#$s < 60 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 + 10#$m * 60 + 10#$s ))
    else
        return 1
    fi

    (( total > 0 )) || return 1
    printf '%s\n' "$total"
}

# Expand a Linux CPU list ("0-3,8,10-11") into sorted unique integers printed one per line.
# Validates every token in the current shell before piping to sort, so malformed tokens (e.g.
# "0-15,foo" or "5-3") return 1 immediately with no partial output.
evo2_expand_cpu_list() {
    local spec part lo hi i
    local -a parts=()
    local -a nums=()
    spec=$(evo2_trim "${1:-}")
    [[ -n "$spec" ]] || return 1
    IFS=',' read -r -a parts <<< "$spec"
    [[ ${#parts[@]} -gt 0 ]] || return 1
    for part in "${parts[@]}"; do
        part=$(evo2_trim "$part")
        [[ -n "$part" ]] || return 1
        if [[ "$part" =~ ^([0-9]+)-([0-9]+)$ ]]; then
            lo=$(( 10#${BASH_REMATCH[1]} ))
            hi=$(( 10#${BASH_REMATCH[2]} ))
            (( lo <= hi )) || return 1
            for (( i = lo; i <= hi; i++ )); do
                nums+=("$i")
            done
        elif [[ "$part" =~ ^([0-9]+)$ ]]; then
            nums+=("$(( 10#${BASH_REMATCH[1]} ))")
        else
            return 1
        fi
    done
    [[ ${#nums[@]} -gt 0 ]] || return 1
    printf '%d\n' "${nums[@]}" | sort -n -u
}

evo2_parse_args() {
    local mode=$1
    shift
    EVO2_CELL=""
    EVO2_VENDOR=""
    EVO2_SUITE=""
    EVO2_CLI_TIME=""
    EVO2_EXTRA_ARGS=()

    local -a pos=()
    local in_extra=0 prev_flag=0 tok
    while [[ $# -gt 0 ]]; do
        tok=$1
        shift
        if [[ $in_extra -eq 1 ]]; then
            EVO2_EXTRA_ARGS+=("$tok")
            continue
        fi
        case "$tok" in
            --)
                in_extra=1
                ;;
            --time)
                [[ $# -gt 0 && -n "${1:-}" ]] || evo2_die "--time requires a Slurm duration value"
                EVO2_CLI_TIME=$1
                shift
                ;;
            --time=*)
                EVO2_CLI_TIME=${tok#--time=}
                [[ -n "$EVO2_CLI_TIME" ]] || evo2_die "--time requires a non-empty Slurm duration value"
                ;;
            -*)
                evo2_die "unknown option '$tok'; usage: <run|perf>.sbatch [--time SPEC] <small|large> <mkl|openblas|aocl> [-- <record_run flags>]"
                ;;
            *)
                pos+=("$tok")
                ;;
        esac
    done

    if [[ ${#pos[@]} -lt 2 ]]; then
        evo2_die "expected exactly 2 positional arguments: <small|large> <mkl|openblas|aocl> (got ${#pos[@]})"
    fi
    if [[ ${#pos[@]} -gt 2 ]]; then
        evo2_die "one cell per job: refusing ${#pos[@]} positional arguments (${pos[*]}); submit one Slurm job per (cell, vendor)"
    fi

    EVO2_CELL=${pos[0]}
    EVO2_VENDOR=${pos[1]}

    case "$EVO2_CELL" in
        small) EVO2_SUITE="colmat-kernels" ;;
        large) EVO2_SUITE="colmat-kernels-large" ;;
        *) evo2_die "invalid cell '$EVO2_CELL': must be exactly one of 'small' or 'large' (multi-cell specifications are refused)" ;;
    esac

    case "$EVO2_VENDOR" in
        mkl|openblas|aocl) ;;
        *) evo2_die "invalid vendor '$EVO2_VENDOR': must be exactly one of 'mkl', 'openblas', or 'aocl' (multi-vendor specifications are refused)" ;;
    esac

    # Prevent smuggling a second cell, suite, vendor, or checkout override after `--`.
    if [[ ${#EVO2_EXTRA_ARGS[@]} -gt 0 ]]; then
        prev_flag=0
        for tok in "${EVO2_EXTRA_ARGS[@]}"; do
            case "$tok" in
                --vendor|--vendor=*)
                    evo2_die "cannot pass --vendor after '--': vendor is fixed to '$EVO2_VENDOR' (one cell per job)"
                    ;;
                --checkout|--checkout=*|--upstream|--upstream=*)
                    evo2_die "cannot pass $tok after '--': checkout paths are managed per cell by the wrapper (campaign.lock isolation)"
                    ;;
                colmat-kernels|colmat-kernels-large|faer-kernels*)
                    evo2_die "cannot pass suite token '$tok' after '--': suite is fixed to '$EVO2_SUITE' (one cell per job)"
                    ;;
                --no-publish|--allow-sub-frozen|--allow-dirty|--dry-run|--skip-verify)
                    prev_flag=0
                    ;;
                -*)
                    if [[ "$tok" == *=* ]]; then
                        prev_flag=0
                    else
                        prev_flag=1
                    fi
                    ;;
                *)
                    if [[ $prev_flag -eq 0 ]]; then
                        evo2_die "unexpected positional argument '$tok' after '--' (one cell per job)"
                    fi
                    prev_flag=0
                    ;;
            esac
        done
    fi

    if [[ "$mode" == "bench" && -n "$EVO2_CLI_TIME" ]]; then
        evo2_parse_slurm_time_sec "$EVO2_CLI_TIME" >/dev/null || evo2_die "invalid --time value '$EVO2_CLI_TIME'"
    fi
}

evo2_check_perf_walltime() {
    local cli_time=$1
    local checked=0 sec start end duration sq_limit

    if [[ -n "$cli_time" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$cli_time") || evo2_die "perf partition rejects invalid/unlimited --time '$cli_time' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but --time='$cli_time' is ${sec}s"
        checked=1
    fi

    if [[ -n "${EVO2_TIME_LIMIT:-}" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$EVO2_TIME_LIMIT") || evo2_die "perf partition rejects invalid/unlimited EVO2_TIME_LIMIT='$EVO2_TIME_LIMIT' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but EVO2_TIME_LIMIT='$EVO2_TIME_LIMIT' is ${sec}s"
        checked=1
    fi

    if [[ -n "${SLURM_TIMELIMIT:-}" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$SLURM_TIMELIMIT") || evo2_die "perf partition rejects invalid/unlimited SLURM_TIMELIMIT='$SLURM_TIMELIMIT' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but SLURM_TIMELIMIT='$SLURM_TIMELIMIT' is ${sec}s"
        checked=1
    fi

    if [[ $checked -eq 0 && -n "${SLURM_JOB_START_TIME:-}" && -n "${SLURM_JOB_END_TIME:-}" ]]; then
        start=${SLURM_JOB_START_TIME}
        end=${SLURM_JOB_END_TIME}
        [[ "$start" =~ ^[0-9]+$ && "$end" =~ ^[0-9]+$ ]] || evo2_die "perf partition requires integer SLURM_JOB_START_TIME/SLURM_JOB_END_TIME (got '$start' / '$end')"
        duration=$(( 10#$end - 10#$start ))
        (( duration > 0 )) || evo2_die "perf partition got non-positive Slurm job duration (${duration}s)"
        (( duration <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but job allocation is ${duration}s"
        checked=1
    fi

    if [[ $checked -eq 0 && "${EVO2_DISABLE_SQUEUE:-0}" != "1" ]] && command -v squeue >/dev/null 2>&1; then
        sq_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null | head -n 1 || true)
        sq_limit=$(evo2_trim "$sq_limit")
        if [[ -n "$sq_limit" ]]; then
            sec=$(evo2_parse_slurm_time_sec "$sq_limit") || evo2_die "perf partition rejects invalid/unlimited Slurm time limit '$sq_limit' (max 30m / 1800s)"
            (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but Slurm time limit '$sq_limit' is ${sec}s"
            checked=1
        fi
    fi

    if [[ $checked -eq 0 ]]; then
        evo2_die "perf partition cannot verify walltime <= 30m (1800s): none of --time, EVO2_TIME_LIMIT, SLURM_TIMELIMIT, SLURM_JOB_START_TIME/SLURM_JOB_END_TIME, or squeue provided a limit"
    fi
}

evo2_check_slurm_and_partition() {
    local mode=$1
    local cli_time=$2
    local part=${SLURM_JOB_PARTITION:-}

    [[ -n "${SLURM_JOB_ID:-}" ]] || evo2_die "SLURM_JOB_ID is unset: evo2 jobs must run inside a Slurm allocation (never outside Slurm)"
    [[ "$SLURM_JOB_ID" =~ ^[0-9A-Za-z_.-]+$ ]] || evo2_die "SLURM_JOB_ID='$SLURM_JOB_ID' contains invalid characters"

    EVO2_EFFECTIVE_MODE=$mode
    if [[ "$mode" == "perf" ]]; then
        if [[ -n "$part" && "$part" != "perf" ]]; then
            evo2_die "perf.sbatch requires partition 'perf', but SLURM_JOB_PARTITION='$part'"
        fi
        EVO2_EFFECTIVE_MODE="perf"
    else
        if [[ -n "$part" && "$part" != "bench" && "$part" != "perf" ]]; then
            evo2_die "run.sbatch expects partition 'bench' (or 'perf' override), but SLURM_JOB_PARTITION='$part'"
        fi
        if [[ "$part" == "perf" ]]; then
            EVO2_EFFECTIVE_MODE="perf"
        fi
    fi

    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        evo2_check_perf_walltime "$cli_time"
    fi
}

evo2_check_forbidden_overrides() {
    if [[ -n "${BENCHMARK_ALLOW_BUSY_HOST:-}" && "${BENCHMARK_ALLOW_BUSY_HOST}" != "0" ]]; then
        evo2_die "BENCHMARK_ALLOW_BUSY_HOST=${BENCHMARK_ALLOW_BUSY_HOST} is refused on evo2: a busy host must exit 75, never bypass the idle gate"
    fi
    if [[ -n "${FBENCH_ALLOW_BOOST:-}" && "${FBENCH_ALLOW_BOOST}" != "0" ]]; then
        evo2_die "FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST} is refused on evo2: boost must be 0"
    fi
    if [[ -n "${PINNED_PLACEMENT:-}" && "${PINNED_PLACEMENT}" != "allocated" ]]; then
        evo2_die "PINNED_PLACEMENT=${PINNED_PLACEMENT} is refused on evo2 Slurm jobs: placement must be 'allocated' (Slurm cgroup, not taskset)"
    fi
}

evo2_check_host_cpu() {
    local root=${1%/}
    local cpuinfo="$root/proc/cpuinfo"
    [[ -r "$cpuinfo" ]] || evo2_die "cannot read $cpuinfo to verify host CPU"
    if ! grep -Eq "$EVO2_EXPECTED_CPU_REGEX" "$cpuinfo"; then
        local seen
        seen=$(grep -m1 '^model name' "$cpuinfo" 2>/dev/null || echo "<none>")
        evo2_die "this host is not evo2 (expected 'Ryzen AI MAX+ 395' in $cpuinfo; saw: $seen)"
    fi
}

# Verify boost=0, scaling_max_freq=3000000, and scaling_governor=performance on all online CPUs.
# Boost decision mirrors pinned campaign_toolkit.hostinfo.boost_decision:
#   - When every online CPU exposes cpuN/cpufreq/boost, the per-CPU values decide (all must be 0,
#     even when whole-host cpufreq/boost reads 1 under amd-pstate-epp).
#   - Otherwise (any online CPU lacks cpuN/cpufreq/boost), whole-host cpufreq/boost decides (must be 0).
evo2_check_power_state() {
    local root=${1%/}
    local phase=$2
    local cpu_dir="$root/sys/devices/system/cpu"
    local online_file="$cpu_dir/online"
    local online_raw c val p

    [[ -r "$online_file" ]] || evo2_die "power check ($phase): cannot read $online_file"
    online_raw=$(evo2_trim "$(cat "$online_file")")
    local expanded_online
    expanded_online=$(evo2_expand_cpu_list "$online_raw") || evo2_die "power check ($phase): invalid online CPU list '$online_raw'"
    local -a online_cpus=()
    mapfile -t online_cpus <<< "$expanded_online"
    [[ ${#online_cpus[@]} -gt 0 ]] || evo2_die "power check ($phase): empty online CPU list in $online_file"

    # 1. Boost decision (whole-host + per-CPU)
    local whole_boost_file="$cpu_dir/cpufreq/boost"
    local whole_boost=""
    if [[ -r "$whole_boost_file" ]]; then
        whole_boost=$(evo2_trim "$(cat "$whole_boost_file")")
    fi

    local per_cpu_present=0
    local -a per_cpu_bad=()
    local -a per_cpu_missing=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/boost"
        if [[ -r "$p" ]]; then
            per_cpu_present=$(( per_cpu_present + 1 ))
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "0" ]]; then
                per_cpu_bad+=("cpu${c}=${val:-<empty>}")
            fi
        else
            per_cpu_missing+=("cpu${c}")
        fi
    done

    local boost_decided_by=""
    if [[ $per_cpu_present -eq ${#online_cpus[@]} ]]; then
        boost_decided_by="per_cpu"
        if [[ ${#per_cpu_bad[@]} -gt 0 ]]; then
            evo2_die "power check ($phase): per-CPU boost must be 0 on every online CPU (decided_by=per_cpu); non-zero/invalid: ${per_cpu_bad[*]}"
        fi
    else
        boost_decided_by="whole_host"
        if [[ ! -r "$whole_boost_file" ]]; then
            evo2_die "power check ($phase): cannot verify boost=0: per-CPU boost missing on (${per_cpu_missing[*]}) and $whole_boost_file is unreadable"
        fi
        if [[ "$whole_boost" != "0" ]]; then
            evo2_die "power check ($phase): boost must be 0 (decided_by=whole_host, whole-host cpufreq/boost=${whole_boost:-<empty>}; per-CPU missing on: ${per_cpu_missing[*]})"
        fi
    fi

    # 2. scaling_max_freq=3000000 on every online CPU
    local -a bad_freq=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/scaling_max_freq"
        if [[ ! -r "$p" ]]; then
            bad_freq+=("cpu${c}=<missing>")
        else
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "$EVO2_EXPECTED_MAX_FREQ" ]]; then
                bad_freq+=("cpu${c}=${val:-<empty>}")
            fi
        fi
    done
    if [[ ${#bad_freq[@]} -gt 0 ]]; then
        evo2_die "power check ($phase): scaling_max_freq must be $EVO2_EXPECTED_MAX_FREQ on every online CPU; mismatches: ${bad_freq[*]}"
    fi

    # 3. scaling_governor=performance on every online CPU
    local -a bad_gov=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/scaling_governor"
        if [[ ! -r "$p" ]]; then
            bad_gov+=("cpu${c}=<missing>")
        else
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "$EVO2_EXPECTED_GOVERNOR" ]]; then
                bad_gov+=("cpu${c}=${val:-<empty>}")
            fi
        fi
    done
    if [[ ${#bad_gov[@]} -gt 0 ]]; then
        evo2_die "power check ($phase): scaling_governor must be $EVO2_EXPECTED_GOVERNOR on every online CPU; mismatches: ${bad_gov[*]}"
    fi

    echo "evo2 power check ($phase): ok online=$online_raw boost=0 (decided_by=$boost_decided_by whole_host=${whole_boost:-n/a}) scaling_max_freq=$EVO2_EXPECTED_MAX_FREQ scaling_governor=$EVO2_EXPECTED_GOVERNOR"
}

evo2_read_allocated_cpus() {
    local root=${1%/}
    local status_file="$root/proc/self/status"
    local line cpus

    [[ -r "$status_file" ]] || evo2_die "cannot read $status_file to determine allocated CPUs (Cpus_allowed_list)"
    line=$(grep -m1 '^Cpus_allowed_list:' "$status_file" || true)
    [[ -n "$line" ]] || evo2_die "Cpus_allowed_list not found in $status_file"
    cpus=$(evo2_trim "${line#Cpus_allowed_list:}")
    evo2_expand_cpu_list "$cpus" >/dev/null || evo2_die "invalid Cpus_allowed_list '$cpus' in $status_file"
    printf '%s\n' "$cpus"
}

evo2_detect_profile() {
    local root=${1%/}
    local cpu_dir="$root/sys/devices/system/cpu"
    local online_raw smt_active expanded_online inferred=""
    local -a online_cpus=()
    online_raw=$(evo2_trim "$(cat "$cpu_dir/online")")
    expanded_online=$(evo2_expand_cpu_list "$online_raw") || evo2_die "cannot parse online CPUs '$online_raw'"
    mapfile -t online_cpus <<< "$expanded_online"
    smt_active=""
    if [[ -r "$cpu_dir/smt/active" ]]; then
        smt_active=$(evo2_trim "$(cat "$cpu_dir/smt/active")")
    fi
    if [[ ${#online_cpus[@]} -eq 16 && ( -z "$smt_active" || "$smt_active" == "0" ) ]]; then
        inferred="evo2-zen5-16c-smt-off"
    elif [[ ${#online_cpus[@]} -eq 32 && ( -z "$smt_active" || "$smt_active" == "1" ) ]]; then
        inferred="evo2-zen5-16c"
    else
        evo2_die "cannot infer evo2 profile from online=${online_raw} (${#online_cpus[@]} CPUs) smt/active=${smt_active:-n/a}"
    fi

    if [[ -n "${EVO2_PROFILE:-}" ]]; then
        case "$EVO2_PROFILE" in
            evo2-zen5-16c-smt-off|evo2-zen5-16c) ;;
            *)
                evo2_die "EVO2_PROFILE='$EVO2_PROFILE' is not a declared evo2 profile (allowed: evo2-zen5-16c-smt-off, evo2-zen5-16c)"
                ;;
        esac
        if [[ "$EVO2_PROFILE" != "$inferred" ]]; then
            evo2_die "EVO2_PROFILE='$EVO2_PROFILE' disagrees with host topology (inferred '$inferred' from online=${online_raw}, smt/active=${smt_active:-n/a})"
        fi
        printf '%s\n' "$EVO2_PROFILE"
        return 0
    fi
    printf '%s\n' "$inferred"
}

evo2_resolve_checkout() {
    local cell=$1
    local vendor=$2
    local cell_key="${cell}-${vendor}"
    local candidate="" pwd_base resolved=""

    pwd_base=$(basename "$PWD")
    if [[ -n "${EVO2_CHECKOUT:-}" ]]; then
        candidate=$EVO2_CHECKOUT
    elif [[ -n "${EVO2_WORK_ROOT:-}" ]]; then
        candidate="${EVO2_WORK_ROOT%/}/${cell_key}"
    elif [[ -f "$PWD/scripts/record_run.py" && -f "$PWD/scripts/build_for_faer_rev.sh" ]] \
            && [[ "$pwd_base" == "$cell_key" || "$pwd_base" == *"-${cell_key}" || "$pwd_base" == *"_${cell_key}" ]]; then
        candidate="$PWD"
    elif [[ -d "$HOME/work/colmat-evo2/${cell_key}" ]]; then
        candidate="$HOME/work/colmat-evo2/${cell_key}"
    else
        evo2_die "per-cell checkout not found: set EVO2_CHECKOUT or EVO2_WORK_ROOT, or submit with --chdir=<checkout ending in ${cell_key}> (expected e.g. \$HOME/work/colmat-evo2/${cell_key})"
    fi

    [[ -d "$candidate" ]] || evo2_die "per-cell checkout directory does not exist: $candidate"
    [[ -f "$candidate/scripts/record_run.py" ]] || evo2_die "checkout $candidate is missing scripts/record_run.py"
    [[ -f "$candidate/scripts/build_for_faer_rev.sh" ]] || evo2_die "checkout $candidate is missing scripts/build_for_faer_rev.sh"
    resolved=$(cd "$candidate" 2>/dev/null && pwd -P) || evo2_die "cannot resolve physical path of checkout: $candidate"
    printf '%s\n' "$resolved"
}

evo2_idle_gate() {
    local checkout=$1
    local allocated_cpus=$2
    local python_bin=$3
    local idle_script=${EVO2_IDLE_CPUS_SCRIPT:-$checkout/benchmarks/scripts/idle_cpus.py}
    local seconds=${PINNED_IDLE_SECONDS:-3}
    local max_busy=${PINNED_MAX_BUSY:-0.05}
    local retries=${EVO2_IDLE_RETRIES:-${PINNED_RETRIES:-3}}
    local wait_s=${PINNED_WAIT:-30}
    local attempt rc who

    evo2_check_forbidden_overrides
    [[ -r "$idle_script" ]] || evo2_die "idle gate script not found: $idle_script"
    [[ "$retries" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid idle gate retry count: '$retries'"

    for (( attempt = 1; attempt <= retries; attempt++ )); do
        rc=0
        "$python_bin" "$idle_script" check "$allocated_cpus" \
            --seconds "$seconds" --max-busy "$max_busy" \
            --own "$$" --own "$PPID" || rc=$?
        if [[ $rc -eq 0 ]]; then
            echo "evo2 idle gate: cpus=$allocated_cpus idle (attempt $attempt/$retries, window=${seconds}s max_busy=$max_busy)"
            return 0
        fi
        if [[ $rc -ne 1 ]]; then
            evo2_die "idle gate failed with unexpected status $rc on cpus=$allocated_cpus (fail closed)"
        fi
        echo "evo2 idle gate: cpus=$allocated_cpus busy (attempt $attempt/$retries)" >&2
        if (( attempt < retries )); then
            sleep "$wait_s"
        fi
    done

    who=$("$python_bin" "$idle_script" who "$allocated_cpus" --own "$$" --own "$PPID" 2>&1) || who="idle_cpus: who unavailable"
    echo "evo2 idle gate: host busy on allocated cpus $allocated_cpus after $retries attempt(s) (exit 75); $who" >&2
    exit 75
}

evo2_extra_has_flag() {
    local flag=$1
    shift
    local tok
    for tok in "$@"; do
        if [[ "$tok" == "$flag" || "$tok" == "${flag}="* ]]; then
            return 0
        fi
    done
    return 1
}

evo2_run_job() {
    local mode=$1
    shift

    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}

    # Log the sourced common.sh path and every effective override/test hook on line 1 so any
    # non-default setting is always visible in the job log (pass or fail).
    echo "evo2 job init: common_sh=${EVO2_COMMON_SH:-${BASH_SOURCE[0]}} EVO2_SCRIPTS_DIR=${EVO2_SCRIPTS_DIR:-<unset>} EVO2_HOST_ROOT=$host_root EVO2_IDLE_CPUS_SCRIPT=${EVO2_IDLE_CPUS_SCRIPT:-<default>} EVO2_IDLE_RETRIES=${EVO2_IDLE_RETRIES:-<default>} EVO2_PROFILE=${EVO2_PROFILE:-<auto>} EVO2_TIME_LIMIT=${EVO2_TIME_LIMIT:-<unset>} EVO2_DISABLE_SQUEUE=${EVO2_DISABLE_SQUEUE:-0} EVO2_PYTHON=$python_bin EVO2_BUILD_TIMEOUT=${EVO2_BUILD_TIMEOUT:-<default>} EVO2_CHECKOUT=${EVO2_CHECKOUT:-<auto>} EVO2_WORK_ROOT=${EVO2_WORK_ROOT:-<unset>} EVO2_EVIDENCE_ROOT=${EVO2_EVIDENCE_ROOT:-<default>} EVO2_FORK_CHECKOUT=${EVO2_FORK_CHECKOUT:-<default>} EVO2_UPSTREAM_CHECKOUT=${EVO2_UPSTREAM_CHECKOUT:-<default>}"

    # 1. Fail-closed preflight checks before touching build or recorder.
    evo2_parse_args "$mode" "$@"
    evo2_check_slurm_and_partition "$mode" "$EVO2_CLI_TIME"
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile
    profile=$(evo2_detect_profile "$host_root")

    local allocated_cpus
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    # Placement: Slurm cgroup (allocated), never taskset.
    export PINNED_PLACEMENT=allocated

    # Per-cell checkout isolation (campaign.lock is exclusive per checkout).
    local checkout
    checkout=$(evo2_resolve_checkout "$EVO2_CELL" "$EVO2_VENDOR")
    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"

    local fork_checkout=${EVO2_FORK_CHECKOUT:-$checkout/extern/colmat}
    local upstream_checkout=${EVO2_UPSTREAM_CHECKOUT:-$checkout/extern/upstream-faer}
    [[ -d "$fork_checkout" ]] || evo2_die "fork checkout not found: $fork_checkout"
    [[ -d "$upstream_checkout" ]] || evo2_die "upstream checkout not found: $upstream_checkout"

    # Retry defaults follow docs/protocol-v2-baseline.md (small: 8x30s, large: 40x60s).
    # In perf mode (max 30m walltime), keep a short default retry budget so the idle gate cannot
    # outlast the allocation.
    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        export PINNED_RETRIES=${PINNED_RETRIES:-3}
        export PINNED_WAIT=${PINNED_WAIT:-30}
    elif [[ "$EVO2_CELL" == "large" ]]; then
        export PINNED_RETRIES=${PINNED_RETRIES:-40}
        export PINNED_WAIT=${PINNED_WAIT:-60}
    else
        export PINNED_RETRIES=${PINNED_RETRIES:-8}
        export PINNED_WAIT=${PINNED_WAIT:-30}
    fi

    # 2. Idle gate against allocated CPUs (busy -> exit 75 before wasting build time).
    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    # 3. Per-job evidence directory (#192 allocated-chain evidence).
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" || evo2_die "cannot create PINNED_EVIDENCE_DIR=$PINNED_EVIDENCE_DIR"

    # 4. Build parallelism derived from nproc of the allocation (never hardcoded 112).
    local nproc_val
    nproc_val=$(nproc) || evo2_die "nproc failed"
    nproc_val=$(evo2_trim "$nproc_val")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="$nproc_val"

    # Scrub ambient build-affecting variables so the warm-up build and record_run.py's own build
    # resolve identical target/profile/feature settings from benchmarks/profiles.yaml.
    local -a scrubbed_build_env=()
    local bvar
    for bvar in BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
                FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS; do
        if [[ -n "${!bvar+x}" ]]; then
            scrubbed_build_env+=("$bvar")
            unset "$bvar"
        fi
    done
    if [[ ${#scrubbed_build_env[@]} -gt 0 ]]; then
        echo "evo2 build env: cleared ambient variables: ${scrubbed_build_env[*]}"
    fi

    # 5. Vendor environment setup (build_for_faer_rev.sh selects link features from --vendor).
    case "$EVO2_VENDOR" in
        mkl|openblas)
            ;;
        aocl)
            local aocl_resolver="$checkout/scripts/resolve_aocl_root.sh"
            [[ -r "$aocl_resolver" ]] || evo2_die "missing AOCL resolver: $aocl_resolver"
            local resolved_aocl
            resolved_aocl=$(bash "$aocl_resolver") || evo2_die "failed to resolve AOCL_ROOT via $aocl_resolver"
            export AOCL_ROOT="$resolved_aocl"
            ;;
    esac

    local build_timeout
    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        build_timeout=${EVO2_BUILD_TIMEOUT:-900}
    else
        build_timeout=${EVO2_BUILD_TIMEOUT:-3600}
    fi

    echo "job=$SLURM_JOB_ID mode=$EVO2_EFFECTIVE_MODE partition=${SLURM_JOB_PARTITION:-unset} cell=$EVO2_CELL vendor=$EVO2_VENDOR suite=$EVO2_SUITE profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout evidence=$PINNED_EVIDENCE_DIR CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"

    # 6. Build inside allocation before timing.
    mkdir -p "$checkout/target"
    local tb brc=0
    tb=$(date +%s)
    BENCH_VENDOR="$EVO2_VENDOR" \
        timeout "$build_timeout" "$checkout/scripts/build_for_faer_rev.sh" \
        --checkout "$fork_checkout" \
        --upstream "$upstream_checkout" \
        --vendor "$EVO2_VENDOR" \
        --out "$checkout/target/pin-${EVO2_VENDOR}.env" \
        --bin fbench \
        --target-profile "$profile" || brc=$?
    echo "build: rc=$brc wall=$(( $(date +%s) - tb ))s CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"
    [[ $brc -eq 0 ]] || { echo "ERROR: in-job build failed or timed out (rc=$brc)" >&2; exit "$brc"; }

    # Re-verify power state immediately before record_run.py so drift during the build stops
    # before any run directory or CSV is written.
    evo2_check_power_state "$host_root" "pre-record"

    # 7. Run recorder directly inside Slurm allocation (no outer taskset).
    local -a record_args=(
        "$profile"
        "$EVO2_SUITE"
        --vendor "$EVO2_VENDOR"
        --checkout "$fork_checkout"
        --upstream "$upstream_checkout"
    )
    if ! evo2_extra_has_flag "--label" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--label "evo2-${EVO2_CELL}-${EVO2_VENDOR}-j${SLURM_JOB_ID}")
    fi
    if ! evo2_extra_has_flag "--reps" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--reps 5)
    fi
    if ! evo2_extra_has_flag "--aa" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--aa 3)
    fi
    if ! evo2_extra_has_flag "--prime-ms" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--prime-ms 250)
    fi
    if [[ ${#EVO2_EXTRA_ARGS[@]} -gt 0 ]]; then
        record_args+=("${EVO2_EXTRA_ARGS[@]}")
    fi

    local t0 rc=0
    t0=$(date +%s)
    "$python_bin" "$checkout/scripts/record_run.py" "${record_args[@]}" || rc=$?
    echo "record_run: rc=$rc wall=$(( $(date +%s) - t0 ))s"

    # 8. Post-measurement verification of boost, scaling_max_freq, and scaling_governor.
    # If power drifted during record_run.py, any run directory already written under data/results/
    # is tainted and must be discarded manually (never committed or published).
    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after record_run.py (job=$SLURM_JOB_ID); discard any run directory written under $checkout/data/results/ before committing or publishing" >&2
        exit 2
    fi

    exit "$rc"
}
