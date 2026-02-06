from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# Customize admin display for CustomUser
class CustomUserAdmin(UserAdmin):
    """
    Admin interface for CustomUser model.
    Shows additional fields like role and phone number.
    """
    list_display = ('username', 'email', 'first_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'created_at')
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role', 'phone_number', 'organization')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
