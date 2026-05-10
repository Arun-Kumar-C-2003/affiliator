from app.database.mongo import get_db
from datetime import datetime

def create_affiliate_link(link_data):
    db = get_db()
    link_data['created_at'] = datetime.utcnow()
    link_data['updated_at'] = datetime.utcnow()
    result = db.affiliate_links.insert_one(link_data)
    link_data['_id'] = result.inserted_id
    return link_data

def get_affiliate_link_by_id(link_id):
    db = get_db()
    return db.affiliate_links.find_one({'_id': link_id})

def get_affiliate_link_by_product(product_id):
    db = get_db()
    return db.affiliate_links.find_one({'product_id': product_id})

def get_affiliate_links_by_platform(platform):
    db = get_db()
    return list(db.affiliate_links.find({'platform': platform}))

def update_affiliate_link(link_id, update_data):
    db = get_db()
    update_data['updated_at'] = datetime.utcnow()
    db.affiliate_links.update_one({'_id': link_id}, {'$set': update_data})
    return get_affiliate_link_by_id(link_id)

def delete_affiliate_link(link_id):
    db = get_db()
    result = db.affiliate_links.delete_one({'_id': link_id})
    return result.deleted_count > 0

def get_all_affiliate_links():
    db = get_db()
    return list(db.affiliate_links.find())