from fastapi import FastAPI

from src.tasks.router import task_routes
from src.utils.db import Base, engine

# from src.tasks.model import TaskModel
Base.metadata.create_all(engine)


app = FastAPI(title="Task Mgmt App")
app.include_router(task_routes)
