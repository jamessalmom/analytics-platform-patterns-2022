"""
Top N por categoria com groupby — Fevereiro/2022.
"""
import pandas as pd


def agrupar_top_n_por_categoria(df: pd.DataFrame, coluna_categoria: str, coluna_valor: str, n: int = 3) -> pd.DataFrame:
    """Retorna os N maiores valores de cada categoria."""
    return (
        df.sort_values(coluna_valor, ascending=False)
          .groupby(coluna_categoria, group_keys=False)
          .head(n)
    )
