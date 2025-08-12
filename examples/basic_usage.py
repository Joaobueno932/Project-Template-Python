#!/usr/bin/env python3
"""
Exemplo básico de uso do My Project.

Este exemplo demonstra como usar as funcionalidades principais do projeto.
"""

import logging
from pathlib import Path

# Importar módulos do projeto
from my_project import MyProjectCore
from my_project.config import get_settings
from my_project.utils import validate_input, get_timestamp

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def exemplo_basico():
    """Demonstra uso básico da aplicação."""
    print("🚀 Exemplo Básico do My Project")
    print("=" * 40)
    
    # Inicializar aplicação
    print("\n1. Inicializando aplicação...")
    app = MyProjectCore()
    
    # Obter configurações
    settings = get_settings()
    print(f"   Ambiente: {settings.environment}")
    print(f"   Debug: {settings.debug}")
    print(f"   Versão: {settings.app_version}")
    
    # Processar alguns dados de exemplo
    print("\n2. Processando dados...")
    dados_exemplo = [
        "Hello, World!",
        "Python é incrível",
        "Template de arquitetura",
        {"tipo": "dicionário", "valor": 42},
        [1, 2, 3, 4, 5]
    ]
    
    for i, dados in enumerate(dados_exemplo, 1):
        print(f"\n   Exemplo {i}: {dados}")
        
        # Validar entrada
        if validate_input(dados):
            try:
                resultado = app.process_data(dados)
                print(f"   ✅ Processado: {resultado['status']}")
                print(f"   📅 Timestamp: {resultado['formatted_at']}")
            except Exception as e:
                print(f"   ❌ Erro: {e}")
        else:
            print("   ⚠️  Dados inválidos - pulando")


def exemplo_configuracao_customizada():
    """Demonstra uso com configuração customizada."""
    print("\n\n🔧 Exemplo com Configuração Customizada")
    print("=" * 45)
    
    # Configuração customizada
    config_customizada = {
        "debug": True,
        "custom_prefix": "CUSTOM",
        "max_retries": 3
    }
    
    # Inicializar com configuração customizada
    app = MyProjectCore(config=config_customizada)
    
    # Processar dados
    dados = "Dados com configuração customizada"
    resultado = app.process_data(dados)
    
    print(f"Resultado: {resultado}")
    print(f"Configuração customizada aplicada: {app.settings.get('custom_prefix')}")


def exemplo_utilitarios():
    """Demonstra uso dos utilitários."""
    print("\n\n🛠️  Exemplo de Utilitários")
    print("=" * 30)
    
    from my_project.utils import (
        load_json_file, 
        save_json_file, 
        ensure_directory,
        get_timestamp
    )
    
    # Criar diretório temporário
    temp_dir = Path("temp_example")
    ensure_directory(temp_dir)
    print(f"✅ Diretório criado: {temp_dir}")
    
    # Salvar dados em JSON
    dados_json = {
        "timestamp": get_timestamp(),
        "dados": ["item1", "item2", "item3"],
        "configuracao": {
            "ativo": True,
            "valor": 42
        }
    }
    
    arquivo_json = temp_dir / "exemplo.json"
    if save_json_file(dados_json, arquivo_json):
        print(f"✅ Arquivo JSON salvo: {arquivo_json}")
        
        # Carregar dados do JSON
        dados_carregados = load_json_file(arquivo_json)
        if dados_carregados:
            print(f"✅ Dados carregados: {len(dados_carregados)} chaves")
            print(f"   Timestamp: {dados_carregados['timestamp']}")
    
    # Limpeza
    import shutil
    shutil.rmtree(temp_dir, ignore_errors=True)
    print(f"🧹 Diretório temporário removido")


def exemplo_decoradores():
    """Demonstra uso dos decoradores."""
    print("\n\n🎭 Exemplo de Decoradores")
    print("=" * 28)
    
    from my_project.utils.decorators import timing, retry, cache_result
    
    @timing
    @cache_result(ttl=60)  # Cache por 60 segundos
    def operacao_lenta(n: int) -> int:
        """Simula uma operação que demora."""
        import time
        time.sleep(0.1)  # Simular processamento
        return n * n
    
    @retry(max_attempts=3, delay=0.1)
    def operacao_com_retry(valor: str) -> str:
        """Operação que pode falhar."""
        if len(valor) < 5:
            raise ValueError("Valor muito curto")
        return valor.upper()
    
    # Testar decoradores
    print("Testando @timing e @cache_result:")
    resultado1 = operacao_lenta(10)  # Primeira chamada - lenta
    resultado2 = operacao_lenta(10)  # Segunda chamada - cache
    print(f"Resultados: {resultado1}, {resultado2}")
    
    print("\nTestando @retry:")
    try:
        resultado = operacao_com_retry("teste longo")
        print(f"✅ Sucesso: {resultado}")
    except ValueError as e:
        print(f"❌ Falhou após tentativas: {e}")


def main():
    """Função principal que executa todos os exemplos."""
    try:
        exemplo_basico()
        exemplo_configuracao_customizada()
        exemplo_utilitarios()
        exemplo_decoradores()
        
        print("\n\n🎉 Todos os exemplos executados com sucesso!")
        
    except Exception as e:
        logger.error(f"Erro durante execução dos exemplos: {e}")
        raise


if __name__ == "__main__":
    main()

