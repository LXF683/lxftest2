"""
推送服务 — 使用 APScheduler + SMTP 发送邮件提醒
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from app.config import settings
from app.database import SessionLocal
from app.models.reminder import Reminder
from app.models.student import Student

# 全局 BackgroundScheduler 单例（后台线程，兼容同步路由）
scheduler = BackgroundScheduler()


def _send_email(to_email: str, subject: str, body: str):
    """通过 SMTP 发送邮件"""
    if not settings.SMTP_HOST or not settings.SMTP_USER:
        return  # 未配置 SMTP 时跳过

    msg = MIMEMultipart()
    msg["From"] = settings.SMTP_USER
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain", "utf-8"))

    try:
        if settings.SMTP_USE_SSL:
            server = smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT, timeout=10)
        else:
            server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=10)
            server.starttls()

        server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        server.sendmail(settings.SMTP_USER, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"[push] 邮件发送失败: {e}")
        return False


def _build_reminder_email(student_id: str, activity_name: str, event_time: datetime, remind_at: datetime):
    """构建提醒邮件内容"""
    event_str = event_time.strftime("%Y年%m月%d日 %H:%M") if event_time else "待定"
    remind_str = remind_at.strftime("%Y年%m月%d日 %H:%M") if remind_at else "待定"

    subject = f"【综测提醒】{activity_name} 即将开始"

    body = f"""同学你好，

你设置的综测活动提醒：

  活动名称：{activity_name}
  活动时间：{event_str}
  提醒时间：{remind_str}

请按时参加活动，不要忘记哦！

——
综测服务智能体
自动发送，请勿回复"""

    return subject, body


def _execute_reminder(reminder_id: int):
    """到点执行：发邮件 + 标记已提醒"""
    db = SessionLocal()
    try:
        reminder = db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder or reminder.is_reminded:
            return  # 已处理或已删除

        # 用学生的 QQ 号构造收件邮箱（而非学号）
        student = db.query(Student).filter(Student.student_id == reminder.student_id).first()
        if student and student.qq:
            to_email = f"{student.qq}@qq.com"
        else:
            to_email = f"{reminder.student_id}@qq.com"  # 兜底

        subject, body = _build_reminder_email(
            student_id=reminder.student_id,
            activity_name=reminder.activity_name,
            event_time=reminder.event_time,
            remind_at=reminder.remind_at,
        )

        success = _send_email(to_email, subject, body)

        if success:
            reminder.is_reminded = True
            db.commit()
            print(f"[push] 提醒已发送: reminder_id={reminder_id}, to={to_email}")
    except Exception as e:
        print(f"[push] 执行提醒失败: {e}")
        db.rollback()
    finally:
        db.close()


def schedule_reminder(reminder_id: int, remind_at: datetime):
    """设置提醒后调用：注册 APScheduler date job"""
    if remind_at <= datetime.now():
        return  # 提醒时间已过，不注册

    job_id = f"reminder_{reminder_id}"
    scheduler.add_job(
        _execute_reminder,
        "date",
        run_date=remind_at,
        args=[reminder_id],
        id=job_id,
        replace_existing=True,
    )
    print(f"[push] 已注册提醒 job: {job_id} at {remind_at}")


def cancel_reminder_job(reminder_id: int):
    """取消提醒后调用：移除 APScheduler job"""
    job_id = f"reminder_{reminder_id}"
    try:
        scheduler.remove_job(job_id)
        print(f"[push] 已取消提醒 job: {job_id}")
    except Exception:
        pass  # job 可能已执行完毕


def restore_pending_reminders():
    """服务启动时调用：恢复未触发和已过期的提醒 job"""
    db = SessionLocal()
    try:
        now = datetime.now()
        pending = (
            db.query(Reminder)
            .filter(Reminder.is_reminded == False)
            .filter(Reminder.remind_at > now)
            .all()
        )
        for r in pending:
            schedule_reminder(r.id, r.remind_at)
        print(f"[push] 已恢复 {len(pending)} 条待触发提醒")

        # 处理已经过期的提醒（直接补发）
        expired = (
            db.query(Reminder)
            .filter(Reminder.is_reminded == False)
            .filter(Reminder.remind_at <= now)
            .all()
        )
        for r in expired:
            print(f"[push] 补发已过期提醒: reminder_id={r.id}, remind_at={r.remind_at}")
            _execute_reminder(r.id)
    finally:
        db.close()


def start_scheduler():
    """启动 BackgroundScheduler"""
    if not scheduler.running:
        scheduler.start()
        print("[push] BackgroundScheduler 已启动")
