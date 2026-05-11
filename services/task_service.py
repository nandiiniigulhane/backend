from models.task import Task
from bson import ObjectId
from beanie.exceptions import DocumentNotFound


async def create_task(title: str, description: str | None, user_id: str):
    task = Task(title=title, description=description, completed=False, user_id=user_id)
    await task.insert()
    return task


async def get_tasks(user_id: str):
    tasks = await Task.find(Task.user_id == user_id).to_list()
    return tasks


async def get_task_by_id(task_id: str, user_id: str):
    try:
        if not ObjectId.is_valid(task_id):
            return None

        task = await Task.find_one(
            Task.id == ObjectId(task_id), Task.user_id == user_id
        )
        return task

    except DocumentNotFound:
        return None


async def update_task(task_id: str, data: dict, user_id: str):
    try:
        if not ObjectId.is_valid(task_id):
            return None

        task = await Task.find_one(
            Task.id == ObjectId(task_id), Task.user_id == user_id
        )

        if not task:
            return None

        await task.set(data)
        return task

    except DocumentNotFound:
        return None


async def patch_task(task_id: str, data: dict, user_id: str):
    if not ObjectId.is_valid(task_id):
        return None

    task = await Task.find_one(Task.id == ObjectId(task_id), Task.user_id == user_id)
    if not task:
        return None

    await task.set(data)
    return task


async def delete_task(task_id: str, user_id: str):
    if not ObjectId.is_valid(task_id):
        return None

    task = await Task.find_one(Task.id == ObjectId(task_id), Task.user_id == user_id)
    if not task:
        return False

    await task.delete()
    return True
