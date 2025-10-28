"""
Management command to create a default admin user if no superusers exist.
This is useful for automated deployments where shell access is not available.
"""

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import os

User = get_user_model()


class Command(BaseCommand):
    help = 'Creates a default admin user if no superusers exist'

    def handle(self, *args, **options):
        # Check if any superusers exist
        if User.objects.filter(is_superuser=True).exists():
            self.stdout.write(
                self.style.WARNING('Admin user already exists. Skipping creation.')
            )
            return

        # Get credentials from environment variables or use defaults
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@gardasakhva.ge')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'admin123')

        # Create superuser
        try:
            User.objects.create_superuser(
                username=username,
                email=email,
                password=password
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully created admin user: {username}'
                )
            )
            self.stdout.write(
                self.style.WARNING(
                    'IMPORTANT: Change the default password immediately!'
                )
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error creating admin user: {str(e)}')
            )
