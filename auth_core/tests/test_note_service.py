import pytest
from unittest.mock import Mock
from datetime import datetime
from auth_core.services.note_service import NoteService


class TestNoteService:

    def test_get_notes_filtering_by_title(self):
        repo_mock = Mock()
        service = NoteService(note_repository=repo_mock)

        note_mock = Mock()
        note_mock.id = 1
        note_mock.title = "Їжа"
        note_mock.content = "Опис"
        note_mock.created_at.strftime.return_value = "2025-12-01 12:00"

        repo_mock.get_notes_by_user.return_value = [note_mock]
        user_id = 1

        # фільтрацію за назвою
        result = service.get_user_notes(user_id, filters={"title": "Їжа"})
        # перевіряємо, що репозиторій викликали з правильними фільтрами
        repo_mock.get_notes_by_user.assert_called_with(user_id, title="Їжа", date=None)
        assert len(result) == 1
        assert result[0]['title'] == "Їжа"

    def test_get_notes_filtering_by_date(self):
        repo_mock = Mock()
        repo_mock.get_notes_by_user.return_value = []

        service = NoteService(note_repository=repo_mock)
        user_id = 1
        test_date = "2025-12-01"

        service.get_user_notes(user_id, filters={"date": test_date})

        repo_mock.get_notes_by_user.assert_called_with(user_id, title=None, date=test_date)

    def test_create_note_success(self):
        repo_mock = Mock()
        repo_mock.create_note.return_value = {"id": 1, "title": "Покупки", "content": "Помидор"}
        service = NoteService(note_repository=repo_mock)

        data = {"title": "Покупки", "content": "Картошка"}

        result = service.create_note(user_id=1, data=data)

        assert result['success'] is True
        repo_mock.create_note.assert_called_once()