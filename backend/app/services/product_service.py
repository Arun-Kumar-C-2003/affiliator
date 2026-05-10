from app.models import product_model
from app.database.mongo import get_db
from bson.objectid import ObjectId

def get_all_products():
    return product_model.get_all_products()

def get_product(product_id):
    return product_model.get_product_by_id(ObjectId(product_id))

def create_product(product_data):
    required_fields = ['title', 'platform']
    for field in required_fields:
        if not product_data.get(field):
            raise ValueError(f"Field '{field}' is required")
    
    existing = product_model.get_product_by_title_and_platform(
        product_data.get('title'),
        product_data.get('platform')
    )
    if existing:
        return existing
    return product_model.create_product(product_data)

def update_product(product_id, update_data):
    return product_model.update_product(ObjectId(product_id), update_data)

def delete_product(product_id):
    return product_model.delete_product(ObjectId(product_id))

def search_products(query):
    db = get_db()
    if not query:
        return []
    
    regex = {"$regex": query, "$options": "i"}
    results = list(db.products.find({
        "$or": [
            {"title": regex},
            {"description": regex}
        ]
    }))
    return results