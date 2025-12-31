# Data Model: Todo In-Memory Python Console App

**Purpose**: Define data structures and entity relationships for task management
**Date**: 2025-12-31
**Feature**: 001-todo-console-app

---

## Entity: Task

**Description**: Represents a single todo item with an ID, title, optional description, and completion status.

### Attributes

| Attribute | Type | Required? | Description | Validation |
|------------|-------|------------|-------------|--------------|
| `id` | `int` | Yes | Unique identifier (auto-incrementing) | Auto-generated, starts at 1 |
| `title` | `str` | Yes | Task title | Must not be empty, max 100 characters |
| `description` | `Optional[str]` | No | Optional detailed description | Max 500 characters |
| `is_complete` | `bool` | No | Task completion status | Default: `False` |

### State Transitions

| Current State | Trigger | Next State | Validation |
|---------------|----------|-------------|--------------|
| `is_complete = False` | User marks as complete | `is_complete = True` | Task must exist |
| `is_complete = True` | User marks as incomplete | `is_complete = False` | Task must exist |

### Constraints

1. **ID Uniqueness**: Each task must have a unique ID. Auto-increment from 1 ensures this.
2. **Title Non-Empty**: Task title cannot be empty string (FR-010).
3. **Title Length**: Task title maximum 100 characters (assumption for reasonable UI display).
4. **Description Length**: Task description maximum 500 characters (assumption for reasonable UI display).
5. **Status Persistence**: Status value must be boolean (True/False).

### Relationships

**No relationships** in Phase I (single-user, single-session application).

---

## Storage Model

### In-Memory Task List

**Description**: Python `list[Task]` storing all tasks in memory during program execution.

**Access Pattern**: ID-based indexing using `task_id - 1` (zero-indexed list).

**Operations**:
- **Add**: `tasks.append(task)` - O(1) amortized
- **Delete**: `tasks.pop(index)` - O(n) due to list reorganization
- **Update**: `tasks[index] = updated_task` - O(1) by index
- **Get**: `tasks[index]` - O(1) by index
- **View All**: Iterate over list - O(n)

### Index Mapping

```
Task ID: 1, 2, 3, 4, 5
List Index: 0, 1, 2, 3, 4
```

**Formula**: `list_index = task_id - 1`

**Validation**: Ensure `0 <= list_index < len(tasks)` before access.

---

## Validation Rules

### Input Validation (User-Provided Data)

| Input Field | Validation Rule | Error Message |
|-------------|-----------------|---------------|
| Task Title | Not empty string | "Task title cannot be empty" |
| Task Title | Max 100 characters | "Task title cannot exceed 100 characters" |
| Task Description | Max 500 characters | "Task description cannot exceed 500 characters" |
| Task ID | Must be integer | "Task ID must be a number" |
| Task ID | Must be positive (> 0) | "Task ID must be positive" |

### System Validation (State Checks)

| Operation | Validation Rule | Error Message |
|------------|-----------------|---------------|
| View/Update/Delete by ID | Task must exist | "Task with ID {id} not found" |
| Mark Complete/Incomplete | Task must exist | "Task with ID {id} not found" |
| View All | No validation required | N/A (can view empty list) |

---

## Data Flow

### 1. Add Task

```
User Input (title, description)
        ↓
Validate title non-empty
        ↓
Create Task object (auto-generate ID, is_complete=False)
        ↓
Append to tasks list
        ↓
Return Task object
```

### 2. View Tasks

```
User request
        ↓
Iterate over tasks list
        ↓
Format each task with __str__
        ↓
Return/display formatted list
```

### 3. Update Task

```
User Input (task_id, new_title, new_description)
        ↓
Validate task_id exists
        ↓
Retrieve task by index (task_id - 1)
        ↓
Update fields (if non-empty, keep existing otherwise)
        ↓
Update tasks list
        ↓
Return updated Task object
```

### 4. Delete Task

```
User Input (task_id)
        ↓
Validate task_id exists
        ↓
Remove task by index (task_id - 1)
        ↓
Reindex remaining tasks (optional - IDs preserved)
        ↓
Return success
```

### 5. Mark Complete/Incomplete

```
User Input (task_id, status)
        ↓
Validate task_id exists
        ↓
Retrieve task by index (task_id - 1)
        ↓
Update task.is_complete = status
        ↓
Update tasks list
        ↓
Return updated Task object
```

---

## Type Hints

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False

# Storage
TaskList = list[Task]
```

---

## Serialization Considerations

**Phase I**: No persistence required (in-memory only, data lost on exit).

**Future Considerations** (not in scope):
- JSON serialization for persistence
- CSV export/import
- Database integration

---

## Edge Cases Handled by Data Model

| Edge Case | Handling |
|------------|-----------|
| Non-existent task ID | Validation error, clear message |
| Empty task title | Validation error, reject creation/update |
| Empty task description | Allowed (Optional[str]) |
| Duplicate task titles | Allowed (no uniqueness constraint on titles) |
| Task list empty | Allow view (shows "No tasks") |
| Special characters in title/description | Allowed (strings accept all characters) |
| Very long title/description | Truncate or reject based on length validation |
