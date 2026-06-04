import unittest
import os
from task_manager.core import add_task, load_tasks, delete_task

TEST_FILE = "test_tasks.json"

class TestTaskManager(unittest.TestCase):

    def setUp(self):
        os.environ["TASKS_FILE_PATH"] = TEST_FILE
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def tearDown(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def test_add_task(self):
        task = add_task("Test task", "high")
        tasks = load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(task["description"], "Test task")

    def test_delete_task(self):
        task = add_task("To delete", "low")
        delete_task(task["id"])
        tasks = load_tasks()
        self.assertEqual(len(tasks), 0)

    def test_delete_missing_task_raises(self):
        with self.assertRaises(ValueError):
            delete_task(999)

    def test_id_increments_after_delete(self):
        first_task = add_task("First task", "medium")
        second_task = add_task("Second task", "medium")
        delete_task(first_task["id"])
        third_task = add_task("Third task", "medium")
        self.assertEqual(third_task["id"], second_task["id"] + 1)


if __name__ == "__main__":
    unittest.main()
