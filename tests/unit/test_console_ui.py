"""Unit tests for Console UI service.

Tests console UI flows with mocked input/output.
Reference:
    - contracts/task-api.md: Console UI contract
    - quickstart.md: Console interaction patterns
"""

import pytest

from src.services.console_ui import ConsoleUI
from src.services.task_manager import TaskManager
from tests.fixtures.task_fixtures import SAMPLE_TASKS


class TestConsoleUI:
    """Test ConsoleUI initialization."""

    def test_initialization_with_manager(self):
        """Test ConsoleUI with provided TaskManager."""
        manager = TaskManager()
        ui = ConsoleUI(task_manager=manager)

        assert ui.task_manager is manager

    def test_initialization_without_manager(self):
        """Test ConsoleUI creates TaskManager if none provided."""
        ui = ConsoleUI(task_manager=None)

        assert ui.task_manager is not None
        assert isinstance(ui.task_manager, TaskManager)


class TestDisplayMenu:
    """Test menu display (contracts/task-api.md)."""

    def test_display_menu_shows_all_options(self, capsys):
        """Test menu displays all 7 options."""
        ui = ConsoleUI()

        ui.display_menu()

        captured = capsys.readouterr()
        assert "1. Add Task" in captured.out
        assert "2. View Tasks" in captured.out
        assert "3. Update Task" in captured.out
        assert "4. Delete Task" in captured.out
        assert "5. Mark Complete" in captured.out
        assert "6. Mark Incomplete" in captured.out
        assert "7. Exit" in captured.out


class TestPromptTaskTitle:
    """Test task title prompt with validation."""

    def test_prompt_title_valid(self, monkeypatch):
        """Test valid task title input."""
        monkeypatch.setattr("builtins.input", lambda _: "Buy groceries")

        ui = ConsoleUI()
        title = ui.prompt_task_title()

        assert title == "Buy groceries"

    def test_prompt_title_empty_prompts_again(self, monkeypatch):
        """Test empty title prompts for re-entry."""
        inputs = iter(["", "Buy groceries"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        ui = ConsoleUI()
        title = ui.prompt_task_title()

        assert title == "Buy groceries"

    def test_prompt_title_whitespace_only_prompts_again(self, monkeypatch):
        """Test whitespace-only title prompts for re-entry."""
        inputs = iter(["   ", "Buy groceries"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        ui = ConsoleUI()
        title = ui.prompt_task_title()

        assert title == "Buy groceries"


class TestPromptTaskDescription:
    """Test optional task description prompt."""

    def test_prompt_description_with_value(self, monkeypatch):
        """Test description with value."""
        monkeypatch.setattr("builtins.input", lambda _: "Milk, eggs")

        ui = ConsoleUI()
        desc = ui.prompt_task_description()

        assert desc == "Milk, eggs"

    def test_prompt_description_empty_returns_none(self, monkeypatch):
        """Test empty description returns None."""
        monkeypatch.setattr("builtins.input", lambda _: "")

        ui = ConsoleUI()
        desc = ui.prompt_task_description()

        assert desc is None

    def test_prompt_description_whitespace_returns_none(self, monkeypatch):
        """Test whitespace description returns None."""
        monkeypatch.setattr("builtins.input", lambda _: "   ")

        ui = ConsoleUI()
        desc = ui.prompt_task_description()

        assert desc is None


class TestPromptTaskId:
    """Test task ID prompt with validation."""

    def test_prompt_id_valid(self, monkeypatch):
        """Test valid task ID input."""
        monkeypatch.setattr("builtins.input", lambda _: "5")

        ui = ConsoleUI()
        task_id = ui.prompt_task_id(action="select")

        assert task_id == 5

    def test_prompt_id_negative_prompts_again(self, monkeypatch):
        """Test negative ID prompts for re-entry."""
        inputs = iter(["-1", "5"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        ui = ConsoleUI()
        task_id = ui.prompt_task_id(action="select")

        assert task_id == 5

    def test_prompt_id_zero_prompts_again(self, monkeypatch):
        """Test zero ID prompts for re-entry."""
        inputs = iter(["0", "5"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        ui = ConsoleUI()
        task_id = ui.prompt_task_id(action="select")

        assert task_id == 5

    def test_prompt_id_non_numeric_prompts_again(self, monkeypatch):
        """Test non-numeric ID prompts for re-entry."""
        inputs = iter(["abc", "5"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))

        ui = ConsoleUI()
        task_id = ui.prompt_task_id(action="delete")

        assert task_id == 5


class TestDisplayTasks:
    """Test task list display (FR-005, contracts/task-api.md)."""

    def test_display_tasks_empty_list(self, capsys):
        """Test displaying empty task list."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=[])

        captured = capsys.readouterr()
        assert "No tasks" in captured.out
        assert "=== Your Tasks ===" in captured.out

    def test_display_tasks_single_task(self, capsys):
        """Test displaying single task."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=[SAMPLE_TASKS[0]])

        captured = capsys.readouterr()
        assert "[1]" in captured.out
        assert "Buy groceries" in captured.out
        assert "Total: 1 task" in captured.out

    def test_display_tasks_multiple_tasks(self, capsys):
        """Test displaying multiple tasks."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=SAMPLE_TASKS[:2])

        captured = capsys.readouterr()
        assert "[1]" in captured.out
        assert "[2]" in captured.out
        assert "Total: 2 task(s)" in captured.out

    def test_display_tasks_shows_incomplete_symbol(self, capsys):
        """Test incomplete task shows ○ symbol."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=SAMPLE_TASKS[:1])

        captured = capsys.readouterr()
        assert "○" in captured.out  # Incomplete symbol

    def test_display_tasks_shows_complete_symbol(self, capsys):
        """Test complete task shows ✓ symbol."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=SAMPLE_TASKS[2:3])

        captured = capsys.readouterr()
        assert "✓" in captured.out  # Complete symbol

    def test_display_tasks_with_description(self, capsys):
        """Test task with description displays correctly."""
        ui = ConsoleUI()

        ui.display_tasks(tasks=SAMPLE_TASKS[:1])

        captured = capsys.readouterr()
        assert "Description:" in captured.out
        assert "Milk, eggs, bread" in captured.out

    def test_display_tasks_without_description(self, capsys):
        """Test task without description doesn't show description line."""
        from src.models.task import Task

        task = Task(id=1, title="Test task", description=None, is_complete=False)
        ui = ConsoleUI()

        ui.display_tasks(tasks=[task])

        captured = capsys.readouterr()
        assert "Test task" in captured.out
        assert "Description:" not in captured.out
