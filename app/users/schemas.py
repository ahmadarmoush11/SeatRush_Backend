from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, PastDate

from app.users.models import UserRole


class UserCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone_number: str | None = Field(default=None, max_length=20)
    password: str = Field(min_length=8, max_length=128)
    date_of_birth: PastDate
    role: Literal[UserRole.CLIENT, UserRole.ORGANIZER] = UserRole.CLIENT


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str | None
    date_of_birth: date
    role: UserRole