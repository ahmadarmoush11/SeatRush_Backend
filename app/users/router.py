from fastapi import APIRouter, status

from app.auth.dependencies import CurrentUser
from app.users.dependencies import UserServiceDep
from app.users.schemas import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def sign_up(data: UserCreate, service: UserServiceDep):
    return await service.sign_up(data)


@router.get("/me", response_model=UserRead)
async def get_my_profile(user: CurrentUser):
    return user
