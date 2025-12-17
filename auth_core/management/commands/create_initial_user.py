# auth_core/management/commands/create_initial_user.py

from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from auth_core.models import User #

class Command(BaseCommand):
    def handle(self, *args, **options):

        User.objects.create(
            email="admin@admin.com",
            password=make_password("1111"),
            role="admin"
        )

        User.objects.create(email="tereta.denys@gmail.com", password=make_password("1111"), role="user")
        User.objects.create(email="rak_danil@gmail.com", password=make_password("1111"), role="user")
        User.objects.create(email="anton_petrov@gmail.com", password=make_password("1111"), role="user")
        User.objects.create(email="polina@gmail.com", password=make_password("1111"), role="user")