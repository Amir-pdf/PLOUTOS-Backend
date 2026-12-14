from flask import Flask
from flask_cors import CORS


def create_app():
    app = Flask(__name__)

    from .main.routes import bp as main_bp
    app.register_blueprint(main_bp)

    from .auth.routes import bp as auth_bp
    app.register_blueprint(auth_bp)

    CORS(app)

    return app