from pydantic import BaseModel


class TaskResponse(BaseModel):
    id: str
    title: str
    description: str | None = None
    completed: bool
