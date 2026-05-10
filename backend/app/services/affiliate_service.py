from datetime import datetime
from app.database.mongo import get_db
import logging

logger = logging.getLogger(__name__)

REQUIRED_FIELDS = ['title', 'price', 'affiliate_url', 'platform']

def store_normalized_products(products):
    """Store normalized products into MongoDB with deduplication."""
    if not products:
        return {'inserted': 0, 'updated': 0, 'failed': 0}
    
    db = get_db()
    inserted = 0
    updated = 0
    failed = 0
    
    db.products.create_index([('title', 1), ('platform', 1)])
    db.products.create_index([('external_id', 1)])
    
    for product_data in products:
        try:
            if not validate_product(product_data):
                logger.warning(f"Invalid product data: {product_data.get('title')}")
                failed += 1
                continue
            
            title = product_data.get('title', '').strip()
            platform = product_data.get('platform', '').lower()
            external_id = (product_data.get('external_id') or '').strip()
            
            existing = None
            if external_id:
                existing = db.products.find_one({'external_id': external_id})
            
            if not existing and title and platform:
                existing = db.products.find_one({
                    'title': {'$regex': f'^{title}$', '$options': 'i'},
                    'platform': platform
                })
            
            now = datetime.utcnow()
            product_data['created_at'] = now
            product_data['updated_at'] = now
            
            if existing:
                update_data = {
                    'price': product_data.get('price'),
                    'original_price': product_data.get('original_price'),
                    'rating': product_data.get('rating'),
                    'review_count': product_data.get('review_count'),
                    'affiliate_url': product_data.get('affiliate_url'),
                    'images': product_data.get('images'),
                    'updated_at': now
                }
                db.products.update_one({'_id': existing['_id']}, {'$set': update_data})
                updated += 1
            else:
                db.products.insert_one(product_data)
                inserted += 1
                
        except Exception as e:
            logger.error(f"Error storing product {product_data.get('title')}: {str(e)}")
            failed += 1
            continue
    
    return {'inserted': inserted, 'updated': updated, 'failed': failed}

def store_affiliate_products(products):
    """Alias for store_normalized_products - backward compatibility."""
    return store_normalized_products(products)

def validate_product(product_data):
    for field in REQUIRED_FIELDS:
        if not product_data.get(field):
            return False
    
    price = product_data.get('price')
    if not isinstance(price, (int, float)) or price <= 0:
        return False
    
    return True

def store_single_product(product_data):
    result = store_normalized_products([product_data])
    return result