"""Command line interface for the AI task prioritizer."""

import argparse
import sys
from datetime import datetime
from typing import List

from src.models import Task
from src.prioritizer import prioritize_tasks
from src.storage import load_tasks, save_tasks


def build_parser() -> argparse.ArgumentParser:
    """Create command line parser."""
    parser = argparse.ArgumentParser(
        prog="ai-task-prioritizer",
        description="Manage tasks and prioritize them using simple AI-like rules.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("--title", required=True, help="Task title")
    add_parser.add_argument(
        "--deadline",
        required=True,
        help="Task deadline in YYYY-MM-DD format",
    )
    add_parser.add_argument(
        "--keywords",
        default="",
        help="Comma-separated keywords, e.g. project,exam,عاجل",
    )

    subparsers.add_parser("list", help="List all saved tasks")
    subparsers.add_parser("prioritize", help="Show tasks ordered by priority")

    return parser


def parse_keywords(raw_keywords: str) -> List[str]:
    """Convert comma-separated keywords into list."""
    return [keyword.strip() for keyword in raw_keywords.split(",") if keyword.strip()]


def handle_add(args: argparse.Namespace) -> None:
    """Add task to storage."""
    try:
        datetime.strptime(args.deadline, "%Y-%m-%d")
    except ValueError:
        print(
            f"Error: Invalid deadline '{args.deadline}'. Expected YYYY-MM-DD format.",
            file=sys.stderr,
        )
        sys.exit(1)

    tasks = load_tasks()
    task = Task(
        title=args.title,
        deadline=args.deadline,
        keywords=parse_keywords(args.keywords),
    )
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task: {task.title}")


def handle_list() -> None:
    """Print all tasks."""
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for index, task in enumerate(tasks, start=1):
        keywords = ",".join(task.keywords) if task.keywords else "none"
        print(
            f"{index}. {task.title} | deadline={task.deadline} | keywords={keywords}"
        )


def handle_prioritize() -> None:
    """Print prioritized tasks."""
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    scored_tasks = prioritize_tasks(tasks)

    for rank, (score, task) in enumerate(scored_tasks, start=1):
        print(f"{rank}. score={score} | {task.title} | deadline={task.deadline}")


def main() -> None:
    """Application entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        handle_add(args)
    elif args.command == "list":
        handle_list()
    elif args.command == "prioritize":
        handle_prioritize()


if __name__ == "__main__":
    main()
