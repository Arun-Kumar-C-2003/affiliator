from flask import Blueprint, jsonify, request
from bson.objectid import ObjectId
from app.services import product_service
from app.utils.error_handler import handle_bad_request

product_bp = Blueprint("product_bp", __name__)

def convert_objectid(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

@product_bp.route('/products', methods=['GET'])
def get_products():
    products = product_service.get_all_products()
    return jsonify({
        "success": True,
        "data": [convert_objectid(p) for p in products],
        "message": ""
    })

@product_bp.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    product = product_service.get_product(ObjectId(product_id))
    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404
    return jsonify({
        "success": True,
        "data": convert_objectid(product),
        "message": ""
    })

@product_bp.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data or not data.get('title'):
        return handle_bad_request(Exception("Title required"))
    product = product_service.create_product(data)
    return jsonify({
        "success": True,
        "data": convert_objectid(product),
        "message": "Product created"
    }), 201

@product_bp.route('/products/<product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    product = product_service.update_product(ObjectId(product_id), data)
    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404
    return jsonify({
        "success": True,
        "data": convert_objectid(product),
        "message": "Product updated"
    })

@product_bp.route('/products/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    result = product_service.delete_product(ObjectId(product_id))
    if not result:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404
    return jsonify({
        "success": True,
        "data": {},
        "message": "Product deleted"
    })