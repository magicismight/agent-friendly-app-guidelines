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

    def invoke(self, *args, error=False):
        run = subprocess.run(
            [str(HERE / "event"), *args], cwd=self.root,
            capture_output=True, text=True, timeout=10,
        )
        if error:
            self.assertNotEqual(run.returncode, 0)
            self.assertEqual(run.stdout, "")
            return run.stderr
        self.assertEqual(run.returncode, 0, run.stderr)
        return run.stdout

    def invoke_json(self, *args, error=None):
        receipt = json.loads(self.invoke(*args, "--json", error=bool(error)))
        if error:
            self.assertIs(receipt["ok"], False)
            self.assertEqual(receipt["error"]["kind"], error)
        return receipt

    def test_plain_text_workflow(self):
        self.assertIn("agenda  Set the agenda", self.invoke("--help"))
        detail = self.invoke("agenda", "--help")
        self.assertIn("./event agenda FILE --rev N --text TEXT -o NEW\n", detail)
        self.assertIn("permission to create NEW", detail)
        self.assertEqual(list(self.root.iterdir()), [])

        (self.root / "input.json").write_text(json.dumps(self.meeting))
        args = ("--text", "Pick a launch date", "-o", "review.json")
        receipt = self.invoke("agenda", "input.json", "--rev", "2", *args)
        self.assertTrue(receipt.startswith("Saved review.json (revision 3)"))
        self.assertIn("input.json (revision 2)", receipt)
        self.assertIn("Pick a launch date", receipt)
        self.assertIn("Thursday", receipt)
        self.assertEqual(receipt, "Saved " + self.invoke("show", "review.json"))
        self.assertEqual(self.invoke_json("show", "review.json")["event"]["agenda"], "Pick a launch date")

    def test_plain_text_conflict_explains_recovery(self):
        (self.root / "input.json").write_text(json.dumps(self.meeting))
        error = self.invoke("agenda", "input.json", "--rev", "1", "--text", "Plan", "-o", "copy.json", error=True)
        self.assertIn("stale_revision", error)
        self.assertIn("revision 2", error)
        self.assertIn("No copy created", error)
        self.assertIn("Read the current event", error)
        self.assertFalse((self.root / "copy.json").exists())

    def test_source_survives_handoff(self):
        (self.root / "copies").mkdir()
        for name in ("a", "b"):
            folder = self.root / name
            folder.mkdir()
            (folder / "input.json").write_text(json.dumps(dict(self.meeting, agenda=name)))
            output = f"copies/{name}.json"
            source = f"{name}/input.json"
            receipt = self.invoke_json("agenda", source, "--rev", "2", "--text", "Plan", "-o", output)
            self.assertIs(receipt["ok"], True)
            self.assertEqual((receipt["input"], receipt["path"]), (source, output))
            event = self.invoke_json("show", receipt["path"])["event"]
            self.assertEqual(receipt["event"], event)
            self.assertEqual(event["source"], {"file": f"../{name}/input.json", "revision": 2})
            self.assertEqual((event["revision"], event["day"], event["agenda"]), (3, "Thursday", "Plan"))

    def test_conflict_and_retry_preserve_both_files(self):
        (self.root / "input.json").write_text(json.dumps(self.meeting))
        output = self.root / "review.json"
        args = ("--text", "Plan", "-o", output.name)
        self.invoke_json("agenda", "input.json", "--rev", "1", *args, error="stale_revision")
        self.assertFalse(output.exists())
        self.invoke_json("agenda", "input.json", "--rev", "2", *args)
        saved = output.read_bytes()
        self.invoke_json("agenda", "input.json", "--rev", "2", *args, error="output_exists")
        self.assertEqual(output.read_bytes(), saved)
        self.assertEqual(self.invoke_json("show", "input.json")["event"], self.meeting)

    def test_help_needs_no_target(self):
        info = self.invoke_json("agenda", "missing.json", "--rev", "2", "--text", "Plan", "-o", "out.json", "--help")
        self.assertEqual(info["action"], "agenda")
        self.assertEqual(list(self.root.iterdir()), [])
