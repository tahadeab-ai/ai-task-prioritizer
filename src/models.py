"""Data models for the AI task prioritizer."""

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any, Dict, List


@dataclass
class Task:
    """Represents a single task."""

    title: str
    deadline: str
    keywords: List[str] = field(default_factory=list)
    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat(timespec="seconds")
    )

    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Create task from dictionary."""
        return cls(
            title=data.get("title", ""),
            deadline=data.get("deadline", ""),
            keywords=data.get("keywords") or [],
            created_at=data.get(
                "created_at",
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
