from typing import Annotated

from fastapi import Depends

from app.core.dependencies import DbSession, UnitOfWorkDep
from app.users.repository import UserRepository
from app.users.service import UserService


def get_user_repository(db: DbSession) -> UserRepository:
    return UserRepository(db)


UserRepositoryDep = Annotated[UserRepository, Depends(get_user_repository)]


def get_user_service(uow: UnitOfWorkDep, users: UserRepositoryDep) -> UserService:
    return UserService(uow, users)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
