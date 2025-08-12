# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Não Lançado]

### Adicionado
- Funcionalidades em desenvolvimento

### Alterado
- Mudanças em funcionalidades existentes

### Descontinuado
- Funcionalidades que serão removidas em versões futuras

### Removido
- Funcionalidades removidas nesta versão

### Corrigido
- Correções de bugs

### Segurança
- Correções de vulnerabilidades

## [0.1.0] - 2024-01-15

### Adicionado
- Estrutura inicial do projeto com layout src/
- Módulo principal `MyProjectCore` com funcionalidade básica de processamento
- Sistema de configurações com suporte a variáveis de ambiente
- Módulo de utilitários com funções auxiliares
- Decoradores para retry, timing e cache
- Testes unitários abrangentes com pytest
- Configuração completa de qualidade de código:
  - Black para formatação
  - isort para organização de imports
  - flake8 para linting
  - mypy para verificação de tipos
  - pylint para análise estática
  - bandit para verificação de segurança
  - safety para verificação de vulnerabilidades
- Pre-commit hooks para garantir qualidade
- CI/CD com GitHub Actions
- Containerização com Docker e Docker Compose
- Scripts de automação com Makefile
- Documentação completa:
  - README.md detalhado
  - Guia de contribuição (CONTRIBUTING.md)
  - Este changelog
- Configuração para múltiplas versões Python (3.8+)
- Suporte a deployment no PyPI
- Configuração do tox para testes em múltiplos ambientes

### Configuração
- `requirements.txt` com dependências de produção
- `requirements-dev.txt` com dependências de desenvolvimento
- `pyproject.toml` com configuração moderna do projeto
- `setup.py` para compatibilidade com ferramentas antigas
- `.env.example` com exemplo de variáveis de ambiente
- `.gitignore` completo para projetos Python
- `.pre-commit-config.yaml` com hooks de qualidade
- `tox.ini` para testes em múltiplos ambientes
- `Dockerfile` para containerização
- `docker-compose.yml` para orquestração de serviços

### Scripts
- `scripts/setup_dev.sh` para configuração automática do ambiente
- `scripts/clean.sh` para limpeza de arquivos temporários

### Estrutura de Diretórios
```
├── src/my_project/          # Código fonte
├── tests/                   # Testes
├── docs/                    # Documentação
├── scripts/                 # Scripts de automação
├── config/                  # Arquivos de configuração
├── .github/workflows/       # GitHub Actions
└── [arquivos de configuração]
```

### Funcionalidades Principais
- Processamento de dados com validação
- Sistema de logging configurável
- Gerenciamento de configurações flexível
- Utilitários para manipulação de arquivos JSON
- Decoradores para funcionalidades comuns
- Estrutura de testes bem organizada

---

## Tipos de Mudanças

- `Adicionado` para novas funcionalidades
- `Alterado` para mudanças em funcionalidades existentes
- `Descontinuado` para funcionalidades que serão removidas
- `Removido` para funcionalidades removidas
- `Corrigido` para correções de bugs
- `Segurança` para correções de vulnerabilidades

## Links

- [Não Lançado]: https://github.com/seuusuario/my-project/compare/v0.1.0...HEAD
- [0.1.0]: https://github.com/seuusuario/my-project/releases/tag/v0.1.0

