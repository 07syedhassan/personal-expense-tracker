
from database import create_table
from expenses import (
    add_expense,
    view_expenses,
    delete_expense,
    total_expenses
)


def main():
    create_table()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Total Expenses")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")
            date = input("Enter date (YYYY-MM-DD): ")

            add_expense(amount, category, description, date)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_id = int(input("Enter expense ID: "))
            delete_expense(expense_id)

        elif choice == "4":
            total_expenses()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
