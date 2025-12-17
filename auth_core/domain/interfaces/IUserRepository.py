from abc import ABC, abstractmethod

class IUserRepository(ABC):
    @abstractmethod
    def get_by_email(self, email: str):
        pass

    @abstractmethod
    def check_password(self, user, password: str) -> bool:
        pass

    @abstractmethod
    def get_all_users(self):
        pass

    @abstractmethod
    def update_user_status(self, user_id, is_blocked):
        pass

    @abstractmethod
    def get_by_id(self, user_id):
        pass

    @abstractmethod
    def delete_user(self, user_id):
        pass

    @abstractmethod
    def create_user(self, email, password, role='user'):
        pass