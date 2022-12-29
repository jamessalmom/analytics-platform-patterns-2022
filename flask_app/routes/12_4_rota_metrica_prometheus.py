"""Métricas simples em formato Prometheus — Dezembro/2022."""
from flask import Blueprint, Response

bp = Blueprint("metricas", __name__)

_contadores = {"requisicoes_total": 0}


@bp.before_app_request
def contar_requisicao():
    _contadores["requisicoes_total"] += 1


@bp.route("/metrics")
def metrics():
    """Exposição manual de métricas no formato texto do Prometheus."""
    linhas = [
        "# HELP requisicoes_total Total de requisições recebidas",
        "# TYPE requisicoes_total counter",
        f"requisicoes_total {_contadores['requisicoes_total']}",
    ]
    return Response("\n".join(linhas), mimetype="text/plain")
