"""Interactive command-line interface for Task Tracker CLI."""

from task_manager import TaskManager


def print_menu() -> None:
    """Display the main menu options."""
    print("\n=== Task Tracker CLI ===")
    print("1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Exit")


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


def handle_complete_task(manager: TaskManager) -> None:
    """Prompt for a task ID and mark it as completed."""
    raw_id = input("Enter task ID to complete: ").strip()
    if not raw_id.isdigit():
        print("Error: Task ID must be a positive number.")
        return

    task = manager.complete_task(int(raw_id))
    if task is None:
        print(f"Task #{raw_id} not found.")
    else:
        print(f"Marked task #{task.task_id} as completed.")


def main() -> None:
    """Run the interactive CLI loop."""
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            handle_add_task(manager)
        elif choice == "2":
            handle_list_tasks(manager)
        elif choice == "3":
            handle_complete_task(manager)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
