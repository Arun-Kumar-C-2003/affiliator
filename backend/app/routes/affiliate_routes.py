from flask import Blueprint, jsonify, request, redirect
from bson.objectid import ObjectId
from app.services import affiliate_service
from app.models import product_model

affiliate_bp = Blueprint("affiliate_bp", __name__)

@affiliate_bp.route('/redirect/<product_id>', methods=['GET'])
def redirect_to_affiliate(product_id):
    try:
        product = product_model.get_product_by_id(ObjectId(product_id))
    except:
        return jsonify({
            "success": False,
            "error": "Invalid product ID"
        }), 400
    
    if not product:
        return jsonify({
            "success": False,
            "error": "Product not found"
        }), 404
    
    affiliate_url = product.get('affiliate_url')
    if not affiliate_url:
        return jsonify({
            "success": False,
            "error": "No affiliate URL found"
        }), 404
    
    click_data = {
        'product_id': str(product['_id']),
        'affiliate_url': affiliate_url,
        'user_agent': request.headers.get('User-Agent', ''),
        'referrer': request.headers.get('Referer', '')
    }
    affiliate_service.track_click(product['_id'], click_data)
    
    return redirect(affiliate_url, code=302)