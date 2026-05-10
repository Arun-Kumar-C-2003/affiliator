from flask import Flask
from flask_cors import CORS
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

def create_app():
    app = Flask(__name__)
    
    CORS(app)
    
    app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://localhost:27017/affiliator')
    
    from app.database.mongo import init_db
    init_db()
    
    from app.routes.product_routes import product_bp
    from app.routes.category_routes import category_bp
    from app.routes.search_routes import search_bp
    from app.routes.affiliate_routes import affiliate_bp
    from app.routes.click_routes import click_bp
    
    app.register_blueprint(product_bp, url_prefix='/api')
    app.register_blueprint(category_bp, url_prefix='/api')
    app.register_blueprint(search_bp, url_prefix='/api')
    app.register_blueprint(affiliate_bp, url_prefix='/api')
    app.register_blueprint(click_bp, url_prefix='/api')
    
    from app.utils.error_handler import register_error_handlers
    register_error_handlers(app)
    
    @app.before_request
    def log_request():
        from datetime import datetime
        print(f"[{datetime.utcnow()}] {request.method} {request.path}")
    
    from flask import request
    
    @app.route('/')
    def index():
        return {'message': 'Affiliator API is running'}
    
    @app.route('/health')
    def health():
        return {'status': 'healthy'}
    
    return app

def register_routes(app):
    pass