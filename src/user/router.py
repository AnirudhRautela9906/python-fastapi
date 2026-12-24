from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from src.user import controller
from src.user.dtos import LoginSchema, UserResponseSchema, UserSchema
from src.utils.db import get_db

user_routes = APIRouter(prefix="/user")

DB_DEPENDENCY = Depends(get_db)


@user_routes.post(
    "/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED
)
def register(body: UserSchema, db: Session = DB_DEPENDENCY):
    return controller.register(body, db)


@user_routes.post("/login", status_code=status.HTTP_200_OK)
def login(body: LoginSchema, db: Session = DB_DEPENDENCY):
    return controller.login(body, db)


@user_routes.get(
    "/is_auth", response_model=UserResponseSchema, status_code=status.HTTP_200_OK
)
def is_auth(request: Request, db: Session = DB_DEPENDENCY):
    return controller.is_authenticated(request, db)
