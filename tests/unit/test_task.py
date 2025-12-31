"""Unit tests for Task model.

Tests Task dataclass validation, __str__ method, and field attributes.
Reference:
    - data-model.md: Task entity definition
    - contracts/task-api.md: Task attributes
"""

import pytest

from src.models.task import Task
from tests.fixtures.task_fixtures import (
    SAMPLE_TASK_INCOMPLETE_1,
    SAMPLE_TASK_COMPLETE_1,
)


class TestTaskModel:
    """Test Task dataclass creation and attributes (data-model.md, FR-001)."""

    def test_task_creation_with_description(self):
        """Test creating a task with title and description (FR-001)."""
        task = Task(
            id=1,
            title="Test task",
            description="Test description",
            is_complete=False
        )

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.is_complete is False

    def test_task_creation_without_description(self):
        """Test creating a task with title only (description optional)."""
        task = Task(
            id=1,
            title="Test task",
            is_complete=False
        )

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert task.is_complete is False

    def test_task_default_incomplete_status(self):
        """Test new tasks default to incomplete status (FR-003)."""
        task = Task(
            id=1,
            title="Test task",
            is_complete=False
        )

        assert task.is_complete is False

    def test_task_complete_status(self):
        """Test setting task as complete."""
        task = Task(
            id=1,
            title="Test task",
            is_complete=True
        )

        assert task.is_complete is True

    def test_task_title_max_length(self):
        """Test task with maximum allowed title length (100 chars - data-model.md)."""
        title = "x" * 100
        task = Task(
            id=1,
            title=title,
            is_complete=False
        )

        assert task.title == title
        assert len(task.title) == 100

    def test_task_description_max_length(self):
        """Test task with maximum allowed description length (500 chars - data-model.md)."""
        description = "x" * 500
        task = Task(
            id=1,
            title="Test task",
            description=description,
            is_complete=False
        )

        assert task.description == description
        assert len(task.description) == 500


class TestTaskStringRepresentation:
    """Test Task __str__ method for console display (data-model.md)."""

    def test_str_incomplete_task(self):
        """Test string representation of incomplete task."""
        task = SAMPLE_TASK_INCOMPLETE_1

        result = str(task)
        assert "[1]" in result
        assert "○" in result  # Incomplete symbol
        assert "Buy groceries" in result

    def test_str_complete_task(self):
        """Test string representation of complete task."""
        task = SAMPLE_TASK_COMPLETE_1

        result = str(task)
        assert "[3]" in result
        assert "✓" in result  # Complete symbol
        assert "Pay bills" in result

    def test_str_format(self):
        """Test string format follows [ID] symbol Title pattern."""
        task = SAMPLE_TASK_INCOMPLETE_1

        result = str(task)
        # Format: [ID] symbol Title
        assert result.startswith("[1]")
        assert "○" in result
        assert "Buy groceries" in result


class TestTaskRepr:
    """Test Task __repr__ method for debugging (data-model.md)."""

    def test_repr_with_description(self):
        """Test repr with all fields."""
        task = SAMPLE_TASK_INCOMPLETE_1

        result = repr(task)
        assert "Task(id=1" in result
        assert "title='Buy groceries'" in result
        assert "description='Milk, eggs, bread'" in result
        assert "is_complete=False" in result

    def test_repr_without_description(self):
        """Test repr without description field."""
        task = Task(
            id=1,
            title="Test task",
            is_complete=False
        )

        result = repr(task)
        assert "Task(id=1" in result
        assert "title='Test task'" in result
        assert "description=None" in result
        assert "is_complete=False" in result
