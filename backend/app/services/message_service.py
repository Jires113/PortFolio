from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.repositories.message_repository import MessageRepository
from app.models.message import Message


class MessageService:
    """Service pour la gestion des messages de chat."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = MessageRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, message_id: int) -> Optional[Message]:
        """Récupère un message par son ID."""
        return await self.repository.get(message_id)

    async def get_by_session(
        self, 
        session_id: int, 
        limit: int = 100, 
        offset: int = 0,
        order: str = "asc"
    ) -> List[Message]:
        """Récupère tous les messages d'une session."""
        return await self.repository.list_by_session(
            chat_session_id=session_id,
            limit=limit,
            offset=offset,
            order=order
        )

    async def create(self, session_id: int, role: str, content: str) -> Message:
        """Crée un nouveau message."""
        return await self.repository.create(
            chat_session_id=session_id,
            role=role,
            content=content
        )

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def get_last(self, session_id: int) -> Optional[Message]:
        """Récupère le dernier message d'une session."""
        return await self.repository.get_last_message(session_id)

    async def count_in_session(self, session_id: int) -> int:
        """Compte le nombre de messages dans une session."""
        return await self.repository.count_messages_in_session(session_id)

    async def get_conversation_stats(self, session_id: int) -> Dict[str, Any]:
        """Statistiques sur une conversation."""
        return await self.repository.get_conversation_stats(session_id)

    async def get_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Message]:
        """Récupère les messages dans une plage de dates."""
        return await self.repository.get_messages_by_date_range(start_date, end_date)

    async def count_user_messages(self, session_id: int) -> int:
        """Compte les messages de l'utilisateur dans une session."""
        return await self.repository.count(chat_session_id=session_id, role="user")

    async def count_bot_messages(self, session_id: int) -> int:
        """Compte les messages du bot dans une session."""
        return await self.repository.count(chat_session_id=session_id, role="bot")

    async def search_in_session(self, session_id: int, query: str) -> List[Message]:
        """Recherche des message²   s contenant un texte dans une session."""
        # Cette méthode nécessiterait une requête LIKE dans le repository
        # À implémenter si nécessaire
        pass