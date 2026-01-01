from __future__ import annotations

import itertools
from typing import Dict, List, Optional

from .models import Task


class TaskManager:
    """In-memory manager for Task CRUD operations."""

    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._id_counter = itertools.count(1)

    def add(self, title: str, description: str = "") -> Task:
        # Validation
        if not title or not title.strip():
            raise ValueError("Title is required")
        if "\n" in title:
            raise ValueError("Title must not contain newlines")
        t = title.strip()
        if len(t) > 100:
            raise ValueError("Title must be at most 100 characters")
        if len(description) > 300:
            raise ValueError("Description must be at most 300 characters")

        tid = next(self._id_counter)
        task = Task(id=tid, title=t, description=description.strip())
        self._tasks[tid] = task
        return task

    def list(self) -> List[Task]:
        return [self._tasks[k] for k in sorted(self._tasks.keys())]

    def get(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def update(self, task_id: int, *, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        task = self._tasks.get(task_id)
        if not task:
            return False
        if title is not None:
            if not title.strip():
                raise ValueError("Title is required")
            if "\n" in title:
                raise ValueError("Title must not contain newlines")
            if len(title.strip()) > 100:
                raise ValueError("Title must be at most 100 characters")
            task.title = title.strip()
        if description is not None:
            if len(description) > 300:
                raise ValueError("Description must be at most 300 characters")
            task.description = description.strip()
        return True

    def toggle(self, task_id: int) -> bool:
        task = self._tasks.get(task_id)
        if not task:
            return False
        task.completed = not task.completed
        return True

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None
