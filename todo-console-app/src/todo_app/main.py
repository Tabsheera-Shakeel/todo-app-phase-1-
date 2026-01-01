from __future__ import annotations

from .manager import TaskManager
from .ui import ConsoleUI


def main() -> None:
    mgr = TaskManager()
    ui = ConsoleUI(mgr)
    ui.run()


if __name__ == "__main__":
    main()
