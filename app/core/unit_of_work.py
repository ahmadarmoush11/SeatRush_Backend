from types import TracebackType
from typing import Self

from sqlalchemy.ext.asyncio import AsyncSession


class UnitOfWork:

    def __init__(self, db: AsyncSession):
        self._db = db

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        error_type: type[BaseException] | None,
        error: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        if error_type is not None:
            await self._db.rollback()
            return
        try:
            await self._db.commit()
        except Exception:
            await self._db.rollback()
            raise
