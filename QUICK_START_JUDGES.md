# 🚀 Quick Start Guide - Green Campus Project

## For Judges, Evaluators & Hackathon Organizers

---

## ⚡ Quick Setup (5 minutes)

### Prerequisites
- Python 3.13+
- Windows PowerShell or Command Prompt
- Browser (Chrome, Firefox, Safari, Edge)
- Optional: Phone with QR scanner

### Step 1: Navigate to Project
```powershell
cd C:\Users\hafij\OneDrive\Desktop\Go_green
```

### Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies (if needed)
```powershell
pip install -r requirements.txt
```

### Step 4: Create Admin User (First Time Only)
```powershell
python manage.py createsuperuser
# Enter: username, email, password
```

### Step 5: Populate Demo Data
```powershell
python manage.py populate_data
```

### Step 6: Start Server
```powershell
python manage.py runserver
```

**Output Should Show:**
```
Starting development server at http://127.0.0.1:8000/
```

---

## 🎯 2-Minute Quick Demo

### Slide 1: Home Page
```
URL: http://127.0.0.1:8000/
Time: 15 seconds

What to show:
- Hero section with "Green Campus" title
- Statistics: Total Trees & Locations
- "Why Donate Trees?" section explaining QR transparency
- Call-to-action buttons
```

### Slide 2: Donation Process
```
URL: http://127.0.0.1:8000/trees/donate/
Time: 30 seconds

What to show:
- Simple donation form
- Select location dropdown
- Enter donor details
- Click "Donate" button
- System creates tree + QR code automatically
```

### Slide 3: View Trees & QR Codes
```
URL: http://127.0.0.1:8000/trees/tree/1/
Time: 30 seconds

What to show:
- Tree details (name, donor, location, date)
- Tree photo if available
- Status badge
```

### Slide 4: Location Detail with QR
```
URL: http://127.0.0.1:8000/trees/location/1/
Time: 30 seconds

What to show:
- Location information
- OpenStreetMap with location marker
- QR code in sidebar
- Trees planted at location
- Download & Print QR buttons
```

### Slide 5: Location Dashboard
```
URL: http://127.0.0.1:8000/trees/location-dashboard/
Time: 15 seconds

What to show:
- Professional statistics table
- Each location: Name, Type, Tree Count, Donations
- Summary card showing total locations
```

---

## 📱 Test QR Code Scanning

### On iPhone:
1. Open Camera app
2. Point at QR code on screen
3. Tap notification to open link
4. Location detail page loads

### On Android:
1. Open Google Lens (or any QR scanner)
2. Point at QR code on screen
3. Tap link
4. Location detail page loads

---

## 🔐 Admin Panel Access

```
URL: http://127.0.0.1:8000/admin/
Username: Your superuser username
Password: Your superuser password
```

**What to explore:**
- Trees (see all donated trees)
- Locations (see all planting locations)
- Donations (see donation tracking)
- Users (see registered users)
- Organizations (organization info)

---

## 🌳 Key Features to Highlight

### 1. Automatic QR Code Generation
- Every tree gets unique QR code
- Every location gets unique QR code
- QR codes generated on save (automatic)
- Located in `media/qrcodes/`

### 2. Complete Donation Tracking
- Track all donations
- See which location received donation
- See donation status (pending, approved, completed)

### 3. Real-Time Statistics
- Total trees planted
- Total locations
- Trees per location
- Donations per location

### 4. Professional Design
- Mobile-responsive
- Clean, modern UI
- No external frameworks (pure CSS)
- Consistent color scheme

### 5. User Authentication
- Register new users
- Login with credentials
- Role-based access (admin, donor, volunteer)
- Password security

---

## 🎓 Code Quality Points

**What Shows Good Programming:**

1. **Models** (Database Design)
   - `CustomUser` - User roles
   - `Location` - Places to plant trees
   - `Tree` - Individual trees
   - `Donation` - Donation tracking
   - Proper relationships (ForeignKey, etc.)

2. **Views** (Business Logic)
   - Function-based views (beginner-friendly)
   - Clear, readable code
   - Error handling
   - Data filtering and aggregation

3. **Templates** (User Interface)
   - Template inheritance
   - Dynamic content
   - Form handling
   - Responsive CSS

4. **Features** (Real Functionality)
   - File uploads (photos, QR images)
   - GPS coordinates
   - Automatic QR generation
   - Email notifications (OTP)
   - Payment confirmation workflow

---

## 📊 Test Data Provided

