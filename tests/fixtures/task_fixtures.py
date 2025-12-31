"""Test fixtures for Todo Console App.

Provides sample task data for unit testing.
"""

from src.models.task import Task


# Sample tasks with different states
SAMPLE_TASK_INCOMPLETE_1 = Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread",
    is_complete=False
)

SAMPLE_TASK_INCOMPLETE_2 = Task(
    id=2,
    title="Call dentist",
    description="Schedule appointment for next week",
    is_complete=False
)

SAMPLE_TASK_COMPLETE_1 = Task(
    id=3,
    title="Pay bills",
    description="Electricity and internet",
    is_complete=True
)

SAMPLE_TASK_COMPLETE_2 = Task(
    id=4,
    title="Walk the dog",
    description=None,  # Test without description
    is_complete=True
)

# Lists of sample tasks for testing
SAMPLE_TASKS = [
    SAMPLE_TASK_INCOMPLETE_1,
    SAMPLE_TASK_INCOMPLETE_2,
    SAMPLE_TASK_COMPLETE_1,
    SAMPLE_TASK_COMPLETE_2,
]

SAMPLE_INCOMPLETE_TASKS = [
    SAMPLE_TASK_INCOMPLETE_1,
    SAMPLE_TASK_INCOMPLETE_2,
]

SAMPLE_COMPLETE_TASKS = [
    SAMPLE_TASK_COMPLETE_1,
    SAMPLE_TASK_COMPLETE_2,
]
