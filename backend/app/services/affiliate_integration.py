import requests
from datetime import datetime
from app.models import product_model
from app.database.mongo import get_db
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

AFFILIATE_APIS = {
    'amazon': {
        'api_url': 'https://api.amazon.com/products',
        'fallback_url': 'https://www.amazon.in'
    },
    'flipkart': {
        'api_url': 'https://api.flipkart.com/api/1/affiliate',
        'fallback_url': 'https://www.flipkart.com'
    }
}

def fetch_affiliate_products(source):
    try:
        config = AFFILIATE_APIS.get(source.lower())
        if not config:
            logger.warning(f"Unknown source: {source}")
            return []
        
        api_url = config.get('api_url')
        if not api_url:
            return []
        
        response = requests.get(api_url, timeout=10)
        if response.status_code == 200:
            return response.json().get('products', [])
        else:
            logger.warning(f"API call failed for {source}: {response.status_code}")
            return []
            
    except requests.RequestException as e:
        logger.error(f"Request error for {source}: {str(e)}")
        return []
    except Exception as e:
        logger.error(f"Error fetching products from {source}: {str(e)}")
        return []

def normalize_affiliate_data(raw_data, source):
    if not raw_data:
        return None
    
    normalized = {
        'title': str(raw_data.get('title', '')).strip(),
        'description': str(raw_data.get('description', '')).strip(),
        'images': raw_data.get('images', []) if isinstance(raw_data.get('images'), list) else [],
        'price': float(raw_data.get('price', 0)),
        'original_price': float(raw_data.get('original_price', 0)),
        'rating': float(raw_data.get('rating', 0)),
        'review_count': int(raw_data.get('review_count', 0)),
        'platform': source.lower(),
        'affiliate_url': str(raw_data.get('affiliate_url', '')).strip(),
        'external_id': str(raw_data.get('id', '')).strip()
    }
    
    normalized['currency'] = raw_data.get('currency', 'INR')
    
    return normalized

def store_affiliate_products(products):
    stored = 0
    for product_data in products:
        if not product_data.get('title'):
            continue
        
        try:
            existing = product_model.get_product_by_title_and_platform(
                product_data.get('title'),
                product_data.get('platform')
            )
            if existing:
                continue
            
            product_model.create_product(product_data)
            stored += 1
        except Exception as e:
            logger.error(f"Error storing product: {str(e)}")
            continue
    
    return stored

def sync_products_from_source(source):
    raw_products = fetch_affiliate_products(source)
    normalized_products = []
    
    for raw_product in raw_products:
        normalized = normalize_affiliate_data(raw_product, source)
        if normalized:
            normalized_products.append(normalized)
    
    if normalized_products:
        count = store_affiliate_products(normalized_products)
        return count
    
    return 0