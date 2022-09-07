"""
Divisão de endereço em colunas com regex + split(expand=True) — Setembro/2022.
"""
import pandas as pd


def dividir_endereco(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Divide endereço em partes usando vírgula, hífen ou barra como delimitador."""
    partes = df[coluna].astype(str).str.split(r'\s*[-,/]\s*', regex=True, expand=True)
    partes.columns = [f"{coluna}_parte_{i + 1}" for i in range(partes.shape[1])]
    return pd.concat([df, partes], axis=1)
