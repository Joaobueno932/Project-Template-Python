#!/bin/bash
# Script para configurar ambiente de desenvolvimento

set -e  # Sair em caso de erro

echo "🚀 Configurando ambiente de desenvolvimento..."

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

# Verificar versão do Python
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "🐍 Python $PYTHON_VERSION detectado"

# Criar ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Atualizar pip
echo "⬆️  Atualizando pip..."
pip install --upgrade pip

# Instalar dependências de desenvolvimento
echo "📚 Instalando dependências de desenvolvimento..."
pip install -r requirements-dev.txt

# Instalar projeto em modo desenvolvimento
echo "🔗 Instalando projeto em modo desenvolvimento..."
pip install -e .

# Configurar pre-commit
echo "🎣 Configurando pre-commit hooks..."
pre-commit install

# Criar diretórios necessários
echo "📁 Criando diretórios necessários..."
mkdir -p data logs output config

# Copiar arquivo de configuração de exemplo
if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    echo "⚙️  Copiando arquivo de configuração de exemplo..."
    cp .env.example .env
    echo "📝 Edite o arquivo .env com suas configurações"
fi

# Executar testes para verificar se tudo está funcionando
echo "🧪 Executando testes para verificar instalação..."
pytest tests/ -v

echo "✅ Ambiente de desenvolvimento configurado com sucesso!"
echo ""
echo "Para ativar o ambiente virtual no futuro, execute:"
echo "  source venv/bin/activate"
echo ""
echo "Comandos úteis:"
echo "  make help          - Ver todos os comandos disponíveis"
echo "  make test          - Executar testes"
echo "  make quality       - Verificar qualidade do código"
echo "  make run           - Executar aplicação"

