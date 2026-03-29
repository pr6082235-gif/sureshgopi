"""Customers routes - In-memory version"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.database import get_db, login_required, customers_db, orders_db, payments_db

customers_bp = Blueprint('customers', __name__)


@customers_bp.route('/')
@login_required
def index():
    search = request.args.get('search', '')
    
    # Filter customers
    filtered_customers = []
    for customer in customers_db:
        if search:
            if search.lower() not in customer['name'].lower() and search.lower() not in customer['phone']:
                continue
        filtered_customers.append(customer)
    
    # Sort by total spent
    filtered_customers.sort(key=lambda x: x.get('total_spent', 0), reverse=True)
    
    return render_template('customers/index.html', 
                         customers=filtered_customers, 
                         search=search,
                         page=1, 
                         total_pages=1, 
                         total=len(filtered_customers))


@customers_bp.route('/view/<int:customer_id>')
@login_required
def view_customer(customer_id):
    # Find customer
    customer = next((c for c in customers_db if c['id'] == customer_id), None)
    
    if not customer:
        flash('Customer not found.', 'danger')
        return redirect(url_for('customers.index'))
    
    # Get customer orders
    customer_orders = []
    for order in orders_db:
        if order['customer_id'] == customer_id:
            order_copy = order.copy()
            # Find payment
            payment = next((p for p in payments_db if p['order_id'] == order['id']), None)
            if payment:
                order_copy['payment_status'] = payment['payment_status']
                order_copy['payment_method'] = payment['payment_method']
            else:
                order_copy['payment_status'] = 'pending'
                order_copy['payment_method'] = 'cash'
            customer_orders.append(order_copy)
    
    # Sort by created_at desc
    customer_orders.sort(key=lambda x: x['created_at'], reverse=True)
    
    return render_template('customers/view.html', customer=customer, orders=customer_orders)
