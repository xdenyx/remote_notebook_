from abc import ABC, abstractmethod

class IProfileRepository(ABC):
    @abstractmethod
    def get_by_user_id(self, user_id: int):
        pass

    @abstractmethod
    def update_profile(self, user_id: int, data: dict):
        pass