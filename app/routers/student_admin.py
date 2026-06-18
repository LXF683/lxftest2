from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.activity import Activity
from app.models.student import Student
from app.schemas import ActivityCreate, ActivityResponse

router = APIRouter(prefix="/api/student-admin", tags=["学生管理员"])


@router.post("/activities", response_model=ActivityResponse)
def publish_activity(
    data: ActivityCreate,
    submitted_by: str,
    db: Session = Depends(get_db)
):
    """学生管理员发布活动 → status=待审核"""
    # 验证角色
    student = db.query(Student).filter(Student.student_id == submitted_by).first()
    if not student or student.role != 3:
        raise HTTPException(status_code=403, detail="仅学生管理员可发布活动")
    
    activity = Activity(
        title=data.title,
        category=data.category,
        organizer=data.organizer,
        target_grade=data.target_grade,
        apply_start=data.apply_start,
        apply_end=data.apply_end,
        event_start=data.event_start,
        event_end=data.event_end,
        credit_hours=data.credit_hours,
        score_value=data.score_value,
        location=data.location,
        description=data.description,
        notes=data.notes,
        capacity=data.capacity,
        image_url=data.image_url,
        current_status="待审核",
        submitted_by=submitted_by,
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return ActivityResponse(
        id=activity.id,
        title=activity.title,
        category=activity.category,
        organizer=activity.organizer,
        target_grade=activity.target_grade,
        apply_start=activity.apply_start,
        apply_end=activity.apply_end,
        event_start=activity.event_start,
        event_end=activity.event_end,
        credit_hours=activity.credit_hours,
        score_value=activity.score_value,
        location=activity.location,
        description=activity.description,
        notes=activity.notes,
        capacity=activity.capacity,
        current_status=activity.current_status,
        submitted_by=activity.submitted_by,
        reviewed_by=activity.reviewed_by,
        review_comment=activity.review_comment,
        created_at=activity.created_at,
    )


@router.get("/activities/mine")
def get_my_activities(submitted_by: str, db: Session = Depends(get_db)):
    """查询我发布的活动审批结果"""
    activities = (
        db.query(Activity)
        .filter(Activity.submitted_by == submitted_by)
        .order_by(Activity.created_at.desc())
        .all()
    )
    return [
        {
            "id": a.id,
            "title": a.title,
            "category": a.category,
            "score_value": a.score_value,
            "current_status": a.current_status,
            "review_comment": a.review_comment,
            "created_at": a.created_at.isoformat() if a.created_at else None,
            "reviewed_at": a.reviewed_at.isoformat() if a.reviewed_at else None,
        }
        for a in activities
    ]
