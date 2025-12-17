import pytest
from unittest.mock import Mock
from auth_core.services.profile_service import ProfileService
from datetime import date

class TestProfileService:
    def test_get_profile_success(self):
        repo_mock = Mock()

        mock_profile_model = Mock()
        mock_profile_model.first_name = "Denys"
        mock_profile_model.last_name = "Tereta"
        mock_profile_model.status = "student"

        mock_profile_model.birth_date = date(2003, 1, 12)

        mock_profile_model.photo = None

        repo_mock.get_by_user_id.return_value = mock_profile_model

        service = ProfileService(profile_repository=repo_mock)

        result = service.get_profile(user_id=1)

        assert result['success'] is True
        # Перевіряємо, що дата правильно відформатована
        assert result['data']['birth_date'] == "2003-01-12"
        assert result['data']['first_name'] == "Denys"
        assert result['data']['photo_url'] is None
        repo_mock.get_by_user_id.assert_called_once_with(1)

    def test_update_profile_validation_success(self):
        repo_mock = Mock()
        repo_mock.update_profile.return_value = True

        service = ProfileService(profile_repository=repo_mock)

        valid_data = {
            "first_name": "Denys",
            "last_name": "Tereta",
            "birth_date": "2003-01-12",
            "sex": "male"
        }

        result = service.update_profile(user_id=1, data=valid_data)

        assert result['success'] is True
        repo_mock.update_profile.assert_called_once()

    def test_update_profile_validation_fail(self):
        repo_mock = Mock()
        service = ProfileService(profile_repository=repo_mock)

        invalid_data = {
            "first_name": "",
            "last_name": "Tereta"
        }

        result = service.update_profile(user_id=1, data=invalid_data)

        assert result['success'] is False
        assert "Ім'я занадто коротке" in result['error']

        repo_mock.update_profile.assert_not_called()

    def test_update_profile_contains_numbers_fail(self):
        repo_mock = Mock()
        service = ProfileService(profile_repository=repo_mock)

        invalid_data = {
            "first_name": "Denys123",
            "last_name": "Tereta"
        }

        result = service.update_profile(user_id=1, data=invalid_data)

        assert result['success'] is False
        assert "не може містити цифри" in result['error']

        repo_mock.update_profile.assert_not_called()

    def test_update_profile_future_date_fail(self):
        repo_mock = Mock()
        service = ProfileService(profile_repository=repo_mock)

        tomorrow = date.today().isoformat().replace(str(date.today().year),
                                                    str(date.today().year + 5))

        invalid_data = {
            "first_name": "Denys",
            "last_name": "Tereta",
            "birth_date": tomorrow,
            "sex": "male"
        }

        result = service.update_profile(user_id=1, data=invalid_data)

        assert result['success'] is False
        assert "не може бути у майбутньому" in result['error']
        repo_mock.update_profile.assert_not_called()

    def test_update_profile_photo_too_large_fail(self):
        repo_mock = Mock()
        service = ProfileService(profile_repository=repo_mock)

        mock_file = Mock()
        mock_file.size = service.MAX_PHOTO_SIZE + 100
        mock_file.content_type = 'image/jpeg'

        files = {'photo': mock_file}

        valid_data = {
            "first_name": "Denys",
            "last_name": "Tereta",
            "birth_date": "2000-01-01",
            "sex": "male"
        }

        result = service.update_profile(user_id=1, data=valid_data, files=files)

        assert result['success'] is False
        assert "Файл завеликий" in result['error']
        repo_mock.update_profile.assert_not_called()