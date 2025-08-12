# My Project - Template de Arquitetura Python Perfeito

[![CI/CD Pipeline](https://github.com/seuusuario/my-project/workflows/CI/CD%20Pipeline/badge.svg)](https://github.com/seuusuario/my-project/actions)
[![codecov](https://codecov.io/gh/seuusuario/my-project/branch/main/graph/badge.svg)](https://codecov.io/gh/seuusuario/my-project)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Um template completo e bem estruturado para projetos Python que segue as melhores práticas de desenvolvimento, organização de código, testes, documentação e deployment.

## ✨ Características

- **Estrutura de projeto moderna** com layout src/
- **Configuração completa de qualidade de código** (Black, isort, flake8, mypy, pylint)
- **Testes abrangentes** com pytest e cobertura de código
- **CI/CD automatizado** com GitHub Actions
- **Containerização** com Docker e Docker Compose
- **Documentação completa** com Sphinx
- **Hooks de pre-commit** para garantir qualidade
- **Scripts de automação** com Makefile
- **Configuração de ambiente** com variáveis de ambiente
- **Suporte a múltiplas versões Python** (3.8+)

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.8 ou superior
- Git
- Docker (opcional)

### Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seuusuario/my-project.git
   cd my-project
   ```

2. **Configure o ambiente de desenvolvimento:**
   ```bash
   ./scripts/setup_dev.sh
   ```

3. **Ative o ambiente virtual:**
   ```bash
   source venv/bin/activate
   ```

4. **Execute os testes:**
   ```bash
   make test
   ```

### Uso Básico

```python
from my_project import MyProjectCore

# Inicializar a aplicação
app = MyProjectCore()

# Processar dados
result = app.process_data("seus dados aqui")
print(result)
```

### Linha de Comando

```bash
# Executar aplicação
my-project

# Ou usando Python
python -m my_project.core
```

## 📁 Estrutura do Projeto

```
my-project/
├── src/                    # Código fonte
│   └── my_project/
│       ├── __init__.py
│       ├── core.py         # Módulo principal
│       ├── config/         # Configurações
│       └── utils/          # Utilitários
├── tests/                  # Testes
├── docs/                   # Documentação
├── scripts/                # Scripts de automação
├── config/                 # Arquivos de configuração
├── data/                   # Dados (gitignored)
├── logs/                   # Logs (gitignored)
├── .github/                # GitHub Actions
├── requirements.txt        # Dependências de produção
├── requirements-dev.txt    # Dependências de desenvolvimento
├── pyproject.toml         # Configuração moderna do projeto
├── setup.py               # Setup tradicional
├── Dockerfile             # Containerização
├── docker-compose.yml     # Orquestração de containers
├── Makefile              # Automação de tarefas
└── README.md             # Este arquivo
```

## 🛠️ Desenvolvimento

### Comandos Úteis

```bash
# Ver todos os comandos disponíveis
make help

# Executar testes
make test

# Executar testes com cobertura
make test-cov

# Verificar qualidade do código
make quality

# Formatar código
make format

# Executar aplicação
make run

# Limpar arquivos temporários
make clean
```

### Configuração de Qualidade de Código

O projeto inclui configuração completa para:

- **Black**: Formatação automática de código
- **isort**: Organização de imports
- **flake8**: Linting e verificação de estilo
- **mypy**: Verificação de tipos estáticos
- **pylint**: Análise estática avançada
- **bandit**: Verificação de segurança
- **safety**: Verificação de vulnerabilidades em dependências

### Pre-commit Hooks

```bash
# Instalar hooks (já incluído no setup_dev.sh)
pre-commit install

# Executar em todos os arquivos
pre-commit run --all-files
```

## 🧪 Testes

### Executar Testes

```bash
# Todos os testes
pytest

# Com cobertura
pytest --cov=src/my_project

# Apenas testes unitários
pytest -m unit

# Apenas testes de integração
pytest -m integration
```

### Estrutura de Testes

- `tests/test_core.py` - Testes do módulo principal
- `tests/test_utils.py` - Testes dos utilitários
- `tests/conftest.py` - Configurações globais dos testes

## 🐳 Docker

### Build e Execução

```bash
# Construir imagem
docker build -t my-project .

# Executar container
docker run -it --rm my-project

# Usar docker-compose
docker-compose up -d
```

### Serviços Incluídos

- **app**: Aplicação principal
- **db**: PostgreSQL (opcional)
- **redis**: Cache Redis (opcional)
- **jupyter**: Jupyter Notebook para desenvolvimento (opcional)

## 📚 Documentação

A documentação completa está disponível em `docs/` e pode ser gerada com:

```bash
make docs
```

### Seções da Documentação

- **API Reference**: Documentação automática das classes e funções
- **User Guide**: Guia do usuário com exemplos
- **Developer Guide**: Guia para desenvolvedores
- **Configuration**: Documentação de configuração

## ⚙️ Configuração

### Variáveis de Ambiente

Copie `.env.example` para `.env` e ajuste as configurações:

```bash
cp .env.example .env
```

### Principais Configurações

- `MY_PROJECT_DEBUG`: Modo debug (true/false)
- `MY_PROJECT_ENVIRONMENT`: Ambiente (development/production)
- `MY_PROJECT_LOG_LEVEL`: Nível de log (DEBUG/INFO/WARNING/ERROR)
- `MY_PROJECT_DATABASE_URL`: URL do banco de dados

## 🚀 Deployment

### PyPI

```bash
# Build do pacote
make build

# Upload para PyPI (configure PYPI_API_TOKEN)
twine upload dist/*
```

### Docker

```bash
# Build e push para registry
docker build -t your-registry/my-project:latest .
docker push your-registry/my-project:latest
```

## 🤝 Contribuindo

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para detalhes sobre como contribuir para o projeto.

### Processo de Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Changelog

Veja [CHANGELOG.md](CHANGELOG.md) para detalhes sobre mudanças em cada versão.

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👥 Autores

- **Seu Nome** - *Trabalho inicial* - [SeuUsuario](https://github.com/seuusuario)

## 🙏 Agradecimentos

- Comunidade Python pelas excelentes ferramentas e bibliotecas
- Contribuidores que ajudaram a melhorar este template
- Projetos open source que serviram de inspiração

## 📞 Suporte

- **Issues**: [GitHub Issues](https://github.com/seuusuario/my-project/issues)
- **Discussões**: [GitHub Discussions](https://github.com/seuusuario/my-project/discussions)
- **Email**: seu.email@exemplo.com

---

**Feito com ❤️ para a comunidade Python**

