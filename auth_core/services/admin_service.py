from auth_core.domain.interfaces.IUserRepository import IUserRepository

class AdminService:
    def __init__(self, user_repository: IUserRepository):
        self.repo = user_repository

    def get_all_users(self):
        users = self.repo.get_all_users()
        # DTO для админки
        return [
            {
                "id": u.id,
                "email": u.email,
                "role": u.role,
                "is_blocked": u.is_blocked,
                "created_at": u.created_at.strftime("%Y-%m-%d %H:%M")
            } for u in users
        ]

    def toggle_block_user(self, user_id, should_block):
        # делегируем в реп
        return self.repo.update_user_status(user_id, should_block)

    def delete_user(self, user_id):
        return self.repo.delete_user(user_id)