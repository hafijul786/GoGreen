# 🌳 Green Campus & Community Tree Donation Platform

A complete, beginner-friendly Django web application for managing tree donations and plantation initiatives.

## ✨ Features

### ✅ Completed Features:

1. **User Authentication System**
   - Custom user model with roles (Admin, Donor, Student/Volunteer)
   - User registration and login
   - Secure logout functionality

2. **Tree Management**
   - Admin can add and manage planted trees
   - Store tree name, species, donor info, location, photos, and planting date
   - Track tree health status (Alive, Unhealthy, Dead)

3. **Donation System**
   - Simple donation form (no payment required - dummy system)
   - Donors enter name and number of trees
   - Automatic donation tracking

4. **Dashboard**
   - Personalized user dashboard
   - Admin controls for managing trees and donations
   - Display statistics (total trees, locations, donors)

5. **Public Transparency**
   - Public page showing all planted trees
   - Donor recognition
   - Tree details with photos
   - Location-based filtering

6. **Organization & Location Management**
   - One main organization (Green Campus)
   - Multiple location types (Campus, Park, Roadside, Community)
   - Tree count by location

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Windows (or adapt commands for your OS)

### Installation Steps

1. **Navigate to project directory:**
   ```powershell
   cd c:\Users\hafij\OneDrive\Desktop\Go_green
   ```

2. **Activate virtual environment:**
   ```powershell
   venv\Scripts\activate
   ```

3. **Run the development server:**
   ```powershell
   C:/Users/hafij/OneDrive/Desktop/Go_green/venv/Scripts/python.exe manage.py runserver 8000
   ```

4. **Open in browser:**
   - Visit: `http://127.0.0.1:8000/`

### First Time Setup (Already Done)

If you want to recreate from scratch:

```powershell
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser

# Populate initial data
python manage.py populate_data

# Start server
python manage.py runserver 8000
```

## 🔐 Login Credentials

### Admin Account (Pre-created)
- **Username:** `admin`
- **Password:** `admin`
- **Role:** Administrator

### How to Create Test Users

1. Visit: `http://127.0.0.1:8000/users/register/`
2. Fill the form:
   - Username: `donor1`
   - Email: `donor@example.com`
   - Password: `testpass123`
   - Role: `Donor`
3. Click "Create Account"
4. Login with your credentials

## 📍 Project Structure

```
Go_green/
├── manage.py                      # Django management script
├── db.sqlite3                     # Database file
├── go_green/                      # Main project settings
│   ├── settings.py               # Configuration
│   ├── urls.py                   # Main URL router
│   └── wsgi.py                   # WSGI configuration
├── users/                        # User authentication app
│   ├── models.py                 # CustomUser model
│   ├── views.py                  # Login, logout, register views
│   ├── urls.py                   # User URLs
│   ├── templates/users/          # User templates
│   │   ├── login.html
│   │   └── register.html
│   └── admin.py                  # Admin configuration
├── trees/                        # Tree management app
│   ├── models.py                 # Organization, Location, Tree models
│   ├── views.py                  # Tree views
│   ├── urls.py                   # Tree URLs
│   ├── templates/trees/          # Tree templates
│   │   ├── public_view.html
│   │   ├── dashboard.html
│   │   ├── add_tree.html
│   │   ├── tree_detail.html
│   │   └── tree_list.html
│   ├── admin.py                  # Admin configuration
│   └── management/commands/      # Custom Django commands
│       └── populate_data.py      # Initial data population
├── donations/                    # Donation management app
│   ├── models.py                 # Donation model
│   ├── views.py                  # Donation views
│   ├── urls.py                   # Donation URLs
│   ├── templates/donations/      # Donation templates
│   │   ├── donate_trees.html
│   │   ├── donation_success.html
│   │   └── donation_list.html
│   └── admin.py                  # Admin configuration
├── templates/                    # Base template
│   └── base.html                 # Shared layout
├── static/                       # Static files (CSS, JS, images)
└── media/                        # User uploads (tree photos)
```

## 🌐 Website Navigation

### Public Pages (No Login Required)
- **Home:** `http://127.0.0.1:8000/trees/` - View all planted trees
- **Donate:** `http://127.0.0.1:8000/donations/donate/` - Donate trees
- **Tree Details:** `http://127.0.0.1:8000/trees/tree/<id>/` - View single tree

