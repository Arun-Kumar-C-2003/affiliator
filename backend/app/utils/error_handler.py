from flask import jsonify
from werkzeug.exceptions import HTTPException

def handle_bad_request(e):
    return jsonify({
        "success": False,
        "error": "Bad Request"
    }), 400

def handle_not_found(e):
    return jsonify({
        "success": False,
        "error": "Not Found"
    }), 404

def handle_internal_error(e):
    return jsonify({
        "success": False,
        "error": "Internal Server Error"
    }), 500

def handle_http_exception(e):
    return jsonify({
        "success": False,
        "error": e.description
    }), e.code

def register_error_handlers(app):
    app.register_error_handler(400, handle_bad_request)
    app.register_error_handler(404, handle_not_found)
    app.register_error_handler(500, handle_internal_error)
    app.register_error_handler(HTTPException, handle_http_exception)