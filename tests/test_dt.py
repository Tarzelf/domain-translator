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


class SyncTests(unittest.TestCase):
    def test_prompt_md_in_sync_with_skill(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_prompt.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_check_fails_when_skill_changes(self):
        import shutil, tempfile
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d) / "repo"
            shutil.copytree(ROOT, tmp, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            skill = tmp / "skills" / "domain-translator" / "SKILL.md"
            skill.write_text(skill.read_text() + "\nAn extra line.\n")
            r = subprocess.run([sys.executable, str(tmp / "scripts" / "build_prompt.py"), "--check"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)

    def test_prompt_md_has_no_frontmatter(self):
        self.assertNotIn("name: domain-translator", (ROOT / "prompt.md").read_text())

    def test_skill_frontmatter_is_standard(self):
        text = (ROOT / "skills" / "domain-translator" / "SKILL.md").read_text()
        self.assertTrue(text.startswith("---\nname: domain-translator\ndescription: "))
        keys = [l.split(":")[0] for l in text.split("---")[1].strip().splitlines()]
        self.assertEqual(keys, ["name", "description"])

    def test_agents_md_points_to_skill(self):
        self.assertIn("skills/domain-translator/SKILL.md", (ROOT / "AGENTS.md").read_text())


class PrintTests(unittest.TestCase):
    def test_print_outputs_prompt_md(self):
        r = subprocess.run(DT + ["--print"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, (ROOT / "prompt.md").read_text())


if __name__ == "__main__":
    unittest.main()
