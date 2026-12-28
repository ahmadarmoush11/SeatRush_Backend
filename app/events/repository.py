from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.events.models import Event, EventCategory


class EventRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def add(self, event: Event) -> None:
        self.db.add(event)
        await self.db.flush()

    async def get_by_id(self, event_id: int) -> Event | None:
        return await self.db.scalar(
            select(Event)
            .options(joinedload(Event.organizer))
            .where(Event.id == event_id)
        )

    async def get_all(
        self, category: EventCategory | None, limit: int, offset: int
    ) -> list[Event]:
        query = (
            select(Event)
            .options(joinedload(Event.organizer))
            .order_by(Event.event_date, Event.start_time, Event.id)
            .limit(limit)
            .offset(offset)
        )
        if category is not None:
            query = query.where(Event.category == category)
        return list(await self.db.scalars(query))

    async def delete(self, event: Event) -> None:
        await self.db.delete(event)
        await self.db.flush()

    async def update(self, event: Event) -> None:
        await self.db.flush()
