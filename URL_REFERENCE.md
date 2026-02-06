# 🌐 GREEN CAMPUS - URL REFERENCE GUIDE

## 📍 All Available URLs

### **Base URL**
```
http://127.0.0.1:8000/
```

---

## 🏠 PUBLIC PAGES (No Login Required)

### **Home Page - Trees Gallery**
```
URL: http://127.0.0.1:8000/trees/
Method: GET
View Name: trees:public_view
Description: View all planted trees with filtering by location
Features:
  - Browse all trees
  - See donor names
  - Filter by location
  - View statistics
  - Click tree for details
Access: PUBLIC
```

### **Single Tree Details**
```
URL: http://127.0.0.1:8000/trees/tree/<id>/
Method: GET
View Name: trees:tree_detail
Example: http://127.0.0.1:8000/trees/tree/1/
Description: View detailed information about a single tree
Features:
  - Tree photo
  - Donor name
  - Location
  - Planting date
  - Status
  - Description
Access: PUBLIC
```

### **Donation Form**
```
URL: http://127.0.0.1:8000/donations/donate/
Method: GET, POST
View Name: donations:donate_trees
Description: Submit a tree donation
Form Fields:
  - Donor name (required)
  - Email (optional)
  - Phone (optional)
  - Number of trees (required)
  - Tree type (required)
  - Location (required)
  - Message (optional)
Access: PUBLIC
```

### **Donation Success Page**
```
URL: http://127.0.0.1:8000/donations/success/<id>/
Method: GET
View Name: donations:donation_success
Example: http://127.0.0.1:8000/donations/success/1/
Description: Donation confirmation page
Shows:
  - Donation details
  - Confirmation message
  - Next steps
Access: PUBLIC
```

### **All Donations List**
```
URL: http://127.0.0.1:8000/donations/list/
Method: GET
View Name: donations:donation_list
Description: View all donations with filters
Features:
  - Filter by status
  - See all donors
  - View donation details
  - Sort by date
Access: PUBLIC
```

---

## 🔐 AUTHENTICATION PAGES

### **User Login**
```
URL: http://127.0.0.1:8000/users/login/
Method: GET, POST
View Name: users:login
Description: User login page
Form Fields:
  - Username (required)
  - Password (required)
Features:
  - Login existing user
  - Redirect to dashboard
  - Link to register
Access: PUBLIC (redirect if authenticated)
```

### **User Registration**
```
URL: http://127.0.0.1:8000/users/register/
Method: GET, POST
View Name: users:register
Description: Create new user account
Form Fields:
  - Username (required)
  - Email (required)
  - Full name
  - Phone (optional)
  - Password (required)
  - Confirm password (required)
  - Role (required) - admin, donor, volunteer
Features:
  - Create account
  - Validate inputs
  - Check duplicates
  - Redirect to login
Access: PUBLIC (redirect if authenticated)
```

### **User Logout**
```
URL: http://127.0.0.1:8000/users/logout/
Method: GET
View Name: users:logout
Description: Logout current user
Features:
  - Clear session
  - Show goodbye message
  - Redirect to home
Access: LOGIN REQUIRED
```

---

## 📊 PROTECTED PAGES (Login Required)

### **User Dashboard**
```
URL: http://127.0.0.1:8000/trees/dashboard/
Method: GET
View Name: trees:dashboard
Description: User dashboard with statistics
Shows:
  - Total trees planted
  - Active locations
  - Total donors
  - Recent trees
  - Admin controls (if admin)
Features:
  - View statistics
  - Quick actions
  - Recent activity
  - Role-based content
Access: LOGIN REQUIRED
```

---

## 🛠️ ADMIN PAGES (Admin Only)

### **Add New Tree**
```
URL: http://127.0.0.1:8000/trees/add/
Method: GET, POST
View Name: trees:add_tree
Description: Admin form to add new tree
Form Fields:
  - Tree name (required)
  - Species (optional)
  - Donor name (required)
  - Location (required)
  - Date planted (required)
  - Description (optional)
  - Photo (optional)
Features:
  - File upload
  - Date picker
  - Location dropdown
  - Form validation
Access: ADMIN ONLY
```

