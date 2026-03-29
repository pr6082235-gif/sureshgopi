"""Reports routes - In-memory version"""
from flask import Blueprint, render_template, request
from models.database import get_db, login_required, admin_required, orders_db, expenses_db
from datetime import datetime, date, timedelta

reports_bp = Blueprint('reports', __name__)


@reports_bp.route('/')
@login_required
def index():
    report_type = request.args.get('type', 'daily')
    selected_date = request.args.get('date', date.today().strftime('%Y-%m-%d'))
    
    data = {}
    
    try:
        if report_type == 'daily':
            # Daily report
            selected_date_obj = datetime.strptime(selected_date, '%Y-%m-%d').date()
            
            total_orders = 0
            total_revenue = 0
            collected = 0
            daily_orders = []
            
            for order in orders_db:
                order_date = order['created_at'].date() if hasattr(order['created_at'], 'date') else date.today()
                if order_date == selected_date_obj:
                    total_orders += 1
                    total_revenue += order['final_amount']
                    if order['status'] == 'delivered':
                        collected += order['final_amount']
                    daily_orders.append(order)
            
            data['summary'] = {
                'total_orders': total_orders,
                'total_revenue': total_revenue,
                'collected': collected
            }
            data['orders'] = daily_orders
            
            # Calculate expenses for the day
            expenses_total = 0
            for expense in expenses_db:
                expense_date = datetime.strptime(expense['expense_date'], '%Y-%m-%d').date() if isinstance(expense['expense_date'], str) else expense['expense_date']
                if expense_date == selected_date_obj:
                    expenses_total += expense['amount']
            
            data['expenses'] = expenses_total
            
        elif report_type == 'monthly':
            month = request.args.get('month', date.today().strftime('%Y-%m'))
            year, mon = month.split('-')
            year, mon = int(year), int(mon)
            
            # Daily breakdown
            daily_breakdown = {}
            by_service = {}
            total_revenue = 0
            total_orders = 0
            
            for order in orders_db:
                order_date = order['created_at']
                if hasattr(order_date, 'year') and order_date.year == year and order_date.month == mon:
                    day_key = order_date.strftime('%Y-%m-%d')
                    if day_key not in daily_breakdown:
                        daily_breakdown[day_key] = {'day': day_key, 'orders': 0, 'revenue': 0}
                    daily_breakdown[day_key]['orders'] += 1
                    daily_breakdown[day_key]['revenue'] += order['final_amount']
                    
                    # By service
                    service = order['service_type']
                    if service not in by_service:
                        by_service[service] = {'service_type': service, 'count': 0, 'revenue': 0}
                    by_service[service]['count'] += 1
                    by_service[service]['revenue'] += order['final_amount']
                    
                    total_revenue += order['final_amount']
                    total_orders += 1
            
            data['daily_breakdown'] = list(daily_breakdown.values())
            data['by_service'] = list(by_service.values())
            data['summary'] = {'total_revenue': total_revenue, 'total_orders': total_orders}
            
            # Expenses
            expenses_total = 0
            for expense in expenses_db:
                expense_date = datetime.strptime(expense['expense_date'], '%Y-%m-%d').date() if isinstance(expense['expense_date'], str) else expense['expense_date']
                if expense_date.year == year and expense_date.month == mon:
                    expenses_total += expense['amount']
            
            data['expenses'] = expenses_total
            data['month'] = month
            
        elif report_type == 'weekly':
            start = date.today() - timedelta(days=date.today().weekday())
            end = start + timedelta(days=6)
            
            weekly_data = {}
            total_revenue = 0
            total_orders = 0
            
            for order in orders_db:
                order_date = order['created_at'].date() if hasattr(order['created_at'], 'date') else date.today()
                if start <= order_date <= end:
                    day_name = order_date.strftime('%A')
                    if day_name not in weekly_data:
                        weekly_data[day_name] = {'day': day_name, 'orders': 0, 'revenue': 0}
                    weekly_data[day_name]['orders'] += 1
                    weekly_data[day_name]['revenue'] += order['final_amount']
                    total_revenue += order['final_amount']
                    total_orders += 1
            
            data['weekly'] = list(weekly_data.values())
            data['summary'] = {'total_revenue': total_revenue, 'total_orders': total_orders}
            data['start'] = start
            data['end'] = end
            
    except Exception as e:
        print(f"Reports error: {e}")
    
    return render_template('reports/index.html', data=data, report_type=report_type,
                         selected_date=selected_date)
