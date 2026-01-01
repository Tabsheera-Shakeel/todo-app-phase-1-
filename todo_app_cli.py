"""Simple in-memory Todo console application CLI.

This file provides a small executable wrapper for manual runs outside the
`todo-console-app` package and is renamed from the original `todo_app.py` to
avoid import shadowing when the package is installed.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional
import itertools


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False


class TodoManager:
    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._id_counter = itertools.count(1)

    def add_task(self, title: str, description: str = "") -> Task:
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

    def list_tasks(self) -> List[Task]:
        return [self._tasks[k] for k in sorted(self._tasks.keys())]

    def get_task(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, *, title: Optional[str] = None, description: Optional[str] = None) -> bool:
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

    def toggle_task(self, task_id: int) -> bool:
        task = self._tasks.get(task_id)
        if not task:
            return False
        task.completed = not task.completed
        return True

    def delete_task(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None


def _render_tasks(tasks: List[Task]) -> str:
    if not tasks:
        return "No tasks."
    rows = ["ID | Done | Title", "---|------|------"]
    for t in tasks:
        done = "✓" if t.completed else "✗"
        rows.append(f"{t.id} | {done} | {t.title}")
    return "\n".join(rows)


def run_cli() -> None:
    mgr = TodoManager()

    def show() -> None:
        print("\n=== Tasks ===")
        print(_render_tasks(mgr.list_tasks()))
        print("=============")

    show()
    while True:
        cmd = input("Command (add/list/update/toggle/delete/help/quit): ").strip().lower()
        if cmd in ("q", "quit", "exit"):
            print("Goodbye.")
            break
        if cmd in ("h", "help"):
            print("Commands: add, list, update, toggle, delete, help, quit")
            continue
        if cmd == "list":
            show()
            continue
        if cmd == "add":
            show()
            title = input("Title: ").strip()
            if not title:
                print("Title required.")
                continue
            desc = input("Description (optional): ").strip()
            task = mgr.add_task(title=title, description=desc)
            print(f"Added task {task.id}.")
            show()
            continue
        if cmd == "update":
            show()
            try:
                tid = int(input("Task ID to update: ").strip())
            except ValueError:
                print("Invalid ID")
                continue
            task = mgr.get_task(tid)
            if not task:
                print("Task not found")
                continue
            new_title = input(f"New title (enter to keep '{task.title}'): ").strip()
            new_desc = input(f"New description (enter to keep existing): ").strip()
            mgr.update_task(tid, title=new_title if new_title else None, description=new_desc if new_desc else None)
            print("Updated")
            show()
            continue
        if cmd == "toggle":
            show()
            try:
                tid = int(input("Task ID to toggle: ").strip())
            except ValueError:
                print("Invalid ID")
                continue
            if mgr.toggle_task(tid):
                print("Toggled")
            else:
                print("Task not found")
            show()
            continue
        if cmd == "delete":
            show()
            try:
                tid = int(input("Task ID to delete: ").strip())
            except ValueError:
                print("Invalid ID")
                continue
            task = mgr.get_task(tid)
            if not task:
                print("Task not found")
                continue
            conf = input(f"Confirm delete task {tid} ('{task.title}')? (y/N): ").strip().lower()
            if conf in ("y", "yes"):
                if mgr.delete_task(tid):
                    print("Deleted")
                else:
                    print("Task not found")
            else:
                print("Delete cancelled")
            show()
            continue
        print("Unknown command. Type 'help' for commands.")


if __name__ == "__main__":
    run_cli()
