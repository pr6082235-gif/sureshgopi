"""Staff Management routes"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.database import get_db, login_required, admin_required, log_activity, users_db
import bcrypt
from datetime import datetime

staff_bp = Blueprint('staff', __name__)


@staff_bp.route('/')
@login_required
@admin_required
def index():
    return render_template('staff/index.html', users=users_db)


@staff_bp.route('/add', methods=['POST'])
@login_required
@admin_required
def add_staff():
    try:
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        full_name = request.form.get('full_name', '').strip()
        phone = request.form.get('phone', '').strip()
        password = request.form.get('password', '')
        role = request.form.get('role', 'staff')
        
        # Check if username exists
        for user in users_db:
            if user['username'] == username:
                flash('Username already exists!', 'danger')
                return redirect(url_for('staff.index'))
        
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        new_user = {
            'id': len(users_db) + 1,
            'username': username,
            'email': email,
            'password_hash': password_hash,
            'full_name': full_name,
            'role': role,
            'phone': phone,
            'is_active': True,
            'created_at': datetime.now(),
            'last_login': None
        }
        
        users_db.append(new_user)
        log_activity(session['user_id'], 'ADD_STAFF', 'staff', f"Added staff: {username}", request.remote_addr)
        flash('Staff member added successfully!', 'success')
    except Exception as e:
        flash('Error adding staff member.', 'danger')
        print(f"Add staff error: {e}")
    
    return redirect(url_for('staff.index'))


@staff_bp.route('/delete/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def delete_staff(user_id):
    try:
        global users_db
        user = None
        for u in users_db:
            if u['id'] == user_id:
                user = u
                break
        
        if user:
            users_db = [u for u in users_db if u['id'] != user_id]
            log_activity(session['user_id'], 'DELETE_STAFF', 'staff', f"Deleted staff: {user['username']}", request.remote_addr)
            flash('Staff member deleted successfully!', 'success')
        else:
            flash('Staff member not found.', 'danger')
    except Exception as e:
        flash('Error deleting staff member.', 'danger')
        print(f"Delete staff error: {e}")
    
    return redirect(url_for('staff.index'))


@staff_bp.route('/toggle/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def toggle_status(user_id):
    try:
        for user in users_db:
            if user['id'] == user_id:
                user['is_active'] = not user['is_active']
                status = 'activated' if user['is_active'] else 'deactivated'
                log_activity(session['user_id'], 'TOGGLE_STAFF', 'staff', f"{status} staff: {user['username']}", request.remote_addr)
                flash(f'Staff member {status} successfully!', 'success')
                break
    except Exception as e:
        flash('Error updating staff status.', 'danger')
        print(f"Toggle staff error: {e}")
    
    return redirect(url_for('staff.index'))
