# Todo Console App (in-memory)

This is a small Python 3.12+ in-memory Todo console application.

Quickstart (from project root):

```bash
# Install editable package and run
pip install -e ./todo-console-app
python -m todo_app.main

# Or without installing (adds src to PYTHONPATH):
PYTHONPATH=./todo-console-app/src python -m todo_app.main
```

Tests:

```bash
pytest
```
