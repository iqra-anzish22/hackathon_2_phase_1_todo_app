# Research Findings: Todo In-Memory Python Console App

**Purpose**: Research best practices and patterns for Python console applications with in-memory storage
**Date**: 2025-12-31
**Feature**: 001-todo-console-app

---

## 1. Console Input/Output Patterns

**Decision**: Use `input()` for user input and `print()` for output with formatted strings

**Rationale**:
- Python standard library provides simple, cross-platform console I/O
- No external dependencies required for basic I/O operations
- `input()` automatically handles prompt display and string reading
- `print()` with formatted strings (f-strings) provides readable output

**Alternatives Considered**:
- `argparse` for command-line arguments: Not needed for interactive menu-based application
- `curses`/`textwrap`: Overkill for simple console interface
- Third-party libraries like `rich` or `questionary`: Would violate Phase I constraint of no external dependencies

**Best Practices**:
- Use f-strings for formatted output (Python 3.6+)
- Validate user input before processing (empty strings, invalid IDs, etc.)
- Provide clear prompts and error messages
- Use `sys.exit()` for graceful program termination

---

## 2. pytest Best Practices for Console Applications

**Decision**: Use pytest with monkeypatch fixture for testing I/O operations

**Rationale**:
- pytest is de facto standard for Python testing
- Built-in fixtures for mocking `input()` and `print()` calls
- Simple test discovery and assertion syntax
- Good integration with CI/CD pipelines

**Alternatives Considered**:
- `unittest`: More verbose and less Pythonic than pytest
- `doctest`: Limited for complex console interaction testing
- `unittest.mock`: More verbose than pytest's `monkeypatch`

**Best Practices**:
- Use `monkeypatch.setattr` to mock `builtins.input` for testing user input
- Use `capsys` or `capfd` fixtures to capture `print()` output
- Parametrize tests with `@pytest.mark.parametrize` for similar test cases
- Keep tests independent (no shared state between tests)
- Use fixtures (`@pytest.fixture`) for reusable test data

**Example Pattern**:
```python
def test_add_task(monkeypatch, capsys):
    # Mock user input
    monkeypatch.setattr('builtins.input', lambda _: "Test Task\nDescription\n")
    # Call function
    result = add_task()
    # Capture output
    captured = capsys.readouterr()
    assert "Task added" in captured.out
```

---

## 3. PEP8 Compliance and Code Organization

**Decision**: Follow PEP8 strictly with `flake8` or `pylint` for linting

**Rationale**:
- PEP8 is Python's official style guide
- Consistent code style improves readability and maintainability
- Required by constitution
- Many IDEs and editors have built-in PEP8 support

**Best Practices**:
- Maximum line length: 79 characters (PEP8) or 88 characters (Black default)
- Use 4 spaces for indentation (no tabs)
- Use snake_case for function and variable names
- Use PascalCase for class names
- Use UPPER_CASE for constants
- Docstrings for all functions and classes (Google or NumPy style)
- Import order: standard library, third-party, local modules

**Code Organization**:
- `models/`: Data structures (Task class)
- `services/`: Business logic and UI (TaskManager, ConsoleUI)
- `main.py`: Application entry point only
- `tests/`: Mirrors `src/` structure for test location

---

## 4. Task Class Design Patterns

**Decision**: Use dataclass or simple class with `__init__`, `__str__`, and `__repr__` methods

**Rationale**:
- Python's `dataclass` (3.7+) provides automatic `__init__`, `__repr__`, and equality
- Simpler than manually writing boilerplate
- Type hints improve code clarity
- Easy to serialize/deserialize if persistence is added later

**Alternatives Considered**:
- NamedTuple: Immutable (tasks need to be updatable)
- Regular class with manual `__init__`: More boilerplate, but more control
- Dictionary: No type safety, no encapsulation

**Best Practices**:
- Use `@dataclass` decorator for automatic method generation
- Add type hints for all fields
- Implement `__str__` for user-friendly display
- Implement `__repr__` for debugging
- Use `frozen=False` to allow mutation (tasks need to be updatable)

**Example Pattern**:
```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False

    def __str__(self) -> str:
        status = "✓" if self.is_complete else "○"
        return f"[{self.id}] {status} {self.title}"
```

---

## 5. Error Handling Patterns for Console Applications

**Decision**: Use try/except for validation errors and custom exception classes

**Rationale**:
- Clear separation between user input errors and system errors
- Custom exceptions improve code readability
- Graceful error messages guide users to correct their input
- Prevents application crashes from invalid operations

**Best Practices**:
- Create custom exception classes for domain-specific errors
- Validate inputs early (fail fast)
- Provide helpful error messages to users
- Log errors to console with context
- Use specific exception types (ValueError, KeyError) where appropriate
- Catch specific exceptions, not bare `except:`

**Example Pattern**:
```python
class TaskNotFoundError(Exception):
    """Raised when attempting to access a non-existent task."""

def delete_task(task_id: int) -> None:
    try:
        task = find_task(task_id)
        # ... deletion logic
    except IndexError:
        raise TaskNotFoundError(f"Task with ID {task_id} not found")
```

---

## 6. In-Memory Storage Patterns

**Decision**: Use Python list with simple index operations for task storage

**Rationale**:
- List provides O(1) access by index (perfect for ID-based lookups)
- Simple API: append, pop, indexing
- No external dependencies
- Matches the requirement of "in-memory list architecture"

**Best Practices**:
- Store tasks as objects (not dictionaries) for type safety
- Use ID-1 as list index (ID 1 → index 0) for O(1) lookup
- Validate list bounds before accessing by index
- Consider using a generator or list comprehension for filtering

**Alternative Considered**:
- Dictionary (ID as key): Slightly more flexible, but list meets all requirements
- Set: No ordering, no duplicate elements (not suitable for tasks)

---

## Summary of Research Decisions

All research topics resolved. No NEEDS_CLARIFICATION items remain. Implementation can proceed with:

1. **Console I/O**: `input()` and `print()` with f-strings
2. **Testing**: pytest with `monkeypatch` and `capsys` fixtures
3. **Code Style**: PEP8 compliance with dataclasses
4. **Task Model**: `@dataclass` with type hints and `__str__` method
5. **Error Handling**: Custom exceptions with try/except blocks
6. **Storage**: Python list with ID-based indexing

**No external dependencies** required beyond pytest (for testing).

---

## Technology Stack Confirmation

| Component | Technology | Rationale |
|-----------|------------|-----------|
| Language | Python 3.13+ | Constitution requirement, latest stable features |
| Runtime | UV environment | Constitution requirement |
| Storage | In-memory list | User decision, constitution requirement |
| Testing | pytest | Best practice, fixtures for console I/O mocking |
| Code Style | PEP8 + dataclasses | Constitution requirement, Pythonic patterns |
| Console I/O | `input()` + `print()` | Standard library, no dependencies |

**Constitution Compliance**: ✅ All requirements satisfied
**Dependencies**: pytest (testing only, not in production)
