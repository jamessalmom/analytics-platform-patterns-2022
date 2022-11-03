"""Rota de logout — Novembro/2022."""
from flask import Blueprint, session, jsonify

bp = Blueprint("logout", __name__)


@bp.route("/api/logout", methods=["POST"])
def logout():
    """Encerra a sessão do usuário atual."""
    session.pop("usuario", None)
    return jsonify({"mensagem": "sessão encerrada"})
