from fastapi import APIRouter, HTTPException, Response
from jose import jwt
from pydantic import BaseModel

from api_backend.services.login_service import validarLogin
from api_backend.services.login_service import tokenLogin

router = APIRouter(prefix="")

class LoginSchema(BaseModel):
    email: str
    password: str
    remember: bool

@router.post("/login")
def login_router(data: LoginSchema, response: Response):
    """Router responsável pela validação de login

    Args:
        email (str): email inserido pelo usuário
        password (str): password em string inserido pelo usuário
    """
    role, id = validarLogin(data.email, data.password)
    
    if role is None:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    
    token = tokenLogin(id, role)
    
    max_age = 60 * 60 * 24 * 30 if data.remember else None
    
    response.set_cookie(
        key = "access_token",
        value=token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=max_age
    )
    
    return {
        "access_token": token,
        "role": role,
        "id": id,
        "remember": data.remember
    }