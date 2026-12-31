
from database import create_connection


def add_expense(amount, category, description, date):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO expenses
        (amount, category, description, date)
        VALUES (?, ?, ?, ?)""",
        (amount, category, description, date)
    )

    connection.commit()
    connection.close()

    print("Expense added successfully!")


def view_expenses():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    connection.close()

    for expense in expenses:
        print(expense)


def delete_expense(expense_id):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()

    print("Expense deleted successfully!")


def total_expenses():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    connection.close()

    print("Total expenses:", total if total else 0)
