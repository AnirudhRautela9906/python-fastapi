from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.tasks import controller
from src.tasks.dtos import TaskResponseSchema, TaskSchema
from src.user.model import UserModel
from src.utils.db import get_db
from src.utils.helpers import is_authenticated

task_routes = APIRouter(prefix="/tasks")

DB_DEPENDENCY = Depends(get_db)
USER_DEPENDENCY = Depends(is_authenticated)


@task_routes.post(
    "/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED
)
def create_tasks(
    body: TaskSchema,
    db: Session = DB_DEPENDENCY,
    user: UserModel = USER_DEPENDENCY,
):
    return controller.create_task(body, db, user)


@task_routes.get(
    "/all_tasks",
    response_model=list[TaskResponseSchema],
    status_code=status.HTTP_200_OK,
)
def get_all_tasks(db: Session = DB_DEPENDENCY, user: UserModel = USER_DEPENDENCY):
    return controller.get_tasks(db, user)


@task_routes.get(
    "/get_task_by_id/{task_id}",
    response_model=TaskResponseSchema,
    status_code=status.HTTP_200_OK,
)
def get_task_by_id(
    task_id: int,
    db: Session = DB_DEPENDENCY,
    user: UserModel = USER_DEPENDENCY,
):
    return controller.get_task_by_id(task_id, db)


@task_routes.put(
    "/update_task_by_id/{task_id}",
    response_model=TaskResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def update_task_by_id(
    body: TaskSchema,
    task_id: int,
    db: Session = DB_DEPENDENCY,
    user: UserModel = USER_DEPENDENCY,
):
    return controller.update_task_by_id(body, task_id, db, user)


@task_routes.delete(
    "/delete_task_by_id/{task_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_task_by_id(
    task_id: int,
    db: Session = DB_DEPENDENCY,
    user: UserModel = USER_DEPENDENCY,
):
    return controller.delete_task_by_id(task_id, db, user)
