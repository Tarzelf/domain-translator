import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import importlib.util
from importlib.machinery import SourceFileLoader

_loader = SourceFileLoader("dt", str(ROOT / "bin" / "dt"))
spec = importlib.util.spec_from_loader("dt", _loader)
dt = importlib.util.module_from_spec(spec)
_loader.exec_module(dt)
DT = [sys.executable, str(ROOT / "bin" / "dt")]


class PromptTests(unittest.TestCase):
    def test_skill_frontmatter_is_stripped(self):
        body = dt.load_skill()
        self.assertTrue(body.startswith("# Domain translator"))
        self.assertNotIn("name: domain-translator", body)

    def test_translate_prompt_carries_fields_and_input(self):
        out = dt.build_prompt("translate", "ship it behind a feature flag", "software", "medical robotics")
        self.assertIn("Mode: translate", out)
        self.assertIn("Source field: software", out)
        self.assertIn("Target field: medical robotics", out)
        self.assertIn("ship it behind a feature flag", out)
        self.assertIn("Where it breaks", out)

    def test_missing_target_asks_model_to_infer(self):
        out = dt.build_prompt("fix", "make it better", None, None)
        self.assertIn("Target field: not given, infer it", out)


class CliTests(unittest.TestCase):
    def run_dt(self, args, stdin=""):
        return subprocess.run(DT + args, input=stdin, capture_output=True, text=True)

    def test_reads_stdin(self):
        r = self.run_dt(["fix", "--to", "law"], stdin="my landlord kept my deposit")
        self.assertEqual(r.returncode, 0)
        self.assertIn("my landlord kept my deposit", r.stdout)

    def test_translate_requires_from(self):
        r = self.run_dt(["translate", "--to", "law", "x"])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("--from", r.stderr)

    def test_run_pipes_prompt_to_command(self):
        r = self.run_dt(["fix", "hello there", "--run", "cat"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("Mode: fix", r.stdout)
        self.assertIn("hello there", r.stdout)


if __name__ == "__main__":
    unittest.main()
