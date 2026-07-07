import sqlite3
"""
Author:Daphne Purcell
Useing SQLite to store and manage expenses.
updating data deleting data, using aggregate functions

"""

connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

#if the table doesn't exist:
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    amount REAL,
    date TEXT,
    notes TEXT
)
""")

connection.commit()


def show_menu():
    print()
    print("Expense Tracker")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Update expense")
    print("4. Delete expense")
    print("5. Show spending summary")
    print("6. Quit")


def add_expense():
    print()
    print("Add Expense")

    name = input("Expense name: ")
    category = input("Category: ")
    amount = input("Amount: ")
    date = input("Date (YYYY-MM-DD): ")
    notes = input("Notes: ")

    if name == "" or category == "" or amount == "" or date == "":
        print("What is the name, category, amount, and date.")
        return

    try:
        amount = float(amount)
    except ValueError:
        print("Amount needs to be a number.")
        return

    # adding expense to database
    cursor.execute("""
    INSERT INTO expenses (name, category, amount, date, notes)
    VALUES (?, ?, ?, ?, ?)
    """, (name, category, amount, date, notes))

    connection.commit()
    print("Expense added.")


def view_expenses():
    print()
    print("All Expenses")

    # get expenses 
    cursor.execute("""
    SELECT id, name, category, amount, date, notes
    FROM expenses
    """)

    expenses = cursor.fetchall()

    if len(expenses) == 0:
        print("No expenses found.")
        return

    for expense in expenses:
        print()
        print("ID:", expense[0])
        print("Name:", expense[1])
        print("Category:", expense[2])
        print("Amount: $", expense[3])
        print("Date:", expense[4])
        print("Notes:", expense[5])


def update_expense():
    view_expenses()

    print()
    expense_id = input("Enter the ID of the expense to update: ")

    name = input("New expense name: ")
    category = input("New category: ")
    amount = input("New amount: ")
    date = input("New date (YYYY-MM-DD): ")
    notes = input("New notes: ")

    if name == "" or category == "" or amount == "" or date == "":
        print("Please fill out the name, category, amount, and date.")
        return

    try:
        amount = float(amount)
    except ValueError:
        print("Amount needs to be a number.")
        return

    # row must match ID
    cursor.execute("""
    UPDATE expenses
    SET name = ?, category = ?, amount = ?, date = ?, notes = ?
    WHERE id = ?
    """, (name, category, amount, date, notes, expense_id))

    connection.commit()

    if cursor.rowcount == 0:
        print("No expense found with that ID.")
    else:
        print("Expense updated.")


def delete_expense():
    view_expenses()

    print()
    expense_id = input("Enter the ID of the expense to delete: ")

    # delete if it matches the id
    cursor.execute("""
    DELETE FROM expenses
    WHERE id = ?
    """, (expense_id,))

    connection.commit()

    if cursor.rowcount == 0:
        print("No expense found with that ID.")
    else:
        print("Expense deleted.")


def show_summary():
    print()
    print("Spending Summary")

    # adds all of the expense amounts
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    # finds the average expense amoun
    cursor.execute("SELECT AVG(amount) FROM expenses")
    average = cursor.fetchone()[0]

    if total is None:
        total = 0

    if average is None:
        average = 0

    print("Total spending: $", round(total, 2))
    print("Average expense: $", round(average, 2))


running = True

while running:
    show_menu()

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        update_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        show_summary()
    elif choice == "6":
        running = False
        print("Goodbye!")
    else:
        print("Please choose a number from 1 to 6.")

connection.close()