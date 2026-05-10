from flask import Blueprint, jsonify, request
from app.models import click_model

click_bp = Blueprint("click_bp", __name__)

def convert_objectid(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

@click_bp.route('/clicks', methods=['POST'])
def create_click():
    data = request.get_json()
    if not data or not data.get('product_id'):
        return jsonify({
            "success": False,
            "error": "product_id required"
        }), 400
    
    click = click_model.create_click(data)
    
    return jsonify({
        "success": True,
        "data": convert_objectid(click),
        "message": "Click tracked"
    }), 201