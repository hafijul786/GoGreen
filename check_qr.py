import sys
sys.path.insert(0, '/c/Users/hafij/OneDrive/Desktop/Go_green')

import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'go_green.settings')

import django
django.setup()

from trees.models import Location

# Get the first location
loc = Location.objects.first()
if loc:
    print(f"Location ID: {loc.id}")
    print(f"Location Name: {loc.name}")
    
    # Check what the generate_qr_code would create
    try:
        import qrcode
        qr_url = f"http://127.0.0.1:8000/trees/location/{loc.id}/"
        print(f"QR URL that will be encoded: {qr_url}")
        
        # Create QR code and check the data
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_url)
        qr.make(fit=True)
        print(f"QR Code data added successfully")
        print(f"QR Code content: {qr_url}")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("No locations found")
