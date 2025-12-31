"""Task data model for Todo Console App.

Defines the Task dataclass with all required attributes as specified in:
- data-model.md: Task entity with id, title, description, is_complete
- FR-001, FR-002, FR-003: Task attributes and initialization
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item with an ID, title, optional description, and completion status.

    Attributes:
        id: Unique identifier (auto-incrementing, starts at 1)
        title: Task title (required, not empty, max 100 characters)
        description: Optional detailed description (max 500 characters, defaults to None)
        is_complete: Task completion status (boolean, defaults to False)

    State Transitions:
        is_complete = False → True: User marks task as complete
        is_complete = True → False: User marks task as incomplete

    Constraints:
        ID Uniqueness: Each task must have a unique ID (enforced by manager)
        Title Non-Empty: Task title cannot be empty (validated by manager)
        Title Length: Task title maximum 100 characters (validated by manager)
        Description Length: Task description maximum 500 characters (validated by manager)
        Status Persistence: Status value must be boolean (True/False)
    """

    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False

    def __str__(self) -> str:
        """Return user-friendly string representation for console display.

        Shows task with ID, status indicator, and title.

        Returns:
            Formatted string like "[1] ✓ Buy groceries"

        Example:
            >>> Task(id=1, title="Buy groceries", is_complete=True)
            [1] ✓ Buy groceries
        """
        status_symbol = "✓" if self.is_complete else "○"
        return f"[{self.id}] {status_symbol} {self.title}"

    def __repr__(self) -> str:
        """Return detailed string representation for debugging.

        Returns:
            Formatted string with all attributes.
        """
        # For description, if it's not None, wrap it in quotes, otherwise show as None
        desc_repr = f"'{self.description}'" if self.description is not None else str(self.description)
        return f"Task(id={self.id}, title='{self.title}', description={desc_repr}, is_complete={self.is_complete})"
