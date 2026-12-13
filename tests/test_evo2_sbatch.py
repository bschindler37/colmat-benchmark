"""Offline tests for scripts/evo2/{run.sbatch,perf.sbatch,common.sh}.

Everything runs against a synthetic filesystem root (EVO2_HOST_ROOT), fake Slurm environment
variables, and stub build/recorder/idle-gate scripts inside a temporary directory. No live host
sysfs, Slurm daemon, SSH connection, or network is touched.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EVO2_DIR = ROOT / "scripts" / "evo2"
RUN_SBATCH = EVO2_DIR / "run.sbatch"
PERF_SBATCH = EVO2_DIR / "perf.sbatch"
COMMON_SH = EVO2_DIR / "common.sh"

EVO2_CPUINFO = (
    "processor\t: 0\n"
    "vendor_id\t: AuthenticAMD\n"
    "model name\t: AMD Ryzen AI MAX+ 395 w/ Radeon 8060S\n"
)


def parse_cpu_list(spec: str) -> list[int]:
    cpus: list[int] = []
    for part in spec.split(","):
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return cpus


def make_synthetic_host(
    root: Path,
    *,
    cpuinfo: str | None = EVO2_CPUINFO,
    online: str | None = "0-15",
    smt_active: str | None = "0",
    whole_boost: str | None = "1",
    per_cpu_boost: dict[int, str | None] | None = None,
    max_freq: dict[int, str | None] | None = None,
    governor: dict[int, str | None] | None = None,
    allowed_cpus: str | None = "0-15",
) -> Path:
    """Create a synthetic /proc and /sys tree under `root`."""
    proc = root / "proc"
    (proc / "self").mkdir(parents=True, exist_ok=True)
    if cpuinfo is not None:
        (proc / "cpuinfo").write_text(cpuinfo)
    if allowed_cpus is not None:
        (proc / "self" / "status").write_text(
            f"Name:\tbash\nPid:\t1234\nCpus_allowed_list:\t{allowed_cpus}\n"
        )

    cpu_dir = root / "sys" / "devices" / "system" / "cpu"
    (cpu_dir / "cpufreq").mkdir(parents=True, exist_ok=True)
    if online is not None:
        (cpu_dir / "online").write_text(online + "\n")
        cpus = parse_cpu_list(online)
    else:
        cpus = []

    if smt_active is not None:
        (cpu_dir / "smt").mkdir(parents=True, exist_ok=True)
        (cpu_dir / "smt" / "active").write_text(smt_active + "\n")

    if whole_boost is not None:
        (cpu_dir / "cpufreq" / "boost").write_text(whole_boost + "\n")

    if per_cpu_boost is None:
        per_cpu_boost = {c: "0" for c in cpus}
    if max_freq is None:
        max_freq = {c: "3000000" for c in cpus}
    if governor is None:
        governor = {c: "performance" for c in cpus}

    for c in cpus:
        cf = cpu_dir / f"cpu{c}" / "cpufreq"
        cf.mkdir(parents=True, exist_ok=True)
        if c in per_cpu_boost and per_cpu_boost[c] is not None:
            (cf / "boost").write_text(per_cpu_boost[c] + "\n")
        if c in max_freq and max_freq[c] is not None:
            (cf / "scaling_max_freq").write_text(max_freq[c] + "\n")
        if c in governor and governor[c] is not None:
            (cf / "scaling_governor").write_text(governor[c] + "\n")

    return root


def make_fake_checkout(
    checkout: Path,
    state_dir: Path,
    *,
    aocl_ok: bool = True,
    record_rc: int = 0,
    mutate_during_record: str = "",
) -> Path:
    """Create a minimal per-cell checkout with stub scripts that record their invocations."""
    scripts = checkout / "scripts"
    bench_scripts = checkout / "benchmarks" / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    bench_scripts.mkdir(parents=True, exist_ok=True)
    (checkout / "extern" / "colmat").mkdir(parents=True, exist_ok=True)
    (checkout / "extern" / "upstream-faer").mkdir(parents=True, exist_ok=True)

    # Copy real evo2 scripts into checkout so spool / --chdir lookup works too.
    evo2_dst = scripts / "evo2"
    evo2_dst.mkdir(parents=True, exist_ok=True)
    for src in (COMMON_SH, RUN_SBATCH, PERF_SBATCH):
        shutil.copy2(src, evo2_dst / src.name)

    # Stub idle_cpus.py
    idle_stub = bench_scripts / "idle_cpus.py"
    idle_stub.write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "log = state / 'idle_calls.jsonl'\n"
        "with log.open('a') as f:\n"
        "    f.write(json.dumps({'argv': sys.argv[1:]}) + '\\n')\n"
        "cmd = sys.argv[1]\n"
        "if cmd == 'who':\n"
        "    print(f'idle_cpus: running on cpus {sys.argv[2]}: own tree (0) []; foreign (1) [999/999: stress]', file=sys.stderr)\n"
        "    sys.exit(0)\n"
        "if cmd == 'check':\n"
        "    rc = int(os.environ.get('TEST_IDLE_RC', '0'))\n"
        "    if rc == 1:\n"
        "        print('cpu0 busy=0.500', file=sys.stderr)\n"
        "    sys.exit(rc)\n"
        "sys.exit(2)\n"
    )

    # Stub resolve_aocl_root.sh
    aocl_stub = scripts / "resolve_aocl_root.sh"
    if aocl_ok:
        aocl_stub.write_text("#!/usr/bin/env bash\necho /opt/AMD/aocl/5.0.0/gcc\n")
    else:
        aocl_stub.write_text("#!/usr/bin/env bash\necho 'no AOCL install' >&2\nexit 1\n")
    aocl_stub.chmod(0o755)

    # Stub build_for_faer_rev.sh
    build_stub = scripts / "build_for_faer_rev.sh"
    build_stub.write_text(
        f"#!{sys.executable}\n"
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "info = {\n"
        "    'argv': sys.argv[1:],\n"
        "    'cwd': os.getcwd(),\n"
        "    'CARGO_BUILD_JOBS': os.environ.get('CARGO_BUILD_JOBS'),\n"
        "    'BENCH_VENDOR': os.environ.get('BENCH_VENDOR'),\n"
        "    'BENCH_BUILD_PROFILE': os.environ.get('BENCH_BUILD_PROFILE'),\n"
        "    'FBENCH_FORK_EXTRA_FEATURES': os.environ.get('FBENCH_FORK_EXTRA_FEATURES'),\n"
        "    'FBENCH_OPENBLAS_SYSTEM': os.environ.get('FBENCH_OPENBLAS_SYSTEM'),\n"
        "    'FBENCH_TARGET_CPU': os.environ.get('FBENCH_TARGET_CPU'),\n"
        "    'FBENCH_TARGET_FEATURES': os.environ.get('FBENCH_TARGET_FEATURES'),\n"
        "    'RUSTFLAGS': os.environ.get('RUSTFLAGS'),\n"
        "    'CARGO_ENCODED_RUSTFLAGS': os.environ.get('CARGO_ENCODED_RUSTFLAGS'),\n"
        "    'AOCL_ROOT': os.environ.get('AOCL_ROOT'),\n"
        "    'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT'),\n"
        "    'PINNED_EVIDENCE_DIR': os.environ.get('PINNED_EVIDENCE_DIR'),\n"
        "}\n"
        "(state / 'build.json').write_text(json.dumps(info))\n"
        "mutate = os.environ.get('TEST_MUTATE_DURING_BUILD', '')\n"
        "if mutate:\n"
        "    rel, val = mutate.split('=', 1)\n"
        "    target = pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel\n"
        "    target.write_text(val + '\\n')\n"
        "sys.exit(int(os.environ.get('TEST_BUILD_RC', '0')))\n"
    )
    build_stub.chmod(0o755)

    # Stub record_run.py
    record_stub = scripts / "record_run.py"
    record_stub.write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "info = {\n"
        "    'argv': sys.argv[1:],\n"
        "    'cwd': os.getcwd(),\n"
        "    'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT'),\n"
        "    'PINNED_EVIDENCE_DIR': os.environ.get('PINNED_EVIDENCE_DIR'),\n"
        "    'PINNED_RETRIES': os.environ.get('PINNED_RETRIES'),\n"
        "    'PINNED_WAIT': os.environ.get('PINNED_WAIT'),\n"
        "    'CARGO_BUILD_JOBS': os.environ.get('CARGO_BUILD_JOBS'),\n"
        "    'BENCH_BUILD_PROFILE': os.environ.get('BENCH_BUILD_PROFILE'),\n"
        "    'FBENCH_FORK_EXTRA_FEATURES': os.environ.get('FBENCH_FORK_EXTRA_FEATURES'),\n"
        "    'FBENCH_OPENBLAS_SYSTEM': os.environ.get('FBENCH_OPENBLAS_SYSTEM'),\n"
        "    'FBENCH_TARGET_CPU': os.environ.get('FBENCH_TARGET_CPU'),\n"
        "    'FBENCH_TARGET_FEATURES': os.environ.get('FBENCH_TARGET_FEATURES'),\n"
        "    'RUSTFLAGS': os.environ.get('RUSTFLAGS'),\n"
        "    'CARGO_ENCODED_RUSTFLAGS': os.environ.get('CARGO_ENCODED_RUSTFLAGS'),\n"
        "    'AOCL_ROOT': os.environ.get('AOCL_ROOT'),\n"
        "}\n"
        "(state / 'record.json').write_text(json.dumps(info))\n"
        "mutate = os.environ.get('TEST_MUTATE_DURING_RECORD', '')\n"
        "if mutate:\n"
        "    rel, val = mutate.split('=', 1)\n"
        "    target = pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel\n"
        "    target.write_text(val + '\\n')\n"
        f"sys.exit({record_rc})\n"
    )
    return checkout


def make_fake_bin(bindir: Path, *, nproc_val: str = "16") -> Path:
    """Create stub `nproc` and a trap `taskset` that fails if ever invoked."""
    bindir.mkdir(parents=True, exist_ok=True)
    nproc = bindir / "nproc"
    nproc.write_text(f"#!/usr/bin/env bash\necho {nproc_val}\n")
    nproc.chmod(0o755)

    taskset = bindir / "taskset"
    taskset.write_text(
        "#!/usr/bin/env bash\n"
        "echo 'FATAL: taskset must not be invoked by evo2 Slurm scripts' >&2\n"
        "exit 99\n"
    )
    taskset.chmod(0o755)
    return bindir


class Evo2SbatchOfflineTest(unittest.TestCase):
    def _run_sbatch(
        self,
        script: Path,
        args: list[str],
        *,
        host_kw: dict | None = None,
        env_overrides: dict[str, str | None] | None = None,
        cell_key: str = "small-mkl",
        nproc_val: str = "16",
        aocl_ok: bool = True,
        record_rc: int = 0,
        mutate_during_record: str = "",
        from_spool: bool = False,
    ) -> tuple[subprocess.CompletedProcess, Path, Path]:
        tmp = tempfile.TemporaryDirectory(prefix="evo2-sbatch-test-")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)

        host_root = make_synthetic_host(root / "host", **(host_kw or {}))
        work_root = root / "work"
        state_dir = root / "state"
        state_dir.mkdir()
        checkout = make_fake_checkout(
            work_root / cell_key,
            state_dir,
            aocl_ok=aocl_ok,
            record_rc=record_rc,
            mutate_during_record=mutate_during_record,
        )
        bindir = make_fake_bin(root / "bin", nproc_val=nproc_val)

        # Build a clean environment with no leaked SLURM_*, PINNED_*, BENCHMARK_*, FBENCH_*, EVO2_*
        clean_prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
        env = {k: v for k, v in os.environ.items() if not k.startswith(clean_prefixes)}
        env.update(
            {
                "PATH": f"{bindir}:{os.environ.get('PATH', '/usr/bin:/bin')}",
                "EVO2_HOST_ROOT": str(host_root),
                "EVO2_WORK_ROOT": str(work_root),
                "EVO2_PYTHON": sys.executable,
                "EVO2_DISABLE_SQUEUE": "1",
                "PINNED_IDLE_SECONDS": "0",
                "PINNED_WAIT": "0",
                "TEST_STATE_DIR": str(state_dir),
                "SLURM_JOB_ID": "4242",
                "SLURM_JOB_PARTITION": "perf" if script == PERF_SBATCH else "bench",
            }
        )
        if script == PERF_SBATCH:
            env["SLURM_TIMELIMIT"] = "00:30:00"
        if mutate_during_record:
            env["TEST_MUTATE_DURING_RECORD"] = mutate_during_record

        for key, val in (env_overrides or {}).items():
            if val is None:
                env.pop(key, None)
            else:
                env[key] = val

        target_script = script
        cwd = checkout
        if from_spool:
            spool = root / "var-spool-slurmd" / "job4242"
            spool.mkdir(parents=True)
            target_script = spool / "slurm_script"
            shutil.copy2(script, target_script)

        result = subprocess.run(
            ["bash", str(target_script), *args],
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
        )
        return result, state_dir, checkout

    # ---- Syntax & SBATCH headers ----

    def test_shell_syntax_passes_bash_n(self):
        for path in (COMMON_SH, RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=path.name):
                res = subprocess.run(["bash", "-n", str(path)], text=True, capture_output=True)
                self.assertEqual(res.returncode, 0, res.stderr)

    def test_sbatch_headers_match_partition_policy(self):
        bench_lines = [l.strip() for l in RUN_SBATCH.read_text().splitlines() if l.startswith("#SBATCH")]
        self.assertEqual(
            bench_lines,
            [
                "#SBATCH -p bench",
                "#SBATCH -N 1",
                "#SBATCH -n 1",
                "#SBATCH -c 16",
                "#SBATCH --exclusive",
                "#SBATCH -t 12:00:00",
            ],
        )
        perf_lines = [l.strip() for l in PERF_SBATCH.read_text().splitlines() if l.startswith("#SBATCH")]
        self.assertEqual(
            perf_lines,
            [
                "#SBATCH -p perf",
                "#SBATCH -N 1",
                "#SBATCH -n 1",
                "#SBATCH -c 16",
                "#SBATCH --exclusive",
                "#SBATCH -t 00:30:00",
            ],
        )

    # ---- Outside Slurm -> exit 2 ----

    def test_outside_slurm_exits_2(self):
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name):
                res, state, _ = self._run_sbatch(
                    script, ["small", "mkl"], env_overrides={"SLURM_JOB_ID": None}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("SLURM_JOB_ID is unset", res.stderr)
                self.assertFalse((state / "build.json").exists())
                self.assertFalse((state / "record.json").exists())

    def test_invalid_slurm_job_id_exits_2(self):
        for bad_id in ("../escape", "123;id", "123 456", "a/b"):
            with self.subTest(job_id=bad_id):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl"], env_overrides={"SLURM_JOB_ID": bad_id}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("invalid characters", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_missing_common_sh_exits_2(self):
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name), tempfile.TemporaryDirectory(prefix="evo2-missing-common-") as tmp:
                root = Path(tmp)
                spool = root / "spool"
                empty_cwd = root / "empty"
                spool.mkdir()
                empty_cwd.mkdir()
                target = spool / "slurm_script"
                shutil.copy2(script, target)
                clean = {k: v for k, v in os.environ.items() if not k.startswith(("SLURM_", "EVO2_"))}
                clean["SLURM_JOB_ID"] = "4242"
                res = subprocess.run(
                    ["bash", str(target), "small", "mkl"],
                    cwd=empty_cwd,
                    env=clean,
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("cannot locate scripts/evo2/common.sh", res.stderr)

    # ---- Single-cell enforcement (2-cell / multi-vendor rejection -> exit 2) ----

    def test_multi_cell_and_invalid_args_exit_2(self):
        bad_cases = [
            [],
            ["small"],
            ["small", "large", "mkl"],
            ["small", "mkl", "large"],
            ["small", "mkl", "openblas"],
            ["small,large", "mkl"],
            ["all", "mkl"],
            ["small", "mkl,openblas"],
            ["small", "all"],
            ["medium", "mkl"],
            ["small", "blis"],
            ["small", "mkl", "--", "--vendor", "openblas"],
            ["small", "mkl", "--", "--vendor=aocl"],
            ["small", "mkl", "--", "--checkout", "/tmp/other"],
            ["small", "mkl", "--", "--checkout=/tmp/other"],
            ["small", "mkl", "--", "--upstream", "/tmp/other"],
            ["small", "mkl", "--", "--upstream=/tmp/other"],
            ["small", "mkl", "--", "colmat-kernels-large"],
            ["small", "mkl", "--", "--no-publish", "large"],
        ]
        for args in bad_cases:
            with self.subTest(args=args):
                res, state, _ = self._run_sbatch(RUN_SBATCH, args)
                self.assertEqual(res.returncode, 2, f"args={args} stderr={res.stderr}")
                self.assertFalse((state / "build.json").exists())
                self.assertFalse((state / "record.json").exists())

    # ---- Host CPU check -> exit 2 ----

    def test_wrong_or_missing_cpuinfo_exits_2(self):
        for label, cpuinfo in (
            ("evo-hx470", "model name\t: AMD Ryzen AI 9 HX 470\n"),
            ("epyc-7702p", "model name\t: AMD EPYC 7702P 64-Core Processor\n"),
            ("missing", None),
        ):
            with self.subTest(label=label):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl"], host_kw={"cpuinfo": cpuinfo}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertFalse((state / "build.json").exists())

    # ---- Boost check (matches pinned campaign_toolkit.hostinfo.boost_decision) ----

    def test_boost_decision_cases(self):
        # 1. evo2 amd-pstate-epp: whole-host=1, all per-CPU=0 -> PASS
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": {c: "0" for c in range(16)}},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=per_cpu", res.stdout)

        # 2. whole-host=0, no per-CPU -> PASS
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=whole_host", res.stdout)

        # 3. whole-host=1, no per-CPU -> FAIL (exit 2)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("decided_by=whole_host", res.stderr)

        # 4. whole-host=0, all per-CPU present, cpu7=1 -> FAIL (exit 2; per-CPU decides)
        per_cpu = {c: "0" for c in range(16)}
        per_cpu[7] = "1"
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": per_cpu},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("cpu7=1", res.stderr)

        # 5. whole-host=1, partial per-CPU (cpu15 missing, 0-14 are 0) -> FAIL (falls back to whole-host=1)
        partial = {c: "0" for c in range(15)}
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": partial},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("decided_by=whole_host", res.stderr)

        # 6. whole-host=0, partial per-CPU (cpu15 missing, 0-14 are 0) -> PASS (falls back to whole-host=0)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": partial},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=whole_host", res.stdout)

        # 7. neither whole-host nor per-CPU -> FAIL (exit 2)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": None, "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 2, res.stderr)

    def test_fbench_allow_boost_is_refused(self):
        res, _, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"FBENCH_ALLOW_BOOST": "1"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("FBENCH_ALLOW_BOOST", res.stderr)

    # ---- scaling_max_freq & scaling_governor pre/post checks -> exit 2 ----

    def test_pre_freq_and_governor_failures_exit_2(self):
        bad_freq = {c: "3000000" for c in range(16)}
        bad_freq[12] = "5100000"
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"max_freq": bad_freq}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("scaling_max_freq", res.stderr)
        self.assertIn("cpu12=5100000", res.stderr)
        self.assertFalse((state / "build.json").exists())

        missing_freq = {c: "3000000" for c in range(15)}
        res, _, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"max_freq": missing_freq}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("cpu15=<missing>", res.stderr)

        bad_gov = {c: "performance" for c in range(16)}
        bad_gov[4] = "powersave"
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"governor": bad_gov}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("scaling_governor", res.stderr)
        self.assertIn("cpu4=powersave", res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_post_measurement_drift_in_freq_governor_or_boost_exits_2(self):
        drift_cases = [
            ("freq", "sys/devices/system/cpu/cpu3/cpufreq/scaling_max_freq=5100000", "power check (post)"),
            ("governor", "sys/devices/system/cpu/cpu5/cpufreq/scaling_governor=schedutil", "power check (post)"),
            ("boost", "sys/devices/system/cpu/cpu2/cpufreq/boost=1", "power check (post)"),
        ]
        for label, mutation, expected_msg in drift_cases:
            with self.subTest(drift=label):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    mutate_during_record=mutation,
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn(expected_msg, res.stderr)
                self.assertIn("discard any run directory", res.stderr)
                self.assertTrue((state / "record.json").exists(), "post-check runs after record_run.py")

    def test_pre_record_power_drift_during_build_stops_before_record_run(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={
                "TEST_MUTATE_DURING_BUILD": "sys/devices/system/cpu/cpu3/cpufreq/scaling_max_freq=5100000"
            },
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("power check (pre-record)", res.stderr)
        self.assertTrue((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())

    def test_malformed_cpu_lists_exit_2_never_75(self):
        for label, host_kw in (
            ("online-malformed", {"online": "0-15,foo", "per_cpu_boost": {}, "max_freq": {}, "governor": {}}),
            ("online-reversed-range", {"online": "5-3", "per_cpu_boost": {}, "max_freq": {}, "governor": {}}),
            ("allowed-malformed", {"allowed_cpus": "0-15,foo"}),
            ("allowed-reversed-range", {"allowed_cpus": "7-2"}),
        ):
            with self.subTest(case=label):
                # For online-malformed, write the malformed text directly after creating a valid base host.
                if label.startswith("online-"):
                    tmp = tempfile.TemporaryDirectory(prefix="evo2-bad-online-")
                    self.addCleanup(tmp.cleanup)
                    root = Path(tmp.name)
                    host_root = make_synthetic_host(root / "host")
                    (host_root / "sys/devices/system/cpu/online").write_text(host_kw["online"] + "\n")
                    res, state, _ = self._run_sbatch(
                        RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_HOST_ROOT": str(host_root)}
                    )
                else:
                    res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], host_kw=host_kw)
                self.assertEqual(res.returncode, 2, f"{label}: {res.stderr}")
                self.assertFalse((state / "idle_calls.jsonl").exists())
                self.assertFalse((state / "build.json").exists())

    def test_idle_gate_unexpected_exit_code_exits_2_not_75(self):
        for bad_rc in ("2", "3"):
            with self.subTest(idle_rc=bad_rc):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    env_overrides={"TEST_IDLE_RC": bad_rc, "PINNED_RETRIES": "1"},
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn(f"unexpected status {bad_rc}", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_real_idle_cpus_cli_contract_exit_0_1_3(self):
        """Verify the real benchmarks/scripts/idle_cpus.py exit contract (0=idle, 1=busy, 3=no /proc/stat)."""
        import contextlib
        import io

        sys.path.insert(0, str(ROOT / "benchmarks" / "scripts"))
        import idle_cpus  # noqa: E402

        with tempfile.TemporaryDirectory(prefix="evo2-real-idle-") as tmp:
            root = Path(tmp)
            # Exit 3: missing /proc/stat (non-Linux / unreadable procfs)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc3 = idle_cpus.main(["check", "0-1", "--seconds", "0"], root=root, sleep=lambda _: None)
            self.assertEqual(rc3, 3, err.getvalue())

            # Exit 0: idle synthetic /proc/stat
            (root / "proc").mkdir()
            stat_idle = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 100 0 0 0 0 0 0\ncpu1 0 0 0 100 0 0 0 0 0 0\n"
            stat_idle_after = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 200 0 0 0 0 0 0\ncpu1 0 0 0 200 0 0 0 0 0 0\n"
            (root / "proc" / "stat").write_text(stat_idle)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc0 = idle_cpus.main(
                    ["check", "0-1", "--seconds", "0", "--max-busy", "0.05"],
                    root=root,
                    sleep=lambda _: (root / "proc" / "stat").write_text(stat_idle_after),
                )
            self.assertEqual(rc0, 0, err.getvalue())

            # Exit 1: busy synthetic /proc/stat (50% busy on cpu1)
            stat_busy_after = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 200 0 0 0 0 0 0\ncpu1 50 0 0 150 0 0 0 0 0 0\n"
            (root / "proc" / "stat").write_text(stat_idle)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc1 = idle_cpus.main(
                    ["check", "0-1", "--seconds", "0", "--max-busy", "0.05"],
                    root=root,
                    sleep=lambda _: (root / "proc" / "stat").write_text(stat_busy_after),
                )
            self.assertEqual(rc1, 1, err.getvalue())

    # ---- Idle gate: busy -> exit 75, BENCHMARK_ALLOW_BUSY_HOST=1 -> exit 2 ----

    def test_busy_host_exits_75_and_checks_allocated_cpus(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"allowed_cpus": "0-7,16-23"},
            env_overrides={"TEST_IDLE_RC": "1", "PINNED_RETRIES": "2"},
        )
        self.assertEqual(res.returncode, 75, res.stderr)
        self.assertIn("exit 75", res.stderr)
        self.assertIn("stress", res.stderr)
        self.assertFalse((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())
        calls = [json.loads(l)["argv"] for l in (state / "idle_calls.jsonl").read_text().splitlines()]
        # 2 check attempts + 1 who diagnostic, all against Cpus_allowed_list
        self.assertEqual([c[0] for c in calls], ["check", "check", "who"])
        self.assertTrue(all(c[1] == "0-7,16-23" for c in calls), calls)

    def test_benchmark_allow_busy_host_is_refused_with_exit_2(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={"BENCHMARK_ALLOW_BUSY_HOST": "1"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("BENCHMARK_ALLOW_BUSY_HOST", res.stderr)
        self.assertFalse((state / "build.json").exists())

    # ---- perf partition 30-minute ceiling ----

    def test_perf_walltime_above_30m_or_missing_exits_2(self):
        bad_envs = [
            ("timelimit-31m", {"SLURM_TIMELIMIT": "31"}),
            ("timelimit-30m01s", {"SLURM_TIMELIMIT": "00:30:01"}),
            ("timelimit-1h", {"SLURM_TIMELIMIT": "01:00:00"}),
            ("timelimit-1d", {"SLURM_TIMELIMIT": "1-00:00:00"}),
            ("timelimit-unlimited", {"SLURM_TIMELIMIT": "UNLIMITED"}),
            ("start-end-1801s", {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000", "SLURM_JOB_END_TIME": "2801"}),
            ("start-only-no-timelimit", {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000"}),
            ("no-walltime-at-all", {"SLURM_TIMELIMIT": None}),
            ("wrong-partition-bench", {"SLURM_JOB_PARTITION": "bench"}),
        ]
        for label, ov in bad_envs:
            with self.subTest(case=label):
                res, state, _ = self._run_sbatch(PERF_SBATCH, ["small", "mkl"], env_overrides=ov)
                self.assertEqual(res.returncode, 2, f"{label}: {res.stderr}")
                self.assertFalse((state / "build.json").exists())

        # CLI --time > 30m rejected too
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["--time", "00:45:00", "small", "mkl"]
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # run.sbatch submitted to perf partition also enforces 30m cap
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={"SLURM_JOB_PARTITION": "perf", "SLURM_TIMELIMIT": "01:00:00"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)

    def test_perf_walltime_at_or_below_30m_succeeds(self):
        good_cases = [
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "00:30:00"}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "30"}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "00:30:00", "SLURM_JOB_START_TIME": "1000"}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000", "SLURM_JOB_END_TIME": "2800"}),
            (RUN_SBATCH, ["small", "mkl"], {"SLURM_JOB_PARTITION": "perf", "SLURM_TIMELIMIT": "00:25:00"}),
        ]
        for script, args, ov in good_cases:
            with self.subTest(script=script.name, ov=ov):
                res, state, _ = self._run_sbatch(script, args, env_overrides=ov)
                self.assertEqual(res.returncode, 0, res.stderr)
                rec = json.loads((state / "record.json").read_text())
                self.assertEqual(rec["PINNED_PLACEMENT"], "allocated")
                self.assertEqual(rec["PINNED_RETRIES"], "3")

    def test_perf_enforces_host_power_and_idle_gates(self):
        # Wrong host CPU -> exit 2
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], host_kw={"cpuinfo": "model name\t: AMD EPYC 7702P\n"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Boost on (whole-host=1, no per-CPU) -> exit 2
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], host_kw={"whole_boost": "1", "per_cpu_boost": {}}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Busy host -> exit 75
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], env_overrides={"TEST_IDLE_RC": "1", "PINNED_RETRIES": "1"}
        )
        self.assertEqual(res.returncode, 75, res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_uninferable_profile_exits_2(self):
        for label, host_kw in (
            ("8-cpus", {"online": "0-7", "smt_active": "0", "allowed_cpus": "0-7"}),
            ("16-cpus-smt-on", {"online": "0-15", "smt_active": "1", "allowed_cpus": "0-15"}),
        ):
            with self.subTest(case=label):
                res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], host_kw=host_kw)
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("cannot infer evo2 profile", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_evo2_profile_override_validation(self):
        # Unknown profile name -> exit 2 before build
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "bogus-profile"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("not a declared evo2 profile", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Declared profile that disagrees with host topology (32-CPU SMT-on on 16-CPU SMT-off host) -> exit 2
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "evo2-zen5-16c"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("disagrees with host topology", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Matching declared profile -> succeeds
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "evo2-zen5-16c-smt-off"}
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertTrue((state / "record.json").exists())

    def test_ambient_pinned_placement_declared_is_refused(self):
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name):
                res, state, _ = self._run_sbatch(
                    script, ["small", "mkl"], env_overrides={"PINNED_PLACEMENT": "declared"}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("PINNED_PLACEMENT=declared is refused", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_bench_cli_time_validation(self):
        for bad_time in ("not-a-duration", "UNLIMITED", "0"):
            with self.subTest(bad_time=bad_time):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["--time", bad_time, "small", "mkl"]
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("invalid --time", res.stderr)
                self.assertFalse((state / "build.json").exists())

        res, _, _ = self._run_sbatch(RUN_SBATCH, ["--time", "06:00:00", "small", "mkl"])
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_ambient_build_env_vars_are_cleared_before_build_and_record(self):
        dirty_env = {
            "BENCH_BUILD_PROFILE": "debug",
            "FBENCH_FORK_EXTRA_FEATURES": "x86-v4",
            "FBENCH_OPENBLAS_SYSTEM": "/tmp/fake-openblas.so",
            "FBENCH_TARGET_CPU": "znver5",
            "FBENCH_TARGET_FEATURES": "+avx512f",
            "RUSTFLAGS": "-C target-cpu=native",
            "CARGO_ENCODED_RUSTFLAGS": "-C\x1ftarget-cpu=native",
        }
        res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], env_overrides=dirty_env)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("evo2 build env: cleared ambient variables:", res.stdout)
        build = json.loads((state / "build.json").read_text())
        rec = json.loads((state / "record.json").read_text())
        for key in dirty_env:
            self.assertIsNone(build[key], f"build saw leaked {key}={build[key]!r}")
            self.assertIsNone(rec[key], f"record saw leaked {key}={rec[key]!r}")

    def test_non_cell_named_pwd_fallback_is_refused_without_explicit_checkout(self):
        # A shared checkout whose basename does not end in <cell>-<vendor> must be refused
        # unless EVO2_CHECKOUT is explicitly set.
        empty_home = tempfile.TemporaryDirectory(prefix="evo2-empty-home-")
        self.addCleanup(empty_home.cleanup)
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="shared-repo",
            env_overrides={"EVO2_WORK_ROOT": None, "HOME": empty_home.name},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("per-cell checkout not found", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Explicit EVO2_CHECKOUT allows any valid checkout path.
        res_ok, state_ok, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="shared-repo",
            env_overrides={
                "EVO2_WORK_ROOT": None,
                "HOME": empty_home.name,
                "EVO2_CHECKOUT": str(checkout),
            },
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stderr)
        self.assertTrue((state_ok / "record.json").exists())

    # ---- Happy paths: placement, nproc, evidence dir, per-cell checkout, AOCL, spool ----

    def test_happy_path_small_mkl_from_slurm_spool(self):
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="small-mkl",
            nproc_val="16",
            from_spool=True,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        first_line = res.stdout.splitlines()[0]
        for token in (
            "evo2 job init: common_sh=",
            "scripts/evo2/common.sh",
            "EVO2_SCRIPTS_DIR=",
            "EVO2_HOST_ROOT=",
            "EVO2_IDLE_CPUS_SCRIPT=",
            "EVO2_IDLE_RETRIES=",
            "EVO2_PROFILE=",
            "EVO2_TIME_LIMIT=",
            "EVO2_DISABLE_SQUEUE=1",
            "EVO2_PYTHON=",
            "EVO2_BUILD_TIMEOUT=",
            "EVO2_CHECKOUT=",
            "EVO2_WORK_ROOT=",
            "EVO2_EVIDENCE_ROOT=",
            "EVO2_FORK_CHECKOUT=",
            "EVO2_UPSTREAM_CHECKOUT=",
        ):
            self.assertIn(token, first_line, f"missing {token!r} in init line: {first_line}")
        self.assertIn("evo2 power check (pre): ok", res.stdout)
        self.assertIn("evo2 power check (pre-record): ok", res.stdout)
        self.assertIn("evo2 power check (post): ok", res.stdout)

        build = json.loads((state / "build.json").read_text())
        self.assertEqual(build["CARGO_BUILD_JOBS"], "16")
        self.assertEqual(build["BENCH_VENDOR"], "mkl")
        self.assertEqual(build["PINNED_PLACEMENT"], "allocated")
        self.assertTrue(build["PINNED_EVIDENCE_DIR"].endswith("/4242"))
        self.assertTrue(Path(build["PINNED_EVIDENCE_DIR"]).is_dir())
        self.assertEqual(Path(build["cwd"]).resolve(), checkout.resolve())

        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["PINNED_PLACEMENT"], "allocated")
        self.assertEqual(rec["PINNED_RETRIES"], "8")
        self.assertEqual(rec["argv"][:4], ["evo2-zen5-16c-smt-off", "colmat-kernels", "--vendor", "mkl"])
        self.assertIn("--reps", rec["argv"])
        self.assertIn("--aa", rec["argv"])
        self.assertIn("--prime-ms", rec["argv"])

    def test_happy_path_large_aocl_resolves_aocl_root_and_uses_large_retries(self):
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["large", "aocl"],
            cell_key="large-aocl",
            nproc_val="32",
            host_kw={"online": "0-31", "smt_active": "1", "allowed_cpus": "0-31"},
            env_overrides={"PINNED_WAIT": None},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        build = json.loads((state / "build.json").read_text())
        self.assertEqual(build["CARGO_BUILD_JOBS"], "32")
        self.assertEqual(build["BENCH_VENDOR"], "aocl")
        self.assertEqual(build["AOCL_ROOT"], "/opt/AMD/aocl/5.0.0/gcc")

        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["AOCL_ROOT"], "/opt/AMD/aocl/5.0.0/gcc")
        self.assertEqual(rec["PINNED_RETRIES"], "40")
        self.assertEqual(rec["PINNED_WAIT"], "60")
        self.assertEqual(rec["argv"][:4], ["evo2-zen5-16c", "colmat-kernels-large", "--vendor", "aocl"])
        self.assertEqual(Path(rec["cwd"]).resolve(), checkout.resolve())

    def test_aocl_missing_fails_closed_with_exit_2(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "aocl"], cell_key="small-aocl", aocl_ok=False
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("failed to resolve AOCL_ROOT", res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_perf_passthrough_flags_do_not_duplicate_label(self):
        res, state, _ = self._run_sbatch(
            PERF_SBATCH,
            ["small", "openblas", "--", "--no-publish", "--shapes", "64,32", "--label", "perf-loop"],
            cell_key="small-openblas",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["argv"].count("--label"), 1)
        self.assertIn("perf-loop", rec["argv"])
        self.assertIn("--no-publish", rec["argv"])

    def test_boost_rule_agrees_with_pinned_hostinfo_boost_decision(self):
        """Cross-check our bash boost gate against pinned campaign_toolkit.hostinfo.boost_decision."""
        from campaign_toolkit import hostinfo

        self.assertTrue(
            hasattr(hostinfo, "boost_decision"),
            "pinned campaign_toolkit.hostinfo must expose boost_decision (requirements.txt @0a2ff1b)",
        )

        matrix = [
            ("evo2-epp", "1", {c: "0" for c in range(16)}),
            ("whole-off-no-percpu", "0", {}),
            ("whole-on-no-percpu", "1", {}),
            ("percpu-one-on", "0", {**{c: "0" for c in range(16)}, 3: "1"}),
            ("partial-percpu-whole-on", "1", {c: "0" for c in range(15)}),
            ("partial-percpu-whole-off", "0", {c: "0" for c in range(15)}),
        ]
        for label, whole, per_cpu in matrix:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                host = make_synthetic_host(Path(tmp), whole_boost=whole, per_cpu_boost=per_cpu)
                toolkit_disabled = hostinfo.boost_decision(hostinfo.power_state(str(host)))["disabled"]
                res, _, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    host_kw={"whole_boost": whole, "per_cpu_boost": per_cpu},
                )
                bash_disabled = res.returncode == 0
                self.assertEqual(
                    bash_disabled,
                    bool(toolkit_disabled),
                    f"{label}: bash={bash_disabled} toolkit={toolkit_disabled} stderr={res.stderr}",
                )


if __name__ == "__main__":
    unittest.main()
