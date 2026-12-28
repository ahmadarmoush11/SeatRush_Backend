from datetime import date, time
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import (
    CheckConstraint,
    Enum,
    ForeignKey,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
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


class SeatType(StrEnum):
    VIP = "vip"
    PREMIUM = "premium"
    STANDARD = "standard"


class SeatStatus(StrEnum):
    AVAILABLE = "available"
    SOLD = "sold"
    BLOCKED = "blocked"


class Currency(StrEnum):
    USD = "USD"
    LBP = "LBP"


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


class EventSeat(Base):
    __tablename__ = "event_seats"
    __table_args__ = (
        UniqueConstraint("event_id", "seat_code", name="event_seats_event_id_seat_code_key"),
        CheckConstraint("price >= 0", name="event_seats_price_not_negative"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"))
    seat_code: Mapped[str] = mapped_column(String(10))
    seat_type: Mapped[SeatType] = mapped_column(
        Enum(
            SeatType,
            native_enum=False,
            length=20,
            values_callable=lambda types: [t.value for t in types],
        )
    )
    status: Mapped[SeatStatus] = mapped_column(
        Enum(
            SeatStatus,
            native_enum=False,
            length=20,
            values_callable=lambda statuses: [s.value for s in statuses],
        ),
        default=SeatStatus.AVAILABLE,
    )
    price: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    currency: Mapped[Currency] = mapped_column(
        Enum(
            Currency,
            native_enum=False,
            length=3,
            values_callable=lambda currencies: [c.value for c in currencies],
        )
    )
