# routes/auth.py
from __future__ import annotations

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi import APIRouter, HTTPException, Form, Depends
from backend.models.user import UserModel
from backend.OIDCAuthentification import verify_password, create_access_token, get_user_by_username, get_password_hash, get_current_user, get_current_admin

router = APIRouter()

@router.post("/login")
async def login(username: str = Form(...), password: str = Form(...)):
    user = await get_user_by_username(username)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    if not verify_password(password, user.hash_password):
        raise HTTPException(status_code=401, detail="Wrong password")

    # JWT erzeugen
    token = create_access_token({"sub": user.username})

    # WICHTIG: User-Daten direkt zurückgeben
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "username": user.username,
            "firstName": user.firstName,
            "lastName": user.lastName,
            "permissionFor": user.permissionFor,  # <-- entscheidend
            "email": user.email,
            "disabled": user.disabled,
        }
    }

# Get me (1)
@router.get("/me")
async def get_me(current_user: UserModel = Depends(get_current_user)):
    return {
        "id": str(current_user.id),
        "username": current_user.username,
        "firstName": current_user.firstName,
        "lastName": current_user.lastName,
        "permissionFor": current_user.permissionFor,
        "email": current_user.email,
        "disabled": current_user.disabled,
    }

