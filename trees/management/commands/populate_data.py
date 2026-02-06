from django.core.management.base import BaseCommand
from trees.models import Organization, Location
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populate initial data for Green Campus'

    def handle(self, *args, **options):
        # Create Organization
        org, created = Organization.objects.get_or_create(
            name='Green Campus & Community Initiative',
            defaults={
                'description': 'A university-wide initiative to promote tree plantation and environmental conservation',
                'email': 'contact@greencampus.edu',
                'phone': '+1 (555) 123-4567',
                'address': 'University Campus, Main Gate',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'✓ Created organization: {org.name}'))
        else:
            self.stdout.write(f'✓ Organization already exists: {org.name}')

        # Create Locations
        locations_data = [
            {
                'name': 'MIT Campus',
                'location_type': 'campus',
                'address': 'MIT Main Campus Area',
                'description': 'Massachusetts Institute of Technology campus grounds'
            },
            {
                'name': 'Front of A-BLOCK',
                'location_type': 'campus',
                'address': 'Academic Building A',
                'description': 'Front entrance area of A-Block building'
            },
            {
                'name': 'Front of C-BLOCK',
                'location_type': 'campus',
                'address': 'Academic Building C',
                'description': 'Front entrance area of C-Block building'
            },
            {
                'name': 'Central Park',
                'location_type': 'park',
                'address': 'City Center Park',
                'description': 'Public green space in the city center'
            },
            {
                'name': 'Roadside Boulevard',
                'location_type': 'roadside',
                'address': 'Main Highway Avenue',
                'description': 'Road beautification project'
            },
            {
                'name': 'Community Garden',
                'location_type': 'community',
                'address': 'Residential Area - West Block',
                'description': 'Community managed green space'
            },
        ]

        for loc_data in locations_data:
            loc, created = Location.objects.get_or_create(
                name=loc_data['name'],
                organization=org,
                defaults={
                    'location_type': loc_data['location_type'],
                    'address': loc_data['address'],
                    'description': loc_data['description'],
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created location: {loc.name}'))
            else:
                self.stdout.write(f'✓ Location already exists: {loc.name}')

        self.stdout.write(self.style.SUCCESS('\n✨ Initial data created successfully!'))
