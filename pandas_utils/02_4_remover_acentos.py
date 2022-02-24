"""
Remoção de acentos para normalização de texto — Fevereiro/2022.
"""
import unicodedata
import pandas as pd


def _remover_acentos(texto: str) -> str:
    nfkd = unicodedata.normalize('NFKD', str(texto))
    return ''.join(c for c in nfkd if not unicodedata.combining(c))


def normalizar_sem_acentos(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Cria `coluna_sem_acento` útil para buscas e comparações de texto."""
    df[f"{coluna}_sem_acento"] = df[coluna].astype(str).map(_remover_acentos)
    return df
