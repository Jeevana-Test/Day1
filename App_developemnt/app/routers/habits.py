from datetime import date

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Habit

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/habits")
def list_habits(request: Request, db: Session = Depends(get_db)):
    habits = db.query(Habit).order_by(Habit.id).all()
    return templates.TemplateResponse(
        request, "habits.html", {"habits": habits}
    )


@router.post("/habits")
def create_habit(
    request: Request,
    name: str = Form(default=""),
    frequency: str = Form(default=""),
    db: Session = Depends(get_db),
):
    name = name.strip()
    if not name:
        habits = db.query(Habit).order_by(Habit.id).all()
        return templates.TemplateResponse(
            request,
            "habits.html",
            {
                "habits": habits,
                "error": "Name is required.",
            },
        )
    habit = Habit(name=name, frequency=frequency.strip())
    db.add(habit)
    db.commit()
    return RedirectResponse("/habits", status_code=303)


@router.post("/habits/{habit_id}/checkin")
def checkin_habit(
    habit_id: int, db: Session = Depends(get_db)
):
    habit = db.query(Habit).filter(
        Habit.id == habit_id
    ).first()
    if habit and habit.last_checkin != date.today():
        habit.streak += 1
        habit.last_checkin = date.today()
        db.commit()
    return RedirectResponse("/habits", status_code=303)


@router.get("/habits/{habit_id}/edit")
def edit_habit_form(
    habit_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    habit = db.query(Habit).filter(
        Habit.id == habit_id
    ).first()
    if not habit:
        return RedirectResponse("/habits", status_code=303)
    return templates.TemplateResponse(
        request, "habit_edit.html", {"habit": habit}
    )


@router.post("/habits/{habit_id}/update")
def update_habit(
    habit_id: int,
    request: Request,
    name: str = Form(default=""),
    frequency: str = Form(default=""),
    db: Session = Depends(get_db),
):
    habit = db.query(Habit).filter(
        Habit.id == habit_id
    ).first()
    if not habit:
        return RedirectResponse("/habits", status_code=303)
    name = name.strip()
    if not name:
        return templates.TemplateResponse(
            request,
            "habit_edit.html",
            {
                "habit": habit,
                "error": "Name is required.",
            },
        )
    habit.name = name
    habit.frequency = frequency.strip()
    db.commit()
    return RedirectResponse("/habits", status_code=303)


@router.post("/habits/{habit_id}/delete")
def delete_habit(
    habit_id: int, db: Session = Depends(get_db)
):
    habit = db.query(Habit).filter(
        Habit.id == habit_id
    ).first()
    if habit:
        db.delete(habit)
        db.commit()
    return RedirectResponse("/habits", status_code=303)
