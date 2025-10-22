import os
from pymongo import MongoClient

from urllib.parse import quote_plus

username = os.getenv("user")
password = os.getenv("password")
encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@cluster1.bwh2ske.mongodb.net/?retryWrites=true&w=majority&appName=Cluster1"

client = MongoClient(uri)
db = client["ma_base"]
collection = db["offres"]