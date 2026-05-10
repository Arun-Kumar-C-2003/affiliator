from flask import Blueprint, jsonify, request
from app.services import search_service

search_bp = Blueprint("search_bp", __name__)

def convert_objectid(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

@search_bp.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify({
            "success": False,
            "error": "Query parameter 'q' required"
        }), 400
    
    results = search_service.search_products(query)
    
    return jsonify({
        "success": True,
        "data": {
            "products": [convert_objectid(p) for p in results.get('products', [])],
            "categories": [convert_objectid(c) for c in results.get('categories', [])]
        },
        "message": ""
    })