"""
Extração de domínio de e-mail — Dezembro/2022.
"""
import pandas as pd


def extrair_dominio_email(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Extrai o domínio (após o @) de uma coluna de e-mails. Útil para análises por provedor."""
    df[f"{coluna}_dominio"] = df[coluna].astype(str).str.extract(r'@([\w\-\.]+)$', expand=False)
    return df
