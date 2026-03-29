"""Orders routes - In-memory version with auto-print"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, send_file
from models.database import get_db, login_required, admin_required, log_activity, orders_db, customers_db, payments_db
from services.order_service import generate_order_id, generate_barcode, calculate_price
from services.pdf_service import generate_invoice_pdf
import json
from datetime import datetime, date

orders_bp = Blueprint('orders', __name__)


@orders_bp.route('/')
@login_required
def index():
    status_filter = request.args.get('status', 'all')
    search = request.args.get('search', '')
    
    # Filter orders
    filtered_orders = []
    for order in orders_db:
        # Find customer
        customer = next((c for c in customers_db if c['id'] == order['customer_id']), None)
        if customer:
            order_with_customer = order.copy()
            order_with_customer['customer_name'] = customer['name']
            order_with_customer['phone'] = customer['phone']
            
            # Apply filters
            if status_filter != 'all' and order['status'] != status_filter:
                continue
            if search and search.lower() not in customer['name'].lower() and search.lower() not in customer['phone'] and search.lower() not in order['order_id'].lower():
                continue
            
            filtered_orders.append(order_with_customer)
    
    # Sort by created_at desc
    filtered_orders.sort(key=lambda x: x['created_at'], reverse=True)
    
    return render_template('orders/index.html',
                         orders=filtered_orders,
                         status_filter=status_filter,
                         search=search,
                         page=1,
                         total_pages=1,
                         total=len(filtered_orders))


@orders_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_order():
    if request.method == 'POST':
        try:
            # Customer info
            customer_name = request.form.get('customer_name', '').strip()
            customer_phone = request.form.get('customer_phone', '').strip()
            customer_email = request.form.get('customer_email', '').strip()
            
            # Order info
            service_type = request.form.get('service_type')
            dress_quantity = int(request.form.get('dress_quantity', 1))
            delivery_date = request.form.get('delivery_date')
            priority = request.form.get('priority', 'normal')
            notes = request.form.get('notes', '')
            payment_method = request.form.get('payment_method', 'cash')
            gst_enabled = request.form.get('gst_enabled') == 'on'
            
            if not all([customer_name, customer_phone, service_type, delivery_date]):
                flash('Please fill all required fields.', 'danger')
                return redirect(url_for('orders.new_order'))
            
            # Get or create customer
            customer = next((c for c in customers_db if c['phone'] == customer_phone), None)
            if not customer:
                customer = {
                    'id': len(customers_db) + 1,
                    'name': customer_name,
                    'phone': customer_phone,
                    'email': customer_email,
                    'address': '',
                    'total_visits': 1,
                    'total_spent': 0,
                    'created_at': datetime.now()
                }
                customers_db.append(customer)
            else:
                customer['total_visits'] += 1
            
            # Calculate totals
            total_amount = calculate_price(service_type, dress_quantity)
            gst_amount = round(total_amount * 0.18, 2) if gst_enabled else 0
            final_amount = total_amount + gst_amount
            
            # Generate unique IDs
            order_id = generate_order_id()
            barcode = generate_barcode(order_id)
            
            # Create order
            new_order = {
                'id': len(orders_db) + 1,
                'order_id': order_id,
                'customer_id': customer['id'],
                'created_by': session['user_id'],
                'service_type': service_type,
                'dress_quantity': dress_quantity,
                'total_amount': total_amount,
                'gst_amount': gst_amount,
                'discount': 0,
                'final_amount': final_amount,
                'delivery_date': delivery_date,
                'priority': priority,
                'notes': notes,
                'barcode': barcode,
                'status': 'pending',
                'created_at': datetime.now(),
                'pdf_path': None,
                'whatsapp_sent': False
            }
            orders_db.append(new_order)
            
            # Create payment record
            payment = {
                'id': len(payments_db) + 1,
                'order_id': new_order['id'],
                'amount': final_amount,
                'payment_method': payment_method,
                'payment_status': 'pending',
                'paid_at': None,
                'created_at': datetime.now()
            }
            payments_db.append(payment)
            
            log_activity(session['user_id'], 'CREATE_ORDER', 'orders', 
                        f"Created order {order_id}", request.remote_addr)
            
            flash(f'Order {order_id} created successfully!', 'success')
            
            # Auto-generate PDF and redirect to view with print flag
            return redirect(url_for('orders.view_order', order_id=order_id, auto_print=1))
            
        except Exception as e:
            flash(f'Error creating order: {str(e)}', 'danger')
            print(f"Order creation error: {e}")
    
    return render_template('orders/new_order.html', pricing=[])


@orders_bp.route('/view/<order_id>')
@login_required
def view_order(order_id):
    # Find order
    order = next((o for o in orders_db if o['order_id'] == order_id), None)
    if not order:
        flash('Order not found.', 'danger')
        return redirect(url_for('orders.index'))
    
    # Find customer
    customer = next((c for c in customers_db if c['id'] == order['customer_id']), None)
    if customer:
        order['customer_name'] = customer['name']
        order['phone'] = customer['phone']
        order['email'] = customer.get('email', '')
        order['address'] = customer.get('address', '')
    
    # Find staff who created the order
    from models.database import users_db
    staff = next((u for u in users_db if u['id'] == order['created_by']), None)
    order['staff_name'] = staff['full_name'] if staff else 'Unknown'
    
    # Find payment
    payment = next((p for p in payments_db if p['order_id'] == order['id']), None)
    
    # Check if auto-print is requested
    auto_print = request.args.get('auto_print', '0') == '1'
    
    return render_template('orders/view_order.html', order=order, items=[], payment=payment, auto_print=auto_print)


@orders_bp.route('/update-status/<order_id>', methods=['POST'])
@login_required
def update_status(order_id):
    new_status = request.form.get('status')
    valid_statuses = ['pending', 'processing', 'ready', 'delivered', 'cancelled']
    
    if new_status not in valid_statuses:
        flash('Invalid status.', 'danger')
        return redirect(url_for('orders.view_order', order_id=order_id))
    
    # Find and update order
    for order in orders_db:
        if order['order_id'] == order_id:
            order['status'] = new_status
            
            # If delivered, update payment
            if new_status == 'delivered':
                for payment in payments_db:
                    if payment['order_id'] == order['id'] and payment['payment_status'] == 'pending':
                        payment['payment_status'] = 'paid'
                        payment['paid_at'] = datetime.now()
                
                # Update customer total spent
                for customer in customers_db:
                    if customer['id'] == order['customer_id']:
                        customer['total_spent'] += order['final_amount']
            
            log_activity(session['user_id'], 'UPDATE_STATUS', 'orders',
                        f"Order {order_id} status -> {new_status}", request.remote_addr)
            flash(f'Order status updated to {new_status}.', 'success')
            break
    
    return redirect(url_for('orders.view_order', order_id=order_id))


@orders_bp.route('/download-pdf/<order_id>')
@login_required
def download_pdf(order_id):
    try:
        # Find order
        order = next((o for o in orders_db if o['order_id'] == order_id), None)
        if not order:
            flash('Order not found.', 'danger')
            return redirect(url_for('orders.index'))
        
        # Find customer
        customer = next((c for c in customers_db if c['id'] == order['customer_id']), None)
        if customer:
            order['customer_name'] = customer['name']
            order['phone'] = customer['phone']
            order['email'] = customer.get('email', '')
        
        # Find payment
        payment = next((p for p in payments_db if p['order_id'] == order['id']), None)
        
        # Generate PDF
        pdf_path = generate_invoice_pdf(order, [], payment)
        order['pdf_path'] = pdf_path
        
        return send_file(pdf_path, as_attachment=True, download_name=f'Invoice_{order_id}.pdf')
        
    except Exception as e:
        flash(f'Error generating PDF: {e}', 'danger')
        print(f"PDF error: {e}")
        return redirect(url_for('orders.view_order', order_id=order_id))


@orders_bp.route('/delete/<order_id>', methods=['POST'])
@admin_required
def delete_order(order_id):
    global orders_db
    orders_db = [o for o in orders_db if o['order_id'] != order_id]
    log_activity(session['user_id'], 'DELETE_ORDER', 'orders',
                f"Deleted order {order_id}", request.remote_addr)
    flash('Order deleted.', 'success')
    return redirect(url_for('orders.index'))

