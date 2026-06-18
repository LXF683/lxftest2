from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import httpx
from app.config import settings

router = APIRouter(prefix="/api/dify", tags=["Dify Chat"])


class ChatRequest(BaseModel):
    query: str
    student_id: str
    student_name: str = "学生"
    grade: str = "大二"
    score_a: float = 50
    score_b: float = 50
    score_c: float = 0
    score_d: float = 0
    total_score: float = 0
    target_score: float = 80
    interests: str = "D类实践,B类竞赛"
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    conversation_id: str


@router.post("/chat", response_model=ChatResponse)
async def dify_chat(req: ChatRequest):
    """调用 Dify Chatflow API 进行对话"""
    if not settings.DIFY_API_KEY or not settings.DIFY_BASE_URL:
        raise HTTPException(status_code=500, detail="Dify 未配置")

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            body = {
                "query": req.query,
                "user": req.student_id,
                "response_mode": "blocking",
                "conversation_id": req.conversation_id or "",
                "inputs": {
                    "student_id": req.student_id,
                    "student_name": req.student_name,
                    "grade": req.grade,
                    "score_a": str(req.score_a),
                    "score_b": str(req.score_b),
                    "score_c": str(req.score_c),
                    "score_d": str(req.score_d),
                    "total_score": str(req.total_score),
                    "target_score": str(req.target_score),
                    "intersets": req.interests,
                },
            }
            resp = await client.post(
                f"{settings.DIFY_BASE_URL}/chat-messages",
                json=body,
                headers={"Authorization": f"Bearer {settings.DIFY_API_KEY}"},
            )
            if resp.status_code != 200:
                raise HTTPException(
                    status_code=resp.status_code,
                    detail=f"Dify API 错误: {resp.text}",
                )
            data = resp.json()
            return ChatResponse(
                answer=data.get("answer", ""),
                conversation_id=data.get("conversation_id", ""),
            )
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Dify 响应超时")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Dify 调用失败: {str(e)}")
