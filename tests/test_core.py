"""
Testes para o módulo core.

Testes unitários para a funcionalidade principal do projeto.
"""

import pytest
from unittest.mock import Mock, patch

from src.my_project.core import MyProjectCore, main


class TestMyProjectCore:
    """Testes para a classe MyProjectCore."""
    
    def test_init_default(self):
        """Testa inicialização com configurações padrão."""
        core = MyProjectCore()
        assert core.settings is not None
    
    def test_init_with_config(self):
        """Testa inicialização com configurações customizadas."""
        custom_config = {"test_key": "test_value"}
        core = MyProjectCore(config=custom_config)
        assert core.settings.get("test_key") == "test_value"
    
    def test_process_data_valid_input(self):
        """Testa processamento com dados válidos."""
        core = MyProjectCore()
        result = core.process_data("dados de teste")
        
        assert result is not None
        assert result["processed"] is True
        assert "original" in result
        assert "timestamp" in result
        assert "formatted_at" in result
    
    def test_process_data_invalid_input(self):
        """Testa processamento com dados inválidos."""
        core = MyProjectCore()
        
        with pytest.raises(ValueError, match="Dados de entrada inválidos"):
            core.process_data("")
    
    def test_process_data_none_input(self):
        """Testa processamento com entrada None."""
        core = MyProjectCore()
        
        with pytest.raises(ValueError, match="Dados de entrada inválidos"):
            core.process_data(None)
    
    @patch('src.my_project.core.logger')
    def test_process_data_logging(self, mock_logger):
        """Testa se o logging está funcionando corretamente."""
        core = MyProjectCore()
        core.process_data("teste")
        
        # Verificar se logs foram chamados
        mock_logger.info.assert_called()


class TestMainFunction:
    """Testes para a função main."""
    
    @patch('src.my_project.core.MyProjectCore')
    @patch('src.my_project.core.logger')
    def test_main_success(self, mock_logger, mock_core_class):
        """Testa execução bem-sucedida da função main."""
        # Configurar mocks
        mock_core = Mock()
        mock_core.process_data.return_value = {"result": "success"}
        mock_core_class.return_value = mock_core
        
        # Executar função
        main()
        
        # Verificar chamadas
        mock_core_class.assert_called_once()
        mock_core.process_data.assert_called_once_with("dados de exemplo")
        mock_logger.info.assert_called()
    
    @patch('src.my_project.core.MyProjectCore')
    @patch('src.my_project.core.logger')
    def test_main_exception(self, mock_logger, mock_core_class):
        """Testa tratamento de exceções na função main."""
        # Configurar mock para levantar exceção
        mock_core_class.side_effect = Exception("Erro de teste")
        
        # Executar e verificar exceção
        with pytest.raises(Exception, match="Erro de teste"):
            main()
        
        # Verificar se erro foi logado
        mock_logger.error.assert_called()


@pytest.mark.integration
class TestCoreIntegration:
    """Testes de integração para o módulo core."""
    
    def test_full_workflow(self):
        """Testa fluxo completo de processamento."""
        core = MyProjectCore()
        
        # Dados de teste
        test_data = "dados de integração"
        
        # Processar dados
        result = core.process_data(test_data)
        
        # Verificar resultado
        assert result["original"] == test_data
        assert result["processed"] is True
        assert result["status"] == "success"
        assert "formatted_at" in result
        assert "timestamp" in result

