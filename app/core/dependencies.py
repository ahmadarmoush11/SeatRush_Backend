from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.unit_of_work import UnitOfWork

DbSession = Annotated[AsyncSession, Depends(get_db)]


def get_unit_of_work(db: DbSession) -> UnitOfWork:
    return UnitOfWork(db)


UnitOfWorkDep = Annotated[UnitOfWork, Depends(get_unit_of_work)]
