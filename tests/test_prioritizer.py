"""Tests for prioritization engine."""

import unittest
from datetime import date

from src.models import Task
from src.prioritizer import calculate_score, prioritize_tasks


class TestPrioritizer(unittest.TestCase):
    """Test priority scoring and sorting."""

    def setUp(self):
        """Fixed today for deterministic tests."""
        self.today = date(2026, 6, 11)

    def test_deadline_today_scores_high(self):
        """Task due today with priority keyword should score high."""
        task = Task(
            title="AI project",
            deadline="2026-06-11",
            keywords=["project"],
        )
        score = calculate_score(task, self.today)
        self.assertGreaterEqual(score, 90)

    def test_overdue_scores_highest(self):
        """Overdue task should get maximum deadline score."""
        task = Task(
            title="Late task",
            deadline="2026-06-10",
            keywords=[],
        )
        score = calculate_score(task, self.today)
        self.assertEqual(score, 100)

    def test_prioritize_sorts_by_score(self):
        """Higher score task should appear first."""
        low_task = Task(
            title="Low",
            deadline="2026-06-20",
            keywords=[],
        )
        high_task = Task(
            title="High",
            deadline="2026-06-11",
            keywords=["project"],
        )

        scored = prioritize_tasks([low_task, high_task], self.today)
        self.assertEqual(scored[0][1].title, "High")


if __name__ == "__main__":
    unittest.main()

