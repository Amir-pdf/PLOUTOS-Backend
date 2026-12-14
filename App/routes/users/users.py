from flask import Blueprint, jsonify, request



from App.database.db import db
from App.models.user import User

users_bp = Blueprint("users", __name__, url_prefix="/api/users")


@users_bp.route("/", methods=["GET"])
def get_users():

    users = User.query.all()

    return jsonify([
        {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
        for user in users
    ])


@users_bp.route("/", methods=["POST"])
def create_user():

    data = request.get_json()

    if not data or not data.get("username") or not data.get("email"):
        return jsonify({"error": "Username and email are required"}), 400

    user = User(
        username=data["username"],
        email=data["email"]
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User created",
        "id": user.id
    }), 201