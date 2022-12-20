"""
Variação percentual por grupo/período — Dezembro/2022.
"""
import pandas as pd


def calcular_variacao_percentual(df: pd.DataFrame, coluna_valor: str, coluna_grupo: str, coluna_data: str) -> pd.DataFrame:
    """Calcula a variação percentual do valor em relação ao período anterior, por grupo."""
    df = df.sort_values([coluna_grupo, coluna_data])
    df[f"{coluna_valor}_var_pct"] = df.groupby(coluna_grupo)[coluna_valor].pct_change() * 100
    return df
