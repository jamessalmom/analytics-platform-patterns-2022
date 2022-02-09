"""Agregador de blueprints da API v1 — Fevereiro/2022."""
from flask import Flask


def registrar_api_v1(app: Flask) -> None:
    """
    Ponto único de registro de blueprints sob o prefixo /api/v1.
    Mantém o app principal enxuto conforme o número de rotas cresce.
    """
    # Exemplo de uso (os módulos reais seriam importados aqui):
    # from .rotas import resumo, vendas, upload
    # app.register_blueprint(resumo.bp, url_prefix="/api/v1")
    # app.register_blueprint(vendas.bp, url_prefix="/api/v1")
    pass
