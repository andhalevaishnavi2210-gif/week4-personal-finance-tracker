"""
utils.py

Utility functions used throughout the
Personal Finance Tracker application.
"""

from datetime import datetime


def validate_date(date):
    """
    Validate date format (YYYY-MM-DD)
    """

    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True

    except ValueError:
        return False


def validate_amount(amount):
    """
    Validate amount entered by user.
    """

    try:
        amount = float(amount)

        if amount <= 0:
            return False

        return True

    except ValueError:
        return False


def validate_category(category):
    """
    Check category is not empty.
    """

    if category.strip() == "":
        return False

    return True


def validate_description(description):
    """
    Check description is not empty.
    """

    if description.strip() == "":
        return False

    return True


def format_currency(amount):
    """
    Return formatted currency.
    """

    return f"₹{amount:.2f}"


def print_heading(title):
    """
    Print formatted heading.
    """

    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def pause():
    """
    Wait until user presses Enter.
    """

    input("\nPress Enter to continue...")


def get_valid_amount():
    """
    Ask user until valid amount is entered.
    """

    while True:

        amount = input("Enter Amount: ")

        if validate_amount(amount):
            return float(amount)

        print("Invalid Amount! Try Again.")


def get_valid_date():
    """
    Ask user until valid date is entered.
    """

    while True:

        date = input("Enter Date (YYYY-MM-DD): ")

        if validate_date(date):
            return date

        print("Invalid Date Format!")


def get_valid_category():
    """
    Ask user until category is entered.
    """

    while True:

        category = input("Enter Category: ").strip()

        if validate_category(category):
            return category.title()

        print("Category cannot be empty.")


def get_valid_description():
    """
    Ask user until description is entered.
    """

    while True:

        description = input("Enter Description: ").strip()

        if validate_description(description):
            return description

        print("Description cannot be empty.")


def calculate_total(expenses):
    """
    Calculate total expenses.
    """

    total = 0

    for expense in expenses:
        total += expense.amount

    return total


def count_expenses(expenses):
    """
    Count total expenses.
    """

    return len(expenses)


def find_highest(expenses):
    """
    Return highest expense.
    """

    if not expenses:
        return None

    return max(expenses, key=lambda expense: expense.amount)


def find_lowest(expenses):
    """
    Return lowest expense.
    """

    if not expenses:
        return None

    return min(expenses, key=lambda expense: expense.amount)


def separator():
    """
    Print separator line.
    """

    print("-" * 50)


def welcome():
    """
    Welcome message.
    """

    print("=" * 60)
    print("      PERSONAL FINANCE TRACKER")
    print("=" * 60)


def goodbye():
    """
    Exit message.
    """

    print("=" * 60)
    print("Thank You For Using Finance Tracker")
    print("=" * 60)