from __future__ import annotations

from typing import Optional

from .manager import TaskManager


class ConsoleUI:
    """Handles console interaction separate from core logic."""

    def __init__(self, manager: TaskManager) -> None:
        self.manager = manager

    def _render_tasks(self) -> str:
        tasks = self.manager.list()
        if not tasks:
            return "No tasks."
        rows = ["ID | Done | Title", "---|------|------"]
        for t in tasks:
            done = "✓" if t.completed else "✗"
            rows.append(f"{t.id} | {done} | {t.title}")
        return "\n".join(rows)

    def show(self) -> None:
        print("\n=== Tasks ===")
        print(self._render_tasks())
        print("=============")

    def prompt(self, prompt_text: str) -> str:
        return input(prompt_text)

    def run(self) -> None:
        self.show()
        while True:
            cmd = self.prompt("Command (add/list/update/toggle/delete/help/quit): ").strip().lower()
            if cmd in ("q", "quit", "exit"):
                print("Goodbye.")
                break
            if cmd in ("h", "help"):
                print("Commands: add, list, update, toggle, delete, help, quit")
                continue
            if cmd == "list":
                self.show()
                continue
            if cmd == "add":
                self.show()
                title = self.prompt("Title: ").strip()
                if not title:
                    print("Title required.")
                    continue
                desc = self.prompt("Description (optional): ")
                try:
                    task = self.manager.add(title, desc)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                print(f"Added task {task.id}.")
                self.show()
                continue
            if cmd == "update":
                self.show()
                try:
                    tid = int(self.prompt("Task ID to update: ").strip())
                except ValueError:
                    print("Invalid ID")
                    continue
                task = self.manager.get(tid)
                if not task:
                    print("Task not found")
                    continue
                new_title = self.prompt(f"New title (enter to keep '{task.title}'): ")
                new_desc = self.prompt("New description (enter to keep existing): ")
                try:
                    self.manager.update(tid, title=new_title if new_title else None, description=new_desc if new_desc else None)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue
                print("Updated")
                self.show()
                continue
            if cmd == "toggle":
                self.show()
                try:
                    tid = int(self.prompt("Task ID to toggle: ").strip())
                except ValueError:
                    print("Invalid ID")
                    continue
                if self.manager.toggle(tid):
                    print("Toggled")
                else:
                    print("Task not found")
                self.show()
                continue
            if cmd == "delete":
                self.show()
                try:
                    tid = int(self.prompt("Task ID to delete: ").strip())
                except ValueError:
                    print("Invalid ID")
                    continue
                task = self.manager.get(tid)
                if not task:
                    print("Task not found")
                    continue
                conf = self.prompt(f"Confirm delete task {tid} ('{task.title}')? (y/N): ").strip().lower()
                if conf in ("y", "yes"):
                    if self.manager.delete(tid):
                        print("Deleted")
                    else:
                        print("Task not found")
                else:
                    print("Delete cancelled")
                self.show()
                continue
            print("Unknown command. Type 'help' for commands.")
