# QR Code Installation Guide for Green Campus

## What is QR Code Feature?

Each location in your Green Campus project can generate a unique QR code that links directly to its detail page. When someone scans the QR code with a phone camera or QR code reader, they're taken to that location's page.

## Installation Steps

### Step 1: Install the qrcode library

Run this command in your terminal (in your project directory):

```bash
pip install qrcode[pil]
```

This installs:
- **qrcode** - QR code generation library
- **pillow** - Image processing library (PIL) for creating the QR code images

### Step 2: Verify Installation

Check if the installation was successful:

```bash
pip list | grep -i qrcode
pip list | grep -i pillow
```

You should see both packages listed with version numbers.

### Step 3: Update requirements.txt (Optional but recommended)

To make sure future installations include QR code support:

```bash
pip freeze > requirements.txt
```

Or manually add to requirements.txt:
```
qrcode[pil]>=7.3.1
Pillow>=9.0.0
```

### Step 4: Test the Feature

1. Start your Django server (if not running):
```bash
python manage.py runserver
```

2. Visit a location detail page:
```
http://127.0.0.1:8000/trees/location/1/
```

3. Scroll down to see the QR code image

4. Try scanning it with your phone's camera - it should open the location page!

---

## How It Works

### Code Overview

**In `trees/models.py`:**
```python
def generate_qr_code(self):
    """Generate QR code for location"""
    import qrcode
    
    # Create the URL for the QR code
    qr_url = f"http://127.0.0.1:8000/trees/location/{self.id}/"
    
    # Generate QR code image
    qr = qrcode.QRCode(version=1, ...)
    qr.add_data(qr_url)
    qr.make(fit=True)
    img = qr.make_image()
    
    # Save image to media/qrcodes/ folder
    img.save(qr_path)
    return relative_path
```

**In `trees/views.py`:**
```python
def location_detail(request, pk):
    location = get_object_or_404(Location, pk=pk)
    qr_code_path = location.generate_qr_code()  # Generate QR code
    # ...
    context = {'qr_code': qr_code_path}
```

**In `location_detail.html`:**
```html
{% if qr_code %}
    <img src="{{ MEDIA_URL }}{{ qr_code }}" alt="QR Code">
{% endif %}
```

---

## QR Code Features

✅ **Automatic Generation** - Generated when location detail page is accessed
✅ **Cached** - Saved to `/media/qrcodes/` folder (not regenerated every time)
✅ **Scannable** - Works with any QR code reader app
✅ **Direct Link** - Scans directly to location page
✅ **Beginner-Friendly** - Simple Python code, no advanced logic

---

## Customization

### Change QR Code Size

In `trees/models.py`, modify the `box_size` parameter:

```python
qr = qrcode.QRCode(
    version=1,
    box_size=10,  # Change this (5-15 typical)
    border=4,     # Change this (1-10 typical)
    ...
)
```

- `box_size=10` = Standard size
- `box_size=5` = Smaller QR code
- `box_size=15` = Larger QR code

### Change QR Code URL

For production, update the URL format:

```python
# Instead of:
qr_url = f"http://127.0.0.1:8000/trees/location/{self.id}/"

# Use:
from django.urls import reverse
from django.conf import settings

domain = settings.DOMAIN_URL  # Set in settings.py
qr_url = domain + reverse('trees:location_detail', args=[self.id])
```

---

## File Structure

After running the feature, your media folder will look like:

```
media/
├── qrcodes/
│   ├── location_1_qr.png
│   ├── location_2_qr.png
│   ├── location_3_qr.png
│   └── ...
└── trees/
    └── (tree photos)
```

---

## Troubleshooting

### "QR code generation failed"

**Solution:** Install the qrcode library:
```bash
pip install qrcode[pil]
```

### "MediaURL not working"

**Make sure in settings.py:**
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

And in main `urls.py`:
```python
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### "Scanned QR opens wrong page"

The QR code encodes: `http://127.0.0.1:8000/trees/location/{id}/`

In production, this URL will need to point to your live domain.

---

## Production Notes

For live deployment:

1. Update the domain in `generate_qr_code()`:
```python
qr_url = f"https://yourdomain.com/trees/location/{self.id}/"
```

2. Ensure `/media/qrcodes/` directory exists and is writable

3. Consider adding a management command to regenerate QR codes:
```bash
python manage.py regenerate_qr_codes
```

---

## Testing with Your Phone

1. Visit location page on your computer
2. Take a screenshot of the QR code
3. Email it to yourself
4. Open on phone, zoom in
5. iPhone: Open Camera app, point at QR code
6. Android: Use Google Lens or similar
7. Should open the location page!

---

## Need Help?

Check these if something's not working:

1. Is qrcode installed? → `pip list | grep qrcode`
2. Is media folder created? → Check `/media/qrcodes/`
3. Are media URLs configured? → Check `settings.py` and `urls.py`
4. Is JavaScript enabled? → Not needed for QR codes, just images
5. Are you in /media/ or just looking at HTML? → Check the network tab

---

**Your QR code feature is ready! 📱**

Each location now has a scannable QR code. Great for printing location maps, posting around campus, or sharing with donors!
