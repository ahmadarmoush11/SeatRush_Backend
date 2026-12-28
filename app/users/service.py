from app.core.security import hash_password
from app.core.unit_of_work import UnitOfWork
from app.users.models import User
from app.users.repository import UserRepository
from app.users.schemas import UserCreate


class UserService:

    def __init__(self, uow: UnitOfWork, users: UserRepository):
        self.uow = uow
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
        async with self.uow:
            await self.users.add(user)
        return user
