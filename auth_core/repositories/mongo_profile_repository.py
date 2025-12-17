from auth_core.domain.interfaces.profile_interfaces import IProfileRepository
from auth_core.mongoDB import profiles_collection
from auth_core.models import UserProfile
from django.core.files.storage import default_storage

class MongoProfileRepository(IProfileRepository):
    def get_by_user_id(self, user_id):
        data = profiles_collection.find_one({"user_id": str(user_id)})

        if not data:
            return None

        # конвертируем JSON з Монго в обьект UserProfile
        profile = UserProfile()
        profile.first_name = data.get('first_name', '')
        profile.last_name = data.get('last_name', '')
        profile.birth_date = data.get('birth_date')
        profile.sex = data.get('sex')
        profile.status = data.get('status')
        profile.photo = data.get('photo')
        return profile

    def update_profile(self, user_id, data, photo):
        update_data = {
            "first_name": data.get('first_name'),
            "last_name": data.get('last_name'),
            "birth_date": data.get('birth_date'),
            "sex": data.get('sex'),
            "status": data.get('status'),
            "user_id": str(user_id)
        }

        if photo:
            file_name = default_storage.save(photo.name, photo)
            update_data["photo"] = file_name

        profiles_collection.update_one(
            {"user_id": str(user_id)},
            {"$set": update_data},
            upsert=True # обновить если что то есть, если нет то создать
        )
        return True