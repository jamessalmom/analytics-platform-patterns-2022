"""
Merge com tolerância de data (merge_asof) — Dezembro/2022.
"""
import pandas as pd


def mesclar_com_tolerancia(esquerda: pd.DataFrame, direita: pd.DataFrame, coluna_data: str, tolerancia: str = '3D') -> pd.DataFrame:
    """Une dois DataFrames pela data mais próxima dentro de uma tolerância (ex.: cotação x pedido)."""
    esquerda = esquerda.sort_values(coluna_data)
    direita = direita.sort_values(coluna_data)
    return pd.merge_asof(esquerda, direita, on=coluna_data, tolerance=pd.Timedelta(tolerancia), direction='nearest')
