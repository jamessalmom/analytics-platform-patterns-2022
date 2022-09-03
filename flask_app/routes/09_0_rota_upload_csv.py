"""Upload e leitura de CSV — Setembro/2022."""
import pandas as pd
from flask import Blueprint, request, jsonify

bp = Blueprint("upload_csv", __name__)


@bp.route("/api/upload", methods=["POST"])
def upload_csv():
    """Recebe um CSV via multipart/form-data e devolve um preview das primeiras linhas."""
    arquivo = request.files.get("arquivo")
    if arquivo is None:
        return jsonify({"erro": "nenhum arquivo enviado"}), 400
    df = pd.read_csv(arquivo)
    return jsonify({"linhas": len(df), "colunas": list(df.columns), "preview": df.head(5).to_dict("records")})
