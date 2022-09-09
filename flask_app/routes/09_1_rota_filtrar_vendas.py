"""Filtro de vendas por query params — Setembro/2022."""
from flask import Blueprint, request, jsonify

bp = Blueprint("filtrar_vendas", __name__)

VENDAS_EXEMPLO = [
    {"categoria": "andaime", "valor": 1200.0},
    {"categoria": "forma", "valor": 850.0},
    {"categoria": "escoramento", "valor": 2100.0},
]


@bp.route("/api/vendas")
def filtrar_vendas():
    """Filtra vendas por categoria e valor mínimo via query string."""
    categoria = request.args.get("categoria")
    valor_min = request.args.get("valor_min", type=float, default=0)
    resultado = [v for v in VENDAS_EXEMPLO if v["valor"] >= valor_min and (not categoria or v["categoria"] == categoria)]
    return jsonify(resultado)