**Pre-populated data from `populate_data.py`:**

### Locations (6 total):
1. MIT Campus
2. Central Park
3. Front of A-BLOCK
4. Front of C-BLOCK
5. Roadside Boulevard
6. Community Garden

### Trees (5+ total):
- Mango tree at MIT Campus
- Neem tree at Central Park
- Banyan tree at Community Garden
- And more...

### Users:
- Admin user (you create via createsuperuser)
- Demo donors (created automatically)

---

## 🐛 Troubleshooting

### Issue: "Port 8000 already in use"
```powershell
python manage.py runserver 8001
# Then access at http://127.0.0.1:8001/
```

### Issue: "No module named qrcode"
```powershell
pip install qrcode[pil]
```

### Issue: "ModuleNotFoundError: No module named Django"
```powershell
pip install -r requirements.txt
```

### Issue: "Database not found"
```powershell
python manage.py migrate
python manage.py populate_data
```

### Issue: QR code not showing
- Check `media/qrcodes/` folder exists
- Ensure MEDIA_ROOT and MEDIA_URL configured in settings.py
- Check file permissions

---

## 📁 Project Structure

```
Go_green/
├── go_green/           # Project settings
│   ├── settings.py     # Configuration
│   ├── urls.py         # URL routing
│   └── wsgi.py         # WSGI config
├── users/              # User authentication app
│   ├── models.py       # CustomUser model
│   ├── views.py        # Login/Register views
│   └── urls.py         # Auth URLs
├── trees/              # Tree management app
│   ├── models.py       # Tree, Location models
│   ├── views.py        # Tree views + dashboard
│   ├── urls.py         # Tree URLs
│   └── templates/      # Tree templates
├── donations/          # Donation app
│   ├── models.py       # Donation model
│   ├── views.py        # Donation views
│   └── urls.py         # Donation URLs
├── templates/          # Global templates
│   ├── base.html       # Base template with navbar
│   └── home.html       # Home page
├── static/             # CSS, JS, images
├── media/              # User uploads (photos, QR codes)
├── requirements.txt    # Python dependencies
└── manage.py          # Django management
```

---

## ✅ Expected Flow

```
1. User lands on home page
   ↓
2. User clicks "Donate Trees"
   ↓
3. User fills donation form (location, name, etc.)
   ↓
4. System creates tree record
   ↓
5. QR code automatically generated
   ↓
6. User can view their donated tree
   ↓
7. User can scan QR code to verify
   ↓
8. Admin can see donation in dashboard
```

---

## 📈 Impact Metrics

**For Final Year Project/Hackathon Judges:**

| Metric | Value |
|--------|-------|
| Lines of Code | ~2000+ |
| Database Models | 5 |
| Views | 15+ |
| Templates | 10+ |
| Features | 20+ |
| Time to Demo | 2-3 minutes |

---

## 🎯 Talking Points

1. **Why QR Codes?**
   - Complete transparency
   - Anyone can verify
   - No special app needed (camera works)
   - Scalable to any number of trees

2. **Why Django?**
   - Powerful web framework
   - Built-in admin panel
   - Strong security
   - Easy to learn and scale

3. **Why This Approach?**
   - Simple and effective
   - No external frameworks (pure CSS)
   - Beginner-friendly code
   - Production-ready features

4. **Future Enhancements?**
   - Mobile app for iOS/Android
   - Real payment integration
   - Advanced analytics dashboard
   - Social sharing features
   - Tree health monitoring via photos

---

## 🏆 What Judges Will Look For

✅ **Functionality** - All features work as intended
✅ **Code Quality** - Clean, readable, well-structured
✅ **UI/UX** - Professional, intuitive, responsive
✅ **Database Design** - Proper relationships and normalization
✅ **Features** - Real functionality, not just mockups
✅ **Documentation** - Clear README and guides
✅ **Problem Solving** - QR codes solve transparency problem
✅ **Scalability** - Can handle growth

---

## 📞 Support

If something breaks:
1. Stop server (Ctrl+C)
2. Check error message in terminal
3. Try troubleshooting steps above
4. Check `settings.py` configuration
5. Ensure all migrations applied

---

## 🎉 You're All Set!

Your project is ready for:
- ✅ Final Year Project Submission
- ✅ Hackathon Demonstration  
- ✅ Interview Questions
- ✅ Peer Evaluation

**Good luck! 🌳**

---

**Questions?** Check the code comments or FINALIZATION_GUIDE.md for more details.
