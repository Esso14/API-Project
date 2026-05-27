from fastapi import Depends, HTTPException, status
#from jose import JWTError
from backend.core.jwt import decode_access_token
from backend.core.security import oauth2_scheme
from backend.core.config import engine
from backend.models import UserModel


def get_engine():
    return engine


async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

    user_id = payload.get("sub")
    user = await engine.find_one(UserModel, UserModel.id == user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )

    return user
