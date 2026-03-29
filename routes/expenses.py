"""Expenses routes - In-memory version"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.database import get_db, login_required, admin_required, log_activity, expenses_db, users_db
from datetime import datetime

expenses_bp = Blueprint('expenses', __name__)


@expenses_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    if request.method == 'POST':
        try:
            title = request.form.get('title', '').strip()
            category = request.form.get('category')
            amount = float(request.form.get('amount', 0))
            description = request.form.get('description', '')
            expense_date = request.form.get('expense_date')
            
            new_expense = {
                'id': len(expenses_db) + 1,
                'title': title,
                'category': category,
                'amount': amount,
                'description': description,
                'expense_date': expense_date,
                'added_by': session['user_id'],
                'created_at': datetime.now()
            }
            expenses_db.append(new_expense)
            
            log_activity(session['user_id'], 'ADD_EXPENSE', 'expenses', f"Added expense: {title}", request.remote_addr)
            flash('Expense added successfully!', 'success')
        except Exception as e:
            flash('Error adding expense.', 'danger')
            print(f"Expense error: {e}")
    
    # Get expenses with user names
    expenses_with_users = []
    for expense in expenses_db:
        expense_copy = expense.copy()
        user = next((u for u in users_db if u['id'] == expense['added_by']), None)
        expense_copy['added_by_name'] = user['full_name'] if user else 'Unknown'
        expenses_with_users.append(expense_copy)
    
    # Sort by date desc
    expenses_with_users.sort(key=lambda x: x['created_at'], reverse=True)
    expenses_with_users = expenses_with_users[:50]  # Limit to 50
    
    # Calculate by category
    by_category = {}
    monthly_total = 0
    current_month = datetime.now().month
    current_year = datetime.now().year
    
    for expense in expenses_db:
        expense_date = datetime.strptime(expense['expense_date'], '%Y-%m-%d') if isinstance(expense['expense_date'], str) else expense['expense_date']
        if expense_date.month == current_month and expense_date.year == current_year:
            monthly_total += expense['amount']
            category = expense['category']
            by_category[category] = by_category.get(category, 0) + expense['amount']
    
    by_category_list = [{'category': k, 'total': v} for k, v in by_category.items()]
    
    return render_template('expenses/index.html', 
                         expenses=expenses_with_users,
                         by_category=by_category_list, 
                         monthly_total=monthly_total)
