
import json
from pathlib import Path


class ExpenseTracker:

    def __init__(self):
        self.file_path = Path(__file__).with_name("expenses.json")
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print("Warning: Expense file is corrupted. Starting fresh.")
            return []

    def save_expenses(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, name, amount, category):
        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        self.expenses.append(expense)
        self.save_expenses()

        print("Expense added and saved successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        print("\n--- Your Expenses ---")

        for expense in self.expenses:
            print(
                expense["name"],
                "| Rs.", expense["amount"],
                "|", expense["category"]
            )

    def total_spending(self):
        total = sum(expense["amount"] for expense in self.expenses)
        print("Total spending: Rs.", total)

    def category_summary(self):
        summary = {}

        for expense in self.expenses:
            category = expense["category"]
            amount = expense["amount"]

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

        print("\n--- Category Summary ---")

        for category, amount in summary.items():
            print(category, ": Rs.", amount)


def main():

    tracker = ExpenseTracker()

    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spending")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":
                name = input("Expense name: ").strip()
                amount = float(input("Amount: "))
                category = input("Category: ").strip()

                if amount <= 0:
                    print("Amount must be positive.")
                    continue

                if not name or not category:
                    print("Name and category cannot be empty.")
                    continue

                tracker.add_expense(name, amount, category)

            elif choice == "2":
                tracker.view_expenses()

            elif choice == "3":
                tracker.total_spending()

            elif choice == "4":
                tracker.category_summary()

            elif choice == "5":
                print("Thank you for using Expense Tracker!")
                break

            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()
