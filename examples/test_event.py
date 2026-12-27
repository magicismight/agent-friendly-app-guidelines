"""Exercise the calendar example with fresh processes and local snapshots."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent


class EventTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.meeting = json.loads((HERE / "planning.json").read_text())

    def invoke(self, *args, error=None):
        run = subprocess.run(
            [str(HERE / "event"), *args, "--json"], cwd=self.root,
            capture_output=True, text=True, timeout=10,
        )
        if error:
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(json.loads(run.stderr)["error"]["kind"], error)
            self.assertEqual(run.stdout, "")
            return
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_source_survives_handoff(self):
        (self.root / "copies").mkdir()
        for name in ("a", "b"):
            folder = self.root / name
            folder.mkdir()
            (folder / "input.json").write_text(json.dumps(dict(self.meeting, agenda=name)))
            output = f"copies/{name}.json"
            self.invoke("agenda", name + "/input.json", "--rev", "2", "--text", "Plan", "-o", output)
            event = self.invoke("show", output)["event"]
            self.assertEqual(event["source"], {"file": f"../{name}/input.json", "revision": 2})
            self.assertEqual((event["revision"], event["day"], event["agenda"]), (3, "Thursday", "Plan"))

    def test_conflict_and_retry_preserve_both_files(self):
        (self.root / "input.json").write_text(json.dumps(self.meeting))
        output = self.root / "review.json"
        args = ("--text", "Plan", "-o", output.name)
        self.invoke("agenda", "input.json", "--rev", "1", *args, error="stale_revision")
        self.assertFalse(output.exists())
        self.invoke("agenda", "input.json", "--rev", "2", *args)
        saved = output.read_bytes()
        self.invoke("agenda", "input.json", "--rev", "2", *args, error="output_exists")
        self.assertEqual(output.read_bytes(), saved)
        self.assertEqual(self.invoke("show", "input.json")["event"], self.meeting)

    def test_help_needs_no_target(self):
        info = self.invoke("agenda", "missing.json", "--rev", "2", "--text", "Plan", "-o", "out.json", "--help")
        self.assertEqual(info["action"], "agenda")
        self.assertEqual(list(self.root.iterdir()), [])
