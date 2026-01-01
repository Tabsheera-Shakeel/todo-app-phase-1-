# Plan for 001 - Todo CLI (Implementation)

Goal
----
Implement a simple, maintainable, in-memory Python 3.12+ Todo console application following an MVC-like pattern. Use `uv` as the project's dependency/project-management placeholder (configuration only); use standard library and minimal dependencies.

Architecture
------------
- `TaskManager` (core): in-memory storage (dict keyed by int ID) and CRUD operations: `add`, `list`, `get`, `update`, `toggle`, `delete`. Performs validation (title required, no newlines, max lengths).
- `ConsoleUI` (presentation): handles `input()`/`print()` interactions, ASCII task table rendering, and command loop. Keeps UI logic separate from core logic.
- `main.py` (entry point): initializes `TaskManager` and `ConsoleUI` and starts the loop.

Data model
----------
- Use `dataclasses.dataclass` for `Task` with typed fields: `id: int`, `title: str`, `description: str`, `completed: bool`.
- IDs: use auto-increment integer (via `itertools.count`) — stable and simple for in-memory usage.

Testing
-------
- Use `pytest` for future TDD adoption. Add a minimal test suite for `TaskManager`.
- Tests validate CRUD behavior and validation rules.

Project layout
--------------
Place implementation under `todo-console-app` package to keep the workspace clean:

todo-app/
├── .specify/
├── specs/
│   └── 001-todo/
│       ├── spec.md
│       └── plan.md  <-- this file
├── history/            <-- artifact folder (created)
└── todo-console-app/
    ├── src/todo_app/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── manager.py
    │   ├── models.py
    │   └── ui.py
    ├── tests/
    ├── pyproject.toml
    └── README.md

Milestones & Tasks
-------------------
1. Core implementation
   - Implement `models.py` with `Task` dataclass.
   - Implement `manager.py` with validation and CRUD.
2. UI implementation
   - Implement `ui.py` with ASCII table rendering and interactive loop (add/list/update/toggle/delete/help/quit).
   - Ensure the table is visible at each prompt and after operations.
3. Entry point
   - Implement `main.py` to wire `TaskManager` and `ConsoleUI`.
4. Testing
   - Add unit tests in `tests/` for `TaskManager` using `pytest` (or `unittest` if preferred).
5. Project files
   - Add `pyproject.toml` with Python requirement (>=3.12) and minimal `tool.uv` placeholder.
   - Add `README.md` with quickstart and test instructions.
6. Verification
   - Run unit tests and perform manual CLI run-through (sample session in `spec.md`).

Acceptance Criteria
-------------------
- `specs/001-todo/spec.md` and `specs/001-todo/plan.md` exist.
- `todo-console-app/src/todo_app/` contains `models.py`, `manager.py`, `ui.py`, `main.py` with the described responsibilities.
- Unit tests for `TaskManager` pass locally (`pytest` or `python -m unittest`).
- Manual CLI run demonstrates: add, list, update, toggle, delete (with delete confirmation).

Notes about `uv`
-----------------
- `uv` is included as a placeholder configuration under `pyproject.toml` to represent your requested dependency/project manager. If you want me to wire a specific tool (e.g., `pip`, `pip-tools`, or a custom `uv` CLI), provide the exact tool details and I'll add install/run instructions.

Risks & Future Enhancements
---------------------------
- Persistence: out-of-scope for this phase; add file-based JSON persistence later.
- Batch operations and search/filter are out-of-scope but can be added as separate tasks.
# Plan for 001 - Todo CLI

Goal
----
Deliver a working in-memory Python 3.12+ CLI Todo application that satisfies the spec and has unit tests for core logic.

Scope
-----
- Implement `TodoManager` core logic with validation and in-memory storage.
- Implement a simple interactive CLI loop that shows tasks and accepts free-form commands.
- Add unit tests for `TodoManager`.

Milestones
----------
1. Core implementation: `TodoManager` with add/list/get/update/toggle/delete and validation.
2. CLI: `run_cli()` loop that displays task table at each prompt and implements commands.
3. Testing: unit tests for `TodoManager` and run verification.
4. Documentation: `spec.md`, `README.md` with quickstart instructions.

Deliverables
------------
- `todo_app.py` (core logic + CLI)
- `tests/test_todo_manager.py` (unit tests)
- `specs/001-todo/spec.md`
- `specs/001-todo/plan.md`

Timeline (suggested)
--------------------
- Day 0: Draft spec and plan (done).
- Day 1: Implement core logic and unit tests.
- Day 2: Add CLI polish and run manual verification.

Risks & Mitigations
-------------------
- Risk: Input validation edge cases — mitigate via robust unit tests.
- Risk: Long-running CLI sessions — out of scope (no persistence or paging yet).

Next steps
----------
- Merge spec into repository and run tests. Consider adding CI and `pre-commit` hooks next.
