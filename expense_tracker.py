import json
import os

FILE_NAME = "expenses.json"


def load_data():
    """Load expense data from JSON file."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_data(expenses):
    """Save expense data to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    category = input("Enter category: ").strip().title()

    try:
        amount = float(input("Enter amount (₹): "))
    except ValueError:
        print("Invalid amount entered.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expenses[category] = expenses.get(category, 0) + amount
    save_data(expenses)

    print("Expense added successfully.")


def view_total(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    total = sum(expenses.values())
    print(f"Total Expense: ₹{total:.2f}")


def view_categorywise(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nCategory-wise Expenses:")
    print("-" * 30)

    for category, amount in expenses.items():
        print(f"{category:<15} ₹{amount:.2f}")


def highest_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    category = max(expenses, key=expenses.get)

    print(
        f"Highest Spending Category: "
        f"{category} (₹{expenses[category]:.2f})"
    )


def edit_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    category = input("Enter category to edit: ").strip().title()

    if category not in expenses:
        print("Category not found.")
        return

    try:
        amount = float(input("Enter new amount (₹): "))
    except ValueError:
        print("Invalid amount entered.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expenses[category] = amount
    save_data(expenses)

    print("Expense updated successfully.")


def delete_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    category = input("Enter category to delete: ").strip().title()

    if category not in expenses:
        print("Category not found.")
        return

    del expenses[category]
    save_data(expenses)

    print("Expense deleted successfully.")


def sort_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    sorted_expenses = sorted(
        expenses.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nExpenses (Highest to Lowest):")
    print("-" * 30)

    for category, amount in sorted_expenses:
        print(f"{category:<15} ₹{amount:.2f}")


def main():
    expenses = load_data()

    print("Welcome to Expense Tracker")

    while True:
        print("\n===== MENU =====")
        print("1. Add Expense")
        print("2. View Total Expense")
        print("3. View Category-wise Expense")
        print("4. Highest Expense Category")
        print("5. Edit Expense")
        print("6. Delete Expense")
        print("7. Sort Expenses")
        print("8. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            add_expense(expenses)

        elif choice == 2:
            view_total(expenses)

        elif choice == 3:
            view_categorywise(expenses)

        elif choice == 4:
            highest_expense(expenses)

        elif choice == 5:
            edit_expense(expenses)

        elif choice == 6:
            delete_expense(expenses)

        elif choice == 7:
            sort_expenses(expenses)

        elif choice == 8:
            print("Thank you for using Expense Tracker.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()