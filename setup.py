"""
Setup script para instalação do projeto.

Este arquivo permite instalar o projeto como um pacote Python usando pip.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Ler README para descrição longa
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

# Ler requirements
def read_requirements(filename):
    """Lê arquivo de requirements e retorna lista de dependências."""
    with open(filename, 'r', encoding='utf-8') as f:
        return [
            line.strip() 
            for line in f 
            if line.strip() and not line.startswith('#') and not line.startswith('-r')
        ]

# Configuração do pacote
setup(
    name="my-project",
    version="0.1.0",
    author="Seu Nome",
    author_email="seu.email@exemplo.com",
    description="Um template de arquitetura Python perfeito",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/seuusuario/my-project",
    project_urls={
        "Bug Tracker": "https://github.com/seuusuario/my-project/issues",
        "Documentation": "https://my-project.readthedocs.io/",
        "Source Code": "https://github.com/seuusuario/my-project",
    },
    
    # Configuração de pacotes
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    # Dependências
    install_requires=read_requirements("requirements.txt"),
    extras_require={
        "dev": read_requirements("requirements-dev.txt")[1:],  # Pular -r requirements.txt
        "test": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "pytest-mock>=3.10.0",
        ],
        "docs": [
            "sphinx>=6.0.0",
            "sphinx-rtd-theme>=1.2.0",
        ],
    },
    
    # Metadados
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    
    # Requisitos de Python
    python_requires=">=3.8",
    
    # Scripts de linha de comando
    entry_points={
        "console_scripts": [
            "my-project=my_project.core:main",
        ],
    },
    
    # Arquivos de dados
    include_package_data=True,
    package_data={
        "my_project": [
            "config/*.json",
            "data/*.json",
        ],
    },
    
    # Configurações adicionais
    zip_safe=False,
    keywords="python template architecture project structure",
)

