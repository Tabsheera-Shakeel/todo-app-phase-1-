import sys
import os

# Ensure package src is on path when tests are run from project root
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from todo_app.manager import TaskManager


def test_add_and_list():
    m = TaskManager()
    m.add("A", "b")
    m.add("B", "c")
    tasks = m.list()
    assert len(tasks) == 2


def test_validation():
    m = TaskManager()
    try:
        m.add("", "d")
    except ValueError:
        pass
    else:
        raise AssertionError("Empty title should raise")
