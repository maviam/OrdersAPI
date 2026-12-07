from fastapi import APIRouter, Depends, HTTPException
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from main import CRYPT_CONTEXT
from schemas import UserSchema

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "You have accessed the auth routes" }, 200

@auth_router.post("/register")
async def register(u: UserSchema, session = Depends(get_session)):
    # Saber se o utilizador já está registado
    user  = session.query(User).filter(User.email==u.email).first()

    if user:
        raise HTTPException(status_code=400, detail="An user with this email already exists")
    else:
        password_crypt = CRYPT_CONTEXT.hash(u.password) # Encriptar a password
        new_user = User(u.name,u.email,password_crypt,u.active if u.active is not None else True,u.admin if u.admin is not None else False)
        session.add(new_user)
        session.commit()
        return { "message": "User registered with success"}, 200





