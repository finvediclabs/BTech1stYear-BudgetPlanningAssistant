from flask_restful import Resource, reqparse
from models import Expense, db

expense_parser = reqparse.RequestParser()
expense_parser.add_argument('description', type=str, required=True, help='Description is required')
expense_parser.add_argument('amount', type=float, required=True, help='Amount is required')
expense_parser.add_argument('date', type=str, required=True, help='Date is required (YYYY-MM-DD)')
expense_parser.add_argument('category_id', type=int, required=True, help='Category ID is required')
expense_parser.add_argument('budget_id', type=int, required=True, help='Budget ID is required')

class ExpenseResource(Resource):
    def get(self, expense_id=None):
        if expense_id:
            expense = Expense.query.get(expense_id)
            if not expense:
                return {'message': 'Expense not found'}, 404
            return {
                'id': expense.id,
                'description': expense.description,
                'amount': expense.amount,
                'date': str(expense.date),
                'category_id': expense.category_id,
                'budget_id': expense.budget_id
            }
        expenses = Expense.query.all()
        return [{
            'id': e.id,
            'description': e.description,
            'amount': e.amount,
            'date': str(e.date),
            'category_id': e.category_id,
            'budget_id': e.budget_id
        } for e in expenses]

    def post(self):
        args = expense_parser.parse_args()
        expense = Expense(
            description=args['description'],
            amount=args['amount'],
            date=args['date'],
            category_id=args['category_id'],
            budget_id=args['budget_id']
        )
        db.session.add(expense)
        db.session.commit()
        return {'message': 'Expense created', 'id': expense.id}, 201

    def put(self, expense_id):
        args = expense_parser.parse_args()
        expense = Expense.query.get(expense_id)
        if not expense:
            return {'message': 'Expense not found'}, 404
        expense.description = args['description']
        expense.amount = args['amount']
        expense.date = args['date']
        expense.category_id = args['category_id']
        expense.budget_id = args['budget_id']
        db.session.commit()
        return {'message': 'Expense updated'}

    def delete(self, expense_id):
        expense = Expense.query.get(expense_id)
        if not expense:
            return {'message': 'Expense not found'}, 404
        db.session.delete(expense)
        db.session.commit()
        return {'message': 'Expense deleted'} 