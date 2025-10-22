import os
from pymongo import MongoClient

mongo_uri = os.environ.get("MONGODB_URI")
client = MongoClient(mongo_uri)
db = client["ma_base"]
collection = db["offres"]