"""
Validação de e-mails com regex — gerado em Fevereiro/2022.
"""
import pandas as pd

EMAIL_REGEX = r'^[\w\.\+\-]+@[\w\-]+(?:\.[\w\-]+)+$'


def validar_emails(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Adiciona `coluna_valido` (bool) validando o formato de e-mail."""
    df[f"{coluna}_valido"] = df[coluna].astype(str).str.match(EMAIL_REGEX, na=False)
    return df
