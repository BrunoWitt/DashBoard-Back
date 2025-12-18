from fastapi import APIRouter, Depends
from jose import jwt
from pydantic import BaseModel

from services.auth import getUsuarioLogado

router = APIRouter(prefix="")

@router.get("/me")
def me(user = Depends(getUsuarioLogado)):
    return {
        "id": user["id"],
        "role": user["role"]
    }