from database import get_connection

def set_goal(user_id, goal_amount, target_date=None):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT OR REPLACE INTO savings_goal (user_id, goal_amount, target_date) VALUES (?, ?, ?)", (user_id, goal_amount, target_date))
    conn.commit()
    conn.close()

    return f"Savings goal of ${goal_amount} set successfully!"

def get_goal(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT goal_amount, target_date FROM savings_goal WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {"goal_amount": row[0], "target_date": row[1]}
    return None

def calculate_savings_plan(user_id, current_balance):
    goal = get_goal(user_id)
    if not goal or not goal['target_date']:
        return None

    from datetime import datetime, date
    target = datetime.strptime(goal['target_date'], '%Y-%m-%d').date()
    today = date.today()

    if target <= today:
        return {"message": "Target date has passed!", "status": "expired"}

    days_remaining = (target - today).days
    months_remaining = max(1, days_remaining // 30)
    amount_needed = goal['goal_amount'] - current_balance

    if amount_needed <= 0:
        return {"message": "Goal already achieved!", "status": "achieved"}

    monthly_savings = amount_needed / months_remaining

    return {
        "amount_needed": amount_needed,
        "days_remaining": days_remaining,
        "months_remaining": months_remaining,
        "monthly_savings": monthly_savings,
        "status": "active"
    }

def track_savings_progress(user_id, balance):
    goal = get_goal(user_id)
    if not goal:
        return "No savings goal set."

    goal_amount = goal['goal_amount']
    remaining = goal_amount - balance
    if remaining > 0:
        return f"You need to save ${remaining:.2f} more to reach your goal of ${goal_amount:.2f}."
    else:
        return f"Congratulations! You've reached your savings goal of ${goal_amount:.2f}!"