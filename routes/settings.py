"""Settings routes"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.database import login_required, admin_required, log_activity, users_db
import bcrypt

settings_bp = Blueprint('settings', __name__)


@settings_bp.route('/')
@login_required
def index():
    # Get current user
    current_user = None
    for user in users_db:
        if user['id'] == session['user_id']:
            current_user = user
            break
    
    return render_template('settings/index.html', user=current_user)


@settings_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    try:
        current_password = request.form.get('current_password', '')
        new_password = request.form.get('new_password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if new_password != confirm_password:
            flash('New passwords do not match!', 'danger')
            return redirect(url_for('settings.index'))
        
        # Find current user
        for user in users_db:
            if user['id'] == session['user_id']:
                # Verify current password
                if bcrypt.checkpw(current_password.encode('utf-8'), user['password_hash'].encode('utf-8')):
                    # Update password
                    user['password_hash'] = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                    log_activity(session['user_id'], 'CHANGE_PASSWORD', 'settings', 'Password changed', request.remote_addr)
                    flash('Password changed successfully!', 'success')
                else:
                    flash('Current password is incorrect!', 'danger')
                break
    except Exception as e:
        flash('Error changing password.', 'danger')
        print(f"Change password error: {e}")
    
    return redirect(url_for('settings.index'))


@settings_bp.route('/update-profile', methods=['POST'])
@login_required
def update_profile():
    try:
        full_name = request.form.get('full_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        
        # Update current user
        for user in users_db:
            if user['id'] == session['user_id']:
                user['full_name'] = full_name
                user['email'] = email
                user['phone'] = phone
                session['full_name'] = full_name
                log_activity(session['user_id'], 'UPDATE_PROFILE', 'settings', 'Profile updated', request.remote_addr)
                flash('Profile updated successfully!', 'success')
                break
    except Exception as e:
        flash('Error updating profile.', 'danger')
        print(f"Update profile error: {e}")
    
    return redirect(url_for('settings.index'))
