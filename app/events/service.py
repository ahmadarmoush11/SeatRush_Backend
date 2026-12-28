import secrets

from app.core.unit_of_work import UnitOfWork
from app.events.exceptions import EventNotFound
from app.events.models import Event, EventCategory
from app.events.repository import EventRepository
from app.events.schemas import EventCreate, EventUpdate
from app.users.models import User

class EventService:
    def __init__(self, uow: UnitOfWork, event_repository: EventRepository):
        self.uow = uow
        self.event_repository=event_repository

    async def create(self, data: EventCreate, organizer: User)->Event:
        event = Event(
        **data.model_dump(),
        organizer=organizer,
        event_code=self._generate_event_code(),
        )
        async with self.uow:
            await self.event_repository.add(event)
        return event

    async def get_by_id(self, event_id: int) -> Event:
        event = await self.event_repository.get_by_id(event_id)
        if event is None:
            raise EventNotFound
        return event

    async def get_all(
        self, category: EventCategory | None, limit: int, offset: int
    ) -> list[Event]:
        return await self.event_repository.get_all(category, limit, offset)

    async def update(self, event_id: int, data: EventUpdate, organizer: User) -> Event:
        async with self.uow:
            event = await self._get_event_by_id_for_organizer(event_id, organizer)

            changes = data.model_dump(exclude_unset=True)
            for field, value in changes.items():
                setattr(event, field, value)

            await self.event_repository.update(event)
        return event

    @staticmethod
    def _generate_event_code() -> str:
        CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
        return "EVT-" + "".join(secrets.choice(CODE_ALPHABET) for _ in range(8))

    async def _get_event_by_id_for_organizer(self, event_id: int, organizer: User) -> Event:
        event = await self.event_repository.get_by_id(event_id)
        if event is None or event.organizer_id != organizer.id:
            raise EventNotFound
        return event
