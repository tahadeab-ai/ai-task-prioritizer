"""Tests for storage module."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.models import Task
from src.storage import MAX_FILE_SIZE_BYTES, MAX_TASKS, load_tasks, save_tasks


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

    def test_atomic_save_preserves_existing_on_replace_failure(self):
        """Failed os.replace should preserve original file and clean up temp file."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "tasks.json"
            original = [Task(title="Original", deadline="2026-06-12")]
            save_tasks(original, path)

            updated = [Task(title="Updated", deadline="2026-06-13")]
            with patch("src.storage.os.replace", side_effect=OSError("disk full")):
                with self.assertRaises(OSError):
                    save_tasks(updated, path)

            loaded = load_tasks(path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].title, "Original")
            leftover_tmps = list(Path(tmp_dir).glob("*.tmp"))
            self.assertEqual(leftover_tmps, [])

    def test_load_rejects_oversized_file(self):
        """Files exceeding MAX_FILE_SIZE_BYTES should raise ValueError."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "large.json"
            path.write_bytes(b" " * (MAX_FILE_SIZE_BYTES + 1))
            with self.assertRaises(ValueError):
                load_tasks(path)

    def test_load_rejects_too_many_tasks(self):
        """Files with more than MAX_TASKS entries should raise ValueError."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "many.json"
            payload = [{"title": "T", "deadline": "2026-06-12"}] * (MAX_TASKS + 1)
            path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_tasks(path)


if __name__ == "__main__":
    unittest.main()
