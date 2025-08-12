"""
Configurações do projeto.

Este módulo gerencia todas as configurações do projeto, incluindo
variáveis de ambiente, arquivos de configuração e valores padrão.
"""

import os
import logging
from pathlib import Path
from typing import Any, Dict, Optional, Union
from dataclasses import dataclass, field

from ..utils.helpers import load_json_file

logger = logging.getLogger(__name__)


@dataclass
class Settings:
    """Classe de configurações do projeto."""
    
    # Configurações gerais
    app_name: str = "My Project"
    app_version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"
    
    # Configurações de logging
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    log_file: Optional[str] = None
    
    # Configurações de dados
    data_dir: str = "data"
    output_dir: str = "output"
    temp_dir: str = "temp"
    
    # Configurações de API (se aplicável)
    api_host: str = "localhost"
    api_port: int = 8000
    api_timeout: int = 30
    
    # Configurações de banco de dados (se aplicável)
    database_url: Optional[str] = None
    database_pool_size: int = 5
    
    # Configurações customizadas
    custom_settings: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """Pós-processamento após inicialização."""
        # Converter strings de boolean das variáveis de ambiente
        if isinstance(self.debug, str):
            self.debug = self.debug.lower() in ('true', '1', 'yes', 'on')
        
        # Garantir que diretórios existam
        for dir_attr in ['data_dir', 'output_dir', 'temp_dir']:
            dir_path = getattr(self, dir_attr)
            if dir_path and not os.path.isabs(dir_path):
                # Converter para caminho absoluto baseado no projeto
                project_root = self.get_project_root()
                setattr(self, dir_attr, str(project_root / dir_path))
    
    @staticmethod
    def get_project_root() -> Path:
        """Obtém o diretório raiz do projeto."""
        # Assumindo que este arquivo está em src/my_project/config/
        return Path(__file__).parent.parent.parent.parent
    
    def update(self, **kwargs) -> None:
        """
        Atualiza configurações.
        
        Args:
            **kwargs: Configurações para atualizar
        """
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                self.custom_settings[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtém valor de configuração.
        
        Args:
            key: Chave da configuração
            default: Valor padrão se não encontrado
            
        Returns:
            Valor da configuração
        """
        if hasattr(self, key):
            return getattr(self, key)
        return self.custom_settings.get(key, default)
    
    def to_dict(self) -> Dict[str, Any]:
        """Converte configurações para dicionário."""
        result = {}
        for key, value in self.__dict__.items():
            if not key.startswith('_'):
                result[key] = value
        return result


def load_config_file(config_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Carrega configurações de arquivo.
    
    Args:
        config_path: Caminho para arquivo de configuração
        
    Returns:
        Dicionário com configurações
    """
    config_path = Path(config_path)
    
    if not config_path.exists():
        logger.warning(f"Arquivo de configuração não encontrado: {config_path}")
        return {}
    
    if config_path.suffix.lower() == '.json':
        config_data = load_json_file(config_path)
        return config_data or {}
    
    # Adicionar suporte para outros formatos (YAML, TOML, etc.) aqui
    logger.warning(f"Formato de arquivo não suportado: {config_path.suffix}")
    return {}


def load_from_environment() -> Dict[str, Any]:
    """
    Carrega configurações de variáveis de ambiente.
    
    Returns:
        Dicionário com configurações das variáveis de ambiente
    """
    env_config = {}
    
    # Mapeamento de variáveis de ambiente para configurações
    env_mapping = {
        'MY_PROJECT_DEBUG': 'debug',
        'MY_PROJECT_ENVIRONMENT': 'environment',
        'MY_PROJECT_LOG_LEVEL': 'log_level',
        'MY_PROJECT_LOG_FILE': 'log_file',
        'MY_PROJECT_DATA_DIR': 'data_dir',
        'MY_PROJECT_OUTPUT_DIR': 'output_dir',
        'MY_PROJECT_API_HOST': 'api_host',
        'MY_PROJECT_API_PORT': 'api_port',
        'MY_PROJECT_DATABASE_URL': 'database_url',
    }
    
    for env_var, config_key in env_mapping.items():
        value = os.getenv(env_var)
        if value is not None:
            # Converter tipos quando necessário
            if config_key in ['api_port', 'database_pool_size']:
                try:
                    value = int(value)
                except ValueError:
                    logger.warning(f"Valor inválido para {env_var}: {value}")
                    continue
            elif config_key == 'debug':
                value = value.lower() in ('true', '1', 'yes', 'on')
            
            env_config[config_key] = value
    
    return env_config


def get_settings(config_file: Optional[Union[str, Path]] = None) -> Settings:
    """
    Obtém configurações do projeto.
    
    Args:
        config_file: Caminho opcional para arquivo de configuração
        
    Returns:
        Instância de Settings com todas as configurações
    """
    # Configurações padrão
    settings = Settings()
    
    # Carregar de arquivo de configuração se especificado
    if config_file:
        file_config = load_config_file(config_file)
        settings.update(**file_config)
    else:
        # Tentar carregar arquivo padrão
        project_root = Settings.get_project_root()
        default_config_files = [
            project_root / "config" / "settings.json",
            project_root / "config.json",
            project_root / ".env.json"
        ]
        
        for config_path in default_config_files:
            if config_path.exists():
                file_config = load_config_file(config_path)
                settings.update(**file_config)
                break
    
    # Sobrescrever com variáveis de ambiente
    env_config = load_from_environment()
    settings.update(**env_config)
    
    logger.info(f"Configurações carregadas: environment={settings.environment}, debug={settings.debug}")
    return settings


# Instância global de configurações (lazy loading)
_settings: Optional[Settings] = None


def get_global_settings() -> Settings:
    """Obtém instância global de configurações."""
    global _settings
    if _settings is None:
        _settings = get_settings()
    return _settings

