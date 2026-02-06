# QR Code Feature - Installation & Setup Guide

## ✅ Installation Status

### Currently Installed
- ✅ Django 6.0.1
- ✅ Pillow 12.1.0 (Image library)
- ✅ qrcode 8.2 (QR code generation)
- ✅ colorama (For colored terminal output)

---

## 🚀 Quick Start - FIX THE QR CODE ERROR

### ⚠️ If you see: "QR code generation failed. Please ensure qrcode library is installed."

**This is EASY to fix! Just run ONE command:**

```powershell
# Open PowerShell in your project folder
cd C:\Users\hafij\OneDrive\Desktop\Go_green

# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Install the qrcode library with Pillow support
pip install qrcode[pil]
```

**Then restart your Django server:**

```powershell
python manage.py runserver
```

---

### If you just cloned the project:

Open PowerShell and run:

```powershell
# Navigate to project folder
cd C:\Users\hafij\OneDrive\Desktop\Go_green

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install all dependencies (including qrcode)
pip install -r requirements.txt

# Start Django
python manage.py runserver
```

---

## 🔍 How to Verify It's Installed

When you start the Django server with `python manage.py runserver`, you should see:

✅ **Success message:**
```
✓ qrcode library is installed and ready for QR code generation
```

❌ **Error message (needs installation):**
```
⚠️  WARNING: qrcode library is NOT installed!
   QR code generation will not work.
   To fix this, run the following command in your terminal:
   pip install qrcode[pil]
```

---

## 📖 How QR Code Works

### 1. **Model: Location (trees/models.py)**
```python
def generate_qr_code(self):
    # Creates QR code linking to location detail page
    # Example: http://127.0.0.1:8000/trees/location/1/
    # Saves PNG image to: media/qrcodes/location_1_qr.png
    # Returns: "qrcodes/location_1_qr.png"
```

### 2. **View: location_detail (trees/views.py)**
```python
qr_code_path = location.generate_qr_code()
context = {'qr_code': qr_code_path}
```

### 3. **Template: location_detail.html**
```html
{% if qr_code %}
    <img src="{{ MEDIA_URL }}{{ qr_code }}" alt="QR Code">
{% else %}
    <p>QR code generation failed. Please ensure qrcode library is installed.</p>
{% endif %}
```

---

## 🧪 Testing QR Code Feature

### Step 1: Install the library
```powershell
pip install qrcode[pil]
```

### Step 2: Make sure server is running
```powershell
cd C:\Users\hafij\OneDrive\Desktop\Go_green
python manage.py runserver
```

### Step 3: Visit location page
```
http://127.0.0.1:8000/trees/location/1/
```

### Step 4: Look for QR Code
- Scroll down on the location detail page
- Look for "📱 Scan to Visit" section on the right sidebar
- You should see a QR code image (no error message!)

### Step 5: Test QR Code
- **On iPhone**: Open Camera app → Point at QR code → Tap notification
- **On Android**: Use Google Lens or any QR scanner app
- It should open the location page in your browser

---

## 📁 File Locations

| Component | File | Purpose |
|-----------|------|---------|
| QR Generation Method | `trees/models.py` | Generates QR codes for locations and trees |
| Startup Check | `go_green/settings.py` | Verifies qrcode is installed when Django starts |
| View Integration | `trees/views.py` | Passes QR code path to template |
| Template Display | `trees/templates/trees/location_detail.html` | Shows QR code image |

---

## 🛠️ Troubleshooting

### Problem: Still seeing the error message
**Solution:** 
1. Make sure virtual environment is activated: `.\venv\Scripts\Activate.ps1`
2. Reinstall the library: `pip install qrcode[pil] --upgrade`
3. Restart Django: `python manage.py runserver`
4. Check your terminal for startup message

### Problem: Virtual environment not activated
**Check:**
```powershell
# You should see "(venv)" at the start of your PowerShell prompt
(venv) PS C:\Users\hafij\OneDrive\Desktop\Go_green>

# If not, activate it:
.\venv\Scripts\Activate.ps1
```

### Problem: Command not found
**Make sure you're in the project folder:**
```powershell
cd C:\Users\hafij\OneDrive\Desktop\Go_green
```

---

