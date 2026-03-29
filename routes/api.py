"""API routes - In-memory version"""
from flask import Blueprint, request, jsonify, session
from models.database import get_db, login_required, orders_db, customers_db, payments_db
from services.order_service import calculate_price
from datetime import datetime

api_bp = Blueprint('api', __name__)


def api_login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated


@api_bp.route('/scan-barcode', methods=['POST'])
@api_login_required
def scan_barcode():
    barcode = request.json.get('barcode', '').strip()
    if not barcode:
        return jsonify({'error': 'No barcode provided'}), 400
    
    # Find order by barcode or order_id
    order = None
    for o in orders_db:
        if o.get('barcode') == barcode or o['order_id'] == barcode:
            order = o.copy()
            # Add customer info
            customer = next((c for c in customers_db if c['id'] == o['customer_id']), None)
            if customer:
                order['customer_name'] = customer['name']
                order['phone'] = customer['phone']
            break
    
    if order:
        # Convert datetime to string
        if 'created_at' in order and hasattr(order['created_at'], 'isoformat'):
            order['created_at'] = order['created_at'].isoformat()
        return jsonify({'success': True, 'order': order})
    else:
        return jsonify({'success': False, 'message': 'Order not found'})


@api_bp.route('/calculate-price', methods=['POST'])
@api_login_required
def api_calculate_price():
    data = request.json
    service_type = data.get('service_type', 'wash')
    quantity = int(data.get('quantity', 1))
    
    price = calculate_price(service_type, quantity)
    return jsonify({'price': price})


@api_bp.route('/pricing', methods=['GET'])
@api_login_required
def get_pricing():
    # Return empty pricing for now
    return jsonify({'pricing': []})


@api_bp.route('/dashboard-stats', methods=['GET'])
@api_login_required
def dashboard_stats():
    today = datetime.now().date()
    current_month = datetime.now().month
    current_year = datetime.now().year
    
    # Calculate today's revenue
    today_revenue = 0
    for payment in payments_db:
        if payment['payment_status'] == 'paid' and payment.get('paid_at'):
            paid_date = payment['paid_at'].date() if hasattr(payment['paid_at'], 'date') else today
            if paid_date == today:
                today_revenue += payment['amount']
    
    # Calculate monthly revenue
    monthly_revenue = 0
    for payment in payments_db:
        if payment['payment_status'] == 'paid' and payment.get('paid_at'):
            paid_date = payment['paid_at']
            if hasattr(paid_date, 'month') and paid_date.month == current_month and paid_date.year == current_year:
                monthly_revenue += payment['amount']
    
    # Count orders by status
    status_counts = {}
    for order in orders_db:
        status = order['status']
        status_counts[status] = status_counts.get(status, 0) + 1
    
    statuses = [{'status': k, 'count': v} for k, v in status_counts.items()]
    
    return jsonify({
        'revenue': {'today_revenue': today_revenue, 'monthly_revenue': monthly_revenue},
        'statuses': statuses
    })


@api_bp.route('/search-customer', methods=['GET'])
@api_login_required
def search_customer():
    phone = request.args.get('phone', '').strip()
    if not phone:
        return jsonify({'customer': None})
    
    customer = next((c for c in customers_db if c['phone'] == phone), None)
    return jsonify({'customer': customer})


@api_bp.route('/send-whatsapp/<order_id>', methods=['POST'])
@api_login_required
def send_whatsapp(order_id):
    """WhatsApp notification via WhatsApp Business API"""
    # Find order
    order = next((o for o in orders_db if o['order_id'] == order_id), None)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    
    # Find customer
    customer = next((c for c in customers_db if c['id'] == order['customer_id']), None)
    if not customer:
        return jsonify({'error': 'Customer not found'}), 404
    
    order['customer_name'] = customer['name']
    order['phone'] = customer['phone']
    
    # Format WhatsApp message
    message_type = request.json.get('type', 'confirmation')
    phone = order['phone'].replace('+', '').replace(' ', '').replace('-', '')
    if not phone.startswith('91'):
        phone = '91' + phone
    
    if message_type == 'confirmation':
        message = f"🧺 *SmartWash Pro*\n\nDear {order['customer_name']},\n\nYour order has been confirmed!\n\n📋 Order ID: *{order['order_id']}*\n👕 Items: {order['dress_quantity']} piece(s)\n🔧 Service: {order['service_type'].replace('_', ' ').title()}\n💰 Amount: ₹{order['final_amount']}\n📅 Delivery: {order['delivery_date']}\n\nThank you for choosing SmartWash Pro! 🌟"
    elif message_type == 'ready':
        message = f"✅ *SmartWash Pro*\n\nDear {order['customer_name']},\n\nYour order is *READY* for pickup!\n\n📋 Order ID: *{order['order_id']}*\n💰 Amount: ₹{order['final_amount']}\n\nPlease visit our store to collect your garments. 🏪"
    else:
        message = f"🧾 *SmartWash Pro*\n\nDear {order['customer_name']},\n\nYour invoice for Order {order['order_id']} is ready.\nAmount: ₹{order['final_amount']}\n\nThank you! 🙏"
    
    whatsapp_url = f"https://api.whatsapp.com/send?phone={phone}&text={message}"
    
    # Mark as sent
    order['whatsapp_sent'] = True
    
    return jsonify({'success': True, 'whatsapp_url': whatsapp_url, 'message': message})
