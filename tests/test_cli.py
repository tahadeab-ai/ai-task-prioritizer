"""Smoke tests for the documented command-line entry point."""

import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class TestCLI(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cwd = directory.name
        self.env = os.environ.copy()
        self.env["PYTHONPATH"] = str(Path(__file__).resolve().parents[1])
        self.env["PYTHONIOENCODING"] = "utf-8"

    def run_cli(self, *args, check=True):
        return subprocess.run(
            [sys.executable, "-m", "src.main", *args],
            cwd=self.cwd,
            env=self.env,
            capture_output=True,
            encoding="utf-8",
            check=check,
            timeout=10,
        )

    def test_add_list_and_prioritize(self):
        self.run_cli("add", "--title", "Sample note", "--deadline", "2099-12-31")
        self.run_cli(
            "add", "--title", "Sample worksheet", "--deadline", "2000-01-01",
            "--keywords", " URGENT, عاجل, urgent ",
        )

        self.assertEqual(
            self.run_cli("list").stdout.splitlines(),
            [
                "1. Sample note | deadline=2099-12-31 | keywords=none",
                "2. Sample worksheet | deadline=2000-01-01 | keywords=URGENT,عاجل,urgent",
            ],
        )
        self.assertEqual(
            self.run_cli("prioritize").stdout.splitlines(),
            [
                "1. score=130 | Sample worksheet | deadline=2000-01-01",
                "2. score=5 | Sample note | deadline=2099-12-31",
            ],
        )

    def test_add_rejects_invalid_deadline(self):
        result = self.run_cli("add", "--title", "Bad", "--deadline", "invalid", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("YYYY-MM-DD", result.stderr)
        self.assertEqual(self.run_cli("list").stdout.strip(), "No tasks found.")

    def test_add_requires_deadline(self):
        result = self.run_cli("add", "--title", "Sample note", check=False)

        self.assertEqual(result.returncode, 2)
        self.assertIn("--deadline", result.stderr)
        self.assertEqual(self.run_cli("list").stdout.strip(), "No tasks found.")
