from fastapi import APIRouter, Depends

from src.tasks import controller
from src.tasks.dtos import TaskSchema
from src.utils.db import get_db

task_routes = APIRouter(prefix="/tasks")


@task_routes.post("/create")
def create_tasks(body: TaskSchema, db=Depends(get_db)):
    return controller.create_task(body, db)


@task_routes.get("/all_tasks")
def get_all_tasks(db=Depends(get_db)):
    return controller.get_tasks(db)


@task_routes.get("/get_task_by_id/{task_id}")
def get_task_by_id(task_id: int, db=Depends(get_db)):
    return controller.get_task_by_id(task_id, db)


@task_routes.put("/update_task_by_id/{task_id}")
def update_task_by_id(body: TaskSchema, task_id: int, db=Depends(get_db)):
    return controller.update_task_by_id(body, task_id, db)


@task_routes.delete("/delete_task_by_id/{task_id}")
def delete_task_by_id(task_id: int, db=Depends(get_db)):
    return controller.delete_task_by_id(task_id, db)
