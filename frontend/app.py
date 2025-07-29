from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__, template_folder='templates', static_folder='static')

API_URL = 'http://localhost:5000/api'

@app.route('/')
def index():
    return render_template('index.html')

# Budgets CRUD
@app.route('/budgets')
def budgets():
    r = requests.get(f'{API_URL}/budgets')
    budgets = r.json() if r.status_code == 200 else []
    return render_template('budgets.html', budgets=budgets, edit_budget=None)

@app.route('/budgets/add', methods=['POST'])
def add_budget():
    month = request.form['month']
    amount = request.form['amount']
    requests.post(f'{API_URL}/budgets', json={'month': month, 'amount': amount})
    return redirect(url_for('budgets'))

@app.route('/budgets/edit/<int:budget_id>', methods=['GET', 'POST'])
def edit_budget(budget_id):
    if request.method == 'POST':
        month = request.form['month']
        amount = request.form['amount']
        requests.put(f'{API_URL}/budgets/{budget_id}', json={'month': month, 'amount': amount})
        return redirect(url_for('budgets'))
    r = requests.get(f'{API_URL}/budgets')
    budgets = r.json() if r.status_code == 200 else []
    r2 = requests.get(f'{API_URL}/budgets/{budget_id}')
    edit_budget = r2.json() if r2.status_code == 200 else None
    return render_template('budgets.html', budgets=budgets, edit_budget=edit_budget)

@app.route('/budgets/delete/<int:budget_id>')
def delete_budget(budget_id):
    requests.delete(f'{API_URL}/budgets/{budget_id}')
    return redirect(url_for('budgets'))

# Expenses CRUD
@app.route('/expenses')
def expenses():
    r = requests.get(f'{API_URL}/expenses')
    expenses = r.json() if r.status_code == 200 else []
    return render_template('expenses.html', expenses=expenses, edit_expense=None)

@app.route('/expenses/add', methods=['POST'])
def add_expense():
    data = {
        'description': request.form['description'],
        'amount': request.form['amount'],
        'date': request.form['date'],
        'category_id': request.form['category_id'],
        'budget_id': request.form['budget_id']
    }
    requests.post(f'{API_URL}/expenses', json=data)
    return redirect(url_for('expenses'))

# BUG: Edit expense form does not pre-fill values or show error if backend returns error
@app.route('/expenses/edit/<int:expense_id>', methods=['GET', 'POST'])
def edit_expense(expense_id):
    if request.method == 'POST':
        data = {
            'description': request.form['description'],
            'amount': request.form['amount'],
            'date': request.form['date'],
            'category_id': request.form['category_id'],
            'budget_id': request.form['budget_id']
        }
        requests.put(f'{API_URL}/expenses/{expense_id}', json=data)
        return redirect(url_for('expenses'))
    r = requests.get(f'{API_URL}/expenses')
    expenses = r.json() if r.status_code == 200 else []
    r2 = requests.get(f'{API_URL}/expenses/{expense_id}')
    edit_expense = r2.json() if r2.status_code == 200 else None
    return render_template('expenses.html', expenses=expenses, edit_expense=edit_expense)

@app.route('/expenses/delete/<int:expense_id>')
def delete_expense(expense_id):
    requests.delete(f'{API_URL}/expenses/{expense_id}')
    return redirect(url_for('expenses'))

if __name__ == '__main__':
    app.run(debug=True, port=5001) 