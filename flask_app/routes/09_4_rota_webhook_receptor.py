"""Recepção de webhook com validação de assinatura — Setembro/2022."""
import hashlib
import hmac
from flask import Blueprint, request, jsonify

bp = Blueprint("webhook", __name__)

SEGREDO = b"segredo-compartilhado-demo"


@bp.route("/api/webhook", methods=["POST"])
def receber_webhook():
    """Valida a assinatura HMAC do payload antes de processar o evento."""
    assinatura_recebida = request.headers.get("X-Signature", "")
    assinatura_calculada = hmac.new(SEGREDO, request.get_data(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(assinatura_recebida, assinatura_calculada):
        return jsonify({"erro": "assinatura inválida"}), 401
    return jsonify({"status": "recebido"})
