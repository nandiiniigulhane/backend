from fastapi import APIRouter, HTTPException, Depends

from models.user import User

from core.dependencies import get_current_user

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
async def create_task_route(
    task: TaskCreate, current_user: User = Depends(get_current_user)
) -> TaskResponse:
    result = await create_task(
        title=task.title, description=task.description, user_id=str(current_user.id)
    )

    return to_task_response(result)


@router.get("/tasks")
async def get_tasks_route(
    current_user: User = Depends(get_current_user),
) -> list[TaskResponse]:
    result = await get_tasks(user_id=str(current_user.id))
    return [to_task_response(task) for task in result]


@router.get("/tasks/{task_id}")
async def get_task_router(
    task_id: str, current_user: User = Depends(get_current_user)
) -> TaskResponse:
    result = await get_task_by_id(task_id=task_id, user_id=str(current_user.id))

    if not result:
        raise HTTPException(status_code=404, detail="Task not found")

    return to_task_response(result)


@router.put("/tasks/{task_id}")
async def update_task_route(
    task_id: str, task: TaskCreate, current_user: User = Depends(get_current_user)
) -> TaskResponse:
    updated = await update_task(
        task_id, task.model_dump(), user_id=str(current_user.id)
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")

    return to_task_response(updated)


@router.patch("/tasks/{task_id}")
async def patch_task_route(
    task_id: str, task: TaskUpdate, current_user: User = Depends(get_current_user)
) -> TaskResponse:
    patched = await patch_task(
        task_id, task.model_dump(exclude_unset=True), user_id=str(current_user.id)
    )

    if not patched:
        raise HTTPException(status_code=404, detail="Task not found")

    return to_task_response(patched)


@router.delete("/tasks/{task_id}")
async def delete_task_route(
    task_id: str, current_user: User = Depends(get_current_user)
):
    deleted = await delete_task(task_id=task_id, user_id=str(current_user.id))

    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task deleted successfully"}
