"""
Normalização de texto para busca — Fevereiro/2022.
"""
import re
import unicodedata
import pandas as pd


def _normalizar(texto: str) -> str:
    texto = unicodedata.normalize('NFKD', str(texto))
    texto = ''.join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r'[^a-zA-Z0-9\s]', '', texto)
    return texto.lower().strip()


def normalizar_texto_busca(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Gera `coluna_busca`: minúscula, sem acento e sem pontuação, para filtros de busca."""
    df[f"{coluna}_busca"] = df[coluna].astype(str).map(_normalizar)
    return df
