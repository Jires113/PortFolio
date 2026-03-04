from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.chat_session_repository import ChatSessionRepository
from app.models.chat_session import ChatSession


class ChatSessionService:
    """Service pour la gestion des sessions de chat."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = ChatSessionRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, session_id: int) -> Optional[ChatSession]:
        """Récupère une session par son ID."""
        return await self.repository.get(session_id)

    async def get_all(self, limit: int = 50, offset: int = 0) -> List[ChatSession]:
        """Liste toutes les sessions."""
        return await self.repository.list_sessions(limit=limit, offset=offset)

    async def create(self) -> ChatSession:
        """Crée une nouvelle session."""
        return await self.repository.create_session()

    # ==================== MÉTHODES AVEC MESSAGES ====================

    async def get_with_messages(self, session_id: int) -> Optional[ChatSession]:
        """Récupère une session avec ses messages."""
        return await self.repository.get_with_messages(session_id)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def delete_old(self, days: int = 30) -> int:
        """Supprime les sessions plus anciennes que X jours."""
        return await self.repository.delete_old_sessions(days)

    async def get_statistics(self) -> Dict[str, Any]:
        """Récupère des statistiques sur les sessions."""
        return await self.repository.get_session_stats()

    async def count_all(self) -> int:
        """Compte le nombre total de sessions."""
        return await self.repository.count()

    async def get_recent(self, limit: int = 10) -> List[ChatSession]:
        """Récupère les sessions les plus récentes."""
        return await self.repository.get_all(order_by="-created_at", limit=limit)