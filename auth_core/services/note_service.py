class NoteService:
    def __init__(self, note_repository):
        self.repo = note_repository

    def get_user_notes(self, user_id, filters=None):
        filters = filters or {}
        notes = self.repo.get_notes_by_user(
            user_id,
            title=filters.get('title'),
            date=filters.get('date')
        )
        # сериализация для ответа
        return [
            {
                "id": n.id,
                "title": n.title,
                "content": n.content,
                "created_at": n.created_at.strftime('%Y-%m-%d %H:%M')
            } for n in notes
        ]

    # создать записку
    def create_note(self, user_id, data):
        if not data.get('title'):
            return {"success": False, "error": "Заголовок обов'язковий"}

        self.repo.create_note(user_id, data)
        return {"success": True}

    # обновить записку
    def update_note(self, note_id, user_id, data):
        if not data.get('title'):
            return {"success": False, "error": "Заголовок не може бути пустим"}

        updated = self.repo.update_note(note_id, user_id, data)
        if updated:
            return {"success": True}
        return {"success": False, "error": "Нотатка не знайдена"}

    # удалить записку
    def delete_note(self, note_id, user_id):
        success = self.repo.delete_note(note_id, user_id)
        return {"success": success}