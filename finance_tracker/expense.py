"""
expense.py

This module contains the Expense class.
It represents a single expense record.
"""

from datetime import datetime


class Expense:
    """
    Represents a single expense.
    """

    def __init__(self, date, amount, category, description):
        self.date = self.validate_date(date)
        self.amount = self.validate_amount(amount)
        self.category = category.strip().title()
        self.description = description.strip()

    def validate_date(self, date):
        """
        Validate date format (YYYY-MM-DD)
        """
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            raise ValueError(
                "Invalid date format! Use YYYY-MM-DD."
            )

    def validate_amount(self, amount):
        """
        Validate expense amount
        """
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

            return amount

        except ValueError:
            raise ValueError(
                "Amount must be greater than zero."
            )

    def to_dict(self):
        """
        Convert object into dictionary
        """

        return {
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create Expense object from dictionary
        """

        return cls(
            data["date"],
            data["amount"],
            data["category"],
            data["description"]
        )

    def __str__(self):
        """
        Display expense in readable format
        """

        return (
            f"Date: {self.date} | "
            f"Amount: ₹{self.amount:.2f} | "
            f"Category: {self.category} | "
            f"Description: {self.description}"
        )