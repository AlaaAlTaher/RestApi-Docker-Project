import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
client = MongoClient(MONGO_URL)

#client = MongoClient("mongodb://localhost:27017")
db = client["fastapi_db"]
users_collection = db["users"]
users_collection.create_index("username", unique=True)