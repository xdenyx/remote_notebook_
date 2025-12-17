from django.contrib.auth.hashers import check_password
from auth_core.models import User
from auth_core.domain.interfaces.IUserRepository import IUserRepository

class UserRepository(IUserRepository):
    def get_by_email(self, email: str):
        return User.objects.filter(email=email).first()

    def check_password(self, user, raw_password: str) -> bool:
        # user - об'єкт User.
        # сравниваем пароль с хешем в базе
        return check_password(raw_password, user.password)

    def get_all_users(self):
        # возвращает всех пользователей
        return User.objects.all().order_by('-created_at')

    def update_user_status(self, user_id, is_blocked):
        # блокирует\разблокирует пользователя
        try:
            user = User.objects.get(id=user_id)
            user.is_blocked = is_blocked
            user.save()
            return True
        except User.DoesNotExist:
            return False

    def get_by_id(self, user_id):
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None

    def delete_user(self, user_id):
        try:
            User.objects.filter(id=user_id).delete()
            return True
        except Exception:
            return False