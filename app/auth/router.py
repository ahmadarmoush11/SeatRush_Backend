from fastapi import APIRouter

from app.auth.dependencies import AuthServiceDep
from app.auth.schemas import Token, UserLogin

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
async def sign_in(data: UserLogin, service: AuthServiceDep):
    return await service.sign_in(data)
