from pymongo import MongoClient

client = MongoClient('mongodb://admin:1111@localhost:27017/')
db = client['remote_notebook']

# коллекции
users_collection = db['users']
profiles_collection = db['profiles']
notes_collection = db['notes']