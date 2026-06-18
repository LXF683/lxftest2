from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from app.database import Base


class Reminder(Base):
    """提醒表"""
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(20), nullable=False)
    activity_name = Column(String(200), nullable=False)
    activity_id = Column(Integer)
    event_time = Column(DateTime, nullable=False)
    remind_at = Column(DateTime, nullable=False)
    remind_before_hours = Column(Integer, default=2)
    is_reminded = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
