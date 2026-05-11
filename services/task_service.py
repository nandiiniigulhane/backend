from models.task import Task
from bson import ObjectId
from beanie.exceptions import DocumentNotFound


async def create_task(title: str, description: str | None):
    task = Task(title=title, description=description, completed=False)
    await task.insert()
    return task


async def get_tasks():
    tasks = await Task.find_all().to_list()
    return tasks


async def get_task_by_id(task_id: str):
    try:
        if not ObjectId.is_valid(task_id):
            return None

        task = await Task.get(ObjectId(task_id))
        return task

    except DocumentNotFound:
        return None


async def update_task(task_id: str, data: dict):
    try:
        if not ObjectId.is_valid(task_id):
            return None

        task = await Task.get(ObjectId(task_id))
        if not task:
            return None

        await task.set(data)
        return task

    except DocumentNotFound:
        return None


async def patch_task(task_id: str, data: dict):
    if not ObjectId.is_valid(task_id):
        return None

    task = await Task.get(ObjectId(task_id))
    if not task:
        return None

    await task.set(data)
    return task


async def delete_task(task_id):
    if not ObjectId.is_valid(task_id):
        return None

    task = await Task.get(ObjectId(task_id))
    if not task:
        return False

    await task.delete()
    return True
