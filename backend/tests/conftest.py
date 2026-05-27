from __future__ import annotations

import sys
import os
#parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import pytest
#from starlette.testclient import TestClient as TestClient
from fastapi.testclient import TestClient
from backend.main import app
from backend.core.config import engine
#from odmantic import AIOEngine


@pytest.fixture(scope="session")
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
async def clear_db():
    # loescht alle Collections vor jedem Test
    for model in engine._models:
        await engine.get_collection(model).delete_many({})
