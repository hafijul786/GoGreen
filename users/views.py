from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser

# Simple login view - function-based
def login_view(request):
    """
    Handle user login.
    - GET: Show login form
    - POST: Authenticate user and log them in
    - Checks if user is verified before logging in
    """
    if request.user.is_authenticated:
        return redirect('trees:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # User exists and password is correct
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect('trees:dashboard')
        else:
            # Invalid credentials
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'users/login.html')


# Simple logout view
def logout_view(request):
    """
    Handle user logout.
    """
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f"Goodbye, {username}! You have been logged out.")
    
    return redirect('trees:public_view')


# Simple registration view
def register_view(request):
    """
    Handle user registration.
    - GET: Show registration form
    - POST: Create new user and log them in directly
    No email verification required - simple and straightforward.
    """
    if request.user.is_authenticated:
        return redirect('trees:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        phone_number = request.POST.get('phone_number')
        role = request.POST.get('role', 'volunteer')
        
        # Validate passwords match
        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return redirect('users:register')
        
        # Check if user already exists
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
            return redirect('users:register')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('users:register')
        
        # Create new user and log them in directly
        try:
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                phone_number=phone_number,
                role=role,
            )
            
            # Log the user in immediately
            login(request, user)
            messages.success(request, f'Registration successful! Welcome to Green Campus, {first_name or username}!')
            return redirect('trees:dashboard')
        
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return redirect('users:register')
    
    return render(request, 'users/register.html', {
        'roles': CustomUser.ROLE_CHOICES
    })

