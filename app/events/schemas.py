from datetime import date, time
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, FutureDate, model_validator
from app.events.models import EventCategory, RegistrationStatus

class EventCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    category: EventCategory
    description: str = Field(min_length=1, max_length=5000)
    capacity: int= Field(gt=0,le=100000)
    location: str= Field(min_length=1, max_length=200)
    event_date: FutureDate
    start_time: time
    end_time: time
    
    registration_status: RegistrationStatus= RegistrationStatus.OPEN

    @model_validator(mode="after")
    def check_times(self) -> Self:
        if self.start_time.tzinfo or self.end_time.tzinfo:
            raise ValueError("Times must not include a time zone")
        if self.start_time >= self.end_time:
            raise ValueError("start_time must be before end_time")
        return self

class EventUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200)
    category: EventCategory
    description: str = Field(min_length=1, max_length=5000)
    capacity: int= Field(gt=0,le=100000)
    location: str= Field(min_length=1, max_length=200)
    event_date: FutureDate
    start_time: time
    end_time: time
    
    registration_status: RegistrationStatus= RegistrationStatus.OPEN

    @model_validator(mode="after")
    def check_times(self) -> Self:
        if self.start_time.tzinfo or self.end_time.tzinfo:
            raise ValueError("Times must not include a time zone")
        if self.start_time >= self.end_time:
            raise ValueError("start_time must be before end_time")
        return self


class OrganizerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str


class EventRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    event_code: str
    title: str
    category: EventCategory
    description: str
    capacity: int
    location: str
    event_date: date
    start_time: time
    end_time: time
    registration_status: RegistrationStatus
    organizer: OrganizerRead
