"""
Testes para o módulo utils.

Testes unitários para funções utilitárias.
"""

import pytest
import json
from pathlib import Path
from unittest.mock import patch, mock_open

from src.my_project.utils.helpers import (
    validate_input,
    format_output,
    get_timestamp,
    load_json_file,
    save_json_file,
    ensure_directory
)


class TestValidateInput:
    """Testes para a função validate_input."""
    
    def test_valid_string(self):
        """Testa validação com string válida."""
        assert validate_input("texto válido") is True
    
    def test_empty_string(self):
        """Testa validação com string vazia."""
        assert validate_input("") is False
        assert validate_input("   ") is False
    
    def test_none_input(self):
        """Testa validação com None."""
        assert validate_input(None) is False
    
    def test_valid_list(self):
        """Testa validação com lista válida."""
        assert validate_input([1, 2, 3]) is True
    
    def test_empty_list(self):
        """Testa validação com lista vazia."""
        assert validate_input([]) is False
    
    def test_valid_dict(self):
        """Testa validação com dicionário válido."""
        assert validate_input({"key": "value"}) is True
    
    def test_empty_dict(self):
        """Testa validação com dicionário vazio."""
        assert validate_input({}) is False
    
    def test_valid_number(self):
        """Testa validação com números."""
        assert validate_input(42) is True
        assert validate_input(0) is True
        assert validate_input(-1) is True


class TestFormatOutput:
    """Testes para a função format_output."""
    
    @patch('src.my_project.utils.helpers.get_timestamp')
    def test_format_output(self, mock_timestamp):
        """Testa formatação de saída."""
        mock_timestamp.return_value = "2023-01-01 12:00:00"
        
        input_data = {"original": "test"}
        result = format_output(input_data)
        
        assert result["original"] == "test"
        assert result["formatted_at"] == "2023-01-01 12:00:00"
        assert result["status"] == "success"
    
    def test_format_output_preserves_original(self):
        """Testa se dados originais são preservados."""
        input_data = {"key1": "value1", "key2": "value2"}
        result = format_output(input_data)
        
        # Dados originais devem estar presentes
        assert result["key1"] == "value1"
        assert result["key2"] == "value2"
        
        # Novos campos devem ser adicionados
        assert "formatted_at" in result
        assert "status" in result


class TestGetTimestamp:
    """Testes para a função get_timestamp."""
    
    def test_default_format(self):
        """Testa formato padrão de timestamp."""
        timestamp = get_timestamp()
        assert isinstance(timestamp, str)
        assert len(timestamp) == 19  # "YYYY-MM-DD HH:MM:SS"
    
    def test_custom_format(self):
        """Testa formato customizado de timestamp."""
        timestamp = get_timestamp("%Y-%m-%d")
        assert isinstance(timestamp, str)
        assert len(timestamp) == 10  # "YYYY-MM-DD"


class TestLoadJsonFile:
    """Testes para a função load_json_file."""
    
    def test_load_valid_json(self, sample_json_file):
        """Testa carregamento de arquivo JSON válido."""
        result = load_json_file(sample_json_file)
        
        assert result is not None
        assert result["name"] == "Teste"
        assert result["value"] == 42
    
    def test_load_nonexistent_file(self):
        """Testa carregamento de arquivo inexistente."""
        result = load_json_file("arquivo_inexistente.json")
        assert result is None
    
    @patch('builtins.open', mock_open(read_data='{"invalid": json}'))
    def test_load_invalid_json(self):
        """Testa carregamento de JSON inválido."""
        result = load_json_file("invalid.json")
        assert result is None


class TestSaveJsonFile:
    """Testes para a função save_json_file."""
    
    def test_save_valid_data(self, temp_dir):
        """Testa salvamento de dados válidos."""
        data = {"test": "data"}
        file_path = temp_dir / "test.json"
        
        result = save_json_file(data, file_path)
        assert result is True
        
        # Verificar se arquivo foi criado
        assert file_path.exists()
        
        # Verificar conteúdo
        with open(file_path) as f:
            loaded_data = json.load(f)
        assert loaded_data == data
    
    def test_save_to_invalid_path(self):
        """Testa salvamento em caminho inválido."""
        data = {"test": "data"}
        invalid_path = "/caminho/inexistente/arquivo.json"
        
        result = save_json_file(data, invalid_path)
        assert result is False


class TestEnsureDirectory:
    """Testes para a função ensure_directory."""
    
    def test_create_new_directory(self, temp_dir):
        """Testa criação de novo diretório."""
        new_dir = temp_dir / "novo_diretorio"
        
        result = ensure_directory(new_dir)
        assert result is True
        assert new_dir.exists()
        assert new_dir.is_dir()
    
    def test_existing_directory(self, temp_dir):
        """Testa com diretório existente."""
        result = ensure_directory(temp_dir)
        assert result is True
    
    def test_create_nested_directories(self, temp_dir):
        """Testa criação de diretórios aninhados."""
        nested_dir = temp_dir / "nivel1" / "nivel2" / "nivel3"
        
        result = ensure_directory(nested_dir)
        assert result is True
        assert nested_dir.exists()
        assert nested_dir.is_dir()
    
    @patch('pathlib.Path.mkdir')
    def test_permission_error(self, mock_mkdir, temp_dir):
        """Testa erro de permissão."""
        mock_mkdir.side_effect = PermissionError("Sem permissão")
        
        result = ensure_directory(temp_dir / "sem_permissao")
        assert result is False

