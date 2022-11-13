"""
Validação de CEP com regex — Novembro/2022.
"""
import pandas as pd

CEP_REGEX = r'^\d{5}-?\d{3}$'


def validar_cep(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Valida formato de CEP brasileiro (com ou sem hífen)."""
    df[f"{coluna}_valido"] = df[coluna].astype(str).str.match(CEP_REGEX, na=False)
    return df
