from typing import Annotated

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.router import router as auth_router
from app.core.database import get_db
from app.core.exceptions import register_exception_handlers
from app.users.router import router as users_router

app = FastAPI(title="SeatRush API")
register_exception_handlers(app)
app.include_router(auth_router)
app.include_router(users_router)


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}
