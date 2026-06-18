from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import httpx
import re
from app.config import settings

router = APIRouter(prefix="/api/dify", tags=["Dify Chat"])


def filter_thinking(text: str) -> str:
    """过滤掉LLM的思考过程，只保留最终答案"""
    if not text:
        return text
    
    # 1. 移除 <think>...</think> 标签及其内容
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    
    # 2. 移除类似"我们被问到..."、"我需要..."等思考性语句
    # 查找最终答案的开始位置（通常在"以下"、"根据"等关键词之后）
    answer_patterns = [
        r'(以下是[查询|找][到的|到].*?：)',
        r'(根据你的情况.*?：)',
        r'(推荐你参加.*?：)',
        r'(当前可报名活动)',
    ]
    
    for pattern in answer_patterns:
        match = re.search(pattern, text)
        if match:
            # 只保留匹配到的内容及其之后的部分
            text = text[match.start():]
            break
    
    # 3. 清理多余空行
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    text = '\n'.join(lines)
    
    # 4. 去除重复内容（如果同一段内容重复出现）
    # 检测是否存在重复块
    parts = text.split('根据查询结果')
    if len(parts) > 2:
        # 存在重复，只保留第一次出现的内容
        text = '根据查询结果' + parts[1]
    
    # 5. 清理多余空行（再次）
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    text = '\n'.join(lines)
    
    return text.strip()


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
    target_score: float = 100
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
            # 构建请求头
            headers = {"Authorization": f"Bearer {settings.DIFY_API_KEY}"}
            # 如果配置了 JWT Token，也添加到请求头
            if settings.DIFY_TOKEN:
                headers["Authorization"] = f"Bearer {settings.DIFY_TOKEN}"

            resp = await client.post(
                f"{settings.DIFY_BASE_URL}/chat-messages",
                json=body,
                headers=headers,
            )
            if resp.status_code != 200:
                raise HTTPException(
                    status_code=resp.status_code,
                    detail=f"Dify API 错误: {resp.text}",
                )
            data = resp.json()
            raw_answer = data.get("answer", "")
            # 过滤思考过程
            clean_answer = filter_thinking(raw_answer)
            return ChatResponse(
                answer=clean_answer,
                conversation_id=data.get("conversation_id", ""),
            )
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Dify 响应超时")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Dify 调用失败: {str(e)}")
