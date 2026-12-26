"""Portable, offline acceptance tests for the MIT recovery example."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "recovery.py"


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="dds-recovery-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.script = self.root / "recovery.py"
        shutil.copyfile(SOURCE, self.script)
        self.workspace = self.root / "challenge-workspace"

    def run_demo(self, command, expected=0):
        p = subprocess.run([sys.executable, str(self.script), command],
                           capture_output=True, text=True, encoding="utf-8",
                           timeout=30, cwd=self.root)
        self.assertEqual(p.returncode, expected, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.workspace), *args],
                                       text=True, encoding="utf-8", timeout=20).strip()

    def sha(self):
        return self.git("rev-parse", "HEAD")

    def test_resume_without_state_stops(self):
        self.assertIn("STOP:", self.run_demo("resume", expected=1))
        self.assertFalse(self.workspace.exists())

    def test_start_resume_repeat_preserve_exact_head_and_bytes(self):
        self.assertIn("DEMO-01: DONE", self.run_demo("start"))
        old_head = self.sha()
        project = self.workspace / "project.txt"
        original_bytes = project.read_bytes()
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "3")
        state = json.loads((self.workspace / "checkpoint.json").read_text(encoding="utf-8"))
        self.assertEqual(hashlib.sha256(original_bytes).hexdigest(), state["completed"]["content_sha256"])
        self.assertEqual(original_bytes.count(b"feature: demo complete"), 1)
        self.assertIn("Recovery PASS", self.run_demo("resume"))
        self.assertIn("NO-OP", self.run_demo("repeat"))
        self.assertEqual(self.sha(), old_head)
        self.assertEqual(project.read_bytes(), original_bytes)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_duplicate_start_never_overwrites(self):
        self.run_demo("start")
        before = self.sha()
        project = self.workspace / "project.txt"
        project.write_bytes(b"owner's edit\n")
        self.assertIn("Workspace already exists", self.run_demo("start", expected=1))
        self.assertEqual(project.read_bytes(), b"owner's edit\n")
        self.assertEqual(self.sha(), before)

    def test_tamper_prevents_resume_and_replay(self):
        self.run_demo("start")
        before = self.sha()
        project = self.workspace / "project.txt"
        project.write_bytes(b"unexpected change\n")
        self.assertIn("Evidence does not match", self.run_demo("resume", expected=1))
        self.assertIn("Evidence does not match", self.run_demo("repeat", expected=1))
        self.assertEqual(project.read_bytes(), b"unexpected change\n")
        self.assertEqual(self.sha(), before)

    def test_invalid_checkpoint_contract_stops(self):
        self.run_demo("start")
        before = self.sha()
        path = self.workspace / "checkpoint.json"
        s = json.loads(path.read_text(encoding="utf-8"))
        s["completed"]["status"] = "unknown"
        path.write_text(json.dumps(s), encoding="utf-8")
        self.assertIn("Checkpoint contract changed", self.run_demo("resume", expected=1))
        self.assertEqual(self.sha(), before)

    def test_uncommitted_other_file_stops(self):
        self.run_demo("start")
        before = self.sha()
        extra = self.workspace / "owner.txt"
        extra.write_text("user-created data", encoding="utf-8")
        self.assertIn("Uncommitted changes", self.run_demo("resume", expected=1))
        self.assertEqual(extra.read_text(encoding="utf-8"), "user-created data")
        self.assertEqual(self.sha(), before)


if __name__ == "__main__":
    unittest.main()
