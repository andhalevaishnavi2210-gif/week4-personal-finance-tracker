import unittest
import os

from finance_tracker.file_handler import FileHandler
from finance_tracker.expense import Expense


class TestFileHandler(unittest.TestCase):

    def setUp(self):
        self.handler = FileHandler()

    def test_save_and_load(self):

        expenses = [
            Expense(
                "2026-07-04",
                500,
                "Food",
                "Pizza"
            )
        ]

        self.handler.save_expenses(expenses)

        loaded = self.handler.load_expenses()

        self.assertEqual(len(loaded), 1)

        self.assertEqual(
            loaded[0].category,
            "Food"
        )

    def test_file_exists(self):

        self.assertTrue(
            os.path.exists(
                self.handler.json_file
            )
        )


if __name__ == "__main__":
    unittest.main()