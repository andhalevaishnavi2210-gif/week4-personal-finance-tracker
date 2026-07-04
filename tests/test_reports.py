import unittest

from finance_tracker.reports import Reports
from finance_tracker.expense import Expense


class TestReports(unittest.TestCase):

    def setUp(self):

        self.report = Reports()

        self.expenses = [

            Expense(
                "2026-07-01",
                500,
                "Food",
                "Pizza"
            ),

            Expense(
                "2026-07-02",
                1000,
                "Shopping",
                "Shoes"
            )
        ]

    def test_statistics(self):

        self.report.statistics(
            self.expenses
        )

    def test_category_report(self):

        self.report.category_report(
            self.expenses
        )

    def test_monthly_report(self):

        self.report.monthly_report(
            self.expenses
        )


if __name__ == "__main__":
    unittest.main()