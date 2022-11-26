"""
Limpeza e classificação de CPF/CNPJ com regex — gerado em Novembro/2022.
"""
import pandas as pd


def limpar_documento(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Remove não-dígitos e classifica pelo tamanho (11=CPF, 14=CNPJ)."""
    limpo = df[coluna].astype(str).str.replace(r'\D', '', regex=True)
    df[f"{coluna}_limpo"] = limpo
    df[f"{coluna}_tipo"] = limpo.str.len().map({11: 'CPF', 14: 'CNPJ'}).fillna('INVALIDO')
    return df
