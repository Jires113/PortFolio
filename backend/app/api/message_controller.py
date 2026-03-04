from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional, Dict, Any
from datetime import datetime

from app.db.session import get_db
from app.services.message_service import MessageService
from app.schemas.message import MessageCreate, MessageUpdate, Message

router = APIRouter(prefix="/messages", tags=["messages"])


def get_message_service(db: AsyncSession = Depends(get_db)):
    return MessageService(db)


@router.get("/{message_id}", response_model=Message)
async def get_message_by_id(
    message_id: int,
    service: MessageService = Depends(get_message_service),
):
    msg = await service.get_by_id(message_id)
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")
    return msg


@router.get("/by-session/{session_id}", response_model=List[Message])
async def list_messages_by_session(
    session_id: int,
    limit: int = 100,
    offset: int = 0,
    order: str = "asc",
    service: MessageService = Depends(get_message_service),
):
    return await service.get_by_session(session_id, limit=limit, offset=offset, order=order)


@router.post("", response_model=Message)
async def create_message(
    body: MessageCreate,
    service: MessageService = Depends(get_message_service),
):
    data = body.model_dump()
    return await service.repository.create(**data)


@router.get("/by-session/{session_id}/last", response_model=Optional[Message])
async def get_last_message(
    session_id: int,
    service: MessageService = Depends(get_message_service),
):
    return await service.get_last(session_id)


@router.get("/by-session/{session_id}/stats", response_model=Dict[str, Any])
async def get_conversation_stats(
    session_id: int,
    service: MessageService = Depends(get_message_service),
):
    return await service.get_conversation_stats(session_id)


@router.get("/by-date-range", response_model=List[Message])
async def get_messages_by_date_range(
    start_date: datetime,
    end_date: datetime,
    service: MessageService = Depends(get_message_service),
):
    return await service.get_by_date_range(start_date, end_date)
