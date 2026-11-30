import os

from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    os.makedirs(app.instance_path, exist_ok=True)

    from app import db
    db.init_app(app)

    from app.main.routes import bp as main_bp
    app.register_blueprint(main_bp)
    
    from app.auth.routes import bp as auth_bp
    app.register_blueprint(auth_bp)
    
    from app.profiles.routes import bp as profiles_bp
    app.register_blueprint(profiles_bp)

    return app