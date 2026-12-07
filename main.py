
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import Response
from pydantic import BaseModel, Field
from typing import Literal


app = FastAPI(title="Task Management API")


# Pydantic Model
class Task(BaseModel):
    title: str = Field(min_length=3)
    description: str | None = None
    priority: Literal["low", "medium", "high"]
    completed: bool = False


# In-memory storage
tasks = []

# Unique ID generator
next_id = 1


# 1. GET - Retrieve All Tasks
@app.get("/tasks")
def get_tasks(
    completed: bool | None = None,
    priority: Literal["low", "medium", "high"] | None = None
):
    filtered_tasks = tasks

    if completed is not None:
        filtered_tasks = [
            task for task in filtered_tasks
            if task["completed"] == completed
        ]

    if priority is not None:
        filtered_tasks = [
            task for task in filtered_tasks
            if task["priority"] == priority
        ]

    return filtered_tasks


# 2. GET - Retrieve Task By ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# 3. POST - Create New Task
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: Task):

    global next_id

    new_task = {
        "id": next_id,
        **task.model_dump()
    }

    tasks.append(new_task)

    next_id += 1

    return new_task


# 4. PUT - Update Existing Task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    for index, existing_task in enumerate(tasks):

        if existing_task["id"] == task_id:

            updated_task = {
                "id": task_id,
                **task.model_dump()
            }

            tasks[index] = updated_task

            return updated_task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# 5  Delete Task
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):

    for index, task in enumerate(tasks):

        if task["id"] == task_id:

            tasks.pop(index)

            return Response(status_code=status.HTTP_204_NO_CONTENT)

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
