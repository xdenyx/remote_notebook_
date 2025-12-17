import pytest
from django.contrib.auth.hashers import make_password
from auth_core.models import User, UserProfile
from auth_core.repositories.profile_repository import ProfileRepository


@pytest.mark.django_db
def test_create_and_get_profile():
    # створюємо юзера
    user = User.objects.create(email="dtereta@test.com", password="pass")

    # створюємо профіль через репозиторій
    repo = ProfileRepository()

    # створюємо явно
    UserProfile.objects.create(user=user, first_name="Den")

    # тестуємо оновлення
    new_data = {
        "first_name": "Denys",
        "last_name": "Tereta",
        "status": "student"
    }

    repo.update_profile(user.id, new_data)

    # перевіряємо в базі
    updated_profile = repo.get_by_user_id(user.id)

    assert updated_profile.first_name == "Denys"
    assert updated_profile.last_name == "Tereta"
    assert updated_profile.status == "student"