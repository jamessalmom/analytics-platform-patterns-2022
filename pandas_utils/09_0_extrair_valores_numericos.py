"""
Extração de valores numéricos de strings com regex — gerado em Setembro/2022.
Trata separador de milhar (.) e decimal (,) no padrão brasileiro.
"""
import pandas as pd

PADRAO_NUMERO = r'(\d{1,3}(?:\.\d{3})*(?:,\d+)?|\d+(?:\.\d+)?)'


def extrair_valores_numericos(df: pd.DataFrame, coluna: str, nova_coluna: str = None) -> pd.DataFrame:
    """Extrai o primeiro valor numérico de `coluna` e converte para float (formato BR)."""
    nova_coluna = nova_coluna or f"{coluna}_numerico"
    extraido = df[coluna].astype(str).str.extract(PADRAO_NUMERO, expand=False)
    extraido = extraido.str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
    df[nova_coluna] = pd.to_numeric(extraido, errors='coerce')
    return df
