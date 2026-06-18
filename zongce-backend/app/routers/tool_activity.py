from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List
from app.database import get_db
from app.models.student import Student
from app.models.activity import Activity
from app.models.reminder import Reminder
from app.services.push_service import schedule_reminder, cancel_reminder_job
from app.schemas import (
    StudentProfile, StudentProfileUpdate, ActivityResponse,
    ActivityCreate, ActivityUpdate, ApproveRequest, RejectRequest,
    ReminderSetRequest, ReminderResponse, ScoreCalcResponse
)

router = APIRouter(prefix="/api/tools", tags=["学生工具"])


# ============ 活动搜索 ============
@router.get("/activity-search")
def activity_search(
    student_id: str = None,
    category: str = None,
    keyword: str = None,
    db: Session = Depends(get_db)
):
    """搜索已通过/报名中/进行中的活动"""
    query = db.query(Activity).filter(
        Activity.current_status.in_(["已通过", "报名中", "进行中"])
    )
    if category:
        query = query.filter(Activity.category == category)
    if keyword:
        query = query.filter(Activity.title.ilike(f"%{keyword}%"))
    results = query.all()
    return [
        {
            "id": a.id, "title": a.title, "category": a.category,
            "organizer": a.organizer, "score_value": a.score_value,
            "apply_end": a.apply_end.isoformat() if a.apply_end else None,
            "event_start": a.event_start.isoformat() if a.event_start else None,
            "location": a.location, "description": a.description,
            "current_status": a.current_status,
        }
        for a in results
    ]


# ============ 画像 ============
@router.get("/user-profile")
def get_user_profile(student_id: str, db: Session = Depends(get_db)):
    """获取用户画像"""
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="用户不存在")
    return {
        "student_id": student.student_id,
        "name": student.name,
        "grade": student.grade,
        "qq": student.qq,
        "score_a": student.score_a,
        "score_b": student.score_b,
        "score_c": student.score_c,
        "score_d": student.score_d,
        "score_target": student.score_target,
        "interests": student.interests,
        "role": student.role,
        "is_new_user": student.is_new_user,
    }


@router.put("/user-profile")
def update_user_profile(student_id: str, data: StudentProfileUpdate, db: Session = Depends(get_db)):
    """更新用户画像（ABCD分数、兴趣等）"""
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="用户不存在")
    if data.grade is not None:
        student.grade = data.grade
    if data.score_a is not None:
        student.score_a = data.score_a
    if data.score_b is not None:
        student.score_b = data.score_b
    if data.score_c is not None:
        student.score_c = data.score_c
    if data.score_d is not None:
        student.score_d = data.score_d
    if data.interests is not None:
        student.interests = data.interests
    student.updated_at = datetime.now()
    db.commit()
    return {"message": "更新成功"}


# ============ 分数计算 ============
@router.get("/score-calc", response_model=ScoreCalcResponse)
def score_calc(student_id: str, db: Session = Depends(get_db)):
    """计算加权总分"""
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="用户不存在")
    total = (
        student.score_a * 0.35
        + student.score_b * 0.30
        + student.score_c * 0.20
        + student.score_d * 0.15
    )
    target = student.score_target or 80
    gap = target - total
    return ScoreCalcResponse(
        total_score=round(total, 2),
        score_a=student.score_a,
        score_b=student.score_b,
        score_c=student.score_c,
        score_d=student.score_d,
        target=target,
        gap=round(gap, 2),
    )


# ============ 提醒 ============
@router.post("/reminder-set", response_model=ReminderResponse)
def set_reminder(data: ReminderSetRequest, db: Session = Depends(get_db)):
    """设置活动提醒"""
    remind_at = data.event_time - timedelta(hours=data.remind_before_hours)
    if remind_at < datetime.now():
        raise HTTPException(status_code=400, detail="提醒时间不能早于当前时间")
    
    reminder = Reminder(
        student_id=data.student_id,
        activity_name=data.activity_name,
        activity_id=data.activity_id,
        event_time=data.event_time,
        remind_at=remind_at,
        remind_before_hours=data.remind_before_hours,
    )
    db.add(reminder)
    db.commit()
    db.refresh(reminder)

    # 注册定点推送（APScheduler date job → 到点发QQ邮件）
    schedule_reminder(reminder.id, remind_at)

    return ReminderResponse(
        id=reminder.id,
        student_id=reminder.student_id,
        activity_name=reminder.activity_name,
        event_time=reminder.event_time,
        remind_at=reminder.remind_at,
        is_reminded=reminder.is_reminded,
    )


@router.get("/reminders")
def get_reminders(student_id: str, db: Session = Depends(get_db)):
    """获取提醒列表"""
    reminders = db.query(Reminder).filter(Reminder.student_id == student_id).order_by(Reminder.remind_at).all()
    return [
        {
            "id": r.id,
            "activity_name": r.activity_name,
            "event_time": r.event_time.isoformat() if r.event_time else None,
            "remind_at": r.remind_at.isoformat() if r.remind_at else None,
            "is_reminded": r.is_reminded,
        }
        for r in reminders
    ]


@router.delete("/reminders/{reminder_id}")
def cancel_reminder(reminder_id: int, db: Session = Depends(get_db)):
    """取消提醒"""
    reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not reminder:
        raise HTTPException(status_code=404, detail="提醒不存在")
    db.delete(reminder)
    db.commit()

    # 移除已注册的推送 job
    cancel_reminder_job(reminder_id)

    return {"message": "已取消"}
