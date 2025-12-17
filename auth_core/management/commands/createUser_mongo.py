from auth_core.repositories.mongo_user_repository import MongoUserRepository

from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    def handle(self, *args, **options):
        repo = MongoUserRepository()
        # repo.create_user(email="admin@admin.com", password=make_password("1111"), role="admin")
        repo.create_user(email="tereta_denys@gmail.com", password=make_password("1111"), role="user")
        repo.create_user(email="dtereta@gmail.com", password=make_password("1111"), role="user")
        repo.create_user(email="polina21@gmail.com", password=make_password("1111"), role="user")
        repo.create_user(email="anton_petrov@gmail.com", password=make_password("1111"), role="user")