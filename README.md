# Todo In-Memory Console App

A simple in-memory todo console application built with Python 3.13+.

## Features

- Add tasks with title and optional description
- View all tasks with status indicators
- Update task title and description
- Delete tasks
- Mark tasks as complete/incomplete
- Console-based interactive menu system

## Prerequisites

- Python 3.13+
- pip (Python package installer)

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies (if any are needed beyond Python standard library):

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install project in development mode
pip install -e .
```

## Usage

Run the application:

```bash
python src/main.py
```

The application will present an interactive menu:

```
=== Todo In-Memory Console App ===
Track your tasks easily!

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

### Available Operations

1. **Add Task**: Create a new task with title and optional description
2. **View Tasks**: Display all tasks with their status
3. **Update Task**: Modify an existing task's title and/or description
4. **Delete Task**: Remove a task from the list
5. **Mark Complete**: Set a task's status to complete
6. **Mark Incomplete**: Set a task's status to incomplete
7. **Exit**: Quit the application

## Architecture

- `src/models/task.py`: Task dataclass with id, title, description, and status
- `src/services/task_manager.py`: Core business logic for task operations
- `src/services/console_ui.py`: Console interface and user interaction
- `src/main.py`: Application entry point

## Testing

Run the unit tests:

```bash
pytest tests/
```

## Project Structure

```
src/
├── __init__.py
├── main.py                 # Application entry point
├── models/
│   ├── __init__.py
│   └── task.py             # Task data model
└── services/
    ├── __init__.py
    ├── task_manager.py     # Task operations
    └── console_ui.py       # Console interface
tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py        # Task model tests
│   ├── test_task_manager.py # Task manager tests
│   └── test_console_ui.py  # Console UI tests
└── fixtures/
    └── task_fixtures.py    # Test data fixtures
```

## License

MIT License - see LICENSE file for details.