from app.core.exceptions import ConflictException, NotFoundException

class EventNotFound(NotFoundException):
    code = "event_not_found"
    message = "Event not found"
