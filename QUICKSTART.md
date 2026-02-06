# 🚀 QUICK START GUIDE

## ⚡ Get Running in 30 Seconds

### **1. Open Terminal**
```powershell
cd c:\Users\hafij\OneDrive\Desktop\Go_green
venv\Scripts\activate
```

### **2. Start Server**
```powershell
python manage.py runserver 8000
```

### **3. Open Browser**
```
http://127.0.0.1:8000/
```

**Done!** ✅

---

## 🔐 Default Login

- **Username:** `admin`
- **Password:** `admin`

---

## 🌐 Main Pages

| Page | URL | Access |
|------|-----|--------|
| 🏠 Home | `http://127.0.0.1:8000/trees/` | Public |
| 🎁 Donate | `http://127.0.0.1:8000/donations/donate/` | Public |
| 📊 Dashboard | `http://127.0.0.1:8000/trees/dashboard/` | Login Required |
| 👨‍💼 Admin | `http://127.0.0.1:8000/admin/` | Admin Only |
| ➕ Add Tree | `http://127.0.0.1:8000/trees/add/` | Admin Only |

---

## 🧪 Test Scenarios

### **Scenario 1: Public User**
1. Go to home page
2. Browse all trees
3. Click on a tree to see details
4. Click "Donate Trees"
5. Fill donation form
6. Submit

### **Scenario 2: Create Account**
1. Click "Register"
2. Fill in:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `testpass123`
   - Role: `Donor` or `Volunteer`
3. Click "Create Account"
4. Login with new account

### **Scenario 3: Admin Features**
1. Login as admin (`admin/admin`)
2. Go to Dashboard
3. Click "Add Tree"
4. Fill in tree details:
   - Name: `Neem`
   - Donor: `John Doe`
   - Location: `Main Campus`
   - Choose photo
   - Set date planted
5. Click "Add Tree"
6. See tree on home page!

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `settings.py` | Configuration |
| `urls.py` | Main routes |
| `users/models.py` | User definition |
| `trees/models.py` | Tree definition |
| `donations/models.py` | Donation definition |
| `db.sqlite3` | Database file |
| `README.md` | Full documentation |
| `COMPLETE_GUIDE.md` | Detailed guide |

---

## 🛠️ Useful Commands

```powershell
# Add test data
python manage.py populate_data

# Django admin
python manage.py createsuperuser

# Database shell
python manage.py shell

# See database queries
python manage.py dbshell

# Stop server
# Press Ctrl + C
```

---

## 📧 Test Donations

Try donating:
1. Name: `Test Donor`
2. Trees: `10`
3. Type: `Mango`
4. Location: `Central Park`
5. Message: `For the environment!`

Then check `/admin/` to see the donation!

---

## 🎨 Customize

### Change Colors
Edit `base.html` CSS:
```css
#667eea → Your primary color
#764ba2 → Your secondary color
```

### Change App Name
Edit `go_green/settings.py`:
```python
# Change INSTALLED_APPS
INSTALLED_APPS = [
    'myapp',  # Your new app
]
```

### Add New Feature
1. Create new view in `views.py`
2. Add URL in `urls.py`
3. Create template in `templates/`
4. Link in navigation

---

## ✅ Checklist

- [x] Project created
- [x] Models defined
- [x] Database migrated
- [x] Users set up
- [x] Admin account created
- [x] Initial data loaded
- [x] Server running
- [x] Website accessible
- [x] All features working

**Status: READY FOR DEPLOYMENT! 🚀**

---

## 🐛 If Something Goes Wrong

### Fix Database
```powershell
# Delete and recreate
del db.sqlite3
python manage.py migrate
python manage.py createsuperuser
python manage.py populate_data
```

### Fix Imports
```powershell
# Reinstall packages
pip install -r requirements.txt
```

### Check Everything
```powershell
# Diagnostic check
python manage.py check
```

---

## 📱 Access from Other Device

If you want to access from another computer:

```powershell
# Instead of localhost
python manage.py runserver 0.0.0.0:8000

# Then visit:
http://YOUR_IP:8000
# where YOUR_IP is your computer's IP (e.g., 192.168.1.100)
```

---

## 🎓 Next: Learn More

Read `COMPLETE_GUIDE.md` for:
- Detailed explanation of each component
- How models work
- How views work
- How to add features
- Deployment instructions
- Troubleshooting tips

---

**You're all set! Have fun building! 🌳💚**
