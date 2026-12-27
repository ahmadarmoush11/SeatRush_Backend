from app.auth.exceptions import InvalidCredentials
from app.auth.schemas import Token, UserLogin
from app.core.security import create_access_token, hash_password, verify_password
from app.users.repository import UserRepository

DUMMY_HASH = hash_password("not-a-real-password")


class AuthService:

    def __init__(self, users: UserRepository):
        self.users = users

    async def sign_in(self, data: UserLogin) -> Token:
        user = await self.users.get_by_email(data.email)
        password_hash = user.password_hash if user else DUMMY_HASH
        password_is_correct = verify_password(data.password, password_hash)
        if user is None or not password_is_correct:
            raise InvalidCredentials
        return Token(access_token=create_access_token(user.id))
