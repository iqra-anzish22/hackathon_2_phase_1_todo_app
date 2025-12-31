# Quick Start Guide: Todo In-Memory Python Console App

**Purpose**: Quick guide to set up and run the todo application
**Date**: 2025-12-31
**Feature**: 001-todo-console-app

---

## Prerequisites

- Python 3.13 or higher
- UV (Python package manager)
- Git (for repository management)

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd phase_1
```

### 2. Initialize UV Environment

```bash
# Create UV environment
uv venv

# Activate environment (Windows)
.venv\Scripts\activate

# Activate environment (Linux/macOS)
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install pytest for testing
uv pip install pytest
```

**Note**: No production dependencies required. Application uses Python standard library only.

---

## Project Structure

```
phase_1/
├── src/                    # Source code
│   ├── models/
│   │   └── task.py         # Task dataclass
│   ├── services/
│   │   ├── task_manager.py  # Task management logic
│   │   └── console_ui.py    # Console interface
│   └── main.py             # Entry point
├── tests/                   # Tests
│   ├── unit/
│   └── fixtures/
├── specs/                   # Specifications
│   └── 001-todo-console-app/
│       ├── spec.md
│       ├── plan.md
│       ├── data-model.md
│       └── contracts/
├── .specify/               # Spec-Kit Plus templates
├── CLAUDE.md               # Claude Code instructions
├── README.md                # Project documentation
└── constitution.md          # Project governance
```

---

## Running the Application

### Start the Application

```bash
python src/main.py
```

### Basic Usage

The application displays an interactive menu:

```
=== Todo App ====
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit
====================
Enter choice (1-7):
```

### Example Workflow

1. **Add a task**:
   ```
   Enter choice (1-7): 1
   Enter task title: Buy groceries
   Enter task description (optional, press Enter to skip): Milk, eggs, bread
   Task added successfully: [1] ○ Buy groceries
   ```

2. **View all tasks**:
   ```
   Enter choice (1-7): 2

   === Your Tasks ====
   [1] ○ Buy groceries
       Description: Milk, eggs, bread
   ====================
   Total: 1 tasks
   ```

3. **Mark task complete**:
   ```
   Enter choice (1-7): 5
   Enter task ID to mark complete: 1
   Task marked as complete: [1] ✓ Buy groceries
   ```

4. **Exit application**:
   ```
   Enter choice (1-7): 7
   Goodbye!
   ```

---

## Testing

### Run All Tests

```bash
pytest tests/
```

### Run Specific Test File

```bash
pytest tests/unit/test_task.py
```

### Run with Verbose Output

```bash
pytest tests/ -v
```

### Run with Coverage Report

```bash
pytest tests/ --cov=src --cov-report=html
```

### Example Test Output

```bash
$ pytest tests/unit/test_task.py -v
========================= test session starts =========================
collected 3 items

test_task.py::test_task_creation PASSED                     [ 33%]
test_task.py::test_task_string_representation PASSED          [ 66%]
test_task.py::test_task_optional_fields PASSED               [100%]

========================== 3 passed in 0.02s ==========================
```

---

## Development Workflow

### Adding a New Feature

1. Update `specs/001-todo-console-app/spec.md` with new requirements
2. Update `specs/001-todo-console-app/data-model.md` if data model changes
3. Update `specs/001-todo-console-app/contracts/task-api.md` if API changes
4. Run `/sp.tasks` to generate implementation tasks
5. Implement changes following Spec-Kit Plus workflow
6. Write/update tests
7. Run `pytest` to verify

### Code Style

Follow PEP8 conventions:

```bash
# Install linting tools
uv pip install flake8 black

# Check code style
flake8 src/

# Auto-format code
black src/
```

---

## Troubleshooting

### Issue: Module Not Found

**Symptom**: `ModuleNotFoundError: No module named 'src'`

**Solution**: Run application from repository root:
```bash
python -m src.main
```

### Issue: Python Version Too Old

**Symptom**: Application fails to run due to syntax errors

**Solution**: Install Python 3.13+:
```bash
# Using pyenv (Linux/macOS)
pyenv install 3.13.0
pyenv global 3.13.0

# Or download from python.org
# https://www.python.org/downloads/
```

### Issue: UV Not Found

**Symptom**: `command not found: uv`

**Solution**: Install UV:
```bash
# Windows (PowerShell)
irm https://astral.sh/uv/install.ps1 | iex

# Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Features Overview

| Feature | Description | Priority |
|---------|-------------|-----------|
| Add Task | Create new task with title and optional description | P1 (MVP) |
| View Tasks | Display all tasks with their status | P1 (MVP) |
| Update Task | Modify task title and/or description | P3 |
| Delete Task | Remove task from system | P4 |
| Mark Complete | Set task status to complete | P2 |
| Mark Incomplete | Set task status to incomplete | P2 |

---

## Limitations

**Phase I Constraints**:
- **In-memory only**: All task data is lost when the application exits
- **Single session**: No persistence across program runs
- **No concurrency**: Single-user, single-threaded application
- **No authentication**: No user accounts or permissions
- **Console only**: No GUI, web, or mobile interface

**Future Enhancements** (not in Phase I):
- Persistence (JSON, database)
- Multiple users and authentication
- Web interface
- Task categories and tags
- Due dates and priorities
- Search and filtering

---

## Getting Help

- **Feature Specification**: `specs/001-todo-console-app/spec.md`
- **Implementation Plan**: `specs/001-todo-console-app/plan.md`
- **API Contract**: `specs/001-todo-console-app/contracts/task-api.md`
- **Data Model**: `specs/001-todo-console-app/data-model.md`
- **Project Constitution**: `.specify/memory/constitution.md`
- **Claude Code Instructions**: `CLAUDE.md`

---

## Version Information

- **Feature**: 001-todo-console-app
- **Python Version**: 3.13+
- **Spec Version**: 1.0.0
- **Constitution Version**: 1.0.0
- **Last Updated**: 2025-12-31