### **All Trees List (Admin View)**
```
URL: http://127.0.0.1:8000/trees/list/
Method: GET
View Name: trees:tree_list
Description: Admin view of all trees
Features:
  - Table display
  - Filter by location
  - Show status
  - Show donor
  - Show date
  - Quick view link
  - Add tree button
Access: ADMIN ONLY
```

### **Django Admin Panel**
```
URL: http://127.0.0.1:8000/admin/
Method: GET, POST
View Name: admin:index
Description: Full Django admin interface
Models Available:
  - Users (CustomUser)
  - Organizations
  - Locations
  - Trees
  - Donations
  - Groups
  - Permissions
Features:
  - Create/edit/delete models
  - Search and filter
  - Bulk actions
  - Change logs
  - User management
Access: ADMIN ONLY (superuser)
```

---

## 🌳 ADMIN SUB-PAGES (Within Admin Panel)

### **User Management**
```
URL: /admin/users/customuser/
Features:
  - Create user
  - Edit user role
  - Manage permissions
  - View user list
  - Search users
```

### **Organization Management**
```
URL: /admin/trees/organization/
Features:
  - Create organization
  - Edit details
  - View all organizations
```

### **Location Management**
```
URL: /admin/trees/location/
Features:
  - Create location
  - Edit details
  - View tree count
  - Filter by type
```

### **Tree Management**
```
URL: /admin/trees/tree/
Features:
  - Create tree
  - Edit details
  - Upload photo
  - Change status
  - Filter by location
  - Search by name
```

### **Donation Management**
```
URL: /admin/donations/donation/
Features:
  - View donations
  - Change status
  - Filter by status
  - Search donors
  - Approve donations
```

---

## 🔄 API ENDPOINTS (None - Not Built)

This application is **NOT a REST API**. It's a traditional Django web application with:
- Template rendering
- Form submissions
- Session-based authentication
- No JSON endpoints (can be added in future)

---

## 🎯 COMMON USER FLOWS

### **Flow 1: New Visitor**
```
1. http://127.0.0.1:8000/trees/
   ↓ (Browse trees)
2. http://127.0.0.1:8000/trees/tree/1/
   ↓ (View tree details)
3. http://127.0.0.1:8000/donations/donate/
   ↓ (Donate trees)
4. http://127.0.0.1:8000/donations/success/1/
   ↓ (See confirmation)
```

### **Flow 2: New User Registration**
```
1. http://127.0.0.1:8000/users/register/
   ↓ (Create account)
2. http://127.0.0.1:8000/users/login/
   ↓ (Login)
3. http://127.0.0.1:8000/trees/dashboard/
   ↓ (See dashboard)
```

### **Flow 3: Admin Workflow**
```
1. http://127.0.0.1:8000/users/login/
   ↓ (Admin login)
2. http://127.0.0.1:8000/trees/dashboard/
   ↓ (View statistics)
3. http://127.0.0.1:8000/admin/donations/donation/
   ↓ (Review donations)
4. http://127.0.0.1:8000/trees/add/
   ↓ (Add tree from donation)
5. http://127.0.0.1:8000/trees/list/
   ↓ (Verify tree added)
```

---

## 📋 URL PATTERNS SUMMARY

| Path | View Name | Method | Access Level | Purpose |
|------|-----------|--------|--------------|---------|
| `/trees/` | public_view | GET | Public | Tree gallery |
| `/trees/tree/<id>/` | tree_detail | GET | Public | Tree details |
| `/trees/dashboard/` | dashboard | GET | Login Req. | User dashboard |
| `/trees/add/` | add_tree | GET, POST | Admin | Add tree |
| `/trees/list/` | tree_list | GET | Admin | All trees |
| `/donations/donate/` | donate_trees | GET, POST | Public | Donate form |
| `/donations/success/<id>/` | donation_success | GET | Public | Thank you |
| `/donations/list/` | donation_list | GET | Public | All donations |
| `/users/login/` | login_view | GET, POST | Public | Login |
| `/users/register/` | register_view | GET, POST | Public | Register |
| `/users/logout/` | logout_view | GET | Login Req. | Logout |
| `/admin/` | admin:index | GET, POST | Admin | Admin panel |

