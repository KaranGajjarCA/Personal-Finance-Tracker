import sqlite3
from database import get_connection

def add_income(user_id, category, amount, transaction_date=None):
    conn = get_connection()
    cursor = conn.cursor()

    if transaction_date:
        cursor.execute("INSERT INTO transactions (user_id, type, category, amount, date) VALUES (?, ?, ?, ?, ?)",
                       (user_id, "Income", category, amount, transaction_date))
    else:
        cursor.execute("INSERT INTO transactions (user_id, type, category, amount) VALUES (?, ?, ?, ?)",
                       (user_id, "Income", category, amount))
    conn.commit()
    conn.close()

    return "Income added successfully!"

def add_expense(user_id, category, amount, receipt_path=None, shared_with=None, transaction_date=None):
    conn = get_connection()
    cursor = conn.cursor()

    if transaction_date:
        cursor.execute("INSERT INTO transactions (user_id, type, category, amount, receipt_path, shared_with, date) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (user_id, "Expense", category, amount, receipt_path, shared_with, transaction_date))
    else:
        cursor.execute("INSERT INTO transactions (user_id, type, category, amount, receipt_path, shared_with) VALUES (?, ?, ?, ?, ?, ?)",
                       (user_id, "Expense", category, amount, receipt_path, shared_with))
    conn.commit()
    conn.close()

    return "Expense added successfully!"

def view_summary(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Income' AND user_id = ?", (user_id,))
    total_income = cursor.fetchone()[0] or 0.0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Expense' AND user_id = ?", (user_id,))
    total_expenses = cursor.fetchone()[0] or 0.0

    balance = total_income - total_expenses

    conn.close()

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance
    }

def get_all_transactions(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, type, category, amount, receipt_path, shared_with, date FROM transactions WHERE user_id = ? ORDER BY date DESC", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    transactions = []
    for row in rows:
        # Format date for display
        date_str = row[6]
        if isinstance(date_str, str):
            # Parse and format
            try:
                from datetime import datetime
                parsed_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                formatted_date = parsed_date.strftime('%B %d, %Y')
            except:
                formatted_date = date_str
        else:
            formatted_date = str(date_str)

        transactions.append({
            "id": row[0],
            "type": row[1],
            "category": row[2],
            "amount": row[3],
            "receipt_path": row[4],
            "shared_with": row[5],
            "date": formatted_date,
            "raw_date": row[6]  # Keep original for sorting
        })
    return transactions
