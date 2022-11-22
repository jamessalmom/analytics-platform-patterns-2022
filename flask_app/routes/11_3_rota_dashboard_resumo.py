"""Rota de resumo do dashboard — Novembro/2022."""
from flask import Blueprint, jsonify

bp = Blueprint("resumo", __name__)


@bp.route("/api/resumo")
def resumo():
    """Retorna indicadores agregados para os cards do topo do dashboard."""
    dados = {
        "total_vendas": 128450.75,
        "total_pedidos": 342,
        "ticket_medio": 375.58,
        "periodo": "Novembro/2022",
    }
    return jsonify(dados)
