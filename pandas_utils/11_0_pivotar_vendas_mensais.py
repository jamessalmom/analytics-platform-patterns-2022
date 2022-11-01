"""
Pivot table de vendas por período — Novembro/2022.
"""
import pandas as pd


def pivotar_vendas_mensais(df: pd.DataFrame, coluna_data: str, coluna_categoria: str, coluna_valor: str) -> pd.DataFrame:
    """Gera tabela dinâmica: linhas = mês, colunas = categoria, valores = soma."""
    df = df.copy()
    df['_mes_ref'] = pd.to_datetime(df[coluna_data]).dt.to_period('M').astype(str)
    return df.pivot_table(index='_mes_ref', columns=coluna_categoria, values=coluna_valor, aggfunc='sum', fill_value=0)
