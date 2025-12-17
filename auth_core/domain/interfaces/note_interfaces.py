from abc import ABC, abstractmethod


class INoteRepository(ABC):
    @abstractmethod
    def get_notes_by_user(self, user_id, title=None, date=None):
        pass

    @abstractmethod
    def create_note(self, user_id, data):
        pass

    @abstractmethod
    def update_note(self, note_id, user_id, data):
        pass

    @abstractmethod
    def get_by_id(self, note_id, user_id):
        pass

    @abstractmethod
    def delete_note(self, note_id, user_id):
        pass