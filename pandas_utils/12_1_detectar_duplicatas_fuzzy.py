"""
Detecção de duplicatas por normalização de texto — Dezembro/2022.
"""
import re
import pandas as pd


def detectar_duplicatas_fuzzy(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Marca duplicatas 'quase iguais' normalizando espaços, caixa e pontuação antes de comparar."""
    chave = (
        df[coluna].astype(str)
        .str.lower()
        .str.strip()
        .str.replace(r'[^\w\s]', '', regex=True)
        .str.replace(r'\s+', ' ', regex=True)
    )
    df[f"{coluna}_chave_normalizada"] = chave
    df[f"{coluna}_duplicado"] = chave.duplicated(keep=False)
    return df
