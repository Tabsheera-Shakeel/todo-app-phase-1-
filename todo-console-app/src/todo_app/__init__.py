"""Compatibility exports for the `todo_app` package.

This module provides `Task` and a `TodoManager` adapter so tests
that import `from todo_app import TodoManager, Task` keep working.
"""

from .models import Task
from .manager import TaskManager as _TaskManager


class TodoManager(_TaskManager):
	def add_task(self, title: str, description: str = "") -> Task:
		return self.add(title, description)

	def list_tasks(self):
		return self.list()

	def get_task(self, task_id: int):
		return self.get(task_id)

	def update_task(self, task_id: int, title: str | None = None, description: str | None = None):
		return self.update(task_id, title=title, description=description)

	def toggle_task(self, task_id: int):
		return self.toggle(task_id)

	def delete_task(self, task_id: int):
		return self.delete(task_id)


__all__ = ["Task", "TodoManager"]
