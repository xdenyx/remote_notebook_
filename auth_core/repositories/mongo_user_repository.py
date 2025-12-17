from auth_core.domain.interfaces.IUserRepository import IUserRepository
from auth_core.mongoDB import users_collection
from auth_core.models import User
from bson.objectid import ObjectId
from datetime import datetime
from django.contrib.auth.hashers import check_password as django_check_pass, make_password

class MongoUserRepository(IUserRepository):
    def get_by_email(self, email):
        data = users_collection.find_one({"email": email})

        if not data:
            return None

        # Mongo Dict -> Django Model
        # наполняем User даними з Mongo
        user = User()
        user.id = str(data['_id'])
        user.email = data['email']
        user.password = data['password']
        user.role = data.get('role', 'user')
        user.is_blocked = data.get('is_blocked', False)
        return user

    def get_by_id(self, user_id):
        try:
            data = users_collection.find_one({"_id": ObjectId(user_id)})
        except:
            return None

        if not data:
            return None

        user = User()
        user.id = str(data['_id'])
        user.email = data['email']
        user.password = data['password']
        user.role = data.get('role', 'user')
        user.is_blocked = data.get('is_blocked', False)
        return user

    def check_password(self, user, raw_password):
        return django_check_pass(raw_password, user.password)

    # чтобы создать пользователя (а то у нас ниче нет)
    def create_user(self, email, password, role='user'):
        new_user = {
            "email": email,
            "password": password,
            "role": role,
            "is_blocked": False,
            "created_at": datetime.now()
        }
        result = users_collection.insert_one(new_user)
        return str(result.inserted_id)

    # для админа
    def get_all_users(self):
        cursor = users_collection.find()
        users = []
        for data in cursor:
            u = User()
            u.id = str(data['_id'])
            u.email = data['email']
            u.role = data.get('role', 'user')
            u.is_blocked = data.get('is_blocked', False)
            u.created_at = data.get('created_at')
            users.append(u)
        return users

    def update_user_status(self, user_id, is_blocked):
        try:
            users_collection.update_one(
                {"_id": ObjectId(user_id)},
                {"$set": {"is_blocked": is_blocked}}
            )
            return True
        except:
            return False

    def delete_user(self, user_id):
        try:
            users_collection.delete_one({"_id": ObjectId(user_id)})
            return True
        except:
            return False

