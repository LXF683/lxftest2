from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.student import Student
from app.schemas import EntryRequest, EntryResponse

router = APIRouter(prefix="/api", tags=["入口"])


@router.post("/entry", response_model=EntryResponse)
def entry(data: EntryRequest, db: Session = Depends(get_db)):
    """
    入口接口 — role 三分支 + is_new_user 判断
    
    学号规则:
      - "admin" 开头 → role=2 (管理员)
      - "stuadmin" 开头 → role=3 (学生管理员)
      - 其他 → role=1 (普通学生)
    """
    student_id = data.student_id.strip()

    # 根据学号前缀判断角色
    if student_id.lower() == "admin":
        role = 2
    elif student_id.lower().startswith("stuadmin"):
        role = 3
    else:
        role = 1

    # 查找或创建学生
    student = db.query(Student).filter(Student.student_id == student_id).first()

    if student is None:
        # 首次登录：创建新记录
        interests_str = ",".join(data.interests) if data.interests else None
        student = Student(
            student_id=student_id,
            name=student_id,  # 默认为学号，后续可修改
            grade=data.grade,
            qq=data.qq,
            score_a=data.score_a or 50,
            score_b=data.score_b or 50,
            score_c=data.score_c or 0,
            score_d=data.score_d or 0,
            interests=interests_str,
            role=role,
            is_new_user=True,
        )
        db.add(student)
        db.commit()
        db.refresh(student)
    else:
        # 已存在：更新 QQ 和 ABCD 分数（如果是首次登录）
        if student.is_new_user:
            student.qq = data.qq
            student.score_a = data.score_a or student.score_a
            student.score_b = data.score_b or student.score_b
            student.score_c = data.score_c or student.score_c
            student.score_d = data.score_d or student.score_d
            if data.grade:
                student.grade = data.grade
            if data.interests:
                student.interests = ",".join(data.interests)
            student.is_new_user = False
            db.commit()

    # 根据角色决定跳转页面
    if role == 2:
        redirect = "/admin"
    elif role == 3:
        redirect = "/student-admin"
    else:
        redirect = "/student"

    return EntryResponse(
        student_id=student.student_id,
        name=student.name or student_id,
        role=student.role,
        is_new_user=student.is_new_user,
        redirect=redirect,
    )
