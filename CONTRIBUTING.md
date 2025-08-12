# Guia de Contribuição

Obrigado por considerar contribuir para o My Project! Este documento fornece diretrizes e informações sobre como contribuir efetivamente para o projeto.

## 📋 Índice

- [Código de Conduta](#código-de-conduta)
- [Como Posso Contribuir?](#como-posso-contribuir)
- [Configuração do Ambiente de Desenvolvimento](#configuração-do-ambiente-de-desenvolvimento)
- [Processo de Contribuição](#processo-de-contribuição)
- [Padrões de Código](#padrões-de-código)
- [Testes](#testes)
- [Documentação](#documentação)
- [Commit Messages](#commit-messages)
- [Pull Requests](#pull-requests)

## 📜 Código de Conduta

Este projeto adere ao [Contributor Covenant Code of Conduct](https://www.contributor-covenant.org/). Ao participar, você deve seguir este código. Por favor, reporte comportamentos inaceitáveis para [seu.email@exemplo.com](mailto:seu.email@exemplo.com).

## 🤝 Como Posso Contribuir?

### Reportando Bugs

Antes de criar um issue para reportar um bug:

1. **Verifique se o bug já foi reportado** procurando nos [issues existentes](https://github.com/seuusuario/my-project/issues)
2. **Verifique se o bug foi corrigido** testando com a versão mais recente
3. **Isole o problema** criando um exemplo mínimo reproduzível

#### Como Submeter um Bug Report

Bugs são rastreados como [GitHub issues](https://github.com/seuusuario/my-project/issues). Crie um issue e forneça as seguintes informações:

- **Use um título claro e descritivo**
- **Descreva os passos exatos para reproduzir o problema**
- **Forneça exemplos específicos** incluindo snippets de código
- **Descreva o comportamento observado** e **explique qual comportamento você esperava**
- **Inclua informações do ambiente**:
  - Versão do Python
  - Sistema operacional
  - Versão do projeto

### Sugerindo Melhorias

#### Como Submeter uma Sugestão de Melhoria

Melhorias são rastreadas como [GitHub issues](https://github.com/seuusuario/my-project/issues). Crie um issue e forneça:

- **Use um título claro e descritivo**
- **Forneça uma descrição detalhada da melhoria sugerida**
- **Explique por que esta melhoria seria útil**
- **Liste alguns outros projetos onde esta melhoria existe**

### Contribuições de Código

#### Configuração Local

1. Fork o repositório
2. Clone seu fork localmente
3. Configure o ambiente de desenvolvimento:

```bash
git clone https://github.com/seuusuario/my-project.git
cd my-project
./scripts/setup_dev.sh
source venv/bin/activate
```

## 🛠️ Configuração do Ambiente de Desenvolvimento

### Pré-requisitos

- Python 3.8+
- Git
- Make (opcional, mas recomendado)

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seuusuario/my-project.git
cd my-project

# Execute o script de setup
./scripts/setup_dev.sh

# Ative o ambiente virtual
source venv/bin/activate

# Verifique se tudo está funcionando
make test
```

### Ferramentas de Desenvolvimento

O projeto usa as seguintes ferramentas:

- **pytest**: Framework de testes
- **black**: Formatador de código
- **isort**: Organizador de imports
- **flake8**: Linter
- **mypy**: Verificador de tipos
- **pre-commit**: Hooks de pre-commit

## 🔄 Processo de Contribuição

1. **Crie uma branch** para sua contribuição:
   ```bash
   git checkout -b feature/nome-da-feature
   ```

2. **Faça suas alterações** seguindo os padrões do projeto

3. **Execute os testes** para garantir que nada quebrou:
   ```bash
   make test
   ```

4. **Execute as verificações de qualidade**:
   ```bash
   make quality
   ```

5. **Commit suas alterações** seguindo o padrão de commit messages

6. **Push para sua branch**:
   ```bash
   git push origin feature/nome-da-feature
   ```

7. **Abra um Pull Request**

## 📏 Padrões de Código

### Estilo de Código

- Seguimos o [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Usamos **Black** para formatação automática
- Linha máxima de 88 caracteres
- Usamos **isort** para organizar imports

### Verificação de Qualidade

Antes de submeter código, execute:

```bash
# Formatação
make format

# Verificações de qualidade
make quality

# Ou execute tudo de uma vez
make pre-commit
```

### Type Hints

- Use type hints em todas as funções públicas
- Use type hints em funções complexas internas
- Importe tipos de `typing` quando necessário

```python
from typing import List, Dict, Optional

def process_data(data: List[str]) -> Dict[str, int]:
    """Processa lista de strings e retorna contagem."""
    return {"count": len(data)}
```

### Docstrings

Use docstrings no formato Google:

```python
def example_function(param1: str, param2: int) -> bool:
    """Exemplo de função com docstring.
    
    Args:
        param1: Descrição do primeiro parâmetro
        param2: Descrição do segundo parâmetro
        
    Returns:
        Descrição do valor de retorno
        
    Raises:
        ValueError: Quando param2 é negativo
    """
    if param2 < 0:
        raise ValueError("param2 deve ser positivo")
    return len(param1) > param2
```

## 🧪 Testes

### Escrevendo Testes

- Todos os novos recursos devem ter testes
- Testes devem ser colocados no diretório `tests/`
- Use nomes descritivos para funções de teste
- Organize testes em classes quando apropriado

```python
import pytest
from my_project.core import MyProjectCore

class TestMyProjectCore:
    """Testes para a classe MyProjectCore."""
    
    def test_process_data_valid_input(self):
        """Testa processamento com entrada válida."""
        core = MyProjectCore()
        result = core.process_data("test data")
        assert result["processed"] is True
    
    def test_process_data_invalid_input(self):
        """Testa processamento com entrada inválida."""
        core = MyProjectCore()
        with pytest.raises(ValueError):
            core.process_data("")
```

### Executando Testes

```bash
# Todos os testes
make test

# Com cobertura
make test-cov

# Testes específicos
pytest tests/test_core.py::TestMyProjectCore::test_process_data_valid_input
```

### Cobertura de Testes

- Mantenha cobertura de testes acima de 80%
- Novos recursos devem ter cobertura de 100%
- Use `make test-cov` para verificar cobertura

## 📚 Documentação

### Documentação de Código

- Todas as classes e funções públicas devem ter docstrings
- Use exemplos em docstrings quando apropriado
- Mantenha docstrings atualizadas com mudanças no código

### Documentação do Usuário

- Atualize o README.md se necessário
- Adicione exemplos de uso para novos recursos
- Documente mudanças breaking no CHANGELOG.md

## 💬 Commit Messages

Use o formato [Conventional Commits](https://www.conventionalcommits.org/):

```
<tipo>[escopo opcional]: <descrição>

[corpo opcional]

[rodapé opcional]
```

### Tipos de Commit

- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Mudanças na documentação
- `style`: Mudanças de formatação (não afetam o código)
- `refactor`: Refatoração de código
- `test`: Adição ou correção de testes
- `chore`: Mudanças em ferramentas, configurações, etc.

### Exemplos

```bash
feat: adicionar função de validação de dados
fix: corrigir erro de divisão por zero
docs: atualizar README com novos exemplos
test: adicionar testes para módulo utils
```

## 🔀 Pull Requests

### Antes de Submeter

- [ ] Código segue os padrões do projeto
- [ ] Testes passam (`make test`)
- [ ] Verificações de qualidade passam (`make quality`)
- [ ] Documentação foi atualizada se necessário
- [ ] CHANGELOG.md foi atualizado se necessário

### Template de Pull Request

```markdown
## Descrição

Breve descrição das mudanças.

## Tipo de Mudança

- [ ] Bug fix (mudança que corrige um problema)
- [ ] Nova funcionalidade (mudança que adiciona funcionalidade)
- [ ] Breaking change (mudança que quebra compatibilidade)
- [ ] Documentação (mudança apenas na documentação)

## Como Foi Testado?

Descreva os testes realizados.

## Checklist

- [ ] Meu código segue os padrões do projeto
- [ ] Realizei auto-revisão do código
- [ ] Comentei código em partes difíceis de entender
- [ ] Fiz mudanças correspondentes na documentação
- [ ] Minhas mudanças não geram novos warnings
- [ ] Adicionei testes que provam que minha correção/funcionalidade funciona
- [ ] Testes novos e existentes passam localmente
```

## ❓ Dúvidas?

Se você tem dúvidas sobre como contribuir:

1. Verifique a documentação existente
2. Procure em issues fechados
3. Abra um issue com a tag "question"
4. Entre em contato: [seu.email@exemplo.com](mailto:seu.email@exemplo.com)

## 🙏 Reconhecimento

Contribuidores são reconhecidos no README.md e releases. Obrigado por ajudar a tornar este projeto melhor!

---

**Obrigado por contribuir! 🎉**

