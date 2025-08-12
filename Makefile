# Makefile para automação de tarefas do projeto Python

.PHONY: help install install-dev test test-cov lint format type-check security clean build docs docker run

# Variáveis
PYTHON := python3
PIP := pip3
PROJECT_NAME := my-project
SRC_DIR := src
TEST_DIR := tests
DOCS_DIR := docs

# Cores para output
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[0;33m
BLUE := \033[0;34m
NC := \033[0m # No Color

# Help
help: ## Mostra esta mensagem de ajuda
	@echo "$(BLUE)Comandos disponíveis:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(GREEN)%-20s$(NC) %s\n", $$1, $$2}'

# Instalação
install: ## Instala dependências de produção
	@echo "$(YELLOW)Instalando dependências de produção...$(NC)"
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

install-dev: ## Instala dependências de desenvolvimento
	@echo "$(YELLOW)Instalando dependências de desenvolvimento...$(NC)"
	$(PIP) install -r requirements-dev.txt
	$(PIP) install -e .
	pre-commit install

# Testes
test: ## Executa testes
	@echo "$(YELLOW)Executando testes...$(NC)"
	pytest $(TEST_DIR)/ -v

test-cov: ## Executa testes com cobertura
	@echo "$(YELLOW)Executando testes com cobertura...$(NC)"
	pytest $(TEST_DIR)/ --cov=$(SRC_DIR) --cov-report=html --cov-report=term-missing

test-unit: ## Executa apenas testes unitários
	@echo "$(YELLOW)Executando testes unitários...$(NC)"
	pytest $(TEST_DIR)/ -m unit -v

test-integration: ## Executa apenas testes de integração
	@echo "$(YELLOW)Executando testes de integração...$(NC)"
	pytest $(TEST_DIR)/ -m integration -v

# Qualidade de código
lint: ## Executa linting (flake8)
	@echo "$(YELLOW)Executando linting...$(NC)"
	flake8 $(SRC_DIR)/ $(TEST_DIR)/

format: ## Formata código (black + isort)
	@echo "$(YELLOW)Formatando código...$(NC)"
	black $(SRC_DIR)/ $(TEST_DIR)/
	isort $(SRC_DIR)/ $(TEST_DIR)/

format-check: ## Verifica formatação sem alterar arquivos
	@echo "$(YELLOW)Verificando formatação...$(NC)"
	black --check $(SRC_DIR)/ $(TEST_DIR)/
	isort --check-only $(SRC_DIR)/ $(TEST_DIR)/

type-check: ## Verifica tipos (mypy)
	@echo "$(YELLOW)Verificando tipos...$(NC)"
	mypy $(SRC_DIR)/

security: ## Verifica segurança (bandit + safety)
	@echo "$(YELLOW)Verificando segurança...$(NC)"
	bandit -r $(SRC_DIR)/
	safety check

# Qualidade completa
quality: format lint type-check security test ## Executa todas as verificações de qualidade

# Pre-commit
pre-commit: ## Executa pre-commit em todos os arquivos
	@echo "$(YELLOW)Executando pre-commit...$(NC)"
	pre-commit run --all-files

# Limpeza
clean: ## Remove arquivos temporários e cache
	@echo "$(YELLOW)Limpando arquivos temporários...$(NC)"
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf .tox/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/

# Build
build: clean ## Constrói pacote para distribuição
	@echo "$(YELLOW)Construindo pacote...$(NC)"
	$(PYTHON) -m build

build-check: build ## Constrói e verifica pacote
	@echo "$(YELLOW)Verificando pacote...$(NC)"
	twine check dist/*

# Documentação
docs: ## Gera documentação
	@echo "$(YELLOW)Gerando documentação...$(NC)"
	cd $(DOCS_DIR) && make html

docs-serve: docs ## Serve documentação localmente
	@echo "$(YELLOW)Servindo documentação em http://localhost:8000$(NC)"
	cd $(DOCS_DIR)/_build/html && $(PYTHON) -m http.server 8000

# Docker
docker-build: ## Constrói imagem Docker
	@echo "$(YELLOW)Construindo imagem Docker...$(NC)"
	docker build -t $(PROJECT_NAME) .

docker-run: ## Executa container Docker
	@echo "$(YELLOW)Executando container Docker...$(NC)"
	docker run -it --rm -p 8000:8000 $(PROJECT_NAME)

docker-compose-up: ## Inicia serviços com docker-compose
	@echo "$(YELLOW)Iniciando serviços com docker-compose...$(NC)"
	docker-compose up -d

docker-compose-down: ## Para serviços do docker-compose
	@echo "$(YELLOW)Parando serviços do docker-compose...$(NC)"
	docker-compose down

# Desenvolvimento
run: ## Executa aplicação localmente
	@echo "$(YELLOW)Executando aplicação...$(NC)"
	$(PYTHON) -m my_project.core

dev: ## Inicia ambiente de desenvolvimento
	@echo "$(YELLOW)Iniciando ambiente de desenvolvimento...$(NC)"
	$(PYTHON) -m my_project.core --debug

# Utilitários
requirements: ## Atualiza requirements.txt
	@echo "$(YELLOW)Atualizando requirements...$(NC)"
	pip-compile requirements.in
	pip-compile requirements-dev.in

upgrade: ## Atualiza todas as dependências
	@echo "$(YELLOW)Atualizando dependências...$(NC)"
	pip-compile --upgrade requirements.in
	pip-compile --upgrade requirements-dev.in

# Tox
tox: ## Executa testes em múltiplas versões Python
	@echo "$(YELLOW)Executando tox...$(NC)"
	tox

tox-recreate: ## Recria ambientes tox
	@echo "$(YELLOW)Recriando ambientes tox...$(NC)"
	tox --recreate

# Release
release-patch: ## Cria release patch (0.0.X)
	@echo "$(YELLOW)Criando release patch...$(NC)"
	bump2version patch

release-minor: ## Cria release minor (0.X.0)
	@echo "$(YELLOW)Criando release minor...$(NC)"
	bump2version minor

release-major: ## Cria release major (X.0.0)
	@echo "$(YELLOW)Criando release major...$(NC)"
	bump2version major

# Status
status: ## Mostra status do projeto
	@echo "$(BLUE)Status do Projeto $(PROJECT_NAME)$(NC)"
	@echo "$(GREEN)Python:$(NC) $(shell $(PYTHON) --version)"
	@echo "$(GREEN)Pip:$(NC) $(shell $(PIP) --version)"
	@echo "$(GREEN)Diretório atual:$(NC) $(shell pwd)"
	@echo "$(GREEN)Branch Git:$(NC) $(shell git branch --show-current 2>/dev/null || echo 'N/A')"
	@echo "$(GREEN)Último commit:$(NC) $(shell git log -1 --pretty=format:'%h - %s (%cr)' 2>/dev/null || echo 'N/A')"

# Default target
.DEFAULT_GOAL := help

