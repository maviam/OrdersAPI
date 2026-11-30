# FastAPI é uma framework
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart
# uvicorn - gestor de servidor 
# agsi - gere requisições assíncronas
# python-jose -> gestão dos tokens
# python-dotenv - criar variáveis do ambiente
# python-multipart - dependência do python-jose

# Testar a aplicação
uvicorn main:app --reload

# Criar as nossas rotas
http://127.0.0.1:8000/orders/

# Extensões
- python
- material icon theme
- sqlite viewer

# Instalação do módulo de migração das classes para a base de dados
pip install alembic
alembic init alembic (Criar uma pasta denominada alembic)

# Configurar o env.py da pasta alembic
import sys
import os 

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

Linha 26: alterar para 
from models import Base
target_metadata = Base.metadata

# Criar o ficheiro de migração
alembic revision --autogenerate -m "Criacao das tabelas base"
# Executar o ficheiro de migração
alembic upgrade head

# O que é uma dependência no SQL Alchemy?
# É uma função que devolve um valor que vai ser utilizado como 
# parâmetro em outras funções.