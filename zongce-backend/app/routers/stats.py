from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.database import get_db
from app.models.activity import Activity
from app.models.reminder import Reminder
from app.models.student import Student

router = APIRouter(prefix="/api/stats", tags=["统计卡片"])


@router.get("/overview")
def get_stats_overview(student_id: str, db: Session = Depends(get_db)):
    """
    4张统计卡片数据
    - 卡片1: 近3日新增活动
    - 卡片2: 即将截止活动
    - 卡片3: 综测活动建议
    - 卡片4: 活动提醒
    """
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if not student:
        return {"cards": [], "total_score": 0}

    now = datetime.now()
    three_days_ago = now - timedelta(days=3)

    # 卡片1: 近3日新增
    recent_activities = (
        db.query(Activity)
        .filter(Activity.created_at >= three_days_ago)
        .filter(Activity.current_status.in_(["已通过", "报名中", "进行中"]))
        .all()
    )

    # 卡片2: 即将截止
    upcoming = (
        db.query(Activity)
        .filter(Activity.apply_end >= now)
        .filter(Activity.apply_end <= now + timedelta(days=7))
        .filter(Activity.current_status.in_(["报名中", "进行中"]))
        .order_by(Activity.apply_end)
        .all()
    )

    # 卡片3: 综测建议（找最低分维度对应活动）
    scores = {
        "A": student.score_a,
        "B": student.score_b,
        "C": student.score_c,
        "D": student.score_d,
    }
    weakest = min(scores, key=scores.get)
    suggested = (
        db.query(Activity)
        .filter(Activity.category == weakest)
        .filter(Activity.current_status.in_(["报名中", "进行中"]))
        .limit(3)
        .all()
    )

    # 卡片4: 活动提醒
    reminders = (
        db.query(Reminder)
        .filter(Reminder.student_id == student_id)
        .filter(Reminder.is_reminded == False)
        .all()
    )

    return {
        "cards": {
            "recent_count": len(recent_activities),
            "recent_items": [
                {"title": a.title, "category": a.category, "score_value": a.score_value}
                for a in recent_activities[:5]
            ],
            "upcoming_count": len(upcoming),
            "upcoming_items": [
                {
                    "title": a.title,
                    "apply_end": a.apply_end.isoformat() if a.apply_end else None,
                    "hours_left": int((a.apply_end - now).total_seconds() / 3600) if a.apply_end else None,
                }
                for a in upcoming[:5]
            ],
            "suggestion_category": weakest,
            "suggestion_items": [
                {"title": a.title, "score_value": a.score_value, "location": a.location}
                for a in suggested
            ],
            "reminder_count": len(reminders),
            "reminder_items": [
                {"activity_name": r.activity_name, "event_time": r.event_time.isoformat() if r.event_time else None}
                for r in reminders[:5]
            ],
        },
        "total_score": round(
            student.score_a * 0.35 + student.score_b * 0.30 + student.score_c * 0.20 + student.score_d * 0.15, 2
        ),
    }
