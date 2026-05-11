from schemas.respone import TaskResponse


def to_task_response(task) -> TaskResponse:
    return TaskResponse(
        id=str(task.id),
        title=task.title,
        description=task.description,
        completed=task.completed,
    )
