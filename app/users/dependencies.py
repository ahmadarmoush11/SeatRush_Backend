from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.users.repository import UserRepository
from app.users.service import UserService

DbSession = Annotated[AsyncSession, Depends(get_db)]


def get_user_repository(db: DbSession) -> UserRepository:
    return UserRepository(db)


UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]


def get_user_service(db: DbSession, users: UserRepositoryDep) -> UserService:
    return UserService(db, users)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
