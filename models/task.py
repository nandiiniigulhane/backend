from beanie import Document
from pydantic import Field


class Task(Document):
    title: str
    description: str | None
    completed: bool
    user_id: str

    class Settings:
        name = "tasks"
