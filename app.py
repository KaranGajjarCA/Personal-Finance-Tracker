from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session, send_from_directory
from datetime import datetime, date
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
import sqlite3
import tracker
import savings
import visualization
import subscriptions
import database

def get_subscription_notifications(user_id):
    subs = subscriptions.get_subscriptions(user_id)
    notifications = []
    today = date.today()
    for sub in subs:
        start = datetime.strptime(sub['start_date'], '%Y-%m-%d').date()
        if sub['frequency'] == 'monthly':
            # Check if today is the renewal day
            if today.day == start.day and today >= start:
                notifications.append(f"Your {sub['name']} subscription renews today!")
        elif sub['frequency'] == 'yearly':
            # Check if today is the renewal date
            if today.day == start.day and today.month == start.month and today >= start:
                notifications.append(f"Your {sub['name']} subscription renews today!")
    return notifications

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, id, username):
        self.id = id
        self.username = username

@login_manager.user_loader
def load_user(user_id):
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return User(row[0], row[1])
    return None

@app.route('/')
@login_required
def index():
    data = tracker.view_summary(current_user.id)
    goal = savings.get_goal(current_user.id)
    progress_message = savings.track_savings_progress(current_user.id, data['balance']) if goal else None
    savings_plan = savings.calculate_savings_plan(current_user.id, data['balance']) if goal else None
    return render_template('index.html', data=data, goal=goal, progress_message=progress_message, savings_plan=savings_plan)

@app.route('/add_income', methods=['GET', 'POST'])
@login_required
def add_income():
    today = date.today().isoformat()
    if request.method == 'POST':
        category = request.form['category']
        amount = float(request.form['amount'])
        transaction_date = request.form.get('date')
        message = tracker.add_income(current_user.id, category, amount, transaction_date)
        return render_template('add_income.html', message=message, today=today)
    return render_template('add_income.html', today=today)

@app.route('/add_expense', methods=['GET', 'POST'])
@login_required
def add_expense():
    today = date.today().isoformat()
    if request.method == 'POST':
        category = request.form['category']
        amount = float(request.form['amount'])
        file = request.files.get('receipt')
        receipt_path = None
        if file and file.filename:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            receipt_path = filepath
        shared_with = request.form.get('shared_with') if request.form.get('is_shared') else None
        transaction_date = request.form.get('date')
        message = tracker.add_expense(current_user.id, category, amount, receipt_path, shared_with, transaction_date)
        return render_template('add_expense.html', message=message, today=today)
    return render_template('add_expense.html', today=today)

@app.route('/activity')
@login_required
def activity():
    transactions = tracker.get_all_transactions(current_user.id)
    return render_template('activity.html', transactions=transactions)

@app.route('/subscriptions', methods=['GET', 'POST'])
@login_required
def manage_subscriptions():
    if request.method == 'POST':
        name = request.form['name']
        amount = float(request.form['amount'])
        frequency = request.form['frequency']
        category = request.form['category']
        start_date = request.form['start_date']
        message = subscriptions.add_subscription(current_user.id, name, amount, frequency, category, start_date)
        flash(message)
        return redirect(url_for('manage_subscriptions'))
    subs = subscriptions.get_subscriptions(current_user.id)
    return render_template('subscriptions.html', subscriptions=subs)

@app.route('/delete_subscription/<int:sub_id>')
@login_required
def delete_subscription(sub_id):
    message = subscriptions.delete_subscription(current_user.id, sub_id)
    flash(message)
    return redirect(url_for('manage_subscriptions'))

@app.route('/set_goal', methods=['GET', 'POST'])
@login_required
def set_goal():
    if request.method == 'POST':
        goal_amount = float(request.form['goal_amount'])
        target_date = request.form.get('target_date')
        message = savings.set_goal(current_user.id, goal_amount, target_date)

    # Get current goal and balance
    goal = savings.get_goal(current_user.id)
    balance_data = tracker.view_summary(current_user.id)
    balance = balance_data['balance']
    progress_message = savings.track_savings_progress(current_user.id, balance)
    savings_plan = savings.calculate_savings_plan(current_user.id, balance)

    return render_template('set_goal.html', goal=goal, balance=balance, progress_message=progress_message, savings_plan=savings_plan)

@app.route('/api/bar_chart')
@login_required
def api_bar_chart():
    data = visualization.bar_chart_expense(current_user.id)
    return jsonify(data)

@app.route('/api/pie_chart')
@login_required
def api_pie_chart():
    data = visualization.pie_chart_expense(current_user.id)
    return jsonify(data)

@app.route('/api/line_chart')
@login_required
def api_line_chart():
    data = visualization.line_chart_expense_over_time(current_user.id)
    return jsonify(data)

@app.route('/api/stacked_chart')
@login_required
def api_stacked_chart():
    data = visualization.stacked_bar_chart_income_expense(current_user.id)
    return jsonify(data)

@app.route('/api/histogram')
@login_required
def api_histogram():
    data = visualization.histogram_expense_distribution(current_user.id)
    return jsonify(data)

@app.route('/api/total_income')
@login_required
def api_total_income():
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Income' AND user_id = ?", (current_user.id,))
    total = cursor.fetchone()[0] or 0.0
    conn.close()
    return jsonify({"total_income": total})

@app.route('/visualize')
@login_required
def visualize():
    return render_template('visualize.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        conn = database.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
            conn.commit()
            flash('Registration successful! Please log in.')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists.')
        finally:
            conn.close()
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        conn.close()

        if row and check_password_hash(row[1], password):
            user = User(row[0], username)
            login_user(user)
            # Check for subscription notifications
            notifications = get_subscription_notifications(user.id)
            for note in notifications:
                flash(note, 'info')
            return redirect(url_for('index'))
        flash('Invalid username or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/uploads/<filename>')
@login_required
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    database.initialize_database()
    app.run(debug=True)