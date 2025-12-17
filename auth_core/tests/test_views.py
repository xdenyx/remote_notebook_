import pytest
from django.urls import reverse
from auth_core.models import User
from django.contrib.auth.hashers import make_password

# client имитация отправки запросов http
@pytest.mark.django_db
def test_login_view_success(client):
    # создаем пользователя в БД
    User.objects.create(
        email="api@test.com",
        password=make_password("apipass")
    )
    # маршрут
    url = reverse('login_api')
    data = {"email": "api@test.com", "password": "apipass"}

    response = client.post(url, data, content_type="application/json")

    assert response.status_code == 200
    assert response.json()['success'] is True


@pytest.mark.django_db
def test_login_view_failure(client):
    url = reverse('login_api')
    data = {"email": "api@test.com", "password": "wrongpass"}

    response = client.post(url, data, content_type="application/json")

    assert response.status_code == 401
    assert response.json()['success'] is False

    # View > Service > Repository > DB > Response.