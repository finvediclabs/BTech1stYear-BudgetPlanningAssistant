from flask_restful import Resource, reqparse
from models import Budget, db

budget_parser = reqparse.RequestParser()
budget_parser.add_argument('month', type=str, required=True, help='Month is required')
budget_parser.add_argument('amount', type=float, required=True, help='Amount is required')

class BudgetResource(Resource):
    def get(self, budget_id=None):
        if budget_id:
            budget = Budget.query.get(budget_id)
            if not budget:
                return {'message': 'Budget not found'}, 404
            return {'id': budget.id, 'month': budget.month, 'amount': budget.amount}
        budgets = Budget.query.all()
        return [{'id': b.id, 'month': b.month, 'amount': b.amount} for b in budgets]

    def post(self):
        args = budget_parser.parse_args()
        budget = Budget(month=args['month'], amount=args['amount'])
        db.session.add(budget)
        db.session.commit()
        return {'message': 'Budget created', 'id': budget.id}, 201

    def put(self, budget_id):
        args = budget_parser.parse_args()
        budget = Budget.query.get(budget_id)
        if not budget:
            return {'message': 'Budget not found'}, 404
        budget.month = args['month']
        budget.amount = args['amount']
        db.session.commit()
        return {'message': 'Budget updated'}

    def delete(self, budget_id):
        budget = Budget.query.get(budget_id)
        if not budget:
            return {'message': 'Budget not found'}, 404
        db.session.delete(budget)
        db.session.commit()
        return {'message': 'Budget deleted'} 