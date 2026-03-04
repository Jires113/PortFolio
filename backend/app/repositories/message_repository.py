from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime

from app.repositories.base import BaseRepository
from app.models.message import Message


class MessageRepository(BaseRepository[Message]):
    def __init__(self, db: AsyncSession):
        super().__init__(Message, db)

    async def list_by_session(
        self,
        chat_session_id: int,
        limit: int = 100,
        offset: int = 0,
        order: str = "asc",  # "asc" ou "desc"
    ) -> List[Message]:
        """Liste les messages d'une session."""
        order_by = "created_at" if order == "asc" else "-created_at"
        return await self.get_all(
            skip=offset,
            limit=limit,
            order_by=order_by,
            chat_session_id=chat_session_id,
        )

    async def get_last_message(self, session_id: int) -> Optional[Message]:
        """Récupère le dernier message d'une session."""
        query = (
            select(Message)
            .where(Message.chat_session_id == session_id)
            .order_by(Message.created_at.desc())
            .limit(1)
        )
        result = await self.db.execute(query)
        return result.scalars().first()

    async def count_messages_in_session(self, session_id: int) -> int:
        """Compte le nombre de messages dans une session."""
        return await self.count(chat_session_id=session_id)

    async def get_messages_by_date_range(
        self, 
        start_date: datetime, 
        end_date: datetime
    ) -> List[Message]:
        """Récupère les messages dans une plage de dates."""
        query = (
            select(Message)
            .where(Message.created_at.between(start_date, end_date))
            .order_by(Message.created_at)
        )
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_conversation_stats(self, session_id: int) -> dict:
        """Statistiques sur une conversation."""
        user_count = await self.count(chat_session_id=session_id, role="user")
        bot_count = await self.count(chat_session_id=session_id, role="bot")
        
        # Durée de la conversation (dernier message - premier message)
        first_msg = await self.list_by_session(session_id, limit=1, order="asc")
        last_msg = await self.list_by_session(session_id, limit=1, order="desc")
        
        duration = None
        if first_msg and last_msg:
            duration = (last_msg[0].created_at - first_msg[0].created_at).total_seconds()
        
        return {
            "total_messages": user_count + bot_count,
            "user_messages": user_count,
            "bot_messages": bot_count,
            "duration_seconds": duration
        }