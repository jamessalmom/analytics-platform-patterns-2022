"""Endpoint formatado para consumo por Chart.js — Fevereiro/2022."""
from flask import Blueprint, jsonify

bp = Blueprint("grafico_dados", __name__)


@bp.route("/api/grafico/vendas-mensais")
def grafico_vendas_mensais():
    """Devolve labels/valores já no formato esperado pelo Chart.js."""
    return jsonify({
        "labels": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"],
        "datasets": [{"label": "Vendas 2022", "data": [12, 19, 14, 22, 18, 25]}],
    })
