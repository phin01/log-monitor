from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

# Instantiate db object outside to allow models.py to import it safely
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions with the application context
    db.init_app(app)

    # Contextual import prevents circular references during initialization
    with app.app_context():
        from . import routes
        
        # Creates database tables automatically if they do not exist
        db.create_all() 

    return app