---

## 🔍 URL LOOKUP IN TEMPLATES

### **How to Link Pages in Templates**

Instead of hardcoding URLs, use Django's `{% url %}` tag:

```html
<!-- Good (Dynamic) -->
<a href="{% url 'trees:public_view' %}">Home</a>
<a href="{% url 'users:login' %}">Login</a>
<a href="{% url 'trees:tree_detail' tree.pk %}">View Tree</a>

<!-- Bad (Hardcoded) -->
<a href="/trees/">Home</a>
<a href="/users/login/">Login</a>
```

### **URL Names by App**

**Users App:**
- `users:login`
- `users:logout`
- `users:register`

**Trees App:**
- `trees:public_view`
- `trees:tree_detail`
- `trees:dashboard`
- `trees:add_tree`
- `trees:tree_list`

**Donations App:**
- `donations:donate_trees`
- `donations:donation_success`
- `donations:donation_list`

---

## 🔗 REDIRECT BEHAVIOR

| Event | Redirects To |
|-------|--------------|
| User visits `/` (root) | 404 error (use `/trees/`) |
| Login successful | `/trees/dashboard/` |
| Logout | `/trees/` |
| Register successful | `/users/login/` |
| Add tree success | `/trees/dashboard/` |
| Donate success | `/donations/success/<id>/` |
| Non-admin visits `/trees/add/` | Error message, stays on page |

---

## 🧪 TESTING URLS

### **Quick Test Checklist**

```
☐ http://127.0.0.1:8000/trees/
☐ http://127.0.0.1:8000/donations/donate/
☐ http://127.0.0.1:8000/users/register/
☐ http://127.0.0.1:8000/users/login/
☐ http://127.0.0.1:8000/trees/dashboard/ (login first)
☐ http://127.0.0.1:8000/admin/ (login as admin)
☐ http://127.0.0.1:8000/trees/add/ (login as admin)
```

---

## ❌ BROKEN URLS (404 Errors)

These URLs do **NOT** exist:

```
❌ http://127.0.0.1:8000/
❌ http://127.0.0.1:8000/home/
❌ http://127.0.0.1:8000/dashboard/
❌ http://127.0.0.1:8000/login/
❌ http://127.0.0.1:8000/logout/
❌ http://127.0.0.1:8000/trees/add/123/  (no edit view)
```

**Note:** Use the correct URLs from the "All Available URLs" section above.

---

## 🚀 NAVIGATION FLOW

```
┌─────────────────────────────────────────────────────┐
│              HOME (/trees/)                         │
│        - View all trees                             │
│        - Filter by location                         │
└──────────────┬──────────────────────────────────────┘
               │
    ┌──────────┼──────────┐
    │          │          │
    ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌─────────────┐
│ LOGIN  │ │REGISTER│ │DONATE TREES │
│(/users │ │(/users │ │(/donations/ │
│ /login)│ │/regist)│ │donate/)    │
└────────┘ └────────┘ └──────┬──────┘
    │          │             │
    └──────────┼─────────────┘
               │
               ▼
        ┌──────────────────┐
        │ DASHBOARD        │
        │(/trees/dashboard)│
        └──────────────────┘
               │
    ┌──────────┴──────────┐
    │                     │
    ▼                     ▼
┌────────────┐    ┌────────────┐
│  ADMIN     │    │  USER INFO │
│  PANEL     │    │  PROFILE   │
│(/admin/)   │    │  (Not yet) │
└────────────┘    └────────────┘
```

---

## 📞 DEBUGGING URLS

### **If you get 404 error:**

1. Check the URL is in the table above
2. Make sure you're using the exact path
3. Check if a login is required
4. Look at the error message in browser

### **If a page doesn't load:**

1. Check server is running (`python manage.py runserver`)
2. Check database is migrated (`python manage.py migrate`)
3. Check INSTALLED_APPS in settings.py
4. Run `python manage.py check`

---

**Happy browsing! 🌳**
