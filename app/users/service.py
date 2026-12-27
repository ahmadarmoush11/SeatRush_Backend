from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.users.exceptions import EmailAlreadyExists, PhoneNumberAlreadyExists
from app.users.models import User
from app.users.repository import UserRepository
from app.users.schemas import UserCreate


class UserService:

    def __init__(self, db: AsyncSession, users: UserRepository):
        self.db = db
        self.users = users

    async def sign_up(self, data: UserCreate) -> User:
        user = User(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email.lower(),
            phone_number=data.phone_number,
            password_hash=hash_password(data.password),
            date_of_birth=data.date_of_birth,
            role=data.role,
        )
        try:
            await self.users.add(user)
            await self.db.commit()
        except IntegrityError as error:
            await self.db.rollback()
            if "users_email_key" in str(error.orig):
                raise EmailAlreadyExists from error
            if "users_phone_number_key" in str(error.orig):
                raise PhoneNumberAlreadyExists from error
            raise
        return user
