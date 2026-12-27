from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.auth.exceptions import InvalidToken
from app.auth.service import AuthService
from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.security import read_access_token
from app.users.dependencies import UserRepositoryDep
from app.users.models import User, UserRole

bearer_scheme = HTTPBearer(auto_error=False)


def get_auth_service(users: UserRepositoryDep) -> AuthService:
    return AuthService(users)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
    users: UserRepositoryDep,
) -> User:
    if credentials is None:
        raise UnauthorizedException
    user_id = read_access_token(credentials.credentials)
    user = await users.get_by_id(user_id) if user_id is not None else None
    if user is None:
        raise InvalidToken
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_role(*allowed_roles: UserRole):
    async def check_role(user: CurrentUser) -> User:
        if user.role not in allowed_roles:
            raise ForbiddenException
        return user

    return check_role
