"""Simple rule-based prioritization engine."""

from datetime import date, datetime
from typing import List, Optional, Tuple

from src.models import Task

HIGH_PRIORITY_KEYWORDS = {
    "urgent",
    "exam",
    "project",
    "deadline",
    "meeting",
    "assignment",
    "اختبار",
    "امتحان",
    "مشروع",
    "عاجل",
    "تسليم",
    "محاضرة",
}


def calculate_score(task: Task, today: Optional[date] = None) -> int:
    """Calculate priority score for a task.

    Higher score means higher priority.
    """
    score = 0

    if today is None:
        today = date.today()

    try:
        deadline_date = datetime.strptime(task.deadline, "%Y-%m-%d").date()
        days_left = (deadline_date - today).days

        if days_left < 0:
            score += 100
        elif days_left == 0:
            score += 80
        elif days_left <= 1:
            score += 60
        elif days_left <= 3:
            score += 40
        elif days_left <= 7:
            score += 20
        else:
            score += 5
    except ValueError:
        # Invalid date gets a small score instead of crashing.
        score += 10

    keywords = {keyword.lower().strip() for keyword in task.keywords if keyword}
    matched_keywords = keywords.intersection(HIGH_PRIORITY_KEYWORDS)
    score += len(matched_keywords) * 15

    return score


def prioritize_tasks(
    tasks: List[Task],
    today: Optional[date] = None,
) -> List[Tuple[int, Task]]:
    """Return tasks sorted by priority score descending."""
    scored_tasks = [(calculate_score(task, today), task) for task in tasks]
    scored_tasks.sort(key=lambda item: item[0], reverse=True)
    return scored_tasks

