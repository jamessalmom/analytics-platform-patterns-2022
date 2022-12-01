"""
Normalização de datas em formatos mistos — Dezembro/2022.
"""
import re
import pandas as pd


def _padroniza_separador(valor) -> str:
    return re.sub(r'[-.]', '/', str(valor).strip())


def normalizar_datas(df: pd.DataFrame, coluna: str, dayfirst: bool = True) -> pd.DataFrame:
    """Unifica separadores (- . /) e converte para datetime."""
    serie = df[coluna].apply(_padroniza_separador)
    df[f"{coluna}_normalizada"] = pd.to_datetime(serie, dayfirst=dayfirst, errors='coerce')
    return df
