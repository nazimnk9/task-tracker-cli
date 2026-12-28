"""Interactive command-line interface for Task Tracker CLI."""

from typing import Optional

from task_manager import TaskManager


def print_menu() -> None:
    """Display the main menu options."""
    print("\n=== Task Tracker CLI ===")
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Filter tasks by priority")
    print("6. Exit")


def handle_add_task(manager: TaskManager) -> None:
    """Prompt the user for task details and add a new task."""
    title = input("Enter task title: ")
    priority = input("Enter priority (low/medium/high) [medium]: ") or "medium"
    try:
        task = manager.add_task(title, priority)
        print(f"Added task #{task.task_id}: {task.title} [{task.priority}]")
    except ValueError as err:
        print(f"Error: {err}")


def handle_list_tasks(manager: TaskManager) -> None:
    """Display all tasks currently stored in the manager."""
    tasks = manager.list_tasks()
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for task in tasks:
        status = "Done" if task.completed else "Pending"
        print(f"  [{task.task_id}] {task.title} (Priority: {task.priority}) - {status}")


def _parse_positive_task_id(raw_id: str) -> Optional[int]:
    """Parse a positive integer task ID, returning None if invalid."""
    try:
        task_id = int(raw_id)
    except ValueError:
        return None
    return task_id if task_id > 0 else None


def handle_complete_task(manager: TaskManager) -> None:
    """Prompt for a task ID and mark it as completed."""
    raw_id = input("Enter task ID to complete: ").strip()
    task_id = _parse_positive_task_id(raw_id)
    if task_id is None:
        print("Error: Task ID must be a positive number.")
        return

    task = manager.complete_task(task_id)
    if task is None:
        print(f"Task #{task_id} not found.")
    else:
        print(f"Marked task #{task.task_id} as completed.")


def handle_delete_task(manager: TaskManager) -> None:
    """Prompt for a task ID and remove the task."""
    raw_id = input("Enter task ID to delete: ").strip()
    task_id = _parse_positive_task_id(raw_id)
    if task_id is None:
        print("Error: Task ID must be a positive number.")
        return

    if manager.delete_task(task_id):
        print(f"Deleted task #{task_id}.")
    else:
        print(f"Task #{task_id} not found.")


def handle_filter_tasks(manager: TaskManager) -> None:
    """Prompt for a priority level and display matching tasks."""
    priority = input("Enter priority to filter (low/medium/high): ")
    try:
        tasks = manager.filter_by_priority(priority)
    except ValueError as err:
        print(f"Error: {err}")
        return

    if not tasks:
        print(f"No tasks found with priority '{priority.strip().lower()}'.")
        return

    print(f"\nTasks with priority '{priority.strip().lower()}':")
    for task in tasks:
        status = "Done" if task.completed else "Pending"
        print(f"  [{task.task_id}] {task.title} - {status}")


def main() -> None:
    """Run the interactive CLI loop."""
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            handle_add_task(manager)
        elif choice == "2":
            handle_list_tasks(manager)
        elif choice == "3":
            handle_complete_task(manager)
        elif choice == "4":
            handle_delete_task(manager)
        elif choice == "5":
            handle_filter_tasks(manager)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