## ✨ What Changed (Fix Details)

**The library is already in `requirements.txt`** - it just needs to be installed.

**New improvements:**
- ✅ Settings.py now shows a startup message when qrcode is missing
- ✅ Better error handling in models.py with clear instructions
- ✅ Templates display helpful error message if library isn't available
- ✅ All existing QR logic stays the same - no rewrite needed
| Template Display | `trees/templates/trees/location_detail.html` | Line ~80 |
| Generated Images | `media/qrcodes/location_*.png` | Auto-created |
| Dependencies | `requirements.txt` | Line 3 |

---

## ⚠️ Troubleshooting

### Problem: "QR code generation failed"
**Solution:**
```powershell
pip install qrcode[pil]
```

### Problem: "ImportError: No module named qrcode"
**Solution:**
```powershell
pip install qrcode[pil] --upgrade
```

### Problem: "media/qrcodes/ directory doesn't exist"
**Solution:** The directory is created automatically. If it fails:
```powershell
# Create it manually
mkdir media\qrcodes

# Give permissions (if needed)
icacls "media\qrcodes" /grant:r "%USERNAME%":F
```

### Problem: QR code image not showing
**Checklist:**
- [ ] Is `MEDIA_URL` set correctly in `settings.py`?
  ```python
  MEDIA_URL = '/media/'
  MEDIA_ROOT = BASE_DIR / 'media'
  ```
- [ ] Is `media` folder URL configured in `urls.py`?
  ```python
  if settings.DEBUG:
      urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  ```
- [ ] Does `media/qrcodes/` folder exist?
- [ ] Is there a PNG file in `media/qrcodes/`?

---

## 🛠️ Required Libraries Explained

| Library | Version | Purpose | Installation |
|---------|---------|---------|--------------|
| **Django** | 6.0.1 | Web framework | Built-in |
| **Pillow** | 12.1.0 | Image processing | `pip install Pillow` |
| **qrcode[pil]** | 8.2 | QR code generation | `pip install qrcode[pil]` |
| **sqlparse** | 0.5.5 | SQL formatting | Built-in |
| **asgiref** | 3.11.0 | Async support | Built-in |
| **tzdata** | 2025.3 | Timezone data | Built-in |

---

## 💡 Key Points

✅ **QR codes are generated dynamically** when you visit a location page
✅ **QR codes are cached** in media/qrcodes/ folder
✅ **QR codes link to public pages** - no login needed to scan
✅ **Works on all devices** - Any QR code reader app works
✅ **Beginner-friendly** - Simple Python code, no advanced concepts

---

## 📱 What Happens When Someone Scans

1. **User scans QR code** with phone camera
2. **Phone opens URL**: `http://127.0.0.1:8000/trees/location/{id}/`
3. **Location detail page** loads in browser
4. **User can see**:
   - Location information
   - Trees planted there
   - Map (if coordinates set)
   - Donation information

---

## 🔗 QR Code URL Format

For **Local Development**:
```
http://127.0.0.1:8000/trees/location/{location_id}/
```

For **Production** (when you deploy):
```
https://yourdomain.com/trees/location/{location_id}/
```

To update for production, edit `trees/models.py` line ~106:
```python
# Change from:
qr_url = f"http://127.0.0.1:8000/trees/location/{self.id}/"

# To:
qr_url = f"https://yourdomain.com/trees/location/{self.id}/"
```

---

## ✨ Feature Summary

**What's Included:**
- ✅ Automatic QR code generation for each location
- ✅ Beautiful QR code display on location pages
- ✅ Works on mobile devices (iPhone, Android)
- ✅ No server requirements beyond standard Django
- ✅ Error handling if library not installed
- ✅ Clean, beginner-friendly code

**Permissions Needed:**
- Read access to `media/qrcodes/` folder
- Write access to create PNG files

**Dependencies:**
- `qrcode[pil]` library (installed via `requirements.txt`)

---

## 📞 Support

If you still have issues:
1. Check if `pip list | findstr qrcode` shows qrcode installed
2. Check if `media/qrcodes/` folder exists and has PNG files
3. Check Django console for error messages (scroll up in terminal)
4. Restart the server after installing libraries

---

**Your QR code feature is ready! 🎉**
