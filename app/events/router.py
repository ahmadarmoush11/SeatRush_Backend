from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.auth.dependencies import get_current_user
from app.events.dependencies import CurrentOrganizer, EventId, EventServiceDep
from app.events.models import EventCategory
from app.events.schemas import EventCreate, EventRead, EventUpdate

router = APIRouter(
    prefix="/events",
    tags=["Events"],
    dependencies=[Depends(get_current_user)],
)


@router.post("", response_model=EventRead, status_code=status.HTTP_201_CREATED)
async def create_event(
    data: EventCreate, organizer: CurrentOrganizer, service: EventServiceDep
):
    return await service.create(data, organizer)


@router.get("", response_model=list[EventRead])
async def list_events(
    service: EventServiceDep,
    category: EventCategory | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0, le=1_000_000)] = 0,
):
    return await service.get_all(category, limit, offset)


@router.get("/{event_id}", response_model=EventRead)
async def get_event(event_id: EventId, service: EventServiceDep):
    return await service.get_by_id(event_id)


@router.put("/{event_id}", response_model=EventRead)
async def update_event(
    event_id: EventId,
    data: EventUpdate,
    organizer: CurrentOrganizer,
    service: EventServiceDep,
):
    return await service.update(event_id, data, organizer)
