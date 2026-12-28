from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.exceptions import EmailAlreadyExists, PhoneNumberAlreadyExists
from app.users.models import User


class UserRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def add(self, user: User) -> None:
        self.db.add(user)
        try:
            await self.db.flush()
        except IntegrityError as error:
            if "users_email_key" in str(error.orig):
                raise EmailAlreadyExists from error
            if "users_phone_number_key" in str(error.orig):
                raise PhoneNumberAlreadyExists from error
            raise

    async def get_by_id(self, user_id: int) -> User | None:
        return await self.db.get(User, user_id)

    async def get_by_email(self, email: str) -> User | None:
        return await self.db.scalar(select(User).where(User.email == email.lower()))
