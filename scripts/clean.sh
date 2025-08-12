#!/bin/bash
# Script para limpeza de arquivos temporários e cache

set -e

echo "🧹 Limpando arquivos temporários e cache..."

# Remover arquivos Python compilados
echo "🐍 Removendo arquivos Python compilados..."
find . -type f -name "*.pyc" -delete
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true

# Remover arquivos de build
echo "📦 Removendo arquivos de build..."
rm -rf build/
rm -rf dist/
rm -rf *.egg-info/
rm -rf .eggs/

# Remover cache de testes
echo "🧪 Removendo cache de testes..."
rm -rf .pytest_cache/
rm -rf .coverage
rm -rf htmlcov/
rm -rf coverage.xml

# Remover cache de ferramentas
echo "🔧 Removendo cache de ferramentas..."
rm -rf .mypy_cache/
rm -rf .tox/
rm -rf .cache/

# Remover logs
echo "📝 Removendo logs..."
rm -rf logs/*.log 2>/dev/null || true

# Remover arquivos temporários
echo "🗑️  Removendo arquivos temporários..."
find . -type f -name "*.tmp" -delete 2>/dev/null || true
find . -type f -name "*.temp" -delete 2>/dev/null || true
find . -type f -name "*.bak" -delete 2>/dev/null || true
find . -type f -name "*~" -delete 2>/dev/null || true

# Remover diretórios vazios
echo "📁 Removendo diretórios vazios..."
find . -type d -empty -delete 2>/dev/null || true

echo "✅ Limpeza concluída!"

