"""Configuração manual de CORS — Novembro/2022."""
from flask import Flask


def configurar_cors(app: Flask, origens_permitidas: list[str]) -> None:
    """Adiciona headers de CORS sem depender de flask-cors."""

    @app.after_request
    def adicionar_headers_cors(response):
        origem = response.headers.get("Origin") or ""
        if origem in origens_permitidas or "*" in origens_permitidas:
            response.headers["Access-Control-Allow-Origin"] = origem or "*"
            response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
            response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response
