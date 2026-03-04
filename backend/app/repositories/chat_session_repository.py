from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete, func
from sqlalchemy.orm import selectinload
from datetime import datetime, timedelta

from app.repositories.base import BaseRepository
from app.models.chat_session import ChatSession
from app.models.message import Message


class ChatSessionRepository(BaseRepository[ChatSession]):
    def __init__(self, db: AsyncSession):
        super().__init__(ChatSession, db)

    async def create_session(self) -> ChatSession:
        """Crée une nouvelle session de chat."""
        return await self.create()

    async def get_with_messages(self, session_id: int) -> Optional[ChatSession]:
        """Récupère une session avec tous ses messages."""
        query = (
            select(ChatSession)
            .where(ChatSession.id == session_id)
            .options(selectinload(ChatSession.messages))
        )
        result = await self.db.execute(query)
        return result.scalars().first()

    async def list_sessions(
        self, 
        limit: int = 50, 
        offset: int = 0,
        order_by: str = "-created_at"
    ) -> List[ChatSession]:
        """Liste toutes les sessions avec pagination."""
        return await self.get_all(skip=offset, limit=limit, order_by=order_by)

    async def delete_old_sessions(self, days: int = 30) -> int:
        """Supprime les sessions plus anciennes que X jours."""
        cutoff_date = datetime.now() - timedelta(days=days)
        
        query = delete(ChatSession).where(ChatSession.created_at < cutoff_date)
        result = await self.db.execute(query)
        await self.db.flush()
        return result.rowcount

    async def get_session_stats(self) -> dict:
        """Statistiques sur les sessions."""
        # Nombre total de sessions
        total_query = select(func.count()).select_from(ChatSession)
        total_result = await self.db.execute(total_query)
        total = total_result.scalar()
        
        # Sessions aujourd'hui
        today = datetime.now().date()
        today_query = select(func.count()).select_from(ChatSession).where(
            func.date(ChatSession.created_at) == today
        )
        today_result = await self.db.execute(today_query)
        today_count = today_result.scalar()
        
        # Sessions des 7 derniers jours
        week_ago = datetime.now() - timedelta(days=7)
        week_query = select(func.count()).select_from(ChatSession).where(
            ChatSession.created_at >= week_ago
        )
        week_result = await self.db.execute(week_query)
        week_count = week_result.scalar()
        
        return {
            "total_sessions": total,
            "today_sessions": today_count,
            "last_7_days_sessions": week_count
        }