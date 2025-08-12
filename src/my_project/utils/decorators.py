"""
Decoradores utilitários.

Este módulo contém decoradores úteis para funcionalidades como retry,
timing, cache, etc.
"""

import time
import logging
from functools import wraps
from typing import Any, Callable, Dict, Optional

logger = logging.getLogger(__name__)

# Cache simples em memória
_cache: Dict[str, Any] = {}


def retry(max_attempts: int = 3, delay: float = 1.0, backoff: float = 2.0):
    """
    Decorador para retry automático de funções.
    
    Args:
        max_attempts: Número máximo de tentativas
        delay: Delay inicial entre tentativas (segundos)
        backoff: Multiplicador do delay a cada tentativa
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        logger.warning(
                            f"Tentativa {attempt + 1} falhou para {func.__name__}: {e}. "
                            f"Tentando novamente em {current_delay}s..."
                        )
                        time.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error(
                            f"Todas as {max_attempts} tentativas falharam para {func.__name__}"
                        )
            
            raise last_exception
        return wrapper
    return decorator


def timing(func: Callable) -> Callable:
    """
    Decorador para medir tempo de execução de funções.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            logger.info(f"{func.__name__} executado em {execution_time:.4f}s")
            return result
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(f"{func.__name__} falhou após {execution_time:.4f}s: {e}")
            raise
    return wrapper


def cache_result(ttl: Optional[float] = None):
    """
    Decorador para cache simples de resultados de funções.
    
    Args:
        ttl: Time to live em segundos (None = cache permanente)
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Criar chave do cache baseada na função e argumentos
            cache_key = f"{func.__name__}_{hash(str(args) + str(sorted(kwargs.items())))}"
            
            # Verificar se existe no cache e se não expirou
            if cache_key in _cache:
                cached_data = _cache[cache_key]
                if ttl is None or (time.time() - cached_data['timestamp']) < ttl:
                    logger.debug(f"Cache hit para {func.__name__}")
                    return cached_data['result']
                else:
                    # Cache expirado
                    del _cache[cache_key]
            
            # Executar função e armazenar no cache
            result = func(*args, **kwargs)
            _cache[cache_key] = {
                'result': result,
                'timestamp': time.time()
            }
            logger.debug(f"Resultado armazenado no cache para {func.__name__}")
            return result
        return wrapper
    return decorator


def log_calls(level: int = logging.INFO):
    """
    Decorador para logar chamadas de funções.
    
    Args:
        level: Nível de log (logging.INFO, logging.DEBUG, etc.)
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.log(level, f"Chamando {func.__name__} com args={args}, kwargs={kwargs}")
            try:
                result = func(*args, **kwargs)
                logger.log(level, f"{func.__name__} retornou: {type(result).__name__}")
                return result
            except Exception as e:
                logger.log(level, f"{func.__name__} levantou exceção: {e}")
                raise
        return wrapper
    return decorator

