from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Habit, Task

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/analytics")
def analytics(request: Request, db: Session = Depends(get_db)):
    tasks = db.query(Task).all()
    total_tasks = len(tasks)
    done_count = sum(
        1 for t in tasks
        if t.status in ("Done", "Closed")
    )
    pending_count = total_tasks - done_count
    done_pct = (
        round(done_count / total_tasks * 100)
        if total_tasks
        else 0
    )

    habits = (
        db.query(Habit).order_by(Habit.streak.desc()).all()
    )
    total_habits = len(habits)
    top_habit = habits[0].name if habits else None

    return templates.TemplateResponse(
        request,
        "analytics.html",
        {
            "total_tasks": total_tasks,
            "done_count": done_count,
            "pending_count": pending_count,
            "done_pct": done_pct,
            "habits": habits,
            "total_habits": total_habits,
            "top_habit": top_habit,
        },
    )
