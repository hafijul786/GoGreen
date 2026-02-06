#!/usr/bin/env python
import os
import sys

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'go_green.settings')
sys.path.insert(0, 'C:\\Users\\hafij\\OneDrive\\Desktop\\Go_green')

import django
django.setup()

from django.test import RequestFactory
from trees.views import location_detail
from trees.models import Location

# Get a location
location = Location.objects.first()

if location:
    print("=" * 70)
    print("QR CODE PATH VERIFICATION")
    print("=" * 70)
    print(f"\nLocation: {location.name} (ID: {location.id})")
    
    # Generate QR code
    qr_path = location.generate_qr_code()
    print(f"QR Path from model: {qr_path}")
    
    # Create a mock request
    factory = RequestFactory()
    request = factory.get(f'/trees/location/{location.id}/')
    
    # Get the view response
    response = location_detail(request, location.id)
    
    # Check context
    if hasattr(response, 'context_data'):
        context = response.context_data
        print(f"\nContext values:")
        print(f"  qr_code: {context.get('qr_code')}")
        print(f"  MEDIA_URL: {context.get('MEDIA_URL')}")
        
        # Show the complete URL
        if context.get('MEDIA_URL') and context.get('qr_code'):
            full_url = context['MEDIA_URL'] + context['qr_code']
            print(f"\nFull URL in template: {full_url}")
    
    # Check if file exists
    from django.conf import settings
    actual_file_path = os.path.join(settings.MEDIA_ROOT, qr_path)
    exists = os.path.exists(actual_file_path)
    print(f"\nFile exists on disk: {exists}")
    if exists:
        file_size = os.path.getsize(actual_file_path)
        print(f"  Location: {actual_file_path}")
        print(f"  Size: {file_size} bytes")
    
    print("\n" + "=" * 70)
    
else:
    print("No locations found in database")
