"""Health check da aplicação — Dezembro/2022."""
from datetime import datetime, timezone
from flask import Blueprint, jsonify

bp = Blueprint("health", __name__)


@bp.route("/health")
def health_check():
    """Endpoint simples usado por load balancers/monitoramento."""
    return jsonify({"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()})
