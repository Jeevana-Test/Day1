import io
from datetime import date

from docx import Document
from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import TASK_STATUSES, Task

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/tasks")
def list_tasks(
    request: Request, db: Session = Depends(get_db)
):
    tasks = (
        db.query(Task)
        .order_by(Task.date.desc(), Task.created_at.desc())
        .all()
    )
    return templates.TemplateResponse(
        request,
        "tasks.html",
        {
            "tasks": tasks,
            "statuses": TASK_STATUSES,
            "today": date.today().isoformat(),
        },
    )


@router.post("/tasks")
def create_task(
    request: Request,
    title: str = Form(default=""),
    jira_id: str = Form(default=""),
    description: str = Form(default=""),
    status: str = Form(default="In Progress"),
    task_date: str = Form(default=""),
    db: Session = Depends(get_db),
):
    title = title.strip()
    if not title:
        tasks = (
            db.query(Task)
            .order_by(
                Task.date.desc(), Task.created_at.desc()
            )
            .all()
        )
        return templates.TemplateResponse(
            request,
            "tasks.html",
            {
                "tasks": tasks,
                "statuses": TASK_STATUSES,
                "today": date.today().isoformat(),
                "error": "Title is required.",
            },
        )
    work_date = date.today()
    if task_date:
        try:
            work_date = date.fromisoformat(task_date)
        except ValueError:
            pass
    task = Task(
        title=title,
        jira_id=jira_id.strip() or None,
        description=description.strip() or None,
        status=status if status in TASK_STATUSES
        else "In Progress",
        date=work_date,
    )
    db.add(task)
    db.commit()
    return RedirectResponse("/tasks", status_code=303)


@router.get("/tasks/export")
def export_tasks(db: Session = Depends(get_db)):
    today = date.today()
    tasks = (
        db.query(Task)
        .filter(Task.date == today)
        .order_by(Task.id)
        .all()
    )
    doc = Document()
    doc.add_heading(
        f"Daily Work Report — "
        f"{today.strftime('%B %d, %Y')}",
        level=0,
    )
    if tasks:
        table = doc.add_table(rows=1, cols=5)
        table.style = "Table Grid"
        hdr = table.rows[0].cells
        hdr[0].text = "Date"
        hdr[1].text = "Jira ID"
        hdr[2].text = "Title"
        hdr[3].text = "Description"
        hdr[4].text = "Status"
        for task in tasks:
            row = table.add_row().cells
            row[0].text = str(task.date)
            row[1].text = task.jira_id or ""
            row[2].text = task.title
            row[3].text = task.description or ""
            row[4].text = task.status
    else:
        doc.add_paragraph("No tasks logged for today.")
    buf = io.BytesIO()
    doc.save(buf)
    buf.seek(0)
    filename = f"daily_report_{today}.docx"
    media_type = (
        "application/vnd.openxmlformats-officedocument"
        ".wordprocessingml.document"
    )
    headers = {
        "Content-Disposition": (
            f'attachment; filename="{filename}"'
        )
    }
    return StreamingResponse(
        buf, media_type=media_type, headers=headers
    )


@router.get("/tasks/{task_id}/edit")
def edit_task_form(
    task_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()
    if not task:
        return RedirectResponse("/tasks", status_code=303)
    return templates.TemplateResponse(
        request,
        "task_edit.html",
        {"task": task, "statuses": TASK_STATUSES},
    )


@router.post("/tasks/{task_id}/update")
def update_task(
    task_id: int,
    request: Request,
    title: str = Form(default=""),
    jira_id: str = Form(default=""),
    description: str = Form(default=""),
    status: str = Form(default="In Progress"),
    task_date: str = Form(default=""),
    db: Session = Depends(get_db),
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()
    if not task:
        return RedirectResponse("/tasks", status_code=303)
    title = title.strip()
    if not title:
        return templates.TemplateResponse(
            request,
            "task_edit.html",
            {
                "task": task,
                "statuses": TASK_STATUSES,
                "error": "Title is required.",
            },
        )
    task.title = title
    task.jira_id = jira_id.strip() or None
    task.description = description.strip() or None
    if status in TASK_STATUSES:
        task.status = status
    if task_date:
        try:
            task.date = date.fromisoformat(task_date)
        except ValueError:
            pass
    db.commit()
    return RedirectResponse("/tasks", status_code=303)


@router.post("/tasks/{task_id}/status")
def update_task_status(
    task_id: int,
    status: str = Form(default="In Progress"),
    db: Session = Depends(get_db),
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()
    if task and status in TASK_STATUSES:
        task.status = status
        db.commit()
    return RedirectResponse("/tasks", status_code=303)


@router.post("/tasks/{task_id}/delete")
def delete_task(
    task_id: int, db: Session = Depends(get_db)
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()
    if task:
        db.delete(task)
        db.commit()
    return RedirectResponse("/tasks", status_code=303)
