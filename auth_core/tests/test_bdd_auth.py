import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from django.urls import reverse
from auth_core.models import User
from django.contrib.auth.hashers import make_password

# подключаем наш сценарий
scenarios('../features/auth.feature')


# фикстура для контексту между шагами (Given > When > Then)
@pytest.fixture
def context():
    return {}


# GIVEN
@given(parsers.parse('a registered user with email "{email}" and password "{password}"'))
def create_user(db, email, password):
    # создание пользователя в тестовой бд
    User.objects.create(
        email=email,
        password=make_password(password)
    )


# WHEN
@when(parsers.parse('the user sends a login request with email "{email}" and password "{password}"'))
def send_login_request(client, context, email, password):
    url = reverse('login_api')  # маршрут до login_api ('api/login/')
    data = {
        "email": email,
        "password": password
    }
    # тестовый клиент
    response = client.post(url, data, content_type="application/json")

    # сохраняем ответ в контексте (для проверки в THEN)
    context['response'] = response


# THEN
@then(parsers.parse('the response status code should be {status_code:d}'))
def check_status_code(context, status_code):
    assert context['response'].status_code == status_code


@then(parsers.parse('the response should contain success {success_state}'))
def check_success_state(context, success_state):
    expected_state = True if success_state == "true" else False
    json_response = context['response'].json()
    assert json_response['success'] is expected_state