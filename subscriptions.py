from database import get_connection

def add_subscription(user_id, name, amount, frequency, category, start_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO subscriptions (user_id, name, amount, frequency, category, start_date) VALUES (?, ?, ?, ?, ?, ?)",
                   (user_id, name, amount, frequency, category, start_date))
    conn.commit()
    conn.close()
    return "Subscription added successfully!"

def get_subscriptions(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, amount, frequency, category, start_date FROM subscriptions WHERE user_id = ? ORDER BY start_date DESC", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    subscriptions = []
    for row in rows:
        subscriptions.append({
            "id": row[0],
            "name": row[1],
            "amount": row[2],
            "frequency": row[3],
            "category": row[4],
            "start_date": row[5]
        })
    return subscriptions

def delete_subscription(user_id, sub_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM subscriptions WHERE id = ? AND user_id = ?", (sub_id, user_id))
    conn.commit()
    conn.close()
    return "Subscription deleted successfully!"