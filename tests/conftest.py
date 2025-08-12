"""
Configurações globais para testes pytest.

Este arquivo contém fixtures e configurações que são compartilhadas
entre todos os testes do projeto.
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock

from src.my_project.config.settings import Settings


@pytest.fixture
def temp_dir():
    """Fixture que cria um diretório temporário para testes."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_data():
    """Fixture com dados de exemplo para testes."""
    return {
        "name": "Teste",
        "value": 42,
        "items": ["a", "b", "c"],
        "nested": {
            "key": "value"
        }
    }


@pytest.fixture
def mock_settings():
    """Fixture com configurações mock para testes."""
    settings = Settings()
    settings.debug = True
    settings.environment = "test"
    settings.log_level = "DEBUG"
    return settings


@pytest.fixture
def mock_logger():
    """Fixture com logger mock para testes."""
    return Mock()


@pytest.fixture(autouse=True)
def setup_test_environment(monkeypatch, temp_dir):
    """
    Fixture que configura ambiente de teste automaticamente.
    
    Esta fixture é executada automaticamente para todos os testes.
    """
    # Configurar variáveis de ambiente para testes
    monkeypatch.setenv("MY_PROJECT_ENVIRONMENT", "test")
    monkeypatch.setenv("MY_PROJECT_DEBUG", "true")
    monkeypatch.setenv("MY_PROJECT_DATA_DIR", str(temp_dir / "data"))
    monkeypatch.setenv("MY_PROJECT_OUTPUT_DIR", str(temp_dir / "output"))


@pytest.fixture
def sample_json_file(temp_dir, sample_data):
    """Fixture que cria um arquivo JSON de exemplo."""
    json_file = temp_dir / "sample.json"
    import json
    with open(json_file, 'w') as f:
        json.dump(sample_data, f)
    return json_file


# Configurações do pytest
def pytest_configure(config):
    """Configuração global do pytest."""
    # Adicionar marcadores customizados
    config.addinivalue_line(
        "markers", "unit: marca testes unitários"
    )
    config.addinivalue_line(
        "markers", "integration: marca testes de integração"
    )
    config.addinivalue_line(
        "markers", "slow: marca testes que demoram para executar"
    )


def pytest_collection_modifyitems(config, items):
    """Modifica itens de teste coletados."""
    # Adicionar marcador 'unit' para testes que não têm marcadores
    for item in items:
        if not any(item.iter_markers()):
            item.add_marker(pytest.mark.unit)

