from database import get_connection

def bar_chart_expense(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT category, SUM(amount) FROM transactions WHERE type = 'Expense' AND user_id = ? GROUP BY category", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    if rows:
        categories = [row[0] for row in rows]
        amounts = [row[1] for row in rows]
        return {"categories": categories, "amounts": amounts}
    else:
        return {"error": "No expenses recorded yet."}

def pie_chart_expense(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT category, SUM(amount) FROM transactions WHERE type = 'Expense' AND user_id = ? GROUP BY category", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    if rows:
        categories = [row[0] for row in rows]
        amounts = [row[1] for row in rows]
        return {"categories": categories, "amounts": amounts}
    else:
        return {"error": "No expenses recorded yet."}

def line_chart_expense_over_time(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT date, SUM(amount) FROM transactions WHERE type = 'Expense' AND user_id = ? GROUP BY date", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    if rows:
        dates = [row[0] for row in rows]
        amounts = [row[1] for row in rows]
        return {"dates": dates, "amounts": amounts}
    else:
        return {"error": "No expenses recorded yet."}

def stacked_bar_chart_income_expense(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT date, SUM(amount) FROM transactions WHERE type = 'Income' AND user_id = ? GROUP BY date", (user_id,))
    income_rows = cursor.fetchall()

    cursor.execute("SELECT date, SUM(amount) FROM transactions WHERE type = 'Expense' AND user_id = ? GROUP BY date", (user_id,))
    expense_rows = cursor.fetchall()

    conn.close()

    if income_rows and expense_rows:
        income_dates = [row[0] for row in income_rows]
        income_amounts = [row[1] for row in income_rows]
        expense_dates = [row[0] for row in expense_rows]
        expense_amounts = [row[1] for row in expense_rows]
        return {
            "income_dates": income_dates,
            "income_amounts": income_amounts,
            "expense_dates": expense_dates,
            "expense_amounts": expense_amounts
        }
    else:
        return {"error": "Not enough data to generate this chart."}

def histogram_expense_distribution(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT amount FROM transactions WHERE type = 'Expense' AND user_id = ?", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    if rows:
        amounts = [row[0] for row in rows]
        import numpy as np
        hist, bin_edges = np.histogram(amounts, bins=10)
        return {"bins": bin_edges.tolist(), "counts": hist.tolist()}
    else:
        return {"error": "No expenses recorded yet."}


