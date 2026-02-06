#!/usr/bin/env python
"""
QR Code Setup Verification Script

This script checks if your environment is properly set up for QR code generation.
Run this before starting the Django server if you're having QR code issues.

USAGE:
  python VERIFY_QR_SETUP.py
"""

import sys
import subprocess

print("=" * 70)
print("QR CODE SETUP VERIFICATION")
print("=" * 70)
print()

# Check 1: Python version
print("✓ Checking Python version...")
print(f"  Python {sys.version.split()[0]} installed")
print()

# Check 2: Virtual environment
print("✓ Checking virtual environment...")
in_venv = hasattr(sys, 'real_prefix') or (
    hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
)
if in_venv:
    print("  ✅ Virtual environment is ACTIVE")
else:
    print("  ❌ Virtual environment is NOT active")
    print("  Please run: .\\venv\\Scripts\\Activate.ps1")
    print()
print()

# Check 3: Django installation
print("✓ Checking Django...")
try:
    import django
    print(f"  ✅ Django {django.get_version()} installed")
except ImportError:
    print("  ❌ Django NOT installed")
    print("  Run: pip install django")
    print()
print()

# Check 4: Pillow installation
print("✓ Checking Pillow (image library)...")
try:
    import PIL
    print(f"  ✅ Pillow {PIL.__version__} installed")
except ImportError:
    print("  ❌ Pillow NOT installed")
    print("  Run: pip install Pillow")
    print()
print()

# Check 5: qrcode installation (THE MOST IMPORTANT ONE)
print("✓ Checking qrcode library...")
try:
    import qrcode
    print(f"  ✅ qrcode {qrcode.__version__} installed - QR generation READY!")
except ImportError:
    print("  ❌ qrcode library NOT installed - THIS IS THE ISSUE!")
    print()
    print("  FIX THIS NOW:")
    print("    pip install qrcode[pil]")
    print()
    print("  Then run this script again to verify.")
print()

print("=" * 70)
print("NEXT STEPS:")
print("=" * 70)
print()
print("1. If qrcode shows ✅ (installed):")
print("   - Restart Django: python manage.py runserver")
print("   - Visit: http://127.0.0.1:8000/trees/location/1/")
print("   - You should see the QR code image (no error message)")
print()
print("2. If qrcode shows ❌ (NOT installed):")
print("   - Run: pip install qrcode[pil]")
print("   - Run this script again: python VERIFY_QR_SETUP.py")
print("   - Restart Django: python manage.py runserver")
print()
print("=" * 70)
