from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from app.database import Base, engine
from app.routers import analytics, habits, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task & Habit Tracker")

templates = Jinja2Templates(directory="app/templates")

app.include_router(tasks.router)
app.include_router(habits.router)
app.include_router(analytics.router)


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        request, "index.html"
    )
