"""Task Manager service for Todo Console App.

Provides CRUD operations for task management as specified in:
- contracts/task-api.md: Complete API contract for task operations
- data-model.md: In-memory list storage with ID-based indexing
- research.md: Error handling patterns

Operations:
    - add_task(title, description) -> Task (FR-001, FR-002, FR-003)
    - get_all_tasks() -> list[Task] (FR-004, FR-005)
    - get_task(task_id) -> Task
    - update_task(task_id, title, description) -> Task (FR-006, FR-007)
    - delete_task(task_id) -> None (FR-008)
    - mark_complete(task_id) -> Task (FR-009)
    - mark_incomplete(task_id) -> Task (FR-009)

Storage:
    - In-memory list[Task] (FR-013)
    - ID-based indexing: list_index = task_id - 1 (data-model.md)

Validation:
    - Title non-empty, max 100 characters (FR-010, data-model.md)
    - Description max 500 characters (data-model.md)
    - Task ID exists for operations (FR-011)

Error Handling:
    - Raises TaskNotFoundError for non-existent IDs
    - Raises ValidationError for validation failures
"""

from typing import Optional, List

from src.models.task import Task
from src.services.exceptions import TaskNotFoundError, ValidationError


class TaskManager:
    """Manages in-memory storage and operations for tasks.

    Provides all task management operations specified in the API contract.
    Uses Python list for storage with ID-based indexing for O(1) lookups.
    """

    def __init__(self) -> None:
        """Initialize Task Manager with empty task list.

        Storage: In-memory list of Task objects (FR-013)
        Next ID: Starts at 1, auto-increments on add_task
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Create a new task with title and optional description.

        Validates:
            - Title not empty (FR-010)
            - Title max 100 characters (data-model.md)
            - Description max 500 characters (data-model.md)

        Assigns:
            - Auto-generated unique ID (FR-002)
            - Default status "incomplete" (FR-003)

        Args:
            title: Task title (required, non-empty, max 100 chars)
            description: Optional detailed description (max 500 chars)

        Returns:
            Newly created Task object

        Raises:
            ValidationError: If validation fails

        API Contract Reference: contracts/task-api.md - Operation: Add Task
        """
        # Validate title
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty")
        if len(title) > 100:
            raise ValidationError("Task title cannot exceed 100 characters")

        # Validate description if provided
        if description is not None and len(description) > 500:
            raise ValidationError("Task description cannot exceed 500 characters")

        # Create task with auto-incremented ID
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            is_complete=False
        )

        # Add to storage and increment next ID
        self._tasks.append(task)
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """Retrieve and display all tasks in the system.

        Returns:
            List of all Task objects (empty list if no tasks exist)

        API Contract Reference: contracts/task-api.md - Operation: View Tasks
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Task:
        """Retrieve a specific task by its ID.

        Args:
            task_id: Unique identifier of the task (must exist)

        Returns:
            Task object matching the ID

        Raises:
            TaskNotFoundError: If task ID doesn't exist

        API Contract Reference: contracts/task-api.md - Operation: Get Task by ID
        """
        index = task_id - 1
        if index < 0 or index >= len(self._tasks):
            raise TaskNotFoundError(task_id)
        return self._tasks[index]

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Task:
        """Modify an existing task's title and/or description.

        Validates:
            - Task ID exists
            - Title not empty if provided
            - Title max 100 characters if provided
            - Description max 500 characters if provided

        Updates:
            - Title if provided (non-empty string)
            - Description if provided

        Args:
            task_id: Unique identifier of the task (must exist)
            title: New title (optional, non-empty if provided)
            description: New description (optional)

        Returns:
            Updated Task object

        Raises:
            TaskNotFoundError: If task ID doesn't exist
            ValidationError: If validation fails
            ValueError: If neither title nor description is provided

        API Contract Reference: contracts/task-api.md - Operation: Update Task
        """
        # Check if at least one field is provided (not None)
        # Note: Empty strings are considered as "provided" but will be skipped in the update logic
        if title is None and description is None:
            raise ValueError("At least one field must be provided to update")

        # Get existing task
        task = self.get_task(task_id)

        # Update title if provided and not empty/whitespace
        if title is not None:
            if title.strip():  # Non-empty string after stripping whitespace, so update it
                if len(title) > 100:
                    raise ValidationError("Task title cannot exceed 100 characters")
                task.title = title
            # Note: If title is empty/whitespace-only, keep existing value (selective update)

        # Update description if provided
        if description is not None:
            if len(description) > 500:
                raise ValidationError("Task description cannot exceed 500 characters")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> None:
        """Remove a task from the system permanently.

        Args:
            task_id: Unique identifier of the task (must exist)

        Returns:
            None

        Raises:
            TaskNotFoundError: If task ID doesn't exist

        API Contract Reference: contracts/task-api.md - Operation: Delete Task
        """
        index = task_id - 1
        if index < 0 or index >= len(self._tasks):
            raise TaskNotFoundError(task_id)
        self._tasks.pop(index)

    def mark_complete(self, task_id: int) -> Task:
        """Set a task's completion status to True.

        Args:
            task_id: Unique identifier of the task (must exist)

        Returns:
            Updated Task object with is_complete=True

        Raises:
            TaskNotFoundError: If task ID doesn't exist

        API Contract Reference: contracts/task-api.md - Operation: Mark Task Complete
        """
        task = self.get_task(task_id)
        task.is_complete = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Set a task's completion status to False.

        Args:
            task_id: Unique identifier of the task (must exist)

        Returns:
            Updated Task object with is_complete=False

        Raises:
            TaskNotFoundError: If task ID doesn't exist

        API Contract Reference: contracts/task-api.md - Operation: Mark Task Incomplete
        """
        task = self.get_task(task_id)
        task.is_complete = False
        return task
