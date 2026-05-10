from app.models import category_model
from bson.objectid import ObjectId

def get_all_categories():
    return category_model.get_all_categories()

def get_category(category_id):
    return category_model.get_category_by_id(ObjectId(category_id))

def create_category(category_data):
    if not category_data.get('name'):
        raise ValueError("Field 'name' is required")
    
    existing = category_model.get_category_by_name(category_data.get('name'))
    if existing:
        return existing
    return category_model.create_category(category_data)