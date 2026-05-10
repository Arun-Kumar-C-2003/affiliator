from app.database.mongo import get_db
from datetime import datetime

def create_product(product_data):
    db = get_db()
    product_data['created_at'] = datetime.utcnow()
    product_data['updated_at'] = datetime.utcnow()
    result = db.products.insert_one(product_data)
    product_data['_id'] = result.inserted_id
    return product_data

def get_product_by_id(product_id):
    db = get_db()
    return db.products.find_one({'_id': product_id})

def get_product_by_title_and_platform(title, platform):
    db = get_db()
    return db.products.find_one({'title': title, 'platform': platform})

def update_product(product_id, update_data):
    db = get_db()
    update_data['updated_at'] = datetime.utcnow()
    db.products.update_one({'_id': product_id}, {'$set': update_data})
    return get_product_by_id(product_id)

def delete_product(product_id):
    db = get_db()
    result = db.products.delete_one({'_id': product_id})
    return result.deleted_count > 0

def get_all_products(limit=100):
    db = get_db()
    return list(db.products.find().limit(limit))

def get_products_by_category(category_id):
    db = get_db()
    return list(db.products.find({'category_id': category_id}))