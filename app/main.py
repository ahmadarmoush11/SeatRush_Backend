from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.router import router as auth_router
from app.core.database import get_db
from app.core.exceptions import register_exception_handlers
from app.events.router import router as events_router
from app.users.router import router as users_router

app = FastAPI(title="SeatRush API")
register_exception_handlers(app)

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(events_router)
app.include_router(api_router)
