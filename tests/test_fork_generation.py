"""An older-generation fork checkout is refused with its reasons, not half-built (colmat-benchmark#61).

The pre-ParShape / pre-team checkouts are packaged as `t4a-faer` and lack `colmat/threadteam`, which
no `--no-default-features` fallback can repair; `check_fork_generation.sh` must say so before a build,
and must accept a checkout of the current generation.
"""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CHECK = REPO / "scripts" / "check_fork_generation.sh"
BUILD = REPO / "scripts" / "build_for_faer_rev.sh"


def make_fork(root: Path, name: str, par_shape: bool, team: bool) -> Path:
    (root / "faer" / "src" / "utils").mkdir(parents=True)
    (root / "faer" / "Cargo.toml").write_text(f'[package]\nname = "{name}"\nversion = "0.24.9"\n')
    (root / "faer" / "src" / "lib.rs").write_text("pub enum ParShape {}\n" if par_shape else "pub enum Par {}\n")
    (root / "faer" / "src" / "utils" / "team.rs").write_text("pub fn with_team() {}\n" if team else "")
    return root


def check(fork: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(CHECK), str(fork)], capture_output=True, text=True)


class ForkGenerationTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.root = Path(self.dir.name)

    def test_current_generation_is_accepted(self):
        r = check(make_fork(self.root, "colmat", True, True))
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_old_generation_is_refused_with_reasons(self):
        r = check(make_fork(self.root, "t4a-faer", False, False))
        self.assertEqual(r.returncode, 1)
        for reason in ("named 't4a-faer'", "ParShape", "with_team", "#61"):
            self.assertIn(reason, r.stderr)

    def test_each_missing_piece_alone_is_refused(self):
        for i, (name, ps, tm) in enumerate([("t4a-faer", True, True), ("colmat", False, True), ("colmat", True, False)]):
            sub = self.root / str(i)
            sub.mkdir()
            self.assertEqual(check(make_fork(sub, name, ps, tm)).returncode, 1, (name, ps, tm))

    def test_missing_checkout_is_refused(self):
        self.assertEqual(check(self.root / "nowhere").returncode, 1)

    def test_build_script_uses_the_check_and_has_no_fallback(self):
        text = BUILD.read_text()
        self.assertIn("check_fork_generation.sh", text)
        self.assertNotIn("--no-default-features", text)


if __name__ == "__main__":
    unittest.main()
