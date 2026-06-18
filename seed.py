"""
模拟数据种子脚本
在 SQLite 数据库初始化后自动填充模拟数据
"""
from app.database import SessionLocal, Base, engine
from app.models.student import Student
from app.models.activity import Activity
from app.models.reminder import Reminder
from app.models.review import Review
from datetime import datetime, timedelta

# 确保表已创建
Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()
    try:
        # 如果已有数据则跳过
        if db.query(Student).count() > 0:
            print("数据库已有数据，跳过种子")
            return

        # ===== 学生 =====
        students = [
            Student(student_id="2024001", name="张三", grade="大二", qq="12345678",
                    score_a=65, score_b=50, score_c=12, score_d=20,
                    score_target=80, interests="D类实践,B类竞赛", role=1, is_new_user=False),
            Student(student_id="2024002", name="李四", grade="大二", qq="23456789",
                    score_a=70, score_b=60, score_c=30, score_d=15,
                    score_target=80, interests="C类体育,A类思想品德", role=1, is_new_user=False),
            Student(student_id="2024003", name="王五", grade="大三", qq="34567890",
                    score_a=50, score_b=70, score_c=5, score_d=40,
                    score_target=80, interests="D类实践", role=1, is_new_user=False),
            Student(student_id="stuadmin1", name="陈明", grade="大三", qq="45678901",
                    score_a=60, score_b=55, score_c=20, score_d=25,
                    score_target=80, interests="B类竞赛,D类实践", role=3, is_new_user=False),
            Student(student_id="stuadmin2", name="林红", grade="大四", qq="56789012",
                    score_a=80, score_b=65, score_c=40, score_d=30,
                    score_target=90, interests="A类思想品德,C类体育", role=3, is_new_user=False),
        ]
        db.add_all(students)
        db.commit()

        # ===== 活动 =====
        now = datetime.now()
        activities = [
            # 已通过 / 报名中
            Activity(title="程序设计大赛", category="B", organizer="计算机学院", target_grade="大二,大三",
                     apply_start=now - timedelta(days=5), apply_end=now + timedelta(days=10),
                     event_start=now + timedelta(days=15), event_end=now + timedelta(days=16),
                     credit_hours=4, score_value=8, location="教学楼A301",
                     description="ACM程序设计竞赛", current_status="已通过", submitted_by="stuadmin1",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=3)),
            Activity(title="社区义务支教", category="D", organizer="青年志愿者协会", target_grade="全年级",
                     apply_start=now - timedelta(days=3), apply_end=now + timedelta(days=2),
                     event_start=now + timedelta(days=4), event_end=now + timedelta(days=4),
                     credit_hours=3, score_value=5, location="阳光社区",
                     description="周末社区支教活动", current_status="已通过", submitted_by="stuadmin1",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=2)),
            Activity(title="敬老院志愿服务", category="D", organizer="学生会", target_grade="大一,大二",
                     apply_start=now - timedelta(days=7), apply_end=now + timedelta(days=5),
                     event_start=now + timedelta(days=6), event_end=now + timedelta(days=6),
                     credit_hours=2, score_value=3, location="夕阳红敬老院",
                     description="敬老爱老志愿服务", current_status="报名中", submitted_by="stuadmin2",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=1)),
            Activity(title="英语演讲比赛", category="B", organizer="外语学院", target_grade="全年级",
                     apply_start=now - timedelta(days=2), apply_end=now + timedelta(days=1),
                     event_start=now + timedelta(days=3), event_end=now + timedelta(days=3),
                     credit_hours=3, score_value=6, location="报告厅",
                     description="英语口语演讲比赛", current_status="已通过", submitted_by="stuadmin2",
                     reviewed_by="admin", reviewed_at=now - timedelta(hours=12)),
            Activity(title="校园摄影展", category="C", organizer="艺术学院", target_grade="全年级",
                     apply_start=now - timedelta(days=1), apply_end=now + timedelta(days=14),
                     event_start=now + timedelta(days=20), event_end=now + timedelta(days=27),
                     credit_hours=2, score_value=4, location="图书馆一楼展厅",
                     description="校园主题摄影作品展", current_status="已通过", submitted_by="stuadmin1",
                     reviewed_by="admin", reviewed_at=now - timedelta(hours=6)),
            Activity(title="羽毛球联赛", category="C", organizer="体育部", target_grade="全年级",
                     apply_start=now - timedelta(days=4), apply_end=now + timedelta(days=8),
                     event_start=now + timedelta(days=10), event_end=now + timedelta(days=12),
                     credit_hours=3, score_value=5, location="体育馆",
                     description="校园羽毛球联赛", current_status="报名中", submitted_by="stuadmin2"),
            # 待审核
            Activity(title="数学建模培训", category="B", organizer="数学学院", target_grade="大二,大三",
                     apply_start=now, apply_end=now + timedelta(days=20),
                     event_start=now + timedelta(days=25), event_end=now + timedelta(days=26),
                     credit_hours=6, score_value=10, location="教学楼B205",
                     description="数学建模赛前培训", current_status="待审核", submitted_by="stuadmin1"),
            Activity(title="三下乡社会实践", category="D", organizer="校团委", target_grade="大一,大二,大三",
                     apply_start=now + timedelta(days=5), apply_end=now + timedelta(days=30),
                     event_start=now + timedelta(days=35), event_end=now + timedelta(days=42),
                     credit_hours=8, score_value=8, location="贵州省黔东南州",
                     description="暑期三下乡支教", current_status="待审核", submitted_by="stuadmin2"),
            Activity(title="思政专题讲座", category="A", organizer="马克思主义学院", target_grade="全年级",
                     apply_start=now - timedelta(days=1), apply_end=now + timedelta(days=5),
                     event_start=now + timedelta(days=7), event_end=now + timedelta(days=7),
                     credit_hours=2, score_value=5, location="大礼堂",
                     description="新时代青年思政讲座", current_status="待审核", submitted_by="stuadmin1"),
            Activity(title="校园歌手大赛", category="C", organizer="文艺部", target_grade="全年级",
                     apply_start=now - timedelta(days=6), apply_end=now + timedelta(days=1),
                     event_start=now + timedelta(hours=6), event_end=now + timedelta(hours=10),
                     credit_hours=2, score_value=4, location="学生活动中心",
                     description="年度校园歌手大赛", current_status="报名中", submitted_by="stuadmin2",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=2)),
            Activity(title="三好学生评选", category="A", organizer="学工处", target_grade="全年级",
                     apply_start=now - timedelta(days=10), apply_end=now - timedelta(days=1),
                     event_start=now - timedelta(days=1), event_end=now,
                     credit_hours=0, score_value=10, location="线上申报",
                     description="年度三好学生评选", current_status="已结束", submitted_by="admin",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=5)),
            Activity(title="创新创业大赛", category="B", organizer="创新创业学院", target_grade="大三,大四",
                     apply_start=now - timedelta(days=15), apply_end=now - timedelta(days=5),
                     event_start=now - timedelta(days=3), event_end=now - timedelta(days=2),
                     credit_hours=4, score_value=10, location="创新创业中心",
                     description="大学生创新创业大赛", current_status="已结束", submitted_by="stuadmin1",
                     reviewed_by="admin", reviewed_at=now - timedelta(days=10)),
            Activity(title="心理健康讲座", category="C", organizer="心理咨询中心", target_grade="大一,大二",
                     apply_start=now + timedelta(days=3), apply_end=now + timedelta(days=10),
                     event_start=now + timedelta(days=12), event_end=now + timedelta(days=12),
                     credit_hours=2, score_value=3, location="心理中心报告厅",
                     description="大学生心理健康专题讲座", current_status="待审核", submitted_by="stuadmin2"),
            Activity(title="植树节志愿活动", category="D", organizer="环保协会", target_grade="全年级",
                     apply_start=now + timedelta(days=1), apply_end=now + timedelta(days=7),
                     event_start=now + timedelta(days=8), event_end=now + timedelta(days=8),
                     credit_hours=3, score_value=4, location="校园后山",
                     description="植树节植树志愿活动", current_status="待审核", submitted_by="stuadmin1"),
            Activity(title="校运会", category="C", organizer="体育部", target_grade="全年级",
                     apply_start=now + timedelta(days=10), apply_end=now + timedelta(days=25),
                     event_start=now + timedelta(days=30), event_end=now + timedelta(days=32),
                     credit_hours=4, score_value=6, location="田径场",
                     description="年度校运会", current_status="待审核", submitted_by="stuadmin2"),
        ]
        db.add_all(activities)
        db.commit()

        # ===== 提醒 =====
        reminders = [
            Reminder(student_id="2024001", activity_name="校园歌手大赛",
                     event_time=now + timedelta(hours=6),
                     remind_at=now + timedelta(hours=4), is_reminded=False),
            Reminder(student_id="2024001", activity_name="英语演讲比赛",
                     event_time=now + timedelta(days=3),
                     remind_at=now + timedelta(days=1), is_reminded=False),
            Reminder(student_id="2024002", activity_name="程序设计大赛",
                     event_time=now + timedelta(days=15),
                     remind_at=now + timedelta(days=13), is_reminded=False),
        ]
        db.add_all(reminders)
        db.commit()

        # ===== 审批记录 =====
        reviews = [
            Review(activity_id=1, submitted_by="stuadmin1", reviewed_by="admin",
                   action="approve", comment="活动安排合理，同意通过"),
            Review(activity_id=2, submitted_by="stuadmin1", reviewed_by="admin",
                   action="approve", comment="志愿服务项目，支持"),
            Review(activity_id=3, submitted_by="stuadmin2", reviewed_by="admin",
                   action="approve", comment="敬老活动有意义"),
            Review(activity_id=4, submitted_by="stuadmin2", reviewed_by="admin",
                   action="approve", comment=""),
            Review(activity_id=5, submitted_by="stuadmin1", reviewed_by="admin",
                   action="approve", comment="摄影展丰富校园文化"),
        ]
        db.add_all(reviews)
        db.commit()

        print(f"种子数据已写入: {db.query(Student).count()} 学生, "
              f"{db.query(Activity).count()} 活动, "
              f"{db.query(Reminder).count()} 提醒, "
              f"{db.query(Review).count()} 审批记录")

    except Exception as e:
        print(f"种子数据写入失败: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
