import os

from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from .database.db import db
from App.routes.users.users import users_bp

load_dotenv()


def create_app():

    app = Flask(__name__)
    CORS(app)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///ploutos.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .models.user import User
    from .routes import users

    app.register_blueprint(users_bp)

    with app.app_context():
        db.create_all()

    return app