import httpx
from app.config import settings
from app.models.activity import Activity


async def sync_activity_to_kb(activity: Activity):
    """实时同步活动到 Dify KB-2（活动库）"""
    if not settings.DIFY_API_KEY or not settings.DIFY_BASE_URL:
        return  # 未配置Dify时静默跳过

    try:
        async with httpx.AsyncClient() as client:
            await client.post(
                f"{settings.DIFY_BASE_URL}/datasets/kb2/documents",
                json={
                    "title": activity.title,
                    "content": f"{activity.title} | {activity.category} | {activity.organizer} | {activity.score_value}分 | {activity.location}",
                },
                headers={"Authorization": f"Bearer {settings.DIFY_API_KEY}"},
                timeout=10,
            )
    except Exception:
        pass  # 静默处理


async def delete_from_kb(activity_id: int):
    """从 Dify KB-2 移除活动"""
    if not settings.DIFY_API_KEY or not settings.DIFY_BASE_URL:
        return

    try:
        async with httpx.AsyncClient() as client:
            await client.delete(
                f"{settings.DIFY_BASE_URL}/datasets/kb2/documents/{activity_id}",
                headers={"Authorization": f"Bearer {settings.DIFY_API_KEY}"},
                timeout=10,
            )
    except Exception:
        pass
