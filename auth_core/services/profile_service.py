import re
from django.conf import settings
from django.core.files.uploadedfile import UploadedFile
from datetime import date


class ProfileService:
    MAX_PHOTO_SIZE = getattr(settings, 'MAX_PHOTO_SIZE', 5 * 1024 * 1024)
    ALLOWED_PHOTO_TYPES = ['image/jpeg', 'image/png']

    def __init__(self, profile_repository):
        self.repo = profile_repository

    def get_profile(self, user_id):
        profile = self.repo.get_by_user_id(user_id)

        if not profile:
            return {
                "success": True,
                "data": {
                    "first_name": "",
                    "last_name": "",
                    "birth_date": None,
                    "sex": None,
                    "status": "student",
                    "photo_url": None
                }
            }

        # birth_date_str = profile.birth_date.isoformat() if profile.birth_date else None
        birth_date_str = profile.birth_date

        return {
            "success": True,
            "data": {
                "first_name": profile.first_name,
                "last_name": profile.last_name,
                "status": profile.status,
                "birth_date": birth_date_str,
                "sex" : profile.sex,
                "photo_url": profile.photo.url if profile.photo else None
            }
        }

    def update_profile(self, user_id, data, files=None):
        name_regex = re.compile(r"^[A-Za-zА-Яа-яЁё\s'-]+$")

        data = data.copy()
        first_name = data.get('first_name', '')
        last_name = data.get('last_name', '')

        # пусто или коротко
        if not first_name or len(first_name) < 2:
            return {"success": False, "error": "Ім'я занадто коротке"}

        # запрещенные символы
        if not name_regex.match(first_name):
            return {"success": False, "error": "Ім'я не може містити цифри або спеціальні символи."}

        if last_name and not name_regex.match(last_name):
            return {"success": False, "error": "Прізвище не може містити цифри або спеціальні символи."}

        # проверка даты
        birth_date_str = data.get('birth_date')
        if not birth_date_str:
            return {"success": False, "error": "Дата народження є обов'язковим полем."}

        try:
            birth_date = date.fromisoformat(birth_date_str)
            if birth_date >= date.today():
                return {"success": False, "error": "Дата народження не може бути у майбутньому."}
        except ValueError:
            return {"success": False, "error": "Некоректний формат дати."}


        # проверка фото
        # photo = files.get('photo') if files else None
        photo: UploadedFile = files.get('photo') if files else None

        if photo:
            # тип
            if photo.size > self.MAX_PHOTO_SIZE:
                return {"success": False,
                        "error": f"Файл завеликий. Макс. розмір: {self.MAX_PHOTO_SIZE / 1024 / 1024} МБ."}
            # размер
            if photo.content_type not in self.ALLOWED_PHOTO_TYPES:
                return {"success": False, "error": "Непідтримуваний формат зображення (лише JPEG, PNG)."}
        try:

            self.repo.update_profile(user_id, data, photo)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}