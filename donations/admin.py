from django.contrib import admin
from .models import Donation


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    """Admin interface for Donation"""
    list_display = ('donor_name', 'number_of_trees', 'tree_type', 'location', 'status', 'donated_at')
    list_filter = ('status', 'location', 'donated_at')
    search_fields = ('donor_name', 'donor_email', 'tree_type')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Donor Information', {
            'fields': ('donor_name', 'donor_email', 'donor_phone')
        }),
        ('Donation Details', {
            'fields': ('number_of_trees', 'tree_type', 'location', 'message')
        }),
        ('Status & Dates', {
            'fields': ('status', 'donated_at', 'created_at')
        }),
    )
