from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List, Dict, Any

from app.db.session import get_db
from app.services.chat_service import ChatSessionService

router = APIRouter(prefix="/chat-sessions", tags=["chat-sessions"])


def get_chat_service(db: AsyncSession = Depends(get_db)):
    return ChatSessionService(db)


@router.post("", response_model=Dict[str, Any])
async def create_chat_session(service: ChatSessionService = Depends(get_chat_service)):
    session = await service.create()
    return {"id": session.id, "created_at": session.created_at}


@router.get("", response_model=List[Dict[str, Any]])
async def list_chat_sessions(
    limit: int = 50,
    offset: int = 0,
    service: ChatSessionService = Depends(get_chat_service),
):
    sessions = await service.get_all(limit=limit, offset=offset)
    return [{"id": s.id, "created_at": s.created_at} for s in sessions]


@router.get("/{session_id}", response_model=Dict[str, Any])
async def get_chat_session(
    session_id: int,
    with_messages: bool = False,
    service: ChatSessionService = Depends(get_chat_service),
):
    if with_messages:
        session = await service.get_with_messages(session_id)
    else:
        session = await service.get_by_id(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")
    return {"id": session.id, "created_at": session.created_at, "messages": getattr(session, "messages", None)}


@router.get("/stats/summary", response_model=Dict[str, Any])
async def get_chat_stats(service: ChatSessionService = Depends(get_chat_service)):
    return await service.get_statistics()


@router.delete("/cleanup", response_model=Dict[str, int])
async def delete_old_sessions(
    days: int = 30,
    service: ChatSessionService = Depends(get_chat_service),
):
    deleted = await service.delete_old(days)
    return {"deleted": deleted}

