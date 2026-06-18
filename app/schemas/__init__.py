from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# ============ Entry ============
class EntryRequest(BaseModel):
    student_id: str
    qq: str
    score_a: int = 50
    score_b: int = 50
    score_c: int = 0
    score_d: int = 0
    score_target: int = 100
    grade: Optional[str] = None
    interests: list = []


class EntryResponse(BaseModel):
    student_id: str
    name: str
    role: int = 1
    is_new_user: bool
    redirect: str = "/student"


# ============ Student ============
class StudentProfile(BaseModel):
    student_id: str
    name: str
    grade: str
    qq: str
    score_a: int
    score_b: int
    score_c: int
    score_d: int
    target_score: Optional[int] = None
    interests: str


class StudentProfileUpdate(BaseModel):
    score_a: Optional[int] = None
    score_b: Optional[int] = None
    score_c: Optional[int] = None
    score_d: Optional[int] = None
    score_target: Optional[int] = None
    interests: Optional[str] = None


# ============ Activity ============
class ActivityCreate(BaseModel):
    title: str
    category: str
    organizer: str
    score_value: int
    apply_end: datetime
    event_start: datetime
    location: str
    description: str
    target_grade: Optional[str] = None
    apply_start: Optional[datetime] = None
    event_end: Optional[datetime] = None
    credit_hours: Optional[int] = 0
    notes: Optional[str] = None
    capacity: Optional[int] = 50
    image_url: Optional[str] = None


class ActivityUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    organizer: Optional[str] = None
    score_value: Optional[int] = None
    apply_end: Optional[datetime] = None
    event_start: Optional[datetime] = None
    location: Optional[str] = None
    description: Optional[str] = None
    target_grade: Optional[str] = None
    apply_start: Optional[datetime] = None
    event_end: Optional[datetime] = None
    credit_hours: Optional[int] = None
    notes: Optional[str] = None
    capacity: Optional[int] = None
    image_url: Optional[str] = None
    status: Optional[str] = None


class ActivityResponse(BaseModel):
    id: int
    title: str
    category: str
    organizer: str
    score_value: int
    apply_end: datetime
    event_start: datetime
    location: str
    description: str
    current_status: Optional[str] = None
    target_grade: Optional[str] = None
    apply_start: Optional[datetime] = None
    event_end: Optional[datetime] = None
    credit_hours: Optional[int] = None
    notes: Optional[str] = None
    capacity: Optional[int] = None
    image_url: Optional[str] = None
    submitted_by: Optional[str] = None
    reviewed_by: Optional[str] = None
    review_comment: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ============ Admin ============
class ApproveRequest(BaseModel):
    pass


class RejectRequest(BaseModel):
    reason: str = ""


# ============ Score ============
class ScoreCalcResponse(BaseModel):
    total_score: float
    score_a: int
    score_b: int
    score_c: int
    score_d: int
    target: int
    gap: float


# ============ Reminder ============
class ReminderSetRequest(BaseModel):
    student_id: str
    activity_name: str
    activity_id: Optional[int] = None
    event_time: datetime
    remind_before_hours: int = 2


class ReminderResponse(BaseModel):
    id: int
    student_id: str
    activity_name: str
    event_time: datetime
    remind_at: datetime
    is_reminded: bool
