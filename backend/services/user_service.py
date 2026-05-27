from odmantic import AIOEngine
from fastapi import HTTPException, status
from backend.core.security import hash_password
from backend.models.user import UserModel


async def create_user(engine: AIOEngine, email: str, password: str, firstName: str, lastName: str):
    # Pruefen, ob User existiert
    existing = await engine.find_one(UserModel, UserModel.email == email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )

    user = UserModel(
        email=email,
        hashed_password=hash_password(password),
        firstname=firstName,
        lastname=lastName
    )

    await engine.save(user)
    return user
