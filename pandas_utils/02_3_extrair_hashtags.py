"""
Extração de múltiplas ocorrências com str.findall — Fevereiro/2022.
"""
import pandas as pd


def extrair_hashtags(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Extrai todas as hashtags de um texto, retornando lista + contagem por linha."""
    df[f"{coluna}_hashtags"] = df[coluna].astype(str).str.findall(r'#(\w+)')
    df[f"{coluna}_qtd_hashtags"] = df[f"{coluna}_hashtags"].str.len()
    return df
