from sqlalchemy.orm import Session

from src.user.dtos import UserSchema


def register(body: UserSchema, db: Session):
    print(body)
    return {}
