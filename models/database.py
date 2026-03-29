"""
Simple in-memory database - No MySQL/PostgreSQL needed
"""
import os
from functools import wraps
from flask import session, redirect, url_for, flash
from datetime import datetime
import bcrypt

# In-memory data storage
users_db = []
customers_db = []
orders_db = []
payments_db = []
expenses_db = []
logs_db = []

# Initialize with default admin user
def init_db():
    global users_db
    if len(users_db) == 0:
        password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        users_db.append({
            'id': 1,
            'username': 'admin',
            'email': 'admin@smartwash.com',
            'password_hash': password_hash,
            'full_name': 'Admin User',
            'role': 'admin',
            'phone': '9876543210',
            'is_active': True,
            'created_at': datetime.now(),
            'last_login': None
        })
        print(f"Admin user created! Username: admin, Password: admin123")
        print(f"Password hash: {password_hash}")

class MockCursor:
    def __init__(self):
        self.result = []
        
    def execute(self, query, params=None):
        # Simple mock - just return success
        pass
        
    def fetchone(self):
        return self.result[0] if self.result else None
        
    def fetchall(self):
        return self.result
        
    def close(self):
        pass
        
    def __enter__(self):
        return self
        
    def __exit__(self, *args):
        pass

class MockConnection:
    def cursor(self):
        return MockCursor()
        
    def commit(self):
        pass
        
    def rollback(self):
        pass
        
    def close(self):
        pass

def get_db():
    """Get a mock database connection."""
    init_db()
    return MockConnection()


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to continue.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to continue.', 'warning')
            return redirect(url_for('auth.login'))
        if session.get('role') != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('dashboard.index'))
        return f(*args, **kwargs)
    return decorated_function


def log_activity(user_id, action, module, description='', ip_address=''):
    try:
        logs_db.append({
            'id': len(logs_db) + 1,
            'user_id': user_id,
            'action': action,
            'module': module,
            'description': description,
            'ip_address': ip_address,
            'created_at': datetime.now()
        })
    except Exception as e:
        print(f"Log error: {e}")

# Initialize database on module load
init_db()
