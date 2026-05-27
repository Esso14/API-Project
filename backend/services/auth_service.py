from odmantic import AIOEngine
from fastapi import HTTPException, status
from backend.core.security import verify_password
from backend.core.jwt import create_access_token
from backend.models.user import UserModel


async def authenticate_user(engine: AIOEngine, email: str, password: str):
    user = await engine.find_one(UserModel, UserModel.email == email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


async def login(engine: AIOEngine, email: str, password: str):
    user = await authenticate_user(engine, email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}
