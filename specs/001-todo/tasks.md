# Tasks for 001 - Todo CLI

This tasks file breaks the feature into small, verifiable implementation steps.

- [ ] **Create core manager**: Implement `TaskManager` with in-memory storage, auto-increment IDs, and methods: `add`, `list`, `get`, `update`, `toggle`, `delete`. Include validation rules (title required, no newlines, lengths).
- [ ] **Add Task model**: Define `Task` as a `dataclasses.dataclass` with `id`, `title`, `description`, `completed` fields and type hints.
- [ ] **Console UI**: Implement `ConsoleUI` that renders the task table and provides the interactive loop (commands: add, list, update, toggle, delete, help, quit). Show the task table at each prompt.
- [ ] **Entry point**: Add `main.py` to initialize `TaskManager` and `ConsoleUI` and run the application.
- [ ] **Unit tests**: Add unit tests for `TaskManager` covering happy paths and validation errors (use `pytest` or `unittest`).
- [ ] **Project scaffold**: Create `todo-console-app` package layout, `pyproject.toml`, and `README.md` with quickstart and test commands.
- [ ] **Run and verify**: Execute the unit tests and perform a manual CLI run-through to validate acceptance criteria.
- [ ] **Spec update**: Ensure `specs/001-todo/spec.md` contains acceptance criteria and a sample session. Update if necessary.
- [ ] **Optional — CI & hooks**: Add `pre-commit` hooks (`black`, `ruff`) and a simple GitHub Actions workflow to run tests and linters on push/PR.

Notes:
- Keep implementation minimal and in-memory for this phase. File-based persistence and batch operations are out of scope.
- Use plain ASCII rendering for the task table; avoid colors or paging.
# Tasks for 001 - Todo CLI

- [ ] Create `TodoManager` core class (add/list/get/update/toggle/delete)
- [ ] Add input validation (title/description constraints)
- [ ] Implement `run_cli()` interactive loop with commands and delete confirmation
- [ ] Add unit tests for `TodoManager`
- [ ] Manual verification: run CLI and perform sample session
- [ ] Document spec and plan in `specs/001-todo`
