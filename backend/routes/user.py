from typing import Annotated

import sys
import os
#parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi import APIRouter, Depends, HTTPException
from backend.models.user import UserModel
from backend.schemas.user import NewUser, UserBaseInfos,UserUpdate
from backend.core.config import engine
#from core.security import hash_password
from backend.OIDCAuthentification import get_password_hash, get_current_user, get_current_admin
from odmantic.bson import ObjectId

router = APIRouter()


# Get me (2)
@router.get("/user", response_model=UserBaseInfos)
#@router.get("/user/me/", response_model=UserModel)
async def get_user(current_user: Annotated[UserModel, Depends(get_current_user)]):
    #return current_user
    return UserBaseInfos(
        id=str(current_user.id),
        username=current_user.username,
        firstName=current_user.firstName,
        lastName=current_user.lastName,
        permissionFor=current_user.permissionFor,
        email=current_user.email,
        disabled=current_user.disabled,
    )

@router.post("/user/new/", response_model=UserModel)
async def create_user(user: NewUser):
    user_instanz = UserModel(
        username=user.username,
        firstName=user.firstName,
        lastName=user.lastName,
        hash_password=get_password_hash(user.password),
        permissionFor=user.permissionFor,
        email=user.email,
        photoUrls=user.photoUrls,
    )
    await engine.save(user_instanz)
    return user_instanz


@router.patch("/users/{user_id}/", response_model=UserModel)
async def update_user(user_id: str, update: UserUpdate, admin_user: UserModel = Depends(get_current_admin)):
    '''The value of PermissionFor is "admin", "tutor", "task_app" or "webinterface_admin" '''
    user = await engine.find_one(UserModel, UserModel.id == ObjectId(user_id))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = update.dict(exclude_unset=True)
    if not update_data:
        return user  # No changes required

    # Update the changed fields
    for key, value in update_data.items():
        setattr(user, key, value)

    await engine.save(user)
    return user
