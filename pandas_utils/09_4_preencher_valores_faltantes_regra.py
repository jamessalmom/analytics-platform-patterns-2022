"""
Preenchimento de faltantes por grupo — Setembro/2022.
"""
import pandas as pd


def preencher_faltantes_por_grupo(df: pd.DataFrame, coluna: str, coluna_grupo: str) -> pd.DataFrame:
    """Preenche NaN com a mediana do próprio grupo (ex.: preço médio por categoria)."""
    df[coluna] = df.groupby(coluna_grupo)[coluna].transform(lambda s: s.fillna(s.median()))
    return df
