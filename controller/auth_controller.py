from flask import Blueprint, request, jsonify
from services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)
auth_service = AuthService()

@auth_bp.route("/api/auth/login", methods=["POST"])
def login():
    username = request.json.get("username")
    token = auth_service.login(username)
    return jsonify({"token": token})
