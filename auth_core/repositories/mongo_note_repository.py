from bson import ObjectId
from auth_core.domain.interfaces.note_interfaces import INoteRepository
from auth_core.mongoDB import notes_collection
from auth_core.models import Note
from datetime import datetime, time

class MongoNoteRepository(INoteRepository):
    def get_notes_by_user(self, user_id, title=None, date=None):
        query = {"user_id": str(user_id)}

        # фильтр по названию
        if title:
            query["title"] = {"$regex": title, "$options": "i"}  # i = case-insensitive

        # фильтр по дате
        if date:
            start_date = datetime.strptime(date, '%Y-%m-%d')
            end_date = datetime.combine(start_date, time.max)

            query["created_at"] = {
                "$gte": start_date,
                "$lte": end_date
            }

        cursor = notes_collection.find(query).sort("created_at", -1)

        notes = []
        for doc in cursor:
            n = Note()
            n.id = str(doc['_id'])
            n.title = doc['title']
            n.content = doc.get('content', '')
            n.created_at = doc.get('created_at')
            notes.append(n)

        return notes

    def create_note(self, user_id, data):
        from datetime import datetime
        new_note = {
            "user_id": str(user_id),
            "title": data.get('title'),
            "content": data.get('content', ''),
            "created_at": datetime.now()
        }
        result = notes_collection.insert_one(new_note)

        n = Note()
        n.id = str(result.inserted_id)
        return n

    def update_note(self, note_id, user_id, data):
        try:
            update_fields = {
                "title": data.get('title'),
                "content": data.get('content')
            }
            res = notes_collection.update_one(
                {"_id": ObjectId(note_id), "user_id": str(user_id)},
                {"$set": update_fields}
            )
            return res.modified_count > 0
        except:
            return False

    def delete_note(self, note_id, user_id):
        try:
            res = notes_collection.delete_one({"_id": ObjectId(note_id), "user_id": str(user_id)})
            return res.deleted_count > 0
        except:
            return False

    def get_by_id(self, note_id, user_id):
        try:
            data = notes_collection.find_one({"_id": ObjectId(note_id), "user_id": str(user_id)})
        except:
            return None

        if not data:
            return None