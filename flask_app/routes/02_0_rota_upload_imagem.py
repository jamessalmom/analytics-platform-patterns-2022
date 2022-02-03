"""Upload de imagem com validação de extensão — Fevereiro/2022."""
from flask import Blueprint, request, jsonify

bp = Blueprint("upload_imagem", __name__)

EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "webp"}


def extensao_permitida(nome_arquivo: str) -> bool:
    return "." in nome_arquivo and nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS


@bp.route("/api/upload-imagem", methods=["POST"])
def upload_imagem():
    """Valida a extensão do arquivo antes de aceitar o upload."""
    arquivo = request.files.get("imagem")
    if arquivo is None or not extensao_permitida(arquivo.filename):
        return jsonify({"erro": "arquivo inválido ou extensão não permitida"}), 400
    return jsonify({"mensagem": "upload aceito", "arquivo": arquivo.filename})
