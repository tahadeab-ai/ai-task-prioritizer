# 🎯 AI Task Prioritizer

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)]()

An intelligent, lightweight command-line tool designed to help you organize, manage, and prioritize tasks effectively using an intelligent scoring algorithm based on deadlines and high-impact keywords (supports both English and Arabic).

Built purely with Python's standard library — zero external runtime dependencies required!

---

## 📌 Table of Contents

- [Features](#-features)
- [How It Works](#-how-it-works)
  - [Priority Scoring Algorithm](#priority-scoring-algorithm)
  - [High-Priority Keywords](#high-priority-keywords)
- [Project Structure](#-project-structure)
- [Installation & Requirements](#-installation--requirements)
- [Usage Guide](#-usage-guide)
  - [1. Add a Task](#1-add-a-task)
  - [2. List All Tasks](#2-list-all-tasks)
  - [3. Prioritize Tasks](#3-prioritize-tasks)
- [Running Tests](#-running-tests)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## ✨ Features

- ⚡ **Zero External Dependencies**: Runs out-of-the-box on standard Python 3.8+.
- 🧠 **Intelligent Urgency Scoring**: Prioritizes tasks dynamically based on proximity to deadlines and keyword weights.
- 🌐 **Bilingual Support**: Recognizes urgency keywords in both **English** and **Arabic** (e.g., `urgent`, `عاجل`, `exam`, `مشروع`).
- 💾 **Persistent JSON Storage**: All tasks are automatically saved to disk in `data/tasks.json`.
- 🧪 **Fully Tested**: Covered with unit tests for scoring and persistence logic.

---

## ⚙️ How It Works

### Priority Scoring Algorithm

When you run the `prioritize` command, each task is evaluated and awarded points according to two key dimensions:

#### 1. Deadline Urgency (Proximity to Today)
| Time Remaining | Points | Urgency Level |
|---|:---:|---|
| **Overdue** (`days < 0`) | **+100** | 🚨 Critical Overdue |
| **Due Today** (`days = 0`) | **+80** | 🔥 Immediate Action |
| **Due within 24h** (`days ≤ 1`) | **+60** | ⚠️ High Urgency |
| **Due within 3 days** (`days ≤ 3`) | **+40** | ⏳ Approaching Soon |
| **Due within 7 days** (`days ≤ 7`) | **+20** | 📅 Upcoming |
| **Due > 7 days** | **+5** | 🟢 Low Urgency |

*(Note: Invalid date strings receive a fallback score of `+10` to avoid crashing.)*

#### 2. Keyword Relevance (+15 pts per match)
Each keyword matching high-priority categories adds **+15 points** to the total score.

```text
Final Priority Score = (Deadline Points) + (15 × Matched Urgency Keywords)
```

Tasks are then ranked in descending order (highest score first).

### High-Priority Keywords

The scoring engine natively recognizes:

| Language | Keywords |
|---|---|
| **English** | `urgent`, `exam`, `project`, `deadline`, `meeting`, `assignment` |
| **Arabic** | `عاجل`, `اختبار`, `امتحان`, `مشروع`, `تسليم`, `محاضرة` |

---

## 📂 Project Structure

```text
ai-task-prioritizer/
├── data/
│   └── tasks.json             # Persistent JSON storage for tasks
├── docs/                      # Documentation and screenshots
├── src/
│   ├── __init__.py
│   ├── main.py                # CLI entry point & argument parsing
│   ├── models.py              # Task data model definition
│   ├── prioritizer.py         # Priority scoring algorithm
│   └── storage.py             # JSON file load & save utilities
├── tests/
│   ├── test_prioritizer.py    # Unit tests for scoring logic
│   └── test_storage.py        # Unit tests for persistence
├── requirements.txt           # Project dependencies (pure Python)
└── README.md                  # Project documentation
```

---

## 🚀 Installation & Requirements

1. **Clone the repository**:
   ```bash
   git clone git@github.com:tahadeab-ai/ai-task-prioritizer.git
   cd ai-task-prioritizer
   ```

2. **Verify Python version**:
   Ensure you have Python 3.8 or newer:
   ```bash
   python3 --version
   ```

3. **No extra packages needed**:
   The project runs entirely on Python's built-in standard libraries (`argparse`, `json`, `datetime`, `unittest`).

---

## 📖 Usage Guide

Run commands using `python3 -m src.main` from the project root directory.

### 1. Add a Task

Use `--title`, `--deadline` (formatted as `YYYY-MM-DD`), and optional comma-separated `--keywords`:

```bash
# Adding an urgent exam
python3 -m src.main add --title "AI Final Exam" --deadline "2026-09-20" --keywords "exam,urgent"

# Adding a project in Arabic
python3 -m src.main add --title "تسليم مشروع التخرج" --deadline "2026-09-19" --keywords "مشروع,عاجل"

# Adding routine tasks
python3 -m src.main add --title "Buy groceries" --deadline "2026-09-30" --keywords "personal"
```

### 2. List All Tasks

To view all stored tasks in chronological order of addition:

```bash
python3 -m src.main list
```

*Example Output:*
```text
1. AI Final Exam | deadline=2026-09-20 | keywords=exam,urgent
2. تسليم مشروع التخرج | deadline=2026-09-19 | keywords=مشروع,عاجل
3. Buy groceries | deadline=2026-09-30 | keywords=personal
```

### 3. Prioritize Tasks

To calculate scores and display tasks in order of importance:

```bash
python3 -m src.main prioritize
```

*Example Output:*
```text
1. score=90 | تسليم مشروع التخرج | deadline=2026-09-19
2. score=70 | AI Final Exam | deadline=2026-09-20
3. score=5  | Buy groceries | deadline=2026-09-30
```

---

## 🧪 Running Tests

Execute the automated test suite with Python's built-in `unittest` runner:

```bash
python3 -m unittest discover -s tests
```

The CLI smoke tests run `python -m src.main` with sample tasks in a temporary directory. They check that tasks persist across commands, priority scores include English and Arabic keywords, invalid dates receive the fallback score, and `add` requires `--deadline`.

---

## 🗺️ Roadmap

- [ ] Interactive terminal UI (Rich / Textual)
- [ ] Customizable weights and custom keyword lists via `.config`
- [ ] Integration with calendar APIs (Google Calendar / Outlook)
- [ ] Task status management (`pending`, `in-progress`, `completed`)
- [ ] LLM-based intelligent task analysis and summary

---

## 👤 Author

**Taha**
- GitHub: [@tahadeab-ai](https://github.com/tahadeab-ai)
- Repository: [ai-task-prioritizer](https://github.com/tahadeab-ai/ai-task-prioritizer)
