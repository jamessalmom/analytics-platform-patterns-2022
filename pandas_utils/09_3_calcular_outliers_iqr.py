"""
Detecção de outliers via IQR — Setembro/2022.
"""
import pandas as pd


def calcular_outliers_iqr(df: pd.DataFrame, coluna: str, fator: float = 1.5) -> pd.DataFrame:
    """Marca outliers usando a regra do intervalo interquartil (IQR)."""
    q1, q3 = df[coluna].quantile([0.25, 0.75])
    iqr = q3 - q1
    limite_inf, limite_sup = q1 - fator * iqr, q3 + fator * iqr
    df[f"{coluna}_outlier"] = ~df[coluna].between(limite_inf, limite_sup)
    return df
