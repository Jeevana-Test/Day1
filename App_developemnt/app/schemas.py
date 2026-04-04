from datetime import date
from typing import Optional

from pydantic import BaseModel

TASK_STATUSES = ["In Progress", "Blocked", "Done", "Closed"]


class TaskCreate(BaseModel):
    title: str
    jira_id: Optional[str] = None
    description: Optional[str] = None
    status: str = "In Progress"
    date: Optional[date] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    jira_id: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    date: Optional[date] = None


class HabitCreate(BaseModel):
    name: str
    frequency: str


class HabitUpdate(BaseModel):
    name: Optional[str] = None
    frequency: Optional[str] = None
