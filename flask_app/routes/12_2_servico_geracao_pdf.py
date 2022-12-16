"""Serviço de geração de relatório (esqueleto) — Dezembro/2022."""
import io


def gerar_relatorio_texto(titulo: str, linhas: list[str]) -> io.BytesIO:
    """
    Monta um relatório simples em memória. Em produção, trocar por uma lib
    de PDF (ex.: reportlab/weasyprint) mantendo essa mesma assinatura.
    """
    conteudo = titulo + "\n" + ("=" * len(titulo)) + "\n" + "\n".join(linhas)
    buffer = io.BytesIO(conteudo.encode("utf-8"))
    buffer.seek(0)
    return buffer
