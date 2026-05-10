from app.database.mongo import get_db
from datetime import datetime

def create_category(category_data):
    db = get_db()
    category_data['created_at'] = datetime.utcnow()
    category_data['updated_at'] = datetime.utcnow()
    result = db.categories.insert_one(category_data)
    category_data['_id'] = result.inserted_id
    return category_data

def get_category_by_id(category_id):
    db = get_db()
    return db.categories.find_one({'_id': category_id})

def get_category_by_name(name):
    db = get_db()
    return db.categories.find_one({'name': name})

def update_category(category_id, update_data):
    db = get_db()
    update_data['updated_at'] = datetime.utcnow()
    db.categories.update_one({'_id': category_id}, {'$set': update_data})
    return get_category_by_id(category_id)

def delete_category(category_id):
    db = get_db()
    result = db.categories.delete_one({'_id': category_id})
    return result.deleted_count > 0

def get_all_categories():
    db = get_db()
    return list(db.categories.find())