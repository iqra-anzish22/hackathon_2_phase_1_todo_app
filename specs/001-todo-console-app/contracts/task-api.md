# Task Operations API Contract

**Purpose**: Define internal interface contract for task management operations
**Date**: 2025-12-31
**Feature**: 001-todo-console-app

---

## Interface Overview

The Task Manager service provides CRUD operations for task management. This contract defines the expected behavior, inputs, outputs, and error handling for each operation.

---

## Operation: Add Task

**Purpose**: Create a new task with title and optional description

**Function Signature**:
```python
def add_task(title: str, description: Optional[str] = None) -> Task
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `title` | `str` | Yes | Non-empty, max 100 characters |
| `description` | `Optional[str]` | No | Max 500 characters, defaults to `None` |

**Output**:
- **Success**: Returns `Task` object with auto-generated ID and `is_complete=False`
- **Error**: Raises `ValueError` if validation fails

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Empty title | `ValueError` | "Task title cannot be empty" |
| Title exceeds 100 characters | `ValueError` | "Task title cannot exceed 100 characters" |
| Description exceeds 500 characters | `ValueError` | "Task description cannot exceed 500 characters" |

**Side Effects**:
- Task ID auto-increments (highest ID + 1)
- Task added to in-memory task list

---

## Operation: View Tasks

**Purpose**: Retrieve and display all tasks in the system

**Function Signature**:
```python
def get_all_tasks() -> list[Task]
```

**Input Parameters**: None

**Output**:
- **Success**: Returns `list[Task]` (empty list if no tasks)
- **Error**: No errors possible

**Side Effects**: None (read-only operation)

---

## Operation: Get Task by ID

**Purpose**: Retrieve a specific task by its ID

**Function Signature**:
```python
def get_task(task_id: int) -> Task
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `task_id` | `int` | Yes | Positive integer (> 0) |

**Output**:
- **Success**: Returns `Task` object matching the ID
- **Error**: Raises `TaskNotFoundError` if task doesn't exist

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Task ID doesn't exist | `TaskNotFoundError` | "Task with ID {task_id} not found" |

**Side Effects**: None (read-only operation)

---

## Operation: Update Task

**Purpose**: Modify an existing task's title and/or description

**Function Signature**:
```python
def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `task_id` | `int` | Yes | Positive integer (> 0) |
| `title` | `Optional[str]` | No | Non-empty, max 100 characters if provided |
| `description` | `Optional[str]` | No | Max 500 characters if provided |

**Behavior**:
- If `title` is provided (non-`None`), updates task title
- If `description` is provided (non-`None`), updates task description
- If parameter is `None`, retains existing value
- At least one of `title` or `description` must be provided

**Output**:
- **Success**: Returns updated `Task` object
- **Error**: Raises `TaskNotFoundError` or `ValueError`

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Task ID doesn't exist | `TaskNotFoundError` | "Task with ID {task_id} not found" |
| Empty title provided | `ValueError` | "Task title cannot be empty" |
| Title exceeds 100 characters | `ValueError` | "Task title cannot exceed 100 characters" |
| Description exceeds 500 characters | `ValueError` | "Task description cannot exceed 500 characters" |
| Neither title nor description provided | `ValueError` | "At least one field must be provided to update" |

**Side Effects**: Task object in list is updated in-place

---

## Operation: Delete Task

**Purpose**: Remove a task from the system permanently

**Function Signature**:
```python
def delete_task(task_id: int) -> None
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `task_id` | `int` | Yes | Positive integer (> 0) |

**Output**:
- **Success**: Returns `None`
- **Error**: Raises `TaskNotFoundError`

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Task ID doesn't exist | `TaskNotFoundError` | "Task with ID {task_id} not found" |

**Side Effects**:
- Task removed from in-memory task list
- IDs of remaining tasks remain unchanged (no renumbering)

---

## Operation: Mark Task Complete

**Purpose**: Set a task's completion status to `True`

