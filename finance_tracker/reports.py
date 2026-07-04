"""
reports.py

Generates reports and statistics for the
Personal Finance Tracker.
"""

from collections import defaultdict


class Reports:

    def monthly_report(self, expenses):
        """
        Display month-wise expense summary.
        """

        if not expenses:
            print("\nNo expenses found.")
            return

        monthly = defaultdict(float)

        for expense in expenses:
            month = expense.date[:7]  # YYYY-MM
            monthly[month] += expense.amount

        print("\n" + "=" * 45)
        print("        MONTHLY REPORT")
        print("=" * 45)

        for month, total in monthly.items():
            print(f"{month} : ₹{total:.2f}")

    # -------------------------------------------------

    def category_report(self, expenses):
        """
        Display category-wise expenses.
        """

        if not expenses:
            print("\nNo expenses found.")
            return

        category = defaultdict(float)

        for expense in expenses:
            category[expense.category] += expense.amount

        print("\n" + "=" * 45)
        print("      CATEGORY REPORT")
        print("=" * 45)

        for cat, total in category.items():
            print(f"{cat:<20} ₹{total:.2f}")

    # -------------------------------------------------

    def statistics(self, expenses):
        """
        Display complete statistics.
        """

        if not expenses:
            print("\nNo expenses found.")
            return

        total = sum(exp.amount for exp in expenses)

        average = total / len(expenses)

        highest = max(expenses, key=lambda exp: exp.amount)

        lowest = min(expenses, key=lambda exp: exp.amount)

        print("\n" + "=" * 50)
        print("          EXPENSE STATISTICS")
        print("=" * 50)

        print(f"Total Expenses      : {len(expenses)}")
        print(f"Total Amount        : ₹{total:.2f}")
        print(f"Average Expense     : ₹{average:.2f}")

        print("\nHighest Expense")
        print("---------------------------")
        print(highest)

        print("\nLowest Expense")
        print("---------------------------")
        print(lowest)

    # -------------------------------------------------

    def expense_trend(self, expenses):
        """
        Show expenses in date order.
        """

        if not expenses:
            print("\nNo expenses found.")
            return

        print("\n" + "=" * 50)
        print("          EXPENSE TREND")
        print("=" * 50)

        sorted_expenses = sorted(
            expenses,
            key=lambda exp: exp.date
        )

        for expense in sorted_expenses:
            print(
                f"{expense.date}  ₹{expense.amount:.2f}"
            )

    # -------------------------------------------------

    def text_chart(self, expenses):
        """
        Display category chart using stars.
        """

        if not expenses:
            print("\nNo expenses found.")
            return

        category = defaultdict(float)

        for expense in expenses:
            category[expense.category] += expense.amount

        print("\n" + "=" * 50)
        print("        CATEGORY CHART")
        print("=" * 50)

        for cat, total in category.items():

            stars = "*" * int(total / 100)

            print(f"{cat:<15} {stars} ₹{total:.2f}")

    # -------------------------------------------------

    def budget_status(self, expenses, budget):
        """
        Compare total expenses with budget.
        """

        total = sum(exp.amount for exp in expenses)

        print("\n" + "=" * 50)
        print("          BUDGET STATUS")
        print("=" * 50)

        print(f"Budget        : ₹{budget:.2f}")
        print(f"Spent         : ₹{total:.2f}")

        if total > budget:
            print("Status        : Budget Exceeded")
            print(f"Exceeded By   : ₹{total-budget:.2f}")

        else:
            print("Status        : Within Budget")
            print(f"Remaining     : ₹{budget-total:.2f}")

    # -------------------------------------------------

    def search_report(self, expenses, keyword):
        """
        Search by category or description.
        """

        keyword = keyword.lower()

        results = []

        for expense in expenses:

            if (
                keyword in expense.category.lower()
                or
                keyword in expense.description.lower()
            ):
                results.append(expense)

        print("\n" + "=" * 50)
        print("          SEARCH RESULTS")
        print("=" * 50)

        if not results:
            print("No matching expense found.")
            return

        for expense in results:
            print(expense)

    # -------------------------------------------------

    def summary(self, expenses):
        """
        Display quick summary.
        """

        if not expenses:
            print("No Data Available")
            return

        total = sum(exp.amount for exp in expenses)

        print("\n" + "=" * 45)
        print("          SUMMARY")
        print("=" * 45)

        print(f"Total Records : {len(expenses)}")
        print(f"Total Amount  : ₹{total:.2f}")