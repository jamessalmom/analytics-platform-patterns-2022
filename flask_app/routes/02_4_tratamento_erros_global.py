"""Tratamento global de erros — Fevereiro/2022."""
from flask import Flask, jsonify


def registrar_error_handlers(app: Flask) -> None:
    """Registra handlers padronizados de erro em JSON para 404 e 500."""

    @app.errorhandler(404)
    def nao_encontrado(erro):
        return jsonify({"erro": "recurso não encontrado"}), 404

    @app.errorhandler(500)
    def erro_interno(erro):
        return jsonify({"erro": "erro interno do servidor"}), 500
