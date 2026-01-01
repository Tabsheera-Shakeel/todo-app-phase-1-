import unittest

from todo_app import TodoManager, Task


class TestTodoManager(unittest.TestCase):
    def setUp(self) -> None:
        self.m = TodoManager()

    def test_add_and_list(self):
        t1 = self.m.add_task("Buy milk", "2 liters")
        t2 = self.m.add_task("Write report", "Due Monday")
        tasks = self.m.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)

    def test_add_invalid_title_empty(self):
        with self.assertRaises(ValueError):
            self.m.add_task("   ", "desc")

    def test_add_invalid_title_newline(self):
        with self.assertRaises(ValueError):
            self.m.add_task("Bad\nTitle", "desc")

    def test_title_max_length(self):
        ok = "x" * 100
        self.m.add_task(ok, "d")
        too_long = "x" * 101
        with self.assertRaises(ValueError):
            self.m.add_task(too_long, "d")

    def test_description_max_length(self):
        long_desc = "a" * 301
        with self.assertRaises(ValueError):
            self.m.add_task("Title", long_desc)

    def test_update_keep_existing(self):
        self.m.add_task("A", "b")
        updated = self.m.update_task(1, title=None, description=None)
        self.assertTrue(updated)
        t = self.m.get_task(1)
        self.assertEqual(t.title, "A")

    def test_update_validation(self):
        self.m.add_task("A", "b")
        with self.assertRaises(ValueError):
            self.m.update_task(1, title="")

    def test_toggle_and_delete(self):
        self.m.add_task("A", "b")
        self.m.add_task("B", "c")
        self.assertTrue(self.m.toggle_task(2))
        self.assertTrue(self.m.get_task(2).completed)
        self.assertTrue(self.m.delete_task(1))
        self.assertIsNone(self.m.get_task(1))


if __name__ == "__main__":
    unittest.main()
