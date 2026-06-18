from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import entry, tool_activity, student_admin, admin_activity, stats, dify_chat
from app.services.push_service import start_scheduler, restore_pending_reminders

# 自动创建表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="综测服务智能体 - API", version="1.0.0")

# CORS 允许前端跨域调用
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(entry.router)
app.include_router(tool_activity.router)
app.include_router(student_admin.router)
app.include_router(admin_activity.router)
app.include_router(stats.router)
app.include_router(dify_chat.router)


@app.on_event("startup")
def on_startup():
    """启动时初始化推送调度器并恢复未触发的提醒"""
    start_scheduler()
    restore_pending_reminders()


@app.get("/")
def root():
    return {"message": "综测服务智能体 API 运行中", "docs": "/docs"}
