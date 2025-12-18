from fastapi import Request, HTTPException
from jose import JWTError, jwt

SECRET_KEY = "123"
ALGORITHM = "HS256"

def getUsuarioLogado(request: Request):
    token = request.cookie.get("access_token")
    
    if not token:
        raise HTTPException(
            status_code=401,
            detail="Não autenticado"
        )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        user_id: str = payload.get("sub")
        role: str = payload.get("role")
        
        if user_id is None or role is None:
            raise HTTPException(
                status_code=401,
                detail="Token invalido"
            )
        
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token inválido ou expirado"
        )
    
    return {
        "id": int(user_id),
        "role": role
    }