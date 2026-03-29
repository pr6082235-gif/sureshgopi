# SmartWash Pro - Complete Testing Checklist

## ✅ Pre-requisites
- [x] Python installed
- [x] All dependencies in requirements.txt
- [x] No database required (in-memory storage)
- [x] .env file created

## 🔐 Authentication Module

### Login Page (/)
- [ ] Navigate to http://localhost:5000
- [ ] Login form displays correctly
- [ ] Login with: username=`admin`, password=`admin123`
- [ ] Should redirect to dashboard
- [ ] Flash message: "Welcome back, Admin User!"

### Logout
- [ ] Click logout button in sidebar
- [ ] Should redirect to login page
- [ ] Flash message: "You have been logged out successfully."

## 📊 Dashboard (/dashboard)

### Stats Cards
- [ ] Today's Orders count displays
- [ ] Pending Orders count displays
- [ ] Completed Orders count displays
- [ ] Today's Revenue displays (₹0 initially)
- [ ] Monthly Revenue displays (₹0 initially)
- [ ] Total Customers count displays

### Charts
- [ ] Revenue Overview chart loads (empty initially)
- [ ] Order Status donut chart loads (empty initially)

### Recent Orders
- [ ] Table displays "No orders yet" message
- [ ] "Create one!" link works

### Quick Actions
- [ ] All 6 quick action buttons display
- [ ] New Order button redirects to /orders/new
- [ ] Scan Barcode opens modal

## 📝 Orders Module

### New Order (/orders/new)
- [ ] Form displays correctly
- [ ] Customer name field works
- [ ] Customer phone field works
- [ ] Service type dropdown works (wash, dry_clean, iron, etc.)
- [ ] Quantity field works
- [ ] Delivery date picker works
- [ ] Priority dropdown works (normal, urgent, express)
- [ ] Payment method dropdown works (cash, card, upi)
- [ ] GST checkbox works
- [ ] Notes textarea works
- [ ] Submit button creates order
- [ ] Redirects to order view page
- [ ] Auto-print prompt appears
- [ ] PDF downloads automatically

### All Orders (/orders)
- [ ] Orders list displays
- [ ] Filter tabs work (all, pending, processing, ready, delivered, cancelled)
- [ ] Search box works (by name, phone, order ID)
- [ ] "Print All" button works
- [ ] Click on order row opens order details
- [ ] Pagination works (if >15 orders)

### View Order (/orders/view/<order_id>)
- [ ] Order details display correctly
- [ ] Customer information displays
- [ ] Payment information displays
- [ ] Barcode displays
- [ ] QR code displays
- [ ] "Download Invoice" button works
- [ ] "WhatsApp" button opens WhatsApp with message
- [ ] Status update dropdown works
- [ ] "Created By" shows staff name
- [ ] Back button works

### Order Status Updates
- [ ] Change status to "processing" - works
- [ ] Change status to "ready" - works
- [ ] Change status to "delivered" - works & updates payment
- [ ] Change status to "cancelled" - works

## 👥 Customers Module

### Customers List (/customers)
- [ ] Customers list displays
- [ ] Search by name works
- [ ] Search by phone works
- [ ] Click on customer opens profile
- [ ] Total spent displays correctly
- [ ] Total visits displays correctly

### Customer Profile (/customers/view/<id>)
- [ ] Customer details display
- [ ] Order history displays
- [ ] Payment status for each order shows
- [ ] Click on order opens order details

## 💰 Expenses Module (/expenses)

### Add Expense
- [ ] "Add Expense" button opens modal
- [ ] Title field works
- [ ] Category dropdown works
- [ ] Amount field works
- [ ] Description field works
- [ ] Expense date picker works
- [ ] Submit creates expense
- [ ] Flash message: "Expense added successfully!"

### Expenses List
- [ ] Recent expenses display (last 50)
- [ ] Monthly total calculates correctly
- [ ] By category breakdown displays
- [ ] Added by name displays

## 📈 Reports Module (/reports)

### Daily Report
- [ ] Select date works
- [ ] Total orders count displays
- [ ] Total revenue displays
- [ ] Collected amount displays
- [ ] Orders list displays
- [ ] Expenses total displays

### Monthly Report
- [ ] Select month works
- [ ] Daily breakdown displays
- [ ] By service breakdown displays
- [ ] Total revenue displays
- [ ] Total orders displays
- [ ] Expenses displays

### Weekly Report
- [ ] Current week displays
- [ ] Day-wise breakdown displays
- [ ] Total revenue displays
- [ ] Total orders displays

## 👨‍💼 Staff Management (/staff) - Admin Only

### Staff List
- [ ] All users display
- [ ] Username displays
- [ ] Full name displays
- [ ] Email displays
- [ ] Phone displays
- [ ] Role badge displays (admin/staff)
- [ ] Status badge displays (active/inactive)
- [ ] Last login displays

### Add Staff
- [ ] "Add Staff" button opens modal
- [ ] Username field works
- [ ] Full name field works
- [ ] Email field works
- [ ] Phone field works
- [ ] Password field works
- [ ] Role dropdown works
- [ ] Submit creates staff
- [ ] Flash message: "Staff member added successfully!"

