"""AOCL link-preflight resolution across 5.x (<ver>/gcc) and 6.x (<ver>/gcc/MT) install layouts.

`benchmarks/link-preflight.yaml` is what `record_run.py` runs before any build or timing, and
`scripts/resolve_aocl_root.sh` is what `scripts/build_for_faer_rev.sh` runs during the build.
Both must accept a 5.2.0-like tree (`<prefix>/5.2.0/gcc/lib_LP64`) and a 6.x-like tree
(`<prefix>/6.0.0/gcc/MT/lib_LP64`, beside `ST`) and agree on the library directory they pick.
"""
import copy
import os
import pathlib
import subprocess
import tempfile
import unittest

from campaign_toolkit import link_preflight

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "benchmarks" / "link-preflight.yaml"
RESOLVE_SCRIPT = ROOT / "scripts" / "resolve_aocl_root.sh"
AOCL_PREFIX = "/opt/AMD/aocl"


def make_aocl_tree(base, rel, libs=("libflame.so", "libblis-mt.so", "libaoclutils.so")):
    lib_dir = base / rel / "lib_LP64"
    lib_dir.mkdir(parents=True, exist_ok=True)
    for name in libs:
        (lib_dir / name).write_text("")
    return (base / rel).resolve()


def relocated_aocl_arm(fake_root):
    """Copy the declared AOCL arm with only `/opt/AMD/aocl` rewritten to `fake_root/opt/AMD/aocl`."""
    config = link_preflight.load_config(CONFIG_PATH)
    arm = copy.deepcopy(config["arms"]["aocl"])
    replacement = str((fake_root / "opt" / "AMD" / "aocl").resolve())
    spec = arm["env"]["AOCL_ROOT"]
    assert spec["default_glob"].startswith(AOCL_PREFIX), spec["default_glob"]
    spec["default_glob"] = replacement + spec["default_glob"][len(AOCL_PREFIX):]
    if arm.get("hints"):
        arm["hints"] = [
            replacement + h[len(AOCL_PREFIX):] if h.startswith(AOCL_PREFIX) else h
            for h in arm["hints"]
        ]
    return arm


def existing_search_dirs(arm, environ):
    """Run `link_preflight.resolve_env` and expand `arm['search']` the same way `probe_arm` does."""
    values, problems, _ = link_preflight.resolve_env(arm, environ)
    dirs = []
    for entry in arm.get("search") or []:
        path, _ = link_preflight.expand(entry, values, environ)
        if path and os.path.isdir(path):
            dirs.append(os.path.realpath(path))
    return values, problems, dirs


def run_resolve_aocl_root(aocl_root):
    environ = {k: v for k, v in os.environ.items() if k != "AOCL_ROOT"}
    environ["AOCL_ROOT"] = str(aocl_root)
    return subprocess.run([str(RESOLVE_SCRIPT)], env=environ, capture_output=True, text=True)


class AoclLinkPreflightTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_declaration_validates_and_keeps_mkl_and_openblas_untouched(self):
        config = link_preflight.load_config(CONFIG_PATH)
        self.assertEqual(set(config["arms"]), {"mkl", "aocl"})
        mkl = config["arms"]["mkl"]
        self.assertEqual(mkl["when"], {"vendor": "mkl"})
        self.assertEqual(mkl["env"]["MKLROOT"]["default_glob"], "/opt/intel/oneapi/mkl/*")
        self.assertEqual(
            mkl["env"]["MKL_THREADING_LIB"]["default_glob"],
            "/opt/intel/oneapi/compiler/*/lib/libiomp5.so",
        )
        self.assertEqual(mkl["libs"], ["mkl_intel_lp64", "mkl_intel_thread", "mkl_core", "iomp5"])

    def test_resolves_5_2_0_layout_without_aocl_root(self):
        tree = make_aocl_tree(self.root, "opt/AMD/aocl/5.2.0/gcc")
        arm = relocated_aocl_arm(self.root)
        values, problems, dirs = existing_search_dirs(arm, {})
        self.assertEqual(problems, [])
        self.assertEqual(values["AOCL_ROOT"], str(tree))
        self.assertEqual(dirs, [str(tree / "lib_LP64")])
        for lib in arm["libs"]:
            self.assertTrue((pathlib.Path(dirs[0]) / link_preflight.soname(lib)).is_file())

        resolved = run_resolve_aocl_root(values["AOCL_ROOT"])
        self.assertEqual(resolved.returncode, 0, resolved.stderr)
        self.assertEqual(str(pathlib.Path(resolved.stdout.strip()) / "lib_LP64"), dirs[0])

    def test_resolves_6_x_mt_layout_without_aocl_root_and_ignores_st(self):
        mt_tree = make_aocl_tree(self.root, "opt/AMD/aocl/6.0.0/gcc/MT")
        make_aocl_tree(self.root, "opt/AMD/aocl/6.0.0/gcc/ST")
        arm = relocated_aocl_arm(self.root)
        values, problems, dirs = existing_search_dirs(arm, {})
        self.assertEqual(problems, [])
        self.assertEqual(dirs, [str(mt_tree / "lib_LP64")])
        for lib in arm["libs"]:
            self.assertTrue((pathlib.Path(dirs[0]) / link_preflight.soname(lib)).is_file())

        resolved = run_resolve_aocl_root(values["AOCL_ROOT"])
        self.assertEqual(resolved.returncode, 0, resolved.stderr)
        self.assertEqual(resolved.stdout.strip(), str(mt_tree))
        self.assertEqual(str(pathlib.Path(resolved.stdout.strip()) / "lib_LP64"), dirs[0])

    def test_newest_version_wins_when_both_5_x_and_6_x_exist(self):
        make_aocl_tree(self.root, "opt/AMD/aocl/5.2.0/gcc")
        mt_tree = make_aocl_tree(self.root, "opt/AMD/aocl/6.0.0/gcc/MT")
        arm = relocated_aocl_arm(self.root)
        _, problems, dirs = existing_search_dirs(arm, {})
        self.assertEqual(problems, [])
        self.assertEqual(dirs, [str(mt_tree / "lib_LP64")])

    def test_explicit_aocl_root_works_for_5_x_and_6_x_tree_or_parent(self):
        tree_5 = make_aocl_tree(self.root, "custom/5.2.0/gcc")
        tree_6_mt = make_aocl_tree(self.root, "custom/6.0.0/gcc/MT")
        tree_6_parent = tree_6_mt.parent
        arm = relocated_aocl_arm(self.root)

        for explicit, expected_tree in (
            (tree_5, tree_5),
            (tree_6_mt, tree_6_mt),
            (tree_6_parent, tree_6_mt),
        ):
            with self.subTest(aocl_root=str(explicit)):
                _, problems, dirs = existing_search_dirs(arm, {"AOCL_ROOT": str(explicit)})
                self.assertEqual(problems, [])
                self.assertEqual(dirs, [str(expected_tree / "lib_LP64")])
                resolved = run_resolve_aocl_root(explicit)
                self.assertEqual(resolved.returncode, 0, resolved.stderr)
                self.assertEqual(resolved.stdout.strip(), str(expected_tree))

    def test_latest_symlink_is_skipped(self):
        tree = make_aocl_tree(self.root, "opt/AMD/aocl/5.2.0/gcc")
        (self.root / "opt/AMD/aocl/latest").symlink_to("5.2.0")
        arm = relocated_aocl_arm(self.root)
        values, problems, dirs = existing_search_dirs(arm, {})
        self.assertEqual(problems, [])
        self.assertEqual(values["AOCL_ROOT"], str(tree))
        self.assertEqual(dirs, [str(tree / "lib_LP64")])

    def test_hints_suggest_export_aocl_root_for_both_layouts(self):
        tree_5 = make_aocl_tree(self.root, "opt/AMD/aocl/5.2.0/gcc")
        arm = relocated_aocl_arm(self.root)
        found_5 = link_preflight.candidates("flame", arm["hints"])
        self.assertEqual(found_5, [str(tree_5 / "lib_LP64/libflame.so")])
        self.assertEqual(
            link_preflight.fix_for("flame", "link", arm, found_5),
            f"export AOCL_ROOT={tree_5}",
        )

        tree_6 = make_aocl_tree(self.root, "opt/AMD/aocl/6.0.0/gcc/MT")
        found_6 = link_preflight.candidates("flame", arm["hints"])
        self.assertEqual(found_6[0], str(tree_6 / "lib_LP64/libflame.so"))
        self.assertEqual(
            link_preflight.fix_for("flame", "link", arm, found_6),
            f"export AOCL_ROOT={tree_6}",
        )


if __name__ == "__main__":
    unittest.main()
