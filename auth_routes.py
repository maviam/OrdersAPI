from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "You have accessed the auth routes" }, 200

@auth_router.post("/register")
async def register(name: str, email: str, password: str):
    # Abrir uma nova sessão
    Session = sessionmaker()
    session = Session()

    # Saber se o utilizador já está registado
    user  = session.query(User).filter(User.email==email).first()

    if user:
        return { "message": "An user with this email already exists"}
    else:
        new_user = User(name,email,password)
        session.add(new_user)
        session.commit()
        return { "message": "User registered with success"}

# Erros de segurança no código
# - Parâmetro da função um User e não "dados soltos"
# - Falta o HTTP Code Status
# - Password não está criptografada
# - Não há fecho da sessão
# - Não há garantia que o commit seja completamente executado

