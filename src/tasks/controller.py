from fastapi import HTTPException
from sqlalchemy.orm import Session

from src.tasks.dtos import TaskSchema
from src.tasks.model import TaskModel
from src.user.model import UserModel


def create_task(body: TaskSchema, db: Session, user: UserModel):
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
        user_id=user.id,
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    # return {"status": "Task Created Successfully!!!", "data": new_task}
    return new_task


def get_tasks(db: Session, user: UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    # return {"status": "All Tasks", "data": tasks}
    return tasks


def get_task_by_id(task_id: int, db: Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(404, detail="Task Id not found")
    # return {"status": "Task fetched Successfully", "data": task}
    return task


def update_task_by_id(body: TaskSchema, task_id: int, db: Session, user: UserModel):
    task: TaskModel = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(404, detail="Task Id not found")

    if task.user_id != user.id:
        raise HTTPException(401, detail="You are not authorized")
    # task.title = body.title
    # task.description = body.description
    # task.is_completed = body.is_completed

    body = body.model_dump()
    for key, value in body.items():
        setattr(task, key, value)

    db.add(task)
    db.commit()
    db.refresh(task)
    # return {"status": "Task Updated Successfully", "data": task}
    return task


def delete_task_by_id(task_id: int, db: Session, user: UserModel):
    task: TaskModel = db.query(TaskModel).get(task_id)
    if task.user_id != user.id:
        raise HTTPException(401, detail="You are not authorized")
    if not task:
        raise HTTPException(404, detail="Task Id not found")

    db.delete(task)
    db.commit()

    # return {"status": "Task deleted Successfully"}
