"""Decorator de cache simples com TTL — Dezembro/2022."""
import time
import functools

_cache = {}


def cache_com_ttl(ttl_segundos: int = 60):
    """Cacheia o retorno de uma função por `ttl_segundos`, evitando recomputar dados pesados."""
    def decorador(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            chave = (func.__name__, args, tuple(sorted(kwargs.items())))
            agora = time.time()
            if chave in _cache:
                valor, expira_em = _cache[chave]
                if agora < expira_em:
                    return valor
            resultado = func(*args, **kwargs)
            _cache[chave] = (resultado, agora + ttl_segundos)
            return resultado
        return wrapper
    return decorador
