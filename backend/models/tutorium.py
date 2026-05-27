from odmantic import Model, Field, Reference
from datetime import datetime
from typing import Optional
from backend.models.user import UserModel
from backend.models.course import CourseModel


class Tutorium(Model):
    title: str
    description: Optional[str] = None
    tutor: UserModel = Reference()
    course: CourseModel = Reference()
    date: datetime
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        collection = "tutorien"
