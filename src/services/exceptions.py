"""Custom exceptions for Todo Console App.

Defines domain-specific exceptions for task operations as specified in:
- contracts/task-api.md: Error handling for task operations
- FR-011: Task ID validation and error reporting
"""


class TaskNotFoundError(Exception):
    """Raised when attempting to access a non-existent task.

    Used by:
        - get_task(task_id) operations
        - update_task(task_id, ...) operations
        - delete_task(task_id) operations
        - mark_complete(task_id) operations
        - mark_incomplete(task_id) operations

    Message format: "Task with ID {task_id} not found"
    """

    def __init__(self, task_id: int):
        """Initialize with task ID for informative error message.

        Args:
            task_id: The ID that was not found
        """
        self.task_id = task_id
        self.message = f"Task with ID {task_id} not found"
        super().__init__(self.message)


class ValidationError(Exception):
    """Raised when task data validation fails.

    Used by:
        - add_task(title, description) operations
        - update_task(task_id, title, description) operations

    Validates:
        - Title non-empty (FR-010)
        - Title max 100 characters
        - Description max 500 characters

    Message format: Describes the specific validation failure
    """

    def __init__(self, message: str):
        """Initialize with specific validation error message.

        Args:
            message: Human-readable validation error description

        Example messages:
            - "Task title cannot be empty"
            - "Task title cannot exceed 100 characters"
            - "Task description cannot exceed 500 characters"
        """
        self.message = message
        super().__init__(self.message)
