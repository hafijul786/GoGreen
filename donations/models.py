from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from trees.models import Location

# Donation model
class Donation(models.Model):
    """
    Represents a donation of trees by a donor.
    Donor enters name and number of trees, and trees are created automatically.
    This is a simple dummy donation system (no real payment).
    """
    
    # Donor information
    donor_name = models.CharField(
        max_length=200,
        help_text="Full name of the donor"
    )
    donor_email = models.EmailField(
        blank=True,
        help_text="Email address of the donor"
    )
    donor_phone = models.CharField(
        max_length=20,
        blank=True,
        help_text="Phone number of the donor"
    )
    
    # Donation details
    number_of_trees = models.IntegerField(
        validators=[MinValueValidator(1)],
        help_text="Number of trees being donated"
    )
    tree_type = models.CharField(
        max_length=200,
        help_text="Type of tree (e.g., Neem, Banyan, Oak)"
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        help_text="Where the trees will be planted"
    )
    
    # Message/Note from donor
    message = models.TextField(
        blank=True,
        help_text="Optional message from the donor"
    )
    
    # Timestamps
    donated_at = models.DateTimeField(
        default=timezone.now,
        help_text="When the donation was made"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Status
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        help_text="Status of the donation"
    )
    
    class Meta:
        verbose_name = 'Donation'
        verbose_name_plural = 'Donations'
        ordering = ['-donated_at']
    
    def __str__(self):
        return f"{self.donor_name} - {self.number_of_trees} trees"
