import logging
from auth_core.domain.interfaces.IUserRepository import IUserRepository

# логер
logger = logging.getLogger(__name__)


class AuthService:
    def __init__(self, user_repository: IUserRepository):
        # Dependency Injection
        self.user_repository = user_repository

    def login(self, email, password):
        logger.info(f"Attempting login for user: {email}")

        user = self.user_repository.get_by_email(email)

        if user and self.user_repository.check_password(user, password):
            logger.info(f"Login successful for: {email}")
            if user.is_blocked:
                return {"success": False, "error": "Ви в бане"}
            return {"success": True, "user_id": user.id, "role": user.role} # возвращаем роль входящего в акк

        logger.warning(f"Login failed for: {email}")
        return {"success": False, "error": "Невірні логін або пароль"}