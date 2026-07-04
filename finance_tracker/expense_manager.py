"""
expense_manager.py

Manages all expense records.
"""

from finance_tracker.expense import Expense


class ExpenseManager:
    """
    Handles adding, removing, searching,
    and managing expenses.
    """

    def __init__(self):
        self.expenses = []

    def add_expense(self, date, amount, category, description):
        """
        Add a new expense.
        """
        expense = Expense(
            date,
            amount,
            category,
            description
        )

        self.expenses.append(expense)

    def get_all_expenses(self):
        """
        Return all expenses.
        """
        return self.expenses

    def remove_expense(self, index):
        """
        Remove expense using index.
        """

        if 0 <= index < len(self.expenses):
            removed = self.expenses.pop(index)
            return removed

        return None

    def search_expenses(self, keyword):
        """
        Search expenses by category
        or description.
        """

        keyword = keyword.lower()

        results = []

        for expense in self.expenses:

            if (
                keyword in expense.category.lower()
                or
                keyword in expense.description.lower()
            ):
                results.append(expense)

        return results

    def filter_by_category(self, category):
        """
        Return expenses of one category.
        """

        category = category.lower()

        filtered = []

        for expense in self.expenses:

            if expense.category.lower() == category:
                filtered.append(expense)

        return filtered

    def filter_by_month(self, month):
        """
        Filter expenses by month.

        Example:
        2026-07
        """

        filtered = []

        for expense in self.expenses:

            if expense.date.startswith(month):
                filtered.append(expense)

        return filtered

    def total_expense(self):
        """
        Calculate total expenses.
        """

        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total

    def highest_expense(self):
        """
        Return highest expense.
        """

        if not self.expenses:
            return None

        return max(
            self.expenses,
            key=lambda expense: expense.amount
        )

    def lowest_expense(self):
        """
        Return lowest expense.
        """

        if not self.expenses:
            return None

        return min(
            self.expenses,
            key=lambda expense: expense.amount
        )

    def category_summary(self):
        """
        Total spending by category.
        """

        summary = {}

        for expense in self.expenses:

            category = expense.category

            if category not in summary:
                summary[category] = 0

            summary[category] += expense.amount

        return summary

    def clear_all(self):
        """
        Remove all expenses.
        """

        self.expenses.clear()