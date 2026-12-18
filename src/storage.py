"""JSON storage operations."""

import json
import os
import tempfile
from pathlib import Path
from typing import List

from src.models import Task

DEFAULT_DATA_DIR = Path("data")
DEFAULT_TASKS_FILE = DEFAULT_DATA_DIR / "tasks.json"
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB
MAX_TASKS = 10_000


def load_tasks(path: Path = DEFAULT_TASKS_FILE) -> List[Task]:
    """Load tasks from JSON file.

    Returns an empty list if the file does not exist or is invalid.
    """
    if not path.exists():
        return []

    if path.stat().st_size > MAX_FILE_SIZE_BYTES:
        raise ValueError(
            f"Task file exceeds maximum size of {MAX_FILE_SIZE_BYTES} bytes."
        )

    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)

        if not isinstance(data, list):
            return []

        if len(data) > MAX_TASKS:
            raise ValueError(f"Task count exceeds maximum of {MAX_TASKS}.")

        return [Task.from_dict(item) for item in data if isinstance(item, dict)]
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: List[Task], path: Path = DEFAULT_TASKS_FILE) -> None:
    """Save tasks to JSON file atomically."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [task.to_dict() for task in tasks]
    serialized = json.dumps(payload, ensure_ascii=False, indent=2)

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            delete=False,
            suffix=".tmp",
        ) as tmp_file:
            tmp_path = Path(tmp_file.name)
            tmp_file.write(serialized)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)
        raise
