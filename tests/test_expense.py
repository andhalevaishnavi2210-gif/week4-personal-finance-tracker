import unittest
from finance_tracker.expense import Expense


class TestExpense(unittest.TestCase):

    def test_create_expense(self):
        expense = Expense(
            "2026-07-04",
            500,
            "Food",
            "Pizza"
        )

        self.assertEqual(expense.amount, 500)
        self.assertEqual(expense.category, "Food")
        self.assertEqual(expense.description, "Pizza")

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Expense(
                "2026-07-04",
                -100,
                "Food",
                "Pizza"
            )

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            Expense(
                "04-07-2026",
                100,
                "Food",
                "Pizza"
            )


if __name__ == "__main__":
    unittest.main()