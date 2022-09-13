"""
Padronização de telefones com regex pré-compilado — Setembro/2022.
"""
import re
import pandas as pd

PADRAO_TELEFONE = re.compile(r'(?:\+?55\s?)?\(?(\d{2})\)?\s?9?\s?(\d{4,5})[-\s]?(\d{4})')


def _formatar(valor):
    m = PADRAO_TELEFONE.search(str(valor))
    if not m:
        return None
    ddd, p1, p2 = m.groups()
    return f"({ddd}) {p1}-{p2}"


def padronizar_telefones(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Padroniza telefones BR para o formato "(DD) NNNNN-NNNN"."""
    df[f"{coluna}_padronizado"] = df[coluna].apply(_formatar)
    return df
