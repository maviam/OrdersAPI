from fastapi import FastAPI
from passlib.context import CryptContext
from dotenv import load_dotenv
import os

# Carregue as variáveis do ambiente do Python
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
# Indicar que é esta chave secreta que vai ser utilizada para encriptar a password
CRYPT_CONTEXT = CryptContext(schemes=["bcrypt"],deprecated="auto")

app = FastAPI()

from order_routes import order_router
from auth_routes import auth_router

# Rotas
app.include_router(auth_router)
app.include_router(order_router)