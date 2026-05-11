from beanie import Document
from pydantic import Field


class Task(Document):
    title: str
    description: str | None
    completed: bool

    class Settings:
        name = "tasks"
