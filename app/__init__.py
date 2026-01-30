"""Flask application factory."""

import os
from flask import Flask
import config


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Ensure output directory exists
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    
    # Register routes
    from app.routes import api
    app.register_blueprint(api)
    
    return app
