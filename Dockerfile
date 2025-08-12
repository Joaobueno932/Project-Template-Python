# Dockerfile para o projeto Python
# Usar imagem oficial do Python como base
FROM python:3.11-slim

# Definir variáveis de ambiente
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    MY_PROJECT_ENVIRONMENT=production

# Definir diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copiar arquivos de requirements primeiro (para cache de layers)
COPY requirements.txt .
COPY requirements-dev.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiar código fonte
COPY src/ src/
COPY config/ config/
COPY scripts/ scripts/

# Copiar arquivos de configuração
COPY pyproject.toml .
COPY setup.py .

# Instalar o projeto em modo desenvolvimento
RUN pip install -e .

# Criar usuário não-root para segurança
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app
USER app

# Criar diretórios necessários
RUN mkdir -p /app/data /app/logs /app/output

# Expor porta (ajustar conforme necessário)
EXPOSE 8000

# Comando padrão
CMD ["python", "-m", "my_project.core"]

# Labels para metadados
LABEL maintainer="seu.email@exemplo.com" \
      version="0.1.0" \
      description="Template de arquitetura Python perfeito"

