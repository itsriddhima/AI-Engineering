
class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def add_expense(self, name, amount, category):
        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        self.expenses.append(expense)
        print("Expense added successfully!")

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
        total = 0

        for expense in self.expenses:
            total += expense["amount"]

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
            name = input("Expense name: ")
            amount = float(input("Amount: "))
            category = input("Category: ")

            if amount <= 0:
                print("Amount must be positive.")
                continue

            if not name.strip() or not category.strip():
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
