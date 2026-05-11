from fastapi import FastAPI
from contextlib import asynccontextmanager

from core.database import init_db

from api.v1.tasks import router as task_router
from api.v1.auth import router as auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(task_router, prefix="/api/v1", tags=["Tasks"])
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
