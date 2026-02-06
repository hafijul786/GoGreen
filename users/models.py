from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom User Model with roles
class CustomUser(AbstractUser):
    """
    Custom user model that extends Django's AbstractUser.
    Allows us to add roles and custom fields.
    """
    
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('donor', 'Donor'),
        ('volunteer', 'Student/Volunteer'),
    ]
    
    # User role - determines what features they can access
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='volunteer',
        help_text="User's role in the platform"
    )
    
    # Optional phone number for contact
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True,
        help_text="Contact phone number"
    )
    
    # Organization (we'll use this in Step 3)
    organization = models.CharField(
        max_length=100,
        default='Green Campus',
        help_text="Associated organization"
    )
    
    # Created timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    def is_admin_user(self):
        """Check if user is an admin"""
        return self.role == 'admin'
    
    def is_donor(self):
        """Check if user is a donor"""
        return self.role == 'donor'
    
    def is_volunteer(self):
        """Check if user is a volunteer"""
        return self.role == 'volunteer'
