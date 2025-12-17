import pytest
from auth_core.models import User, Note
from auth_core.repositories.note_repository import NoteRepository

@pytest.mark.django_db
def test_create_and_filter_notes_db():
    # создаем польз
    user = User.objects.create(email="dtereta@test.com", password="1111")
    repo = NoteRepository()

    # создаем 2 записки
    repo.create_note(user.id, {"title": "Еда", "content": "Яйца"})
    repo.create_note(user.id, {"title": "Домашка", "content": "Лаб 3"})

    # проверяем фильтрацию через реп.
    all_notes = repo.get_notes_by_user(user.id)
    assert all_notes.count() == 2

    filtered_notes = repo.get_notes_by_user(user.id, title="Дом")
    assert filtered_notes.count() == 1
    assert filtered_notes.first().title == "Домашка"