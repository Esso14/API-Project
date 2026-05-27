# Token erstellen und pruefen

from __future__ import annotations

from datetime import datetime, timedelta
from jose import jwt, JWTError
from backend.core.config import SETTINGS


def create_access_token(data: dict, expires_minutes: int | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=expires_minutes or SETTINGS.ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SETTINGS.SECRET_KEY.get_secret_value(),
        algorithm=SETTINGS.ALGORITHM,
    )


def decode_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SETTINGS.SECRET_KEY.get_secret_value(),
            algorithms=[SETTINGS.ALGORITHM],
        )
        return payload
    except JWTError:
        return None
