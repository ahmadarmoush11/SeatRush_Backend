import asyncio
from datetime import date

from sqlalchemy import make_url

from app.core.config import settings
from app.core.database import SessionLocal, engine
from app.core.security import hash_password
from app.core.unit_of_work import UnitOfWork
from app.users.models import User, UserRole
from app.users.repository import UserRepository

LOCAL_HOSTS = {"localhost", "127.0.0.1", "db"}
PASSWORD = "password123"

USERS = [
    ("Admin", "admin@example.com", UserRole.ADMIN),
    ("Organizer", "organizer@example.com", UserRole.ORGANIZER),
    ("Client", "client@example.com", UserRole.CLIENT),
]


async def seed_users() -> None:
    async with SessionLocal() as db:
        users = UserRepository(db)
        async with UnitOfWork(db):
            for first_name, email, role in USERS:
                if await users.get_by_email(email):
                    print(f"Already exists: {email}")
                    continue
                await users.add(
                    User(
                        first_name=first_name,
                        last_name="Test",
                        email=email,
                        password_hash=hash_password(PASSWORD),
                        date_of_birth=date(2000, 1, 1),
                        role=role,
                    )
                )
                print(f"Created: {email} ({role})")
    await engine.dispose()


if __name__ == "__main__":
    if make_url(settings.database_url).host not in LOCAL_HOSTS:
        raise SystemExit("Refusing to add test users: this is not a local database")
    asyncio.run(seed_users())
