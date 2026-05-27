from typing import Annotated

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi import APIRouter
from datetime import datetime
from backend.core.config import engine
from backend.schemas.task import NewTask
from backend.models.task import TaskModel


router = APIRouter()

# New task
@router.post("/task/new/", response_model=TaskModel)
async def create_task(task: NewTask):

    taskdoc = TaskModel(
        name=task.name,
        topics=task.topics,
        exercise=task.exercise,
        exerciseImage=task.exerciseImage,
        ancestorTaskId=task.ancestorTaskId,
        creationdate=int(datetime.now().timestamp()),
        lastmodified=int(datetime.now().timestamp()),
        # disabled=task.disabled,
    )
    await engine.save(taskdoc)
    return taskdoc
