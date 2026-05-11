from fastapi import APIRouter, HTTPException

from schemas.task import TaskCreate, TaskUpdate
from schemas.respone import TaskResponse

from utils.mapper import to_task_response

from services.task_service import (
    create_task,
    get_tasks,
    get_task_by_id,
    update_task,
    patch_task,
    delete_task,
)

router = APIRouter()


@router.post("/tasks")
async def create_task_route(task: TaskCreate):
    result = await create_task(title=task.title, description=task.description)

    return to_task_response(result)


@router.get("/tasks")
async def get_tasks_route():
    result = await get_tasks()
    return [to_task_response(task) for task in result]


@router.get("/tasks/{task_id}")
async def get_task_router(task_id: str):
    result = await get_task_by_id(task_id=task_id)

    if not result:
        raise HTTPException(status_code=404, detail="Task not found")

    return to_task_response(result)


@router.put("/tasks/{task_id}")
async def update_task_route(task_id: str, task: TaskCreate):
    updated = await update_task(task_id, task.model_dump())

    if not updated:
        return HTTPException(status_code=404, detail="Task not found")

    return to_task_response(updated)


@router.patch("/tasks/{task_id}")
async def patch_task_route(task_id: str, task: TaskUpdate):
    patched = await patch_task(task_id, task.model_dump(exclude_unset=True))

    if not patched:
        return HTTPException(status_code=404, detail="Task not found")

    return to_task_response(patched)


@router.delete("/tasks/{task_id}")
async def delete_task_route(task_id: str):
    deleted = await delete_task(task_id=task_id)

    if not deleted:
        return HTTPException(status_code=404, detail="Task not found")

    return deleted
