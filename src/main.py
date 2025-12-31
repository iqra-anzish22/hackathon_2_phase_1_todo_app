"""Main entry point for Todo In-Memory Console App.

Initializes and runs the console UI application as specified in:
- quickstart.md: Application entry point
- contracts/task-api.md: Console UI contract
- plan.md: Single project structure with main.py entry point
"""

import sys
import os

# Add project root to path to allow proper imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.services.console_ui import ConsoleUI


def main():
    """Main application entry point.

    Creates and runs the ConsoleUI instance for the todo application.
    Handles any startup initialization and application lifecycle.
    """
    # Initialize and run the console UI
    ui = ConsoleUI()
    ui.run()


if __name__ == "__main__":
    main()
