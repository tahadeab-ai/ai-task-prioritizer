"""JSON storage operations."""

import json
from pathlib import Path
from typing import List

from src.models import Task

DEFAULT_DATA_DIR = Path("data")
DEFAULT_TASKS_FILE = DEFAULT_DATA_DIR / "tasks.json"


def load_tasks(path: Path = DEFAULT_TASKS_FILE) -> List[Task]:
    """Load tasks from JSON file.

    Returns an empty list if the file does not exist or is invalid.
    """
    if not path.exists():
        return []

    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)

        if not isinstance(data, list):
            return []

        return [Task.from_dict(item) for item in data if isinstance(item, dict)]
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: List[Task], path: Path = DEFAULT_TASKS_FILE) -> None:
    """Save tasks to JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [task.to_dict() for task in tasks]
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
