from typing import Dict, List, Optional
from models import Task

class TodoService:
    """Service for managing todo tasks in memory."""

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def _get_task_or_raise(self, task_id: int) -> Task:
        """Helper to find a task or raise an error."""
        if task_id not in self._tasks:
            raise ValueError(f"Task with ID {task_id} not found.")
        return self._tasks[task_id]

    def add_task(self, title: str, description: str = "") -> Task:
        """Adds a new task to the in-memory store."""
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """Returns all tasks sorted by ID."""
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """Updates task details."""
        task = self._get_task_or_raise(task_id)
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def toggle_complete(self, task_id: int) -> Task:
        """Toggles the completion status of a task."""
        task = self._get_task_or_raise(task_id)
        task.is_completed = not task.is_completed
        return task

    def delete_task(self, task_id: int) -> None:
        """Deletes a task from the store."""
        self._get_task_or_raise(task_id)
        del self._tasks[task_id]
