# ✅ QUICK ACTION CHECKLIST - Fix QR Code Error

## The Problem
You see: "QR code generation failed. Please ensure qrcode library is installed."

## The Fix (2 minutes)

### ☐ Step 1: Open PowerShell
Navigate to your project folder:
```powershell
cd C:\Users\hafij\OneDrive\Desktop\Go_green
```

### ☐ Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```
You should see `(venv)` at the start of your prompt.

### ☐ Step 3: Install the Library
```powershell
pip install qrcode[pil]
```
Wait for it to complete. You'll see:
```
Successfully installed ...
```

### ☐ Step 4: Verify Installation (Optional but Recommended)
```powershell
python VERIFY_QR_SETUP.py
```
You should see a ✅ next to "qrcode library"

### ☐ Step 5: Start Django
```powershell
python manage.py runserver
```
Look for this message:
```
✓ qrcode library is installed and ready for QR code generation
```

### ☐ Step 6: Test It
Open browser: http://127.0.0.1:8000/trees/location/1/

You should see the QR code image on the right side (no error!)

---

## That's It! ✨

The error is permanently fixed. No more QR code errors!

---

## If Something Goes Wrong

### Error: "pip: command not found"
**Fix:** Virtual environment not activated  
→ Run: `.\venv\Scripts\Activate.ps1`

### Error: "module not found"
**Fix:** Library didn't install  
→ Run: `pip install qrcode[pil] --upgrade`

### Still seeing error message?
→ Run: `python VERIFY_QR_SETUP.py`  
→ Check what's missing and install it

### Need detailed help?
→ Read: `QR_FIX_SUMMARY.md`  
→ Read: `QR_CODE_INSTALL_GUIDE.md`

---

## Summary

| What | Command |
|------|---------|
| Activate venv | `.\venv\Scripts\Activate.ps1` |
| Install library | `pip install qrcode[pil]` |
| Verify setup | `python VERIFY_QR_SETUP.py` |
| Start server | `python manage.py runserver` |
| Test QR codes | http://127.0.0.1:8000/trees/location/1/ |

---

**Need help?** See `QR_FIX_SUMMARY.md` for detailed explanation of what changed and why.