### Authentication Pages
- **Login:** `http://127.0.0.1:8000/users/login/`
- **Register:** `http://127.0.0.1:8000/users/register/`
- **Logout:** `http://127.0.0.1:8000/users/logout/`

### Dashboard (Login Required)
- **Dashboard:** `http://127.0.0.1:8000/trees/dashboard/` - User dashboard

### Admin Pages (Admin Only)
- **Admin Panel:** `http://127.0.0.1:8000/admin/` - Django admin interface
- **Add Tree:** `http://127.0.0.1:8000/trees/add/` - Add new tree
- **All Trees:** `http://127.0.0.1:8000/trees/list/` - View all trees
- **Donations:** `http://127.0.0.1:8000/donations/list/` - View all donations

## 📚 Code Explanation

### Simple Function-Based Views

All views use **function-based views** (not class-based) for simplicity:

```python
# Example: Login view
def login_view(request):
    if request.method == 'POST':
        # Process login
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('trees:dashboard')
    return render(request, 'users/login.html')
```

### Custom User Model

Simple role-based access control:

```python
class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('donor', 'Donor'),
        ('volunteer', 'Student/Volunteer'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
```

### Tree Model

Stores all tree information:

```python
class Tree(models.Model):
    name = models.CharField(max_length=200)
    species = models.CharField(max_length=200)
    donor_name = models.CharField(max_length=200)
    location = models.ForeignKey(Location, on_delete=models.SET_NULL)
    photo = models.ImageField(upload_to='trees/%Y/%m/')
    date_planted = models.DateField()
    status = models.CharField(choices=STATUS_CHOICES)
```

## 🎨 Frontend

- **Base Template:** `templates/base.html` - Shared navigation and styling
- **Responsive Design:** Works on desktop and mobile
- **Colors:** Purple gradient (#667eea to #764ba2)
- **Framework:** Plain HTML, CSS, JavaScript (no React or other frameworks)

## 🔒 Security Features

- **CSRF Protection:** All forms use `{% csrf_token %}`
- **Login Required:** Protected views use `@login_required` decorator
- **Permissions:** Role-based access control
- **Password Hashing:** Django's built-in password hashing

## 📊 Database

- **Type:** SQLite (sqlite3)
- **File:** `db.sqlite3`
- **Models:** CustomUser, Organization, Location, Tree, Donation

## 🛠️ How to Add a New Feature

### Example: Adding a "Gallery" Page

1. **Create a view in trees/views.py:**
   ```python
   def gallery(request):
       trees = Tree.objects.filter(photo__isnull=False)
       return render(request, 'trees/gallery.html', {'trees': trees})
   ```

2. **Add URL in trees/urls.py:**
   ```python
   path('gallery/', views.gallery, name='gallery'),
   ```

3. **Create template in trees/templates/trees/gallery.html**

4. **Add link in base.html navigation**

That's it! No complex routing or configuration needed.

## 🐛 Troubleshooting

### "Port 8000 already in use"
```powershell
python manage.py runserver 8001
```

### Database locked error
Delete `db.sqlite3` and re-run migrations:
```powershell
python manage.py migrate
```

### Static files not loading
Run this command:
```powershell
python manage.py collectstatic --noinput
```

## 📝 Common Django Commands

```powershell
# Start development server
python manage.py runserver

# Create migrations after model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# View database queries
python manage.py sqlmigrate trees 0001
```

## 🎓 Learning Resources

- **Django Official Docs:** https://docs.djangoproject.com/
- **Django Models:** https://docs.djangoproject.com/en/6.0/topics/db/models/
- **Django Views:** https://docs.djangoproject.com/en/6.0/topics/http/views/
- **Django Forms:** https://docs.djangoproject.com/en/6.0/topics/forms/

## 🚢 Deployment

This application is ready for deployment on:
- **Heroku** (with Procfile and requirements.txt)
- **AWS** (Elastic Beanstalk)
- **PythonAnywhere**
- **Railway**
- **Any WSGI-compatible server**

For production, remember to:
1. Change `DEBUG = False` in settings.py
2. Set a strong `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Use a production database (PostgreSQL)
5. Set up email configuration

## 📄 License

This is an educational project. Feel free to use and modify for your needs.

## 🤝 Support

For questions or issues, refer to the Django documentation or the comments in the code.

---

**Happy coding! 🌱 Let's build a greener future together!**
