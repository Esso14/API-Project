from __future__ import annotations

from datetime import timedelta
from typing import Annotated

import sys
import os
#parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import uvicorn
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from starlette import status

from jose import jwt
from OIDCAuthentification import oauth2_scheme, authenticate_user, create_access_token
from backend.routes.user import router as user_router
from backend.routes.course import router as course_router
from backend.routes.task import router as task_router
from backend.routes.auth import router as auth_router
#from routes.root import router as root_router
from backend.routes.root_html3 import router as root_router
from backend.core.config import SETTINGS

# Create FastAPI application
app=FastAPI(title="MyTutorium API")

'''
origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]
'''
# Add session middleware: Allow CORS (Cross-Origin Ressource Sharing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Erlaubte Urspruenge oder fuer mehr Kontrole: allow_origins=origins,
    allow_credentials=True,   # Erlaubt Anfragen mit Authentifizierung
    allow_methods=["*"],      # Erlaubt alle HTTP-Methoden (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],      # Erlaubt alle HTTP-Header
)

# Verbindung zu REACT-Frontend
@app.get("/api/hello")
async def hallo():
    return {"message": "Hallo from FastAPI!"}

app.include_router(auth_router, prefix="/api/auth")
app.include_router(root_router) #, tags=["Root"])
app.include_router(user_router, tags=["user"])
app.include_router(course_router, tags=["course"])
app.include_router(task_router, tags=["task"])


#from fastapi.staticfiles import StaticFiles
#app.mount("/", StaticFiles(directory="../frontend/src/build", html=True), name="frontend")


if __name__ == "__main__":
    uvicorn.run(app, host='127.0.0.1', port=8000)



# Installation: cd backend + pip install fastapi uvicorn fastapi[standard]
# Start with: uvicorn main:app --reload
# http://127.0.0.1:8000/docs
# Press CTRL+C to quit
# Info: pip install python-multipart