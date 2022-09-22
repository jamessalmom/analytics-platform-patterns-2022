"""Rota de login (exemplo didático) — Setembro/2022."""
from flask import Blueprint, request, jsonify, session

bp = Blueprint("login", __name__)

USUARIOS_EXEMPLO = {"tiago": "senha-hash-fake"}


@bp.route("/api/login", methods=["POST"])
def login():
    """Autentica usuário e cria sessão. Senha real deveria vir com hash (ex.: bcrypt)."""
    dados = request.get_json(silent=True) or {}
    usuario, senha = dados.get("usuario"), dados.get("senha")
    if USUARIOS_EXEMPLO.get(usuario) != senha:
        return jsonify({"erro": "credenciais inválidas"}), 401
    session["usuario"] = usuario
    return jsonify({"mensagem": "login efetuado"})
