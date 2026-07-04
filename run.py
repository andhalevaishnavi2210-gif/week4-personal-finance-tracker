"""
run.py
Entry point for the Personal Finance Tracker application.
"""

from finance_tracker.main import FinanceTracker


def main():
    """
    Create FinanceTracker object and start the program.
    """
    app = FinanceTracker()
    app.run()


if __name__ == "__main__":
    main()