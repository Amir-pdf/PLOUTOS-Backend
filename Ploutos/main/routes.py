from flask import Blueprint, render_template

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return "hello world"

@bp.route("/api/test")
def test():
    return {
        "message": "Backend laueft!"
    }