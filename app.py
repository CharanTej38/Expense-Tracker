import sqlite3
import calendar
import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, amount REAL NOT NULL, category TEXT NOT NULL)')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET'])
def index():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses').fetchall()
    conn.close()

    budget = 20000.00
    total_expenses = sum([exp['amount'] for exp in expenses])
    remaining_budget = budget - total_expenses

    now = datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day
    daily_budget = remaining_budget / remaining_days if remaining_days > 0 else 0

    return render_template('index.html', expenses=expenses, budget=budget, total_expenses=total_expenses, remaining_budget=remaining_budget, daily_budget=daily_budget)

@app.route('/add', methods=['POST'])
def add_expense():
    name = request.form.get('name')
    amount = float(request.form.get('amount'))
    category = request.form.get('category')
    
    conn = get_db_connection()
    conn.execute('INSERT INTO expenses (name, amount, category) VALUES (?, ?, ?)', (name, amount, category))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))
@app.route('/remove', methods=['POST'])
def remove_expense():
    expense_id = request.form.get('id')
    
    conn = get_db_connection()
    conn.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))
    



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

