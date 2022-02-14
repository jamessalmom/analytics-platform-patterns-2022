"""Exportação de dados para Excel — Fevereiro/2022."""
import io
import pandas as pd
from flask import Blueprint, send_file

bp = Blueprint("exportar_excel", __name__)


@bp.route("/api/exportar")
def exportar_excel():
    """Gera um .xlsx em memória a partir dos dados do período e envia como download."""
    df = pd.DataFrame({"mes": ["Fevereiro"], "ano": [2022], "total": [128450.75]})
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Resumo")
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="resumo.xlsx")
