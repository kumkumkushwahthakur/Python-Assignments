
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="Tasks API")


tasks = [
    {"id": 1, "title": "Learn Python", "completed": True},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Practice SQL", "completed": False}
]


class TaskUpdate(BaseModel):
    title: str
    completed: bool


class TaskNotFound(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id


@app.exception_handler(TaskNotFound)
async def task_not_found_handler(request: Request, exc: TaskNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Task Not Found",
            "message": f"Task with ID {exc.task_id} does not exist"
        }
    )


def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise TaskNotFound(task_id)


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate):
    task = find_task(task_id)

    task["title"] = updated_task.title
    task["completed"] = updated_task.completed

    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task = find_task(task_id)

    tasks.remove(task)

    return {"message": "Task deleted successfully"}
