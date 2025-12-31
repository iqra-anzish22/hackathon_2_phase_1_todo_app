"""Console User Interface for Todo Console App.

Provides interactive menu system for all task operations as specified in:
- contracts/task-api.md: Console UI contract
- quickstart.md: Console interaction patterns

Menu Options:
    1. Add Task
    2. View Tasks
    3. Update Task
    4. Delete Task
    5. Mark Complete
    6. Mark Incomplete
    7. Exit

Display Format:
    - Tasks show: [ID] ✓/○ Title
    - Legend: ✓ = complete, ○ = incomplete
"""

from typing import Optional

from src.services.task_manager import TaskManager
from src.services.exceptions import TaskNotFoundError, ValidationError


class ConsoleUI:
    """Interactive console interface for todo application.

    Manages:
        - Menu display and user input
        - Prompt handling for each operation
        - Error message display
        - Task list formatting
    """

    MENU = """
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
"""

    def __init__(self, task_manager: Optional[TaskManager] = None) -> None:
        """Initialize Console UI with task manager.

        Args:
            task_manager: TaskManager instance (creates new one if None)
        """
        self.task_manager = task_manager or TaskManager()

    def display_menu(self) -> None:
        """Display the main menu prompt.

        Shows all available options and waits for user input.
        """
        print(self.MENU, end="")

    def prompt_task_title(self) -> str:
        """Prompt user for task title.

        Returns:
            User-provided task title (non-empty)

        Validates:
            - Title not empty
        """
        while True:
            title = input("Enter task title: ").strip()
            if title:
                return title
            print("Error: Task title cannot be empty. Please try again.")

    def prompt_task_description(self) -> Optional[str]:
        """Prompt user for optional task description.

        Returns:
            User-provided description or None if left empty

        Note:
            Optional field - user can press Enter to skip.
        """
        desc = input("Enter task description (optional, press Enter to skip): ").strip()
        return desc if desc else None

    def prompt_task_id(self, action: str = "select") -> int:
        """Prompt user for task ID.

        Args:
            action: Action being performed (for prompt message)

        Returns:
            Valid task ID (positive integer)

        Validates:
            - Input is a valid integer
            - Input is positive (> 0)
        """
        while True:
            try:
                task_id_input = input(f"Enter task ID to {action}: ").strip()
                task_id = int(task_id_input)
                if task_id > 0:
                    return task_id
                print("Error: Task ID must be positive. Please try again.")
            except ValueError:
                print("Error: Task ID must be a number. Please try again.")

    def display_tasks(self, tasks: list) -> None:
        """Display list of tasks with status indicators.

        Args:
            tasks: List of Task objects to display

        Format:
            Each task: [ID] ✓/○ Title
                Description (if provided)

        Legend:
            ✓ = Complete task
            ○ = Incomplete task
        """
        if not tasks:
            print("\n=== Your Tasks ====")
            print("No tasks")
            print("====================")
            return

        print("\n=== Your Tasks ====")
        for task in tasks:
            print(str(task))
            if task.description:
                print(f"    Description: {task.description}")
        print(f"====================")
        print(f"Total: {len(tasks)} task(s)")

    def add_task_flow(self) -> None:
        """Add task flow for User Story 1.

        Prompts user for title and optional description, then adds task to manager.

        FR References:
            - FR-001: Create task with title and optional description
            - FR-010: Validate title not empty

        Raises:
            ValidationError: If validation fails (via manager)
        """
        print("\n=== Add New Task ===")

        # Prompt for task title (FR-001, FR-010)
        title = self.prompt_task_title()

        # Prompt for optional description
        description = self.prompt_task_description()

        try:
            # Add task via manager (validates and creates)
            from src.services.exceptions import ValidationError
            task = self.task_manager.add_task(
                title=title,
                description=description
            )
            print(f"Task added successfully: {task}")
            print(f"  ID: {task.id}")
            print(f"  Status: {'Complete' if task.is_complete else 'Incomplete'}")
        except ValidationError as e:
            print(f"Error: {e.message}")

    def view_tasks_flow(self) -> None:
        """View tasks flow for User Story 1.

        Retrieves and displays all tasks from manager.

        FR References:
            - FR-004: Allow users to view all tasks
            - FR-005: Display each task with ID, title, description, status

        Handles:
            - Empty task list (displays "No tasks" message)
        """
        print("\n=== Your Tasks ===")

        # Get all tasks (FR-004)
        tasks = self.task_manager.get_all_tasks()

        # Display tasks (FR-005)
        self.display_tasks(tasks)

    def mark_complete_flow(self) -> None:
        """Mark complete flow for User Story 2.

        Prompts user for task ID and marks it complete.

        FR References:
            - FR-009: Allow users to mark task as complete
        """
        print("\n=== Mark Task Complete ===")

        try:
            task_id = self.prompt_task_id(action="mark complete")
            task = self.task_manager.mark_complete(task_id)
            print(f"Task marked as complete: {task}")
        except TaskNotFoundError as e:
            print(f"Error: {e.message}")
        except Exception as e:
            print(f"Error: {e}")

    def mark_incomplete_flow(self) -> None:
        """Mark incomplete flow for User Story 2.

        Prompts user for task ID and marks it incomplete.

        FR References:
            - FR-009: Allow users to mark task as incomplete
        """
        print("\n=== Mark Task Incomplete ===")

        try:
            task_id = self.prompt_task_id(action="mark incomplete")
            task = self.task_manager.mark_incomplete(task_id)
            print(f"Task marked as incomplete: {task}")
        except TaskNotFoundError as e:
            print(f"Error: {e.message}")
        except Exception as e:
            print(f"Error: {e}")

    def update_task_flow(self) -> None:
        """Update task flow for User Story 3.

        Prompts user for task ID, new title and/or description, then updates task.

        FR References:
            - FR-006: Allow users to update the title of an existing task
            - FR-007: Allow users to update the description of an existing task
            - FR-010: Validate that task titles are not empty when creating or updating

        Handles:
            - Selective updates (only update provided fields)
            - Validation for empty titles and length limits
        """
        print("\n=== Update Task ===")

        # Prompt for task ID
        try:
            task_id = self.prompt_task_id(action="update")

            # Get current task to show existing values
            current_task = self.task_manager.get_task(task_id)
            print(f"Current task: {current_task}")
            if current_task.description:
                print(f"Current description: {current_task.description}")

            # Prompt for new title (or keep existing if empty input)
            new_title_input = input(f"Enter new title (current: '{current_task.title}', press Enter to keep current): ").strip()
            new_title = new_title_input if new_title_input else None  # None means keep current

            # Prompt for new description (or keep existing if empty input)
            new_desc_input = input(f"Enter new description (current: '{current_task.description or 'None'}', press Enter to keep current): ").strip()
            new_description = new_desc_input if new_desc_input else None  # None means keep current

            # Update task via manager (validates and updates)
            updated_task = self.task_manager.update_task(
                task_id=task_id,
                title=new_title,
                description=new_description
            )

            print(f"Task updated successfully: {updated_task}")
            if updated_task.description:
                print(f"  Description: {updated_task.description}")

        except TaskNotFoundError as e:
            print(f"Error: {e.message}")
        except ValidationError as e:
            print(f"Error: {e.message}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def delete_task_flow(self) -> None:
        """Delete task flow for User Story 4.

        Prompts user for task ID and deletes the task.

        FR References:
            - FR-008: Allow users to delete a task by its ID
            - FR-011: Inform users when a task ID does not exist for delete operations

        Handles:
            - Confirmation before deletion
            - Error handling for non-existent task IDs
        """
        print("\n=== Delete Task ===")

        try:
            # Prompt for task ID to delete
            task_id = self.prompt_task_id(action="delete")

            # Get task to show what will be deleted
            task = self.task_manager.get_task(task_id)
            print(f"Task to be deleted: {task}")
            if task.description:
                print(f"Description: {task.description}")

            # Confirm deletion
            confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                self.task_manager.delete_task(task_id)
                print(f"Task {task_id} deleted successfully.")
            else:
                print("Task deletion cancelled.")

        except TaskNotFoundError as e:
            print(f"Error: {e.message}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    def handle_menu_choice(self, choice: str) -> bool:
        """Handle user menu choice.

        Args:
            choice: User's menu selection (1-7)

        Returns:
            False if user chooses to exit (7), True otherwise

        Routes:
            1: Add Task (US1)
            2: View Tasks (US1)
            3: Update Task (US3)
            4: Delete Task (US4)
            5: Mark Complete (US2)
            6: Mark Incomplete (US2)
            7: Exit
        """
        if choice == "1":
            # US1: Add task (T015)
            self.add_task_flow()
        elif choice == "2":
            # US1: View tasks (T016)
            self.view_tasks_flow()
        elif choice == "3":
            # US3: Update task (T030)
            self.update_task_flow()
        elif choice == "4":
            # US4: Delete task (T036)
            self.delete_task_flow()
        elif choice == "5":
            # US2: Mark complete (T023)
            self.mark_complete_flow()
        elif choice == "6":
            # US2: Mark incomplete (T024)
            self.mark_incomplete_flow()
        elif choice == "7":
            # Exit application
            print("Goodbye!")
            return False
        else:
            print("This feature is not yet implemented.")
            print("Please try options 1, 2, 3, 4, 5, or 6.")

        return True

    def run(self) -> None:
        """Run the main application loop.

        Displays menu, gets user input, and handles choices until exit.
        """
        print("=== Todo In-Memory Console App ===")
        print("Track your tasks easily!")

        while True:
            self.display_menu()

            try:
                choice = input("Enter your choice: ").strip()

                if choice in ["1", "2", "3", "4", "5", "6", "7"]:
                    if not self.handle_menu_choice(choice):
                        break
                else:
                    print("Error: Invalid choice. Please enter a number from 1 to 7.")
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Unexpected error: {e}")
                print("Please try again.")
