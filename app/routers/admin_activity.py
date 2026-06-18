from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.activity import Activity
from app.models.student import Student
from app.models.review import Review
from app.schemas import (
    ActivityCreate, ActivityResponse, ActivityUpdate,
    ApproveRequest, RejectRequest
)
from app.services.dify_sync import sync_activity_to_kb, delete_from_kb

router = APIRouter(prefix="/api/admin", tags=["管理端"])


# ============ 待审核列表 ============
@router.get("/activities/pending")
def get_pending_activities(db: Session = Depends(get_db)):
    """获取待审核活动列表"""
    activities = (
        db.query(Activity)
        .filter(Activity.current_status == "待审核")
        .order_by(Activity.created_at.desc())
        .all()
    )
    return [
        {
            "id": a.id,
            "title": a.title,
            "category": a.category,
            "score_value": a.score_value,
            "organizer": a.organizer,
            "target_grade": a.target_grade,
            "capacity": a.capacity,
            "location": a.location,
            "description": a.description,
            "notes": a.notes,
            "submitted_by": a.submitted_by,
            "created_at": a.created_at.isoformat() if a.created_at else None,
        }
        for a in activities
    ]


# ============ 审批 ============
@router.post("/activities/{activity_id}/approve")
def approve_activity(
    activity_id: int,
    data: ApproveRequest,
    db: Session = Depends(get_db)
):
    """管理员通过活动 → status=已通过 + 实时同步KB-2"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    
    activity.current_status = "已通过"
    activity.reviewed_by = data.reviewed_by
    activity.review_comment = data.comment
    activity.reviewed_at = datetime.now()
    db.commit()
    
    # 写入审批记录
    review = Review(
        activity_id=activity_id,
        submitted_by=activity.submitted_by,
        reviewed_by=data.reviewed_by,
        action="approve",
        comment=data.comment,
    )
    db.add(review)
    db.commit()
    
    # 实时同步KB-2
    sync_activity_to_kb(activity)
    
    return {"message": "已通过", "activity_id": activity_id}


@router.post("/activities/{activity_id}/reject")
def reject_activity(
    activity_id: int,
    data: RejectRequest,
    db: Session = Depends(get_db)
):
    """管理员驳回活动 → status=已驳回 + 填写原因"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    
    activity.current_status = "已驳回"
    activity.reviewed_by = data.reviewed_by
    activity.review_comment = data.comment
    activity.reviewed_at = datetime.now()
    db.commit()
    
    # 写入审批记录
    review = Review(
        activity_id=activity_id,
        submitted_by=activity.submitted_by,
        reviewed_by=data.reviewed_by,
        action="reject",
        comment=data.comment,
    )
    db.add(review)
    db.commit()
    
    return {"message": "已驳回", "activity_id": activity_id}


# ============ CRUD ============
@router.get("/activities")
def get_activities(
    keyword: Optional[str] = None,
    category: Optional[str] = None,
    status_filter: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
    db: Session = Depends(get_db)
):
    """查询活动（支持筛选+分页）"""
    query = db.query(Activity)
    if keyword:
        query = query.filter(Activity.title.ilike(f"%{keyword}%"))
    if category:
        query = query.filter(Activity.category == category)
    if status_filter:
        query = query.filter(Activity.current_status == status_filter)
    
    total = query.count()
    activities = query.order_by(Activity.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": [
            {
                "id": a.id,
                "title": a.title,
                "category": a.category,
                "organizer": a.organizer,
                "target_grade": a.target_grade,
                "score_value": a.score_value,
                "credit_hours": a.credit_hours,
                "current_status": a.current_status,
                "apply_start": a.apply_start.isoformat() if a.apply_start else None,
                "apply_end": a.apply_end.isoformat() if a.apply_end else None,
                "event_start": a.event_start.isoformat() if a.event_start else None,
                "event_end": a.event_end.isoformat() if a.event_end else None,
                "location": a.location,
                "description": a.description,
                "notes": a.notes,
                "capacity": a.capacity,
                "created_at": a.created_at.isoformat() if a.created_at else None,
            }
            for a in activities
        ]
    }


@router.post("/activities", response_model=ActivityResponse)
def admin_publish_activity(
    data: ActivityCreate,
    reviewed_by: str,
    db: Session = Depends(get_db)
):
    """管理员直接发布活动（跳过审批）"""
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
        current_status="已通过",
        submitted_by=reviewed_by,
        reviewed_by=reviewed_by,
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)
    
    sync_activity_to_kb(activity)
    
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


@router.put("/activities/{activity_id}")
def update_activity(
    activity_id: int,
    data: ActivityUpdate,
    db: Session = Depends(get_db)
):
    """修改活动"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(activity, key, value)
    
    db.commit()
    sync_activity_to_kb(activity)
    return {"message": "已更新"}


@router.delete("/activities/{activity_id}")
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    """删除活动"""
    activity = db.query(Activity).filter(Activity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    
    db.delete(activity)
    db.commit()
    delete_from_kb(activity_id)
    return {"message": "已删除"}


@router.post("/activities/batch-delete")
def batch_delete_activities(
    activity_ids: List[int],
    db: Session = Depends(get_db)
):
    """批量删除活动"""
    count = db.query(Activity).filter(Activity.id.in_(activity_ids)).delete(synchronize_session=False)
    db.commit()
    for aid in activity_ids:
        delete_from_kb(aid)
    return {"message": f"已删除 {count} 条活动"}
