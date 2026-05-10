from app.database.mongo import get_db
from datetime import datetime

def create_price_history(price_data):
    db = get_db()
    price_data['timestamp'] = datetime.utcnow()
    result = db.price_history.insert_one(price_data)
    price_data['_id'] = result.inserted_id
    return price_data

def get_price_history_by_product(product_id):
    db = get_db()
    return list(db.price_history.find({'product_id': product_id}).sort('timestamp', -1))

def get_latest_price(product_id):
    db = get_db()
    return db.price_history.find_one({'product_id': product_id}, sort=[('timestamp', -1)])

def get_price_by_date(product_id, date):
    db = get_db()
    return db.price_history.find_one({
        'product_id': product_id,
        'timestamp': {'$lte': date}
    })

def get_prices_by_platform(platform):
    db = get_db()
    return list(db.price_history.find({'platform': platform}))

def get_price_count_by_product(product_id):
    db = get_db()
    return db.price_history.count_documents({'product_id': product_id})