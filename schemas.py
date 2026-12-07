from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool] # bool or None
    admin: Optional[bool]

    # Conectar este schema à base de dados
    class Config:
        from_attributes = True

class OrderSchema(BaseModel):
    user_id: int

    class Config:
        from_attributes = True