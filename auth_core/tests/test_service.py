import pytest
from unittest.mock import Mock
from auth_core.services.auth_service import AuthService


class TestAuthService:
    def test_authenticate_user_success(self):

        repo_mock = Mock()
        # имитация пользователя и правильного пароля
        user_mock = Mock()
        repo_mock.get_by_email.return_value = user_mock
        repo_mock.check_password.return_value = True

        service = AuthService(user_repository=repo_mock)

        result = service.login("test1@example.com", "pass")

        assert result['success'] is True
        repo_mock.get_by_email.assert_called_with("test1@example.com")

    def test_authenticate_user_wrong_password(self):

        repo_mock = Mock()
        user_mock = Mock()
        repo_mock.get_by_email.return_value = user_mock
        repo_mock.check_password.return_value = False  # неверный пароль

        service = AuthService(user_repository=repo_mock)

        result = service.login("test2@example.com", "wrongpass")

        assert result['success'] is False
        assert "Невірні логін або пароль" in result['error']