from flask import Blueprint, jsonify, request
from bson.objectid import ObjectId
from app.services import category_service

category_bp = Blueprint("category_bp", __name__)

def convert_objectid(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

@category_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = category_service.get_all_categories()
    return jsonify({
        "success": True,
        "data": [convert_objectid(c) for c in categories],
        "message": ""
    })

@category_bp.route('/categories/<category_id>', methods=['GET'])
def get_category(category_id):
    category = category_service.get_category(ObjectId(category_id))
    if not category:
        return jsonify({
            "success": False,
            "error": "Category not found"
        }), 404
    return jsonify({
        "success": True,
        "data": convert_objectid(category),
        "message": ""
    })

@category_bp.route('/categories', methods=['POST'])
def create_category():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({
            "success": False,
            "error": "Name required"
        }), 400
    category = category_service.create_category(data)
    return jsonify({
        "success": True,
        "data": convert_objectid(category),
        "message": "Category created"
    }), 201