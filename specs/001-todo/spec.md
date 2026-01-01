# 001 - Todo CLI (in-memory)

Feature: Personal Todo console application (in-memory)

Overview
--------
A simple Python 3.12+ console-based Todo application for personal task management. The app runs in-memory (no persistence) and supports Add, List, Update, Toggle (complete/incomplete), and Delete operations via a free-form CLI.

Requirements
------------
- UI mode: Free-form commands (CLI prompt).
- Task fields:
  - Title: required, max 100 characters, no newline characters.
  - Description: optional, max 300 characters, may contain newlines.
- Core operations:
  1. Add Task: prompt user for Title and Description and create a new task.
  2. List Tasks: display all tasks in a simple ASCII table showing ID, Done marker, and Title.
  3. Update Task: modify title or description by selecting a task by ID. Empty input keeps existing value.
  4. Toggle Task: flip completed/incomplete status for a task by ID (immediate, no confirmation).
  5. Delete Task: permanently remove a task by ID (requires confirmation).
- Ordering: tasks listed by ID (creation order).
- UX: plain ASCII output; always show the task table before input prompts to provide context.

Validation & Error Handling
---------------------------
- Reject empty or whitespace-only titles.
- Reject titles containing newline characters.
- Enforce max lengths for title (100) and description (300).
- Provide clear error messages on invalid input.

Testing & Acceptance
--------------------
- Unit tests for `TodoManager` covering add/list/update/toggle/delete and validation must pass.
- Manual CLI run-through should demonstrate add, list, update, toggle, delete.
- Sample session included below.

Sample session
--------------
> (initial tasks shown)
ID | Done | Title
---|------|------
No tasks.

Command: add
Title: Buy milk
Description: 2 liters
Added task 1.

Command: list
ID | Done | Title
---|------|------
1 | [ ] | Buy milk

Command: update
Task ID to update: 1
New title (enter to keep 'Buy milk'): Buy almond milk
Updated

Command: toggle
Task ID to toggle: 1
Toggled

Command: delete
Task ID to delete: 1
Confirm delete task 1 ('Buy almond milk')? (y/N): y
Deleted

Notes
-----
- Persistence: intentionally in-memory for MVP. File-based persistence can be added later as an enhancement.
- No batch operations in this phase.
