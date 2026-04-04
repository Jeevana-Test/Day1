from datetime import date, datetime

from sqlalchemy import Column, Date, DateTime, Integer, String

from app.database import Base

TASK_STATUSES = ["In Progress", "Blocked", "Done", "Closed"]


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    jira_id = Column(String, nullable=True)
    description = Column(String, nullable=True)
    status = Column(
        String, default="In Progress", nullable=False
    )
    date = Column(Date, default=date.today, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    frequency = Column(String, nullable=False)
    streak = Column(Integer, default=0, nullable=False)
    last_checkin = Column(Date, nullable=True)
