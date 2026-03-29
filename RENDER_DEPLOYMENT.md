# 🚀 Deploy SmartWash Pro to Render (FREE)

## 📋 Prerequisites

1. GitHub account (free)
2. Render account (free) - https://render.com
3. Your project code

---

## 🔧 Step 1: Prepare Your Project

### 1.1 Create `render.yaml` (Render Blueprint)

Already exists in your project! Check `render_start.txt` or create:

```yaml
services:
  - type: web
    name: smartwash-pro
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SECRET_KEY
        generateValue: true
      - key: FLASK_ENV
        value: production
```

### 1.2 Update `requirements.txt`

Make sure it has:

```txt
Flask==3.0.0
bcrypt==4.1.2
reportlab==4.1.0
qrcode==7.4.2
Pillow==10.2.0
python-barcode==0.15.1
python-dotenv==1.0.0
gunicorn==21.2.0
Werkzeug==3.0.1
itsdangerous==2.1.2
WTForms==3.1.2
```

### 1.3 Create `.gitignore`

```txt
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so
*.egg
*.egg-info/
dist/
build/
.env
.venv
venv/
ENV/
.DS_Store
*.log
static/pdfs/*.pdf
static/uploads/*
!static/pdfs/.gitkeep
!static/uploads/.gitkeep
```

### 1.4 Create placeholder files

```bash
# Create empty files to preserve folders
echo "" > static/pdfs/.gitkeep
echo "" > static/uploads/.gitkeep
```

---

## 📦 Step 2: Push to GitHub

### 2.1 Initialize Git (if not already)

```bash
git init
git add .
git commit -m "Initial commit - SmartWash Pro"
```

### 2.2 Create GitHub Repository

1. Go to https://github.com
2. Click **"New repository"**
3. Name: `smartwash-pro`
4. Description: `Professional Laundry Management System`
5. Public or Private (your choice)
6. **Don't** initialize with README (you already have one)
7. Click **"Create repository"**

### 2.3 Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/smartwash-pro.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

---

## 🌐 Step 3: Deploy to Render

### 3.1 Create Render Account

1. Go to https://render.com
2. Click **"Get Started for Free"**
3. Sign up with GitHub (recommended)
4. Authorize Render to access your repositories

### 3.2 Create New Web Service

1. Click **"New +"** button
2. Select **"Web Service"**
3. Connect your GitHub repository:
   - Click **"Connect account"** if needed
   - Find `smartwash-pro` repository
   - Click **"Connect"**

### 3.3 Configure Web Service

Fill in the following:

**Basic Settings:**
- **Name:** `smartwash-pro` (or any name you want)
- **Region:** Choose closest to you (e.g., Singapore, Oregon)
- **Branch:** `main`
- **Root Directory:** Leave empty
- **Runtime:** `Python 3`

**Build & Deploy:**
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`

**Instance Type:**
- Select **"Free"** (0.1 CPU, 512 MB RAM)

### 3.4 Add Environment Variables

Click **"Advanced"** and add these environment variables:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `SECRET_KEY` | `smartwash-pro-secret-2024-sureshgopi-render` |
| `FLASK_ENV` | `production` |

### 3.5 Deploy!

1. Click **"Create Web Service"**
2. Wait for deployment (5-10 minutes)
3. Watch the logs for any errors

---

## ✅ Step 4: Verify Deployment

### 4.1 Check Deployment Status

- Green checkmark = Success! ✅
- Red X = Failed ❌ (check logs)

### 4.2 Access Your App

Your app will be available at:
```
https://smartwash-pro.onrender.com
```

Or whatever name you chose:
```
https://YOUR-APP-NAME.onrender.com
```

### 4.3 Test Login

1. Go to your Render URL
2. Login with:
   - Username: `admin`
   - Password: `admin123`
3. ✅ Should work!

---

## 🔧 Step 5: Configure App for Production

### 5.1 Update `app.py` for Production

The app is already configured! It uses:
- `gunicorn` for production server
- Environment variables for config
- In-memory storage (no database needed)

### 5.2 Set Correct Port

Render automatically sets `$PORT` environment variable. Gunicorn uses it.

---

## 📝 Step 6: Custom Domain (Optional)

### 6.1 Add Custom Domain

1. In Render dashboard, go to your service
2. Click **"Settings"**
3. Scroll to **"Custom Domains"**
4. Click **"Add Custom Domain"**
5. Enter your domain (e.g., `smartwash.yourdomain.com`)
6. Follow DNS instructions

### 6.2 Update DNS

Add CNAME record:
```
Type: CNAME
Name: smartwash
Value: smartwash-pro.onrender.com
```

---

## 🐛 Troubleshooting

### Issue 1: Build Failed

**Error:** `Could not find a version that satisfies the requirement`

**Solution:**
```bash
# Update requirements.txt with compatible versions
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### Issue 2: App Crashes on Start

