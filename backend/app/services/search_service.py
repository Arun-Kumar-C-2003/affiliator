from app.models import product_model, category_model
from app.database.mongo import get_db

def search_products(query):
    db = get_db()
    regex = {"$regex": query, "$options": "i"}
    
    products = list(db.products.find({
        "$or": [
            {"title": regex},
            {"description": regex}
        ]
    }))
    
    categories = list(db.categories.find({"name": regex}))
    
    results = {
        "products": products,
        "categories": categories
    }
    return results