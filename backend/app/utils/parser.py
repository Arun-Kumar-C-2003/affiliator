import re
from datetime import datetime

PLATFORM_MAP = {
    'amazon': 'amazon',
    'flipkart': 'flipkart',
    'meesho': 'meesho',
    'aliexpress': 'aliexpress',
    'snapdeal': 'snapdeal'
}

def parse_affiliate_product(raw_product, source):
    """Parse raw affiliate product into normalized internal schema."""
    if not raw_product:
        return None
    
    title = clean_string(raw_product.get('title', ''))
    price = parse_price(raw_product.get('price'))
    affiliate_url = clean_string(raw_product.get('affiliate_url', raw_product.get('url', '')))
    
    if not title:
        return None
    if not price or price <= 0:
        return None
    if not affiliate_url:
        return None
    
    platform = normalize_platform(source)
    original_price = parse_price(raw_product.get('original_price', raw_product.get('mrp', 0)))
    if original_price <= 0:
        original_price = price
    
    parsed = {
        'title': title,
        'description': clean_string(raw_product.get('description', '')),
        'images': normalize_images(raw_product.get('images', [])),
        'price': price,
        'original_price': original_price,
        'currency': normalize_currency(raw_product.get('currency', 'INR')),
        'rating': parse_rating(raw_product.get('rating')),
        'review_count': parse_review_count(raw_product.get('review_count', raw_product.get('reviews', 0))),
        'platform': platform,
        'affiliate_url': affiliate_url,
        'external_id': clean_string(raw_product.get('external_id', raw_product.get('asin', raw_product.get('id', '')))) or None,
        'created_at': datetime.utcnow(),
        'updated_at': datetime.utcnow()
    }
    
    return parsed

def parse_product_data(raw_product, source):
    return parse_affiliate_product(raw_product, source)

def normalize_platform(source):
    if not source:
        return 'unknown'
    return PLATFORM_MAP.get(source.lower(), source.lower())

def clean_string(value):
    if not value:
        return ''
    return str(value).strip()

def normalize_images(images):
    if not images:
        return []
    if isinstance(images, list):
        return [str(img).strip() for img in images if img]
    if isinstance(images, str):
        return [images.strip()]
    return []

def parse_price(value):
    if not value:
        return 0
    if isinstance(value, (int, float)):
        return float(value)
    value = str(value)
    value = re.sub(r'[^\d.]', '', value)
    try:
        return float(value)
    except:
        return 0

def normalize_currency(currency):
    if not currency:
        return 'INR'
    return currency.upper()

def parse_rating(value):
    if not value:
        return 0
    if isinstance(value, (int, float)):
        return float(value)
    try:
        return float(str(value))
    except:
        return 0

def parse_review_count(value):
    if not value:
        return 0
    if isinstance(value, int):
        return value
    value = str(value)
    value = re.sub(r'[^\d]', '', value)
    try:
        return int(value)
    except:
        return 0