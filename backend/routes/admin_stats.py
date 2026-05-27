from fastapi import APIRouter, Depends, HTTPException
from backend.models.user import UserModel
from backend.models.course import CourseModel
from backend.models.tutorium import Tutorium
from backend.schemas.user import NewUser, UserBaseInfos, UserUpdate
from backend.core.config import engine
from backend.OIDCAuthentification import get_password_hash, get_current_user, get_current_admin
from odmantic.bson import ObjectId
from odmantic import AIOEngine
from datetime import datetime
from typing import List, Dict
from bson.regex import Regex

router = APIRouter(
    prefix="/api/admin/stats",
    tags=["Admin Stats"]
)

# ODMantic Engine
db: AIOEngine = engine


# ---------------------------------------------------------
# 1) Übersicht: Benutzer, Kurse, Tutorien
# ---------------------------------------------------------
@router.get("/overview")
async def get_overview_stats(admin=Depends(get_current_admin)):
    total_users = await db.count(UserModel)
    active_users = await db.count(UserModel, UserModel.disabled == False)
    total_courses = await db.count(CourseModel)
    total_tutorien = await db.count(Tutorium)

    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_courses": total_courses,
        "total_tutorien": total_tutorien
    }


# ---------------------------------------------------------
# 2) Tutorien pro Kurs
# ---------------------------------------------------------
@router.get("/tutorien-per-course")
async def tutorien_per_course(admin=Depends(get_current_admin)):
    courses = await db.find(CourseModel)
    result = []

    for course in courses:
        count = await db.count(Tutorium, Tutorium.course == course.id)
        result.append({
            "course": course.coursename,
            "count": count
        })

    return result


# ---------------------------------------------------------
# 3) Tutorien pro Monat (YYYY-MM)
# ---------------------------------------------------------
@router.get("/tutorien-per-month")
async def tutorien_per_month(admin=Depends(get_current_admin)):
    tutorien = await db.find(Tutorium)
    stats = {}

    for t in tutorien:
        month = t.date.strftime("%Y-%m")
        stats[month] = stats.get(month, 0) + 1

    return [{"month": m, "count": c} for m, c in stats.items()]


# ---------------------------------------------------------
# 4) Neue Benutzer pro Monat
# ---------------------------------------------------------
@router.get("/users-per-month")
async def users_per_month(admin=Depends(get_current_admin)):
    users = await db.find(UserModel)
    stats = {}

    for u in users:
        # Falls du ein created_at Feld hast → ersetzen
        created = datetime.fromtimestamp(u.consent_date) if u.consent_date else None
        if created:
            month = created.strftime("%Y-%m")
            stats[month] = stats.get(month, 0) + 1

    return [{"month": m, "count": c} for m, c in stats.items()]
