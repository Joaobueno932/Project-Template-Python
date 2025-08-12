"""
Funções auxiliares e utilitários gerais.

Este módulo contém funções utilitárias que podem ser usadas em todo o projeto.
"""

import json
import logging
from datetime import datetime
from typing import Any, Dict, Optional, Union
from pathlib import Path

logger = logging.getLogger(__name__)


def validate_input(data: Any) -> bool:
    """
    Valida dados de entrada.
    
    Args:
        data: Dados para validar
        
    Returns:
        True se os dados são válidos, False caso contrário
    """
    if data is None:
        return False
    
    if isinstance(data, str) and not data.strip():
        return False
    
    if isinstance(data, (list, dict)) and len(data) == 0:
        return False
    
    return True


def format_output(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Formata dados de saída.
    
    Args:
        data: Dados para formatar
        
    Returns:
        Dados formatados
    """
    formatted_data = data.copy()
    formatted_data["formatted_at"] = get_timestamp()
    formatted_data["status"] = "success"
    
    return formatted_data


def get_timestamp(format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Obtém timestamp atual formatado.
    
    Args:
        format_str: Formato do timestamp
        
    Returns:
        Timestamp formatado como string
    """
    return datetime.now().strftime(format_str)


def load_json_file(file_path: Union[str, Path]) -> Optional[Dict[str, Any]]:
    """
    Carrega arquivo JSON.
    
    Args:
        file_path: Caminho para o arquivo JSON
        
    Returns:
        Dados do JSON ou None se houver erro
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error(f"Erro ao carregar arquivo JSON {file_path}: {e}")
        return None


def save_json_file(data: Dict[str, Any], file_path: Union[str, Path]) -> bool:
    """
    Salva dados em arquivo JSON.
    
    Args:
        data: Dados para salvar
        file_path: Caminho para o arquivo JSON
        
    Returns:
        True se salvou com sucesso, False caso contrário
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        logger.error(f"Erro ao salvar arquivo JSON {file_path}: {e}")
        return False


def ensure_directory(directory: Union[str, Path]) -> bool:
    """
    Garante que um diretório existe, criando-o se necessário.
    
    Args:
        directory: Caminho do diretório
        
    Returns:
        True se o diretório existe ou foi criado, False caso contrário
    """
    try:
        Path(directory).mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        logger.error(f"Erro ao criar diretório {directory}: {e}")
        return False

