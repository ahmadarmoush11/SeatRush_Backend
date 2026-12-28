from datetime import date, time
from enum import StrEnum

from sqlalchemy import CheckConstraint, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.users.models import User


class EventCategory(StrEnum):
    CONCERT = "concert"
    THEATRE = "theatre"
    SPORTS = "sports"
    COMEDY = "comedy"
    CONFERENCE = "conference"


class RegistrationStatus(StrEnum):
    OPEN = "open"
    CLOSED = "closed"


class Event(Base):
    __tablename__ = "events"
    __table_args__ = (CheckConstraint("capacity > 0", name="events_capacity_positive"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    event_code: Mapped[str] = mapped_column(String(20), unique=True)
    organizer_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str] = mapped_column(String(200))
    category: Mapped[EventCategory] = mapped_column(
        Enum(
            EventCategory,
            native_enum=False,
            length=20,
            values_callable=lambda categories: [c.value for c in categories],
        )
    )
    description: Mapped[str] = mapped_column(Text)
    capacity: Mapped[int]
    location: Mapped[str] = mapped_column(String(200))
    event_date: Mapped[date]
    start_time: Mapped[time]
    end_time: Mapped[time]
    registration_status: Mapped[RegistrationStatus] = mapped_column(
        Enum(
            RegistrationStatus,
            native_enum=False,
            length=20,
            values_callable=lambda statuses: [s.value for s in statuses],
        ),
        default=RegistrationStatus.OPEN,
    )

    organizer: Mapped[User] = relationship()
