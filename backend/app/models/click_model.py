from app.database.mongo import get_db
from datetime import datetime

def create_click(click_data):
    db = get_db()
    click_data['timestamp'] = datetime.utcnow()
    result = db.clicks.insert_one(click_data)
    click_data['_id'] = result.inserted_id
    return click_data

def get_clicks_by_product(product_id):
    db = get_db()
    return list(db.clicks.find({'product_id': product_id}))

def get_clicks_by_date_range(start_date, end_date):
    db = get_db()
    return list(db.clicks.find({
        'timestamp': {
            '$gte': start_date,
            '$lte': end_date
        }
    }))

def get_clicks_by_platform(platform):
    db = get_db()
    return list(db.clicks.find({'platform': platform}))

def get_click_count_by_product(product_id):
    db = get_db()
    return db.clicks.count_documents({'product_id': product_id})

def get_all_clicks(limit=100):
    db = get_db()
    return list(db.clicks.find().limit(limit))