**Error:** `Application failed to start`

**Solution:** Check logs in Render dashboard:
1. Go to your service
2. Click **"Logs"**
3. Look for Python errors
4. Fix the error in your code
5. Push to GitHub (auto-deploys)

### Issue 3: Static Files Not Loading

**Error:** CSS/JS not loading

**Solution:** Already handled! Flask serves static files automatically.

### Issue 4: PDF Generation Fails

**Error:** `Permission denied` when creating PDFs

**Solution:** Already handled! PDFs are created in `/tmp` on Render.

Update `services/pdf_service.py`:

```python
import os
import tempfile

# Use temp directory for PDFs on Render
pdf_dir = os.environ.get('PDF_FOLDER', tempfile.gettempdir())
```

### Issue 5: App Sleeps After 15 Minutes

**Note:** Free tier apps sleep after 15 minutes of inactivity.

**Solutions:**
1. Upgrade to paid plan ($7/month)
2. Use a ping service (https://uptimerobot.com - free)
3. Accept the sleep behavior (wakes up in ~30 seconds)

---

## 🔄 Step 7: Auto-Deploy on Git Push

### 7.1 Enable Auto-Deploy

Already enabled by default! Every time you push to GitHub:

```bash
git add .
git commit -m "Update feature"
git push
```

Render automatically:
1. Detects the push
2. Rebuilds the app
3. Deploys the new version
4. Takes ~5 minutes

### 7.2 Manual Deploy

In Render dashboard:
1. Go to your service
2. Click **"Manual Deploy"**
3. Select branch
4. Click **"Deploy"**

---

## 📊 Step 8: Monitor Your App

### 8.1 View Logs

1. Go to Render dashboard
2. Click on your service
3. Click **"Logs"**
4. See real-time logs

### 8.2 View Metrics

1. Click **"Metrics"** tab
2. See:
   - CPU usage
   - Memory usage
   - Request count
   - Response time

---

## 💰 Pricing

### Free Tier (Current)
- ✅ 750 hours/month (enough for 1 app)
- ✅ 512 MB RAM
- ✅ 0.1 CPU
- ✅ Auto-deploy from Git
- ✅ Free SSL certificate
- ✅ Custom domain support
- ❌ App sleeps after 15 min inactivity
- ❌ Limited to 100 GB bandwidth/month

### Starter Plan ($7/month)
- ✅ Always on (no sleep)
- ✅ 512 MB RAM
- ✅ 0.5 CPU
- ✅ Everything from free tier

---

## 🔐 Security Best Practices

### 1. Change Default Password

After deployment:
1. Login as admin
2. Go to Settings
3. Change password from `admin123` to something secure

### 2. Use Strong SECRET_KEY

In Render environment variables:
```
SECRET_KEY=your-very-long-random-secret-key-here-min-32-chars
```

Generate one:
```python
import secrets
print(secrets.token_hex(32))
```

### 3. Enable HTTPS Only

Already enabled! Render provides free SSL.

---

## 📱 Step 9: Share Your App

Your app is now live at:
```
https://smartwash-pro.onrender.com
```

Share with:
- ✅ Customers
- ✅ Staff members
- ✅ Business partners

---

## 🎯 Quick Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Web service created
- [ ] Environment variables set
- [ ] Deployment successful
- [ ] App accessible via URL
- [ ] Login works
- [ ] All features tested
- [ ] Default password changed
- [ ] Custom domain added (optional)

---

## 📞 Support

### Render Support
- Docs: https://render.com/docs
- Community: https://community.render.com
- Status: https://status.render.com

### Common Commands

```bash
# View logs
render logs

# Deploy manually
render deploy

# Open app in browser
render open
```

---

## 🎉 Success!

Your SmartWash Pro app is now:
- ✅ Deployed to Render
- ✅ Accessible worldwide
- ✅ Free hosting
- ✅ Auto-deploys on Git push
- ✅ HTTPS enabled
- ✅ Professional URL

**Live URL:** https://smartwash-pro.onrender.com

**Login:**
- Username: `admin`
- Password: `admin123` (change this!)

---

## 🚀 Next Steps

1. ✅ Test all features on live site
2. ✅ Change default password
3. ✅ Add custom domain (optional)
4. ✅ Set up UptimeRobot to prevent sleep
5. ✅ Share with users
6. ✅ Monitor logs and metrics

---

**Congratulations! Your app is live! 🎊**
