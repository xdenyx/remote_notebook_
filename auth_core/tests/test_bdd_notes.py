import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from django.test import Client
from auth_core.models import User, Note

scenarios('../features/notes.feature')

@pytest.fixture
def client():
    return Client()

@given(parsers.parse('a logged-in user with email "{email}"'), target_fixture="user_context")
def logged_in_user(client, email, db):
    user = User.objects.create(email=email, password="password")
    session = client.session
    session['user_id'] = user.id
    session.save()
    return {'client': client, 'user': user}

@given(parsers.parse('the user has a note titled "{title}"'))
def create_initial_note(user_context, title):
    Note.objects.create(user=user_context['user'], title=title, content="...")

# все файн
@when(parsers.parse('the user creates a note with title "{title}" and content "{content}"'), target_fixture="response")
def create_note_request(user_context, title, content):
    client = user_context['client']
    return client.post('/api/notes/',
                       {'action': 'create', 'title': title, 'content': content},
                       content_type='application/json')
# пустой title
@when(parsers.parse('the user creates a note with title "" and content "{content}"'), target_fixture="response")
def create_note_with_empty_title(user_context, content):
    client = user_context['client']
    return client.post('/api/notes/',
                       {'action': 'create', 'title': '', 'content': content},
                       content_type='application/json')
# фильтрация
@when(parsers.parse('the user filters notes by title "{title}"'), target_fixture="filter_response")
def filter_notes(user_context, title):
    client = user_context['client']
    return client.get(f'/api/notes/?title={title}')

# ответы
@then('the response success should be true')
def check_success_true(response):
    assert response.json()['success'] is True

@then('the response success should be false')
def check_success_false(response):
    assert response.json()['success'] is False

@then(parsers.parse('the user notes list should contain "{title}"'))
def check_list_contains_new(user_context, title):
    # проверяем через БД
    assert Note.objects.filter(user=user_context['user'], title=title).exists()

@then(parsers.parse('the notes list should contain "{title}"'))
def check_filter_result_contains(filter_response, title):
    data = filter_response.json()['data']
    titles = [n['title'] for n in data]
    assert title in titles

@then(parsers.parse('the notes list should not contain "{title}"'))
def check_filter_result_not_contains(filter_response, title):
    data = filter_response.json()['data']
    titles = [n['title'] for n in data]
    assert title not in titles