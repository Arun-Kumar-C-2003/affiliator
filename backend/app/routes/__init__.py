def register_routes(app):
    @app.route('/')
    def index():
        return {'message': 'Affiliator API is running'}
    
    @app.route('/health')
    def health():
        return {'status': 'healthy'}