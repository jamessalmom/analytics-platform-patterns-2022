"""Paginação de listas em uma rota Flask — Setembro/2022."""
from flask import Blueprint, request, jsonify

bp = Blueprint("paginacao", __name__)

ITENS_EXEMPLO = [{"id": i, "nome": f"Item {i}"} for i in range(1, 251)]


@bp.route("/api/itens")
def listar_itens_paginado():
    """Pagina uma lista usando `page` e `per_page` na query string."""
    page = request.args.get("page", type=int, default=1)
    per_page = request.args.get("per_page", type=int, default=20)
    inicio = (page - 1) * per_page
    fim = inicio + per_page
    return jsonify({
        "page": page, "per_page": per_page, "total": len(ITENS_EXEMPLO),
        "itens": ITENS_EXEMPLO[inicio:fim],
    })
