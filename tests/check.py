"""Run from any directory. All installation writes stay in a disposable fixture."""

from pathlib import Path
import re
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def assert_license(self, entry):
        notice = (ROOT / "LICENSE").read_bytes()
        self.assertIn(b"Copyright (c) 2026 Open Agent Systems contributors", notice)
        self.assertIn(b"```text\n" + notice + b"```\n", entry.read_bytes())

    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=ROOT / "tests")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "source"
        self.dest = self.root / "destination"
        self.dest.mkdir()
        for folder in ("tools", "skills"):
            shutil.copytree(ROOT / folder, self.source / folder, symlinks=True)
        self.tool = self.source / "tools/skills.py"

    def invoke(self, *args, fail=False):
        result = subprocess.run([sys.executable, "-I", self.tool, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if fail else 0, result.stderr)
        return result.stdout

    def test_install(self):
        args = ["--target", self.dest]
        self.invoke(*args)
        self.assertFalse(list(self.dest.iterdir()))
        for abbreviation in ("--a", "--ap", "--app", "--appl"):
            self.invoke(*args, abbreviation, fail=True)
            self.assertFalse(list(self.dest.iterdir()))
        for skill in (self.source / "skills").iterdir():
            target = self.root / skill.name
            target.mkdir()
            self.invoke("--target", target, "--skill", skill.name, "--apply")
            self.assertEqual(list(target.iterdir()), [target / skill.name])
            installed = target / skill.name / "SKILL.md"
            self.assert_license(installed)
            for link in re.findall(r"\]\(([^)]+)\)", installed.read_text()):
                if not link.startswith("https://"):
                    self.assertEqual((installed.parent / link).resolve(), installed)
            self.assertEqual((target / skill.name / "SKILL.md").read_bytes(),
                             (skill / "SKILL.md").read_bytes())
        self.invoke(*args, "--apply")
        self.assertEqual(self.invoke(*args, "--apply").count("unchanged"), 10)
        for skill in (self.source / "skills").iterdir():
            self.assert_license(self.dest / skill.name / "SKILL.md")

    def test_upgrade(self):
        args = ["--target", self.dest, "--skill", "oas-migrate", "--apply"]
        self.invoke(*args)
        entry = self.dest / "oas-migrate/SKILL.md"
        original = entry.read_bytes()
        source = self.source / "skills/oas-migrate/SKILL.md"
        source.write_bytes(original + b"\nRevised plan.\n")
        self.invoke(*args, fail=True)
        self.assertEqual(entry.read_bytes(), original)
        backup = self.root / "previous"
        entry.parent.rename(backup)
        self.invoke(*args)
        self.assertEqual(entry.read_bytes(), source.read_bytes())
        self.assert_license(entry)
        entry.parent.rename(self.root / "candidate")
        backup.rename(entry.parent)
        self.assertEqual(entry.read_bytes(), original)

    def test_partial_and_occupied(self):
        args = ["--target", self.dest, "--apply"]
        last = self.dest / "oas-retire"
        last.write_text("reserved")
        self.invoke(*args, fail=True)
        self.assertEqual(last.read_text(), "reserved")
        last.rename(self.root / "reserved")
        last.mkdir()
        self.invoke(*args, fail=True)
        self.assertEqual(list(last.iterdir()), [])
        (last / "SKILL.md").write_text("partial")
        (last / "notes").write_text("keep")
        self.invoke(*args, fail=True)
        self.assertEqual(list(self.dest.iterdir()), [last])
        last.rename(self.root / "interrupted")
        self.assertEqual(self.invoke(*args).count("installed"), 10)
        self.assertEqual((self.root / "interrupted/notes").read_text(), "keep")

    def test_custom_last(self):
        skill = self.dest / "oas-retire"
        skill.mkdir()
        custom = skill / "SKILL.md"
        custom.write_text("custom")
        self.invoke("--target", self.dest, "--apply", fail=True)
        self.assertEqual(custom.read_text(), "custom")
        self.assertEqual(list(self.dest.iterdir()), [skill])

    def test_escape(self):
        link = self.root / "redirect"
        link.symlink_to(self.root)
        for path in [link / self.dest.name, self.source, self.source / "tools",
                     self.root, ".", self.dest / ".." / "destination"]:
            self.invoke("--target", path, "--apply", fail=True)
        self.invoke("--target", self.dest, "--skill", "../escape", "--apply", fail=True)
        self.assertFalse(list(self.dest.iterdir()))
        (self.dest / "oas-retire").symlink_to(self.source / "skills/oas-retire")
        self.invoke("--target", self.dest, "--apply", fail=True)
        self.assertEqual(len(list(self.dest.iterdir())), 1)

    def test_source(self):
        entry = self.source / "skills/oas-develop/SKILL.md"
        entry.write_text("invalid")
        self.invoke(fail=True)
        entry.unlink()
        entry.symlink_to(ROOT / "skills/oas-develop/SKILL.md")
        self.invoke("--target", self.dest, "--apply", fail=True)
        self.assertFalse(list(self.dest.iterdir()))


class SearchHandoff(unittest.TestCase):
    def setUp(self):
        folder = ROOT / "examples/session-search"
        self.rows = json.loads((folder / "rounds.json").read_text())
        self.notes = (folder / "handoff.md").read_text()

    def validate(self, rows):
        self.assertEqual(len(rows), 2)
        for n, row in enumerate(rows, 1):
            self.assertEqual((row["task"], row["attempt"], row["candidate"]),
                             ("S-02", n, f"C{n}"))
            self.assertEqual((row["scope"], row["condition"]), ("A", "S-01"))
            self.assertEqual(row["evidence"], f"E{n}")
            self.assertIn(row["evidence"] + " ·", self.notes)
            self.assertEqual(len({row[k] for k in ("owner", "reviewer", "acceptor")}), 3)
            self.assertEqual(row["expected"], 3)
            if n == 1:
                self.assertEqual(row["actual"], 4)
                self.assertEqual(row["verdict"], "return")
                self.assertIsNone(row["approved"])
                self.assertEqual(row["next"], rows[1]["owner"])
            else:
                self.assertEqual(row["actual"], row["expected"])
                self.assertEqual(row["verdict"], "accepted")
                self.assertEqual(row["approved"], [n, row["candidate"]])

    def test_rework(self):
        self.validate(self.rows)
        for key, value in (("approved", [1, "C1"]), ("reviewer", "林舟"),
                           ("scope", "B"), ("evidence", ""), ("actual", 4),
                           ("candidate", "C1"), ("attempt", 1)):
            with self.subTest(key=key), self.assertRaises(AssertionError):
                self.validate([self.rows[0], {**self.rows[1], key: value}])


class Documentation(unittest.TestCase):
    def test_links(self):
        files = [ROOT / "README.md"]
        for folder in ("docs", "skills"):
            files.extend((ROOT / folder).rglob("*.md"))
        for file in files:
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if link.startswith("https://"):
                    self.assertRegex(link, r"^https://github.com/Open-Agent-Systems/oas-(skills|design|standards)$")
                else:
                    target = (file.parent / link).resolve()
                    self.assertIn(ROOT, target.parents)
                    self.assertTrue(target.is_file(), link)


if __name__ == "__main__":
    unittest.main(verbosity=2)
