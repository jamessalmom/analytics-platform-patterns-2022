"""Validação manual de schema de request — Novembro/2022."""
from flask import Blueprint, request, jsonify

bp = Blueprint("validacao_schema", __name__)

CAMPOS_OBRIGATORIOS = {"nome": str, "email": str, "idade": int}


def validar_payload(dados: dict) -> list[str]:
    """Confere presença e tipo dos campos obrigatórios, retornando lista de erros."""
    erros = []
    for campo, tipo in CAMPOS_OBRIGATORIOS.items():
        if campo not in dados:
            erros.append(f"campo obrigatório ausente: {campo}")
        elif not isinstance(dados[campo], tipo):
            erros.append(f"tipo inválido para {campo}, esperado {tipo.__name__}")
    return erros


@bp.route("/api/cadastro", methods=["POST"])
def cadastrar():
    dados = request.get_json(silent=True) or {}
    erros = validar_payload(dados)
    if erros:
        return jsonify({"erros": erros}), 400
    return jsonify({"mensagem": "cadastro válido"})
