from flask import Flask
from dotenv import load_dotenv
import os 

def create_app(): 
    load_dotenv() # Load environment variables from .env file

    app = Flask(__name__) # initialize the Flask application

    # Load configuration from environment variables
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret_key')

     # Application configuration
    app.config["DEBUG"] = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    # Register routes
    from app.routes import chatbot_bp

    app.register_blueprint(chatbot_bp)

    return app