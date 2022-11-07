"""
Classificação em faixas com pd.cut — Novembro/2022.
"""
import pandas as pd

FAIXAS = [0, 17, 25, 35, 50, 65, 120]
ROTULOS = ['menor', '18-25', '26-35', '36-50', '51-65', '65+']


def classificar_faixa_etaria(df: pd.DataFrame, coluna_idade: str) -> pd.DataFrame:
    """Cria `coluna_idade_faixa` categorizando por faixa etária."""
    df[f"{coluna_idade}_faixa"] = pd.cut(df[coluna_idade], bins=FAIXAS, labels=ROTULOS, right=True)
    return df
