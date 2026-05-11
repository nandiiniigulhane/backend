from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient

from core.config import settings

client = AsyncIOMotorClient(settings.mongodb_url)
db = client[settings.database_name]


async def init_db():
    from models.task import Task
    from models.user import User

    await init_beanie(
        database=db,
        document_models=[Task, User],
    )