**Function Signature**:
```python
def mark_complete(task_id: int) -> Task
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `task_id` | `int` | Yes | Positive integer (> 0) |

**Output**:
- **Success**: Returns updated `Task` object with `is_complete=True`
- **Error**: Raises `TaskNotFoundError`

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Task ID doesn't exist | `TaskNotFoundError` | "Task with ID {task_id} not found" |

**Side Effects**: Task object in list is updated in-place

---

## Operation: Mark Task Incomplete

**Purpose**: Set a task's completion status to `False`

**Function Signature**:
```python
def mark_incomplete(task_id: int) -> Task
```

**Input Parameters**:
| Parameter | Type | Required? | Constraints |
|-----------|-------|------------|-------------|
| `task_id` | `int` | Yes | Positive integer (> 0) |

**Output**:
- **Success**: Returns updated `Task` object with `is_complete=False`
- **Error**: Raises `TaskNotFoundError`

**Error Conditions**:
| Condition | Exception Type | Message |
|-----------|-----------------|---------|
| Task ID doesn't exist | `TaskNotFoundError` | "Task with ID {task_id} not found" |

**Side Effects**: Task object in list is updated in-place

---

## Exception Definitions

```python
class TaskNotFoundError(Exception):
    """Raised when attempting to access a non-existent task."""
    pass

class ValidationError(Exception):
    """Raised when task data validation fails."""
    pass
```

---

## Performance Guarantees

| Operation | Time Complexity | Notes |
|-----------|------------------|--------|
| `add_task` | O(1) amortized | List append |
| `get_all_tasks` | O(n) | Iterates all tasks |
| `get_task` | O(1) | Direct index access |
| `update_task` | O(1) | Direct index access |
| `delete_task` | O(n) | List reorganization |
| `mark_complete` | O(1) | Direct index access |
| `mark_incomplete` | O(1) | Direct index access |

---

## Idempotency

| Operation | Idempotent? | Notes |
|-----------|--------------|-------|
| `add_task` | No | Creates new task each call |
| `get_all_tasks` | Yes | Read-only, no side effects |
| `get_task` | Yes | Read-only, no side effects |
| `update_task` | No | Modifies task state |
| `delete_task` | No | Removes task permanently |
| `mark_complete` | Yes | Setting to True again has no effect |
| `mark_incomplete` | Yes | Setting to False again has no effect |

---

## Thread Safety

**Phase I**: No thread safety required (single-threaded console application).

**Future Considerations**: For multi-user or concurrent access, implement thread locking or use thread-safe data structures.

---

## Console UI Contract

### Menu System

The console UI must display a numbered menu:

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

### Input Prompts

| Operation | Prompt Format | Example |
|-----------|---------------|----------|
| Add Task | "Enter task title: " then "Enter task description (optional, press Enter to skip): " | "Buy groceries", "Milk, eggs, bread" |
| Update Task | "Enter task ID to update: " then "New title (leave empty to keep): " then "New description (leave empty to keep): " | "1", "Buy groceries", "Milk, eggs, bread" |
| Delete Task | "Enter task ID to delete: " | "1" |
| Mark Complete | "Enter task ID to mark complete: " | "1" |
| Mark Incomplete | "Enter task ID to mark incomplete: " | "1" |

### Output Format

**Single Task Display**:
```
[1] ✓ Buy groceries
    Description: Milk, eggs, bread
```

**All Tasks Display**:
```
=== Your Tasks ====
[1] ✓ Buy groceries
    Description: Milk, eggs, bread
[2] ○ Call dentist
    Description: Schedule appointment
====================
Total: 2 tasks
```

**Legend**:
- `✓` = Complete task
- `○` = Incomplete task

### Error Messages

| Scenario | Message |
|----------|---------|
| Empty task title | "Error: Task title cannot be empty. Please try again." |
| Task not found | "Error: Task with ID {id} not found. Please try again." |
| Invalid ID format | "Error: Task ID must be a number. Please try again." |
| Invalid menu choice | "Error: Invalid choice. Please enter a number from 1 to 7." |

---

## Success/Error Response Codes

For console UI, return semantic values (not HTTP status codes):

| Operation | Success | Error |
|-----------|----------|-------|
| Add Task | `Task` object | `ValueError` |
| View Tasks | `list[Task]` | N/A (no error) |
| Get Task | `Task` object | `TaskNotFoundError` |
| Update Task | `Task` object | `TaskNotFoundError`, `ValueError` |
| Delete Task | `None` | `TaskNotFoundError` |
| Mark Complete | `Task` object | `TaskNotFoundError` |
| Mark Incomplete | `Task` object | `TaskNotFoundError` |

---

## Contract Version

**Version**: 1.0.0
**Last Updated**: 2025-12-31
**Status**: Draft
