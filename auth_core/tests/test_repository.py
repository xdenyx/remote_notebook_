import pytest
from auth_core.models import User
from django.urls import reverse
from django.contrib.auth.hashers import make_password
from auth_core.repositories.user_repositories import UserRepository


@pytest.mark.django_db  # декоратор для работы с временной БД
def test_django_repository_get_by_email():
    email = "test@test.com"
    raw_password = "password"

    # Створюємо користувача
    User.objects.create(
        email=email,
        password=make_password(raw_password)
    )

    repo = UserRepository()
    user = repo.get_by_email(email)

    assert user is not None
    assert user.email == email

    # Перевіряємо, що репозиторій вміє звіряти паролі

    assert repo.check_password(user, raw_password) is True
    assert repo.check_password(user, "wrong") is False