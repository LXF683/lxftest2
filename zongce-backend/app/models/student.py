from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from datetime import datetime
from app.database import Base


class Student(Base):
    """学生表"""
    __tablename__ = "students"

    student_id = Column(String(20), primary_key=True)
    name = Column(String(50), nullable=False)
    grade = Column(String(10))
    qq = Column(String(20), nullable=False)
    score_a = Column(Integer, default=50)
    score_b = Column(Integer, default=50)
    score_c = Column(Integer, default=0)
    score_d = Column(Integer, default=0)
    score_target = Column(Integer)
    interests = Column(Text)
    role = Column(Integer, default=1)
    is_new_user = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