### Staff Actions
- [ ] Toggle status button works (activate/deactivate)
- [ ] Delete button works (with confirmation)
- [ ] Cannot delete self

## ⚙️ Settings (/settings)

### Profile Information
- [ ] Username displays (disabled)
- [ ] Full name field works
- [ ] Email field works
- [ ] Phone field works
- [ ] "Update Profile" button works
- [ ] Flash message: "Profile updated successfully!"

### Change Password
- [ ] Current password field works
- [ ] New password field works
- [ ] Confirm password field works
- [ ] Passwords must match
- [ ] "Change Password" button works
- [ ] Flash message: "Password changed successfully!"

### Account Information
- [ ] Role displays
- [ ] Status displays
- [ ] Member since displays
- [ ] Last login displays

## 🔌 API Endpoints

### Scan Barcode (/api/scan-barcode)
- [ ] POST with barcode returns order
- [ ] POST with order_id returns order
- [ ] Invalid barcode returns error

### Calculate Price (/api/calculate-price)
- [ ] POST with service_type and quantity returns price

### Search Customer (/api/search-customer)
- [ ] GET with phone returns customer
- [ ] Invalid phone returns null

### Send WhatsApp (/api/send-whatsapp/<order_id>)
- [ ] POST with type="confirmation" returns WhatsApp URL
- [ ] POST with type="ready" returns WhatsApp URL
- [ ] Message format is correct

## 🎨 UI/UX Testing

### Navigation
- [ ] Sidebar displays correctly
- [ ] All menu items work
- [ ] Active menu item highlights
- [ ] Mobile menu button works
- [ ] User avatar displays
- [ ] User name displays
- [ ] User role badge displays

### Responsive Design
- [ ] Desktop view works (>1200px)
- [ ] Tablet view works (768px-1200px)
- [ ] Mobile view works (<768px)
- [ ] Sidebar collapses on mobile

### Dark Mode
- [ ] Dark mode toggle button works
- [ ] Theme persists across pages

### Flash Messages
- [ ] Success messages display (green)
- [ ] Error messages display (red)
- [ ] Warning messages display (yellow)
- [ ] Info messages display (blue)
- [ ] Close button works

### Modals
- [ ] Scan barcode modal opens/closes
- [ ] Add staff modal opens/closes
- [ ] Add expense modal opens/closes
- [ ] Modals have backdrop
- [ ] ESC key closes modal

## 🔒 Security Testing

### Authentication
- [ ] Cannot access dashboard without login
- [ ] Cannot access orders without login
- [ ] Cannot access customers without login
- [ ] Logout clears session

### Authorization
- [ ] Staff management only accessible to admin
- [ ] Delete order only accessible to admin
- [ ] Regular staff cannot access admin features

## 📱 WhatsApp Integration

### Message Templates
- [ ] Confirmation message format correct
- [ ] Ready message format correct
- [ ] Invoice message format correct
- [ ] Phone number formatting correct (91XXXXXXXXXX)

### WhatsApp Button
- [ ] Opens WhatsApp web/app
- [ ] Pre-filled message displays
- [ ] Customer phone number correct

## 🖨️ PDF Generation

### Invoice PDF
- [ ] PDF generates successfully
- [ ] Order details correct
- [ ] Customer details correct
- [ ] Payment details correct
- [ ] Barcode displays
- [ ] QR code displays
- [ ] Company info displays
- [ ] GST calculation correct
- [ ] Total amount correct

### Auto-Print
- [ ] PDF downloads after order creation
- [ ] Print dialog appears
- [ ] Can cancel print
- [ ] Can proceed with print

### Print All Orders
- [ ] "Print All" button works
- [ ] Downloads multiple PDFs
- [ ] Delay between downloads works
- [ ] Alert shows count

## 🐛 Error Handling

### Form Validation
- [ ] Empty fields show error
- [ ] Invalid email shows error
- [ ] Invalid phone shows error
- [ ] Invalid date shows error

### Network Errors
- [ ] API errors show flash message
- [ ] Failed operations show error

### Edge Cases
- [ ] No orders displays message
- [ ] No customers displays message
- [ ] No expenses displays message
- [ ] Empty search results displays message

## 🚀 Performance

### Page Load
- [ ] Dashboard loads in <2s
- [ ] Orders list loads in <2s
- [ ] Customer list loads in <2s

### Search
- [ ] Search responds instantly
- [ ] Filter updates immediately

### PDF Generation
- [ ] Single PDF generates in <3s
- [ ] Multiple PDFs don't freeze browser

## 📊 Data Persistence

### In-Memory Storage
- [ ] Orders persist during session
- [ ] Customers persist during session
- [ ] Expenses persist during session
- [ ] Staff persist during session
- [ ] Data resets on app restart (expected)

## ✅ Final Checks

- [ ] No console errors
- [ ] No broken images
- [ ] No broken links
- [ ] All icons display
- [ ] All fonts load
- [ ] CSS loads correctly
- [ ] JavaScript works
- [ ] No 404 errors
- [ ] No 500 errors

---

## 🎯 Test Results Summary

**Total Tests:** 200+
**Passed:** ___
**Failed:** ___
**Skipped:** ___

**Overall Status:** ⬜ PASS / ⬜ FAIL

**Tested By:** _______________
**Date:** _______________
**Notes:** _______________
