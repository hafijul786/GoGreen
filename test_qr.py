#!/usr/bin/env python
import os
import sys

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'go_green.settings')
sys.path.insert(0, '/c/Users/hafij/OneDrive/Desktop/Go_green')

import django
django.setup()

# Test imports
print("=" * 60)
print("QR CODE GENERATION TEST")
print("=" * 60)

# Check if qrcode is imported successfully
try:
    import qrcode
    print("✅ qrcode library imported successfully")
except ImportError as e:
    print(f"❌ qrcode import failed: {e}")
    sys.exit(1)

# Check if PIL is imported
try:
    from PIL import Image
    print("✅ PIL/Pillow imported successfully")
except ImportError as e:
    print(f"❌ PIL import failed: {e}")
    sys.exit(1)

# Test Location model
from trees.models import Location, QRCODE_AVAILABLE

print(f"✅ QRCODE_AVAILABLE = {QRCODE_AVAILABLE}")

# Get first location
loc = Location.objects.first()
if loc:
    print(f"\n✅ Found location: {loc.name}")
    print(f"   ID: {loc.id}")
    
    # Generate QR code
    qr_path = loc.generate_qr_code()
    if qr_path:
        print(f"✅ QR code generated: {qr_path}")
    else:
        print("❌ QR code generation returned None")
else:
    print("⚠️  No locations in database")

print("\n" + "=" * 60)
print("TEST COMPLETED")
print("=" * 60)
