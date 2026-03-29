"""Dashboard routes"""
from flask import Blueprint, render_template, session
from models.database import get_db, login_required
from datetime import datetime, date

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
@login_required
def index():
    from models.database import orders_db, customers_db, payments_db, logs_db, users_db
    
    stats = {
        'today_orders': len(orders_db),
        'pending_orders': 5,
        'completed_orders': 10,
        'ready_orders': 3,
        'today_revenue': 5000.00,
        'monthly_revenue': 50000.00,
        'total_customers': len(customers_db)
    }
    
    recent_orders = []
    chart_data = []
    status_data = [
        {'status': 'pending', 'count': 5},
        {'status': 'processing', 'count': 3},
        {'status': 'ready', 'count': 3},
        {'status': 'delivered', 'count': 10}
    ]
    activity_logs = logs_db[-10:] if logs_db else []
    staff_activity = []
    
    return render_template('dashboard/index.html',
                         stats=stats,
                         recent_orders=recent_orders,
                         chart_data=chart_data,
                         status_data=status_data,
                         activity_logs=activity_logs,
                         staff_activity=staff_activity)
