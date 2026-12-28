"""Core task management logic for Task Tracker CLI."""

from dataclasses import dataclass, field
from typing import List, Optional


VALID_PRIORITIES = ("low", "medium", "high")


@dataclass
class Task:
    """Represents a single to-do task."""

    task_id: int
    title: str
    priority: str = "medium"
    completed: bool = False


class TaskManager:
    """Manages a collection of tasks in memory."""

    def __init__(self) -> None:
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def _normalize_priority(self, priority: str) -> str:
        """Validate and normalize a priority string."""
        normalized_priority = priority.strip().lower()
        if normalized_priority not in VALID_PRIORITIES:
            raise ValueError(
                f"Invalid priority '{priority}'. Choose from: {', '.join(VALID_PRIORITIES)}."
            )
        return normalized_priority

    def add_task(self, title: str, priority: str = "medium") -> Task:
        """Create and store a new task."""
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")

        normalized_priority = self._normalize_priority(priority)

        task = Task(
            task_id=self._next_id,
            title=cleaned_title,
            priority=normalized_priority,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """Return all tasks."""
        return list(self._tasks)

    def complete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as completed by its ID. Returns None if not found."""
        for task in self._tasks:
            if task.task_id == task_id:
                task.completed = True
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID. Returns True if deleted, False if not found."""
        for index, task in enumerate(self._tasks):
            if task.task_id == task_id:
                del self._tasks[index]
                return True
        return False

    def filter_by_priority(self, priority: str) -> List[Task]:
        """Return tasks matching the given priority level."""
        normalized_priority = self._normalize_priority(priority)
        return [task for task in self._tasks if task.priority == normalized_priority]
