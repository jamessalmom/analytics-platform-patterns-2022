"""Busca simples por substring — Dezembro/2022."""
from flask import Blueprint, request, jsonify

bp = Blueprint("busca", __name__)

REGISTROS = [
    {"id": 1, "titulo": "Andaime fachadeiro"},
    {"id": 2, "titulo": "Forma de laje"},
    {"id": 3, "titulo": "Escoramento metálico"},
]


@bp.route("/api/busca")
def buscar():
    """Busca case-insensitive por substring no título dos registros."""
    termo = request.args.get("q", "").lower().strip()
    resultado = [r for r in REGISTROS if termo in r["titulo"].lower()]
    return jsonify(resultado)
