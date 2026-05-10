from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

_client = None
_db = None

def init_db():
    global _client, _db
    if _client is None:
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/affiliator')
        _client = MongoClient(mongo_uri)
        _db = _client.get_default_database()
    return _db

def get_db():
    global _db
    if _db is None:
        init_db()
    return _db

def close_db():
    global _client, _db
    if _client:
        _client.close()
        _client = None
        _db = None