import jwt
from fastapi import Depends, HTTPException, Request, status
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session

from src.user.model import UserModel
from src.utils.db import get_db
from src.utils.settings import settings


def is_authenticated(request: Request, db: Session = Depends(get_db)):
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
