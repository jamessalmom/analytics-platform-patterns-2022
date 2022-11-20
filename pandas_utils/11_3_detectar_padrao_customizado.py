"""
Detecção de padrão customizado (ex.: código de produto) — Novembro/2022.
"""
import pandas as pd

PADRAO_CODIGO_PRODUTO = r'^[A-Z]{2,4}-\d{3,6}$'


def detectar_codigo_produto(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Marca linhas cujo valor segue o padrão de código de produto (ex.: "SKU-12345")."""
    df[f"{coluna}_segue_padrao"] = df[coluna].astype(str).str.match(PADRAO_CODIGO_PRODUTO, na=False)
    return df
