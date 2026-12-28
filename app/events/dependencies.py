from typing import Annotated

from fastapi import Depends, Path

from app.auth.dependencies import require_role
from app.core.dependencies import DbSession, UnitOfWorkDep
from app.events.repository import EventRepository
from app.events.service import EventService
from app.users.models import User, UserRole

EventId = Annotated[int, Path(ge=1, le=2_147_483_647)]

CurrentOrganizer = Annotated[User, Depends(require_role(UserRole.ORGANIZER))]


def get_event_repository(db: DbSession) -> EventRepository:
    return EventRepository(db)


EventRepositoryDep = Annotated[EventRepository, Depends(get_event_repository)]


def get_event_service(uow: UnitOfWorkDep, events: EventRepositoryDep) -> EventService:
    return EventService(uow, events)


EventServiceDep = Annotated[EventService, Depends(get_event_service)]
