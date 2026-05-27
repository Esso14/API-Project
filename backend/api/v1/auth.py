# Login-Endpoint

from fastapi import APIRouter, Depends
from backend.schemas.user import UserCreate
from backend.services.user_service import create_user
from pydantic import BaseModel
from backend.services.auth_service import login
from backend.api.deps import get_engine

router = APIRouter()


@router.post("/register")
async def register_user(data: UserCreate, engine=Depends(get_engine)):
    user = await create_user(
        engine,
        email=data.email,
        password=data.password,
        firstName=data.firstName,
        lastName=data.lastName,
    )
    return {"id": str(user.id), "email": user.email}


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
async def login_user(data: LoginRequest, engine=Depends(get_engine)):
    return await login(engine, data.email, data.password)
