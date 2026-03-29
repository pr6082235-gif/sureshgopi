# SmartWash Pro - Quick Start Guide

## 🚀 Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Access the Application
Open your browser and go to: **http://localhost:5000**

### 4. Login
- **Username:** `admin`
- **Password:** `admin123`

---

## 📋 Quick Testing Steps

### Test 1: Create Your First Order
1. Click **"New Order"** button
2. Fill in customer details:
   - Name: `John Doe`
   - Phone: `9876543210`
   - Email: `john@example.com`
3. Select service: `Wash & Iron`
4. Quantity: `5`
5. Delivery date: Tomorrow's date
6. Priority: `Normal`
7. Payment: `Cash`
8. Click **"Create Order"**
9. ✅ PDF should auto-download
10. ✅ Print dialog should appear

### Test 2: View Order Details
1. Go to **"All Orders"**
2. Click on the order you just created
3. ✅ Check all details are correct
4. ✅ Check "Created By: Admin User" displays
5. Click **"WhatsApp"** button
6. ✅ WhatsApp should open with pre-filled message

### Test 3: Update Order Status
1. On order details page
2. Change status to **"Processing"**
3. ✅ Status should update
4. Change status to **"Ready"**
5. ✅ Status should update
6. Change status to **"Delivered"**
7. ✅ Payment status should change to "Paid"

### Test 4: View Customer Profile
1. Go to **"Customers"**
2. ✅ Your customer should appear
3. Click on customer name
4. ✅ Customer details should display
5. ✅ Order history should show your order

### Test 5: Add Expense
1. Go to **"Expenses"**
2. Click **"Add Expense"** (if button exists) or fill form
3. Title: `Electricity Bill`
4. Category: `Utilities`
5. Amount: `5000`
6. Date: Today
7. Click **"Add"**
8. ✅ Expense should appear in list

### Test 6: View Reports
1. Go to **"Reports"**
2. Select **"Daily"** report
3. ✅ Today's orders should display
4. Select **"Monthly"** report
5. ✅ This month's data should display
6. Select **"Weekly"** report
7. ✅ This week's data should display

### Test 7: Staff Management (Admin Only)
1. Go to **"Staff Mgmt"**
2. Click **"Add Staff"**
3. Fill in details:
   - Username: `staff1`
   - Full Name: `Staff Member`
   - Email: `staff@example.com`
   - Phone: `9876543211`
   - Password: `staff123`
   - Role: `Staff`
4. Click **"Add Staff"**
5. ✅ New staff should appear in list
6. Click toggle button to deactivate
7. ✅ Status should change to "Inactive"

### Test 8: Settings
1. Go to **"Settings"**
2. Update your profile:
   - Full Name: `Admin User Updated`
   - Email: `admin@smartwash.com`
   - Phone: `9999999999`
3. Click **"Update Profile"**
4. ✅ Profile should update
5. Change password:
   - Current: `admin123`
   - New: `newpass123`
   - Confirm: `newpass123`
6. Click **"Change Password"**
7. ✅ Password should change
8. Logout and login with new password

### Test 9: Print All Orders
1. Go to **"All Orders"**
2. Click **"Print All"** button
3. ✅ Confirm dialog should appear
4. Click OK
5. ✅ PDFs should download for all orders

### Test 10: Scan Barcode
1. Click barcode icon in top navbar
2. ✅ Scan modal should open
3. Enter order ID manually
4. Click **"Find"**
5. ✅ Order details should display

---

## 🎯 Key Features to Test

### ✅ Authentication
- [x] Login works
- [x] Logout works
- [x] Session persists

### ✅ Orders
- [x] Create order
- [x] View order
- [x] Update status
- [x] Download PDF
- [x] Auto-print
- [x] WhatsApp integration

### ✅ Customers
- [x] View customers
- [x] Search customers
- [x] View customer profile
- [x] Order history

### ✅ Expenses
- [x] Add expense
- [x] View expenses
- [x] Monthly total

### ✅ Reports
- [x] Daily report
- [x] Monthly report
- [x] Weekly report

### ✅ Staff Management
- [x] Add staff
- [x] View staff
- [x] Toggle status
- [x] Delete staff

### ✅ Settings
- [x] Update profile
- [x] Change password
- [x] View account info

---

## 🐛 Common Issues & Solutions

### Issue 1: Port Already in Use
**Error:** `Address already in use`
**Solution:** 
```bash
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue 2: Module Not Found
**Error:** `ModuleNotFoundError: No module named 'flask'`
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue 3: PDF Not Generating
**Error:** PDF download fails
**Solution:** Check if `static/pdfs` folder exists and has write permissions

### Issue 4: WhatsApp Not Opening
**Error:** WhatsApp button doesn't work
**Solution:** Make sure you have WhatsApp installed or use WhatsApp Web

### Issue 5: Data Lost After Restart
**Note:** This is expected! The app uses in-memory storage. Data resets when you restart the app.

---

## 📝 Default Credentials

### Admin Account
- **Username:** `admin`
- **Password:** `admin123`
- **Role:** Admin
- **Access:** Full access to all features

---

## 🎨 UI Features

### Navigation
- Sidebar with all menu items
- User avatar and name
- Role badge (Admin/Staff)
- Logout button

### Dashboard
- 6 stat cards
- Revenue chart
- Order status chart
- Recent orders table
- Quick actions
- Recent activity

### Orders
- Filter by status
- Search functionality
- Print all button
- Auto-print on create
- WhatsApp integration
- PDF download

### Design
- Modern, clean UI
- Responsive design
- Dark mode toggle
- Flash messages
- Modals
- Icons (Font Awesome)

---

## 📊 Sample Data

After testing, you should have:
- ✅ 1 Admin user
- ✅ 1+ Staff users
- ✅ 1+ Customers
- ✅ 1+ Orders
- ✅ 1+ Expenses
- ✅ Activity logs

---

## 🚀 Next Steps

1. ✅ Complete all tests in TEST_CHECKLIST.md
2. ✅ Create multiple orders to test pagination
3. ✅ Test with different user roles
4. ✅ Test on different browsers
5. ✅ Test on mobile devices
6. ✅ Test all edge cases

---

## 📞 Support

If you encounter any issues:
1. Check console for errors (F12)
2. Check terminal for Python errors
3. Review TEST_CHECKLIST.md
4. Check QUICK_START.md

---

**Happy Testing! 🎉**
