import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from django.test import Client
from auth_core.models import User, UserProfile

scenarios('../features/profile.feature')

# given

@pytest.fixture
def client():
    return Client()


@given(parsers.parse('a logged-in user with email "{email}"'), target_fixture="user_context")
def logged_in_user(client, email, db):
    user = User.objects.create(email=email, password="password123")

    UserProfile.objects.create(user=user)

    # Емулюємо вхід
    session = client.session
    session['user_id'] = user.id
    session.save()

    return {'client': client, 'user': user}


# when

@when(parsers.parse('the user updates profile with first_name "{first_name}" and last_name "{last_name}"'),
      target_fixture="response")
def update_profile_valid(user_context, first_name, last_name):
    client = user_context['client']
    data = {
        "first_name": first_name,
        "last_name": last_name,
        "status": "student",
        "birth_date": "2000-01-01"
    }
    # Відправляємо POST запит
    return client.post('/api/profile/', data)


@when(parsers.parse('the user updates profile with invalid first_name "{invalid_name}"'), target_fixture="response")
def update_profile_invalid(user_context, invalid_name):
    client = user_context['client']
    data = {
        "first_name": invalid_name,  # Занадто коротке ім'я
        "last_name": "ValidSurname"
    }
    return client.post('/api/profile/', data)

@when(parsers.parse('the user updates profile with first_name "{first_name}" and future_birth_date "{birth_date}"'), target_fixture="response")
def update_profile_future_date(user_context, first_name, birth_date):
    client = user_context['client']
    data = {
        "first_name": first_name,
        "last_name": "ValidSurname",
        "birth_date": birth_date
    }
    return client.post('/api/profile/', data)

# then

@then('the response success should be true')
def check_success_true(response):
    assert response.status_code == 200
    assert response.json()['success'] is True


@then('the response success should be false')
def check_success_false(response):
    assert response.status_code == 200
    assert response.json()['success'] is False


@then(parsers.parse('the database should contain first_name "{expected_name}"'))
def check_db_update(user_context, expected_name):
    user = user_context['user']
    # Оновлюємо об'єкт з БД
    user.profile.refresh_from_db()
    assert user.profile.first_name == expected_name


@then(parsers.parse('the response error should contain "{error_msg}"'))
def check_error_message(response, error_msg):
    json_data = response.json()
    assert error_msg in json_data['error']