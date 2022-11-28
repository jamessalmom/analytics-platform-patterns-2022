"""Middleware simples de autenticação por token — Novembro/2022."""
from flask import Blueprint, request, jsonify, g

bp = Blueprint("auth_middleware", __name__)

TOKENS_VALIDOS = {"token-demo-123"}


@bp.before_app_request
def validar_token():
    """Bloqueia rotas /api/* sem um token Bearer válido no header Authorization."""
    if not request.path.startswith("/api/"):
        return
    auth = request.headers.get("Authorization", "")
    token = auth.replace("Bearer ", "")
    if token not in TOKENS_VALIDOS:
        return jsonify({"erro": "não autorizado"}), 401
    g.usuario_autenticado = True
