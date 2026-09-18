"""Tests for storage module."""

import tempfile
import unittest
from pathlib import Path

from src.models import Task
from src.storage import load_tasks, save_tasks


class TestStorage(unittest.TestCase):
    """Test JSON persistence."""

    def test_save_and_load(self):
        """Saved tasks should be loadable."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "tasks.json"
            tasks = [
                Task(
                    title="Test",
                    deadline="2026-06-12",
                    keywords=["ai"],
                )
            ]

            save_tasks(tasks, path)
            loaded = load_tasks(path)

            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].title, "Test")
            self.assertEqual(loaded[0].deadline, "2026-06-12")

    def test_load_missing_file(self):
        """Missing file should return empty list."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "missing.json"
            self.assertEqual(load_tasks(path), [])


if __name__ == "__main__":
    unittest.main()
