from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# ============ Entry / Login ============
class EntryRequest(BaseModel):
    student_id: str
    qq: str
    grade: Optional[str] = None
    score_a: Optional[int] = 50
    score_b: Optional[int] = 50
    score_c: Optional[int] = 0
    score_d: Optional[int] = 0
    interests: Optional[List[str]] = []


class EntryResponse(BaseModel):
    student_id: str
    name: str
    role: int
    is_new_user: bool
    redirect: str


# ============ Student ============
class StudentProfile(BaseModel):
    student_id: str
    name: Optional[str] = None
    grade: Optional[str] = None
    qq: Optional[str] = None
    score_a: Optional[int] = 50
    score_b: Optional[int] = 50
    score_c: Optional[int] = 0
    score_d: Optional[int] = 0
    score_target: Optional[int] = None
    interests: Optional[str] = None
    role: Optional[int] = 1


class StudentProfileUpdate(BaseModel):
    grade: Optional[str] = None
    score_a: Optional[int] = None
    score_b: Optional[int] = None
    score_c: Optional[int] = None
    score_d: Optional[int] = None
    interests: Optional[str] = None


# ============ Activity ============
class ActivityCreate(BaseModel):
    title: str
    category: str
    organizer: Optional[str] = None
    target_grade: Optional[str] = None
    apply_start: Optional[datetime] = None
    apply_end: Optional[datetime] = None
    event_start: Optional[datetime] = None
    event_end: Optional[datetime] = None
    credit_hours: Optional[int] = None
    score_value: int
    location: Optional[str] = None
    description: Optional[str] = None
    notes: Optional[str] = None
    capacity: Optional[int] = None
    image_url: Optional[str] = None


class ActivityUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    organizer: Optional[str] = None
    target_grade: Optional[str] = None
    apply_start: Optional[datetime] = None
    apply_end: Optional[datetime] = None
    event_start: Optional[datetime] = None
    event_end: Optional[datetime] = None
    credit_hours: Optional[int] = None
    score_value: Optional[int] = None
    location: Optional[str] = None
    description: Optional[str] = None
    notes: Optional[str] = None
    capacity: Optional[int] = None
    image_url: Optional[str] = None
    current_status: Optional[str] = None


class ActivityResponse(BaseModel):
    id: int
    title: str
    category: str
    organizer: Optional[str]
    target_grade: Optional[str]
    apply_start: Optional[datetime]
    apply_end: Optional[datetime]
    event_start: Optional[datetime]
    event_end: Optional[datetime]
    credit_hours: Optional[int]
    score_value: int
    location: Optional[str]
    description: Optional[str]
    notes: Optional[str]
    capacity: Optional[int]
    current_status: str
    submitted_by: Optional[str]
    reviewed_by: Optional[str]
    review_comment: Optional[str]
    created_at: datetime


# ============ Admin approval ============
class ApproveRequest(BaseModel):
    reviewed_by: str
    comment: Optional[str] = None


class RejectRequest(BaseModel):
    reviewed_by: str
    comment: str


# ============ Score ============
class ScoreCalcResponse(BaseModel):
    total_score: float
    score_a: int
    score_b: int
    score_c: int
    score_d: int
    target: Optional[int]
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

