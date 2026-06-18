from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from app.database import Base


class Activity(Base):
    """活动表"""
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    category = Column(String(1), nullable=False)
    organizer = Column(String(200))
    target_grade = Column(String(50))
    apply_start = Column(DateTime)
    apply_end = Column(DateTime)
    event_start = Column(DateTime)
    event_end = Column(DateTime)
    credit_hours = Column(Integer)
    score_value = Column(Integer, nullable=False)
    location = Column(String(200))
    description = Column(Text)
    notes = Column(Text)
    capacity = Column(Integer)
    image_url = Column(String(500))
    current_status = Column(String(20), default='待审核')
    submitted_by = Column(String(20))
    reviewed_by = Column(String(20))
    review_comment = Column(Text)
    reviewed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
