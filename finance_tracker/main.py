"""
main.py
Main application for Personal Finance Tracker
"""

from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import FileHandler
from finance_tracker.reports import Reports


class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()
        self.file_handler = FileHandler()
        self.reports = Reports()

        # Load existing expenses
        self.manager.expenses = self.file_handler.load_expenses()

    def run(self):
        while True:
            self.show_menu()

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                self.search_expenses()

            elif choice == "4":
                self.monthly_report()

            elif choice == "5":
                self.category_report()

            elif choice == "6":
                self.export_csv()

            elif choice == "7":
                self.statistics()

            elif choice == "8":
                self.backup_data()

            elif choice == "0":
                self.file_handler.save_expenses(self.manager.expenses)
                print("\nData Saved Successfully.")
                print("Thank You for using Personal Finance Tracker.")
                break

            else:
                print("Invalid Choice!")

    def show_menu(self):
        print("\n" + "=" * 50)
        print("        PERSONAL FINANCE TRACKER")
        print("=" * 50)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expense")
        print("4. Monthly Report")
        print("5. Category Report")
        print("6. Export to CSV")
        print("7. Statistics")
        print("8. Backup Data")
        print("0. Exit")
        print("=" * 50)

    def add_expense(self):
        print("\nAdd New Expense")

        date = input("Date (YYYY-MM-DD): ")
        category = input("Category: ")
        description = input("Description: ")

        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Invalid Amount!")
            return

        self.manager.add_expense(
            date,
            amount,
            category,
            description
        )

        self.file_handler.save_expenses(self.manager.expenses)

        print("Expense Added Successfully!")

    def view_expenses(self):
        expenses = self.manager.get_all_expenses()

        if not expenses:
            print("\nNo Expenses Found.")
            return

        print("\nAll Expenses\n")

        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. {expense}")

    def search_expenses(self):
        keyword = input("Enter category or description: ")

        results = self.manager.search_expenses(keyword)

        if not results:
            print("No Matching Expenses Found.")
            return

        print("\nSearch Results\n")

        for expense in results:
            print(expense)

    def monthly_report(self):
        self.reports.monthly_report(self.manager.expenses)

    def category_report(self):
        self.reports.category_report(self.manager.expenses)

    def export_csv(self):
        self.file_handler.export_csv(self.manager.expenses)
        print("CSV Exported Successfully.")

    def statistics(self):
        self.reports.statistics(self.manager.expenses)

    def backup_data(self):
        self.file_handler.backup(self.manager.expenses)
        print("Backup Created Successfully.")