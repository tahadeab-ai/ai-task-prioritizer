# AI Task Prioritizer

[![MIT license for repository code](https://img.shields.io/badge/Code%20license-MIT-334155?style=flat-square)](LICENSE)
[![Python CI](https://github.com/tahadeab-ai/ai-task-prioritizer/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/tahadeab-ai/ai-task-prioritizer/actions/workflows/ci.yml)

[![Python](https://img.shields.io/badge/Python-306998?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

A local, rule-based Python CLI that ranks tasks by due date and urgency keywords in English and Arabic. It uses the standard library only and does not call an AI model or network service.

## Quick start

Use Python 3.11 or 3.12, the versions covered by CI.

```sh
git clone https://github.com/tahadeab-ai/ai-task-prioritizer.git
cd ai-task-prioritizer
python -m src.main add --title "Review notes" --deadline 2027-01-15 --keywords "exam,urgent"
python -m src.main add --title "تسليم المشروع" --deadline 2027-02-01 --keywords "مشروع,عاجل"
python -m src.main list
python -m src.main prioritize
```

The commands use `data/tasks.json` relative to the current directory. `list` prints tasks in insertion order; `prioritize` prints scores in descending order. Scores change with the current date, so the same task may move up as its due date approaches.

## How scoring works

| Deadline relative to today | Points |
| --- | ---: |
| Overdue | 100 |
| Today | 80 |
| Tomorrow | 60 |
| Within three days | 40 |
| Within seven days | 20 |
| More than seven days away | 5 |
| Invalid date | 10 |

Each distinct matching keyword adds 15 points. Keyword matches are exact after trimming whitespace and lowercasing, not inferred from the title. Examples include `urgent`, `exam`, `عاجل`, and `مشروع`. The CLI requires a deadline argument; enter dates as `YYYY-MM-DD`.

## Project layout

- `src/main.py`: CLI entry point.
- `src/prioritizer.py`: scoring and sorting.
- `src/storage.py`: local JSON persistence.
- `tests/`: unit and CLI regression tests.
- [Development notes](docs/vibe-coding.md).

## Tests

```sh
python -m unittest discover -s tests -p 'test_*.py'
```

The CLI tests use temporary storage to check persistence, ranking, and argument validation. This is a single-user CLI; it has no calendar integration or cross-device sync.

## Contributing and credit

See [CONTRIBUTING.md](CONTRIBUTING.md). Maintained by [@tahadeab-ai](https://github.com/tahadeab-ai); other changes are credited in the [commit history](https://github.com/tahadeab-ai/ai-task-prioritizer/commits/main/).

## License

The original Python source code and tests in this repository are licensed under the [MIT License](LICENSE). Screenshots and third-party material are not covered by this grant and remain subject to their respective terms.
