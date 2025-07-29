from flask import Flask
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql://user:password@localhost/budget_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
api = Api(app)

# Import resources here (to be created)
from resources.budget import BudgetResource
from resources.expense import ExpenseResource

api.add_resource(BudgetResource, '/api/budgets', '/api/budgets/<int:budget_id>')
api.add_resource(ExpenseResource, '/api/expenses', '/api/expenses/<int:expense_id>')

if __name__ == '__main__':
    app.run(debug=True) 