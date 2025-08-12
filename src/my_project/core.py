"""
Módulo principal da aplicação.

Este módulo contém a lógica principal do projeto e serve como ponto de entrada
para as funcionalidades principais.
"""

import logging
from typing import Optional, Dict, Any

from .config.settings import get_settings
from .utils.helpers import validate_input, format_output

logger = logging.getLogger(__name__)


class MyProjectCore:
    """Classe principal do projeto."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Inicializa a classe principal.
        
        Args:
            config: Configurações opcionais para sobrescrever as padrões
        """
        self.settings = get_settings()
        if config:
            self.settings.update(config)
        
        logger.info("MyProjectCore inicializado com sucesso")
    
    def process_data(self, data: Any) -> Dict[str, Any]:
        """
        Processa dados de entrada.
        
        Args:
            data: Dados para processar
            
        Returns:
            Dados processados em formato de dicionário
            
        Raises:
            ValueError: Se os dados de entrada são inválidos
        """
        if not validate_input(data):
            raise ValueError("Dados de entrada inválidos")
        
        # Lógica de processamento aqui
        processed_data = {
            "original": data,
            "processed": True,
            "timestamp": self.settings.get("timestamp_format", "%Y-%m-%d %H:%M:%S")
        }
        
        logger.info(f"Dados processados: {len(str(data))} caracteres")
        return format_output(processed_data)


def main() -> None:
    """Função principal de entrada do programa."""
    logger.info("Iniciando aplicação...")
    
    try:
        app = MyProjectCore()
        result = app.process_data("dados de exemplo")
        print(f"Resultado: {result}")
        
    except Exception as e:
        logger.error(f"Erro na execução: {e}")
        raise
    
    logger.info("Aplicação finalizada com sucesso")


if __name__ == "__main__":
    main()

