from datetime import UTC, datetime, timedelta

import jwt
from fastapi import HTTPException, Request, status
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from src.user.dtos import UserSchema
from src.user.model import UserModel
from src.utils.settings import settings

password_hash = PasswordHash.recommended()


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password):
    return password_hash.hash(password)


def register(body: UserSchema, db: Session):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()

    if is_user:
        raise HTTPException(400, detail="Username already exist!!!")

    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()

    if is_user:
        raise HTTPException(400, detail="Email already exist!!!")
    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login(body: UserSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong email"
        )

    if not verify_password(body.password, user.hash_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Wrong email or password"
        )

    exp_time = datetime.now(UTC) + timedelta(minutes=settings.EXP_TIME)
    print(exp_time)

    token = jwt.encode(
        {"_id": user.id, "username": user.username, "exp": exp_time},
        settings.SECRET_KEY,
        settings.ALGORITHM,
    )

    return {"token": token}


def is_authenticated(request: Request, db: Session):
    try:
        # print(request.headers)
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised"
            )

        token = token.split(" ")[-1]
        # print(token)

        data = jwt.decode(
            token,
            settings.SECRET_KEY,
            settings.ALGORITHM,
        )

        # print(data)

        user_id = data.get("_id")
        # exp_time = data.get("exp")

        # current_time = datetime.now().timestamp()

        # if current_time > exp_time:
        #     raise HTTPException(
        #         status_code=status.HTTP_401_UNAUTHORIZED, detail="Token Expired"
        #     )

        is_user = db.query(UserModel).filter(UserModel.id == user_id).first()

        if not is_user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised"
            )

        return is_user
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorised"
        )
