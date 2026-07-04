"""
file_handler.py

Handles:
- Save expenses to JSON
- Load expenses from JSON
- Export expenses to CSV
- Create backup files
"""

import json
import csv
import os
from datetime import datetime

from finance_tracker.expense import Expense


class FileHandler:

    def __init__(self):
        self.data_folder = "data"
        self.backup_folder = os.path.join(self.data_folder, "backup")
        self.export_folder = os.path.join(self.data_folder, "exports")

        self.json_file = os.path.join(
            self.data_folder,
            "expenses.json"
        )

        # Create folders if they don't exist
        os.makedirs(self.data_folder, exist_ok=True)
        os.makedirs(self.backup_folder, exist_ok=True)
        os.makedirs(self.export_folder, exist_ok=True)

    # ----------------------------
    # Save Expenses
    # ----------------------------
    def save_expenses(self, expenses):
        """
        Save all expenses into JSON file.
        """

        try:

            data = []

            for expense in expenses:
                data.append(expense.to_dict())

            with open(self.json_file, "w", encoding="utf-8") as file:
                json.dump(
                    data,
                    file,
                    indent=4
                )

        except Exception as e:
            print("Error Saving File:", e)

    # ----------------------------
    # Load Expenses
    # ----------------------------
    def load_expenses(self):
        """
        Load expenses from JSON file.
        """

        expenses = []

        try:

            if not os.path.exists(self.json_file):
                return expenses

            with open(self.json_file, "r", encoding="utf-8") as file:

                data = json.load(file)

                for item in data:
                    expenses.append(
                        Expense.from_dict(item)
                    )

        except json.JSONDecodeError:
            print("JSON File is Corrupted.")

        except Exception as e:
            print("Error Loading File:", e)

        return expenses

    # ----------------------------
    # Export CSV
    # ----------------------------
    def export_csv(self, expenses):
        """
        Export expenses into CSV file.
        """

        filename = os.path.join(
            self.export_folder,
            "expenses.csv"
        )

        try:

            with open(
                filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as csvfile:

                writer = csv.writer(csvfile)

                writer.writerow(
                    [
                        "Date",
                        "Amount",
                        "Category",
                        "Description"
                    ]
                )

                for expense in expenses:

                    writer.writerow(
                        [
                            expense.date,
                            expense.amount,
                            expense.category,
                            expense.description
                        ]
                    )

            print("CSV Exported Successfully.")

        except Exception as e:
            print("CSV Export Failed:", e)

    # ----------------------------
    # Backup
    # ----------------------------
    def backup(self, expenses):
        """
        Create backup JSON file.
        """

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = os.path.join(
            self.backup_folder,
            f"backup_{timestamp}.json"
        )

        try:

            data = []

            for expense in expenses:
                data.append(expense.to_dict())

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    indent=4
                )

            print("Backup Created Successfully.")

        except Exception as e:
            print("Backup Failed:", e)

    # ----------------------------
    # Restore Backup
    # ----------------------------
    def restore_backup(self, backup_file):
        """
        Restore data from backup file.
        """

        try:

            with open(
                backup_file,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            expenses = []

            for item in data:
                expenses.append(
                    Expense.from_dict(item)
                )

            self.save_expenses(expenses)

            print("Backup Restored Successfully.")

            return expenses

        except Exception as e:
            print("Restore Failed:", e)
            return []

    # ----------------------------
    # Delete JSON File
    # ----------------------------
    def delete_data(self):
        """
        Delete expenses.json file.
        """

        try:

            if os.path.exists(self.json_file):
                os.remove(self.json_file)
                print("Data Deleted Successfully.")

        except Exception as e:
            print("Delete Failed:", e)

    # ----------------------------
    # Check File Exists
    # ----------------------------
    def file_exists(self):
        """
        Check whether expenses.json exists.
        """

        return os.path.exists(self.json_file)