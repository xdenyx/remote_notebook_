from auth_core.models import Note
from auth_core.domain.interfaces.note_interfaces import INoteRepository

class NoteRepository(INoteRepository):
    def get_notes_by_user(self, user_id, title=None, date=None):
        queryset = Note.objects.filter(user_id=user_id)

        # фильтрация за названием записки
        if title:
            queryset = queryset.filter(title__icontains=title)

        # фильтрация за датой
        if date:
            queryset = queryset.filter(created_at__date=date)

        return queryset

    # создать записку
    def create_note(self, user_id, data):
        return Note.objects.create(
            user_id=user_id,
            title=data.get('title'),
            content=data.get('content', '')
        )

    def get_by_id(self, note_id, user_id):
        try:
            return Note.objects.get(id=note_id, user_id=user_id)
        except Note.DoesNotExist:
            return None

    # обновить записку
    def update_note(self, note_id, user_id, data):
        note = self.get_by_id(note_id, user_id)
        if note:
            note.title = data.get('title', note.title)
            note.content = data.get('content', note.content)
            note.save()
            return note
        return None

    # удалить записку
    def delete_note(self, note_id, user_id):
        note = self.get_by_id(note_id, user_id)
        if note:
            note.delete()
            return True
        return False