from database import connect
from datetime import datetime

def add_expense(amount, category, description):
    conn = connect()
    cursor = conn.cursor()

    date = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "INSERT INTO expenses (amount, category, date, description) VALUES (?, ?, ?, ?)",
        (amount, category, date, description)
    )

    conn.commit()
    conn.close()
    print("✅ Expense added successfully!")


def view_expenses():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()


def delete_expense(expense_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()

    conn.close()
    print("🗑️ Expense deleted!")


def monthly_summary():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    rows = cursor.fetchall()

    print("\n📊 Expense Summary:")
    for row in rows:
        print(f"{row[0]}: ₹{row[1]}")

    conn.close()