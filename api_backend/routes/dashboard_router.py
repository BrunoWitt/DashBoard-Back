from fastapi import FastAPI, APIRouter, Depends

from services.auth import getUsuarioLogado

router = APIRouter(prefix="")

@router.post("/dashboard")
def dashboard_router(user = Depends(getUsuarioLogado)):
    pass