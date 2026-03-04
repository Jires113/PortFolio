from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.experience_repository import ExperienceRepository
from app.models.experience import Experience


class ExperienceService:
    """Service pour la gestion des expériences professionnelles."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = ExperienceRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, experience_id: int) -> Optional[Experience]:
        """Récupère une expérience par son ID."""
        return await self.repository.get(experience_id)

    async def get_by_profile(self, profile_id: int, skip: int = 0, limit: int = 100) -> List[Experience]:
        """Récupère toutes les expériences d'un profil."""
        return await self.repository.list_by_profile(profile_id, skip=skip, limit=limit)

    async def create(self, profile_id: int, experience_data: dict) -> Experience:
        """Crée une nouvelle expérience."""
        return await self.repository.create(profile_id=profile_id, **experience_data)

    async def update(self, experience_id: int, experience_data: dict) -> Optional[Experience]:
        """Met à jour une expérience."""
        return await self.repository.update(experience_id, **experience_data)

    async def delete(self, experience_id: int) -> bool:
        """Supprime une expérience."""
        return await self.repository.delete(experience_id)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def get_current(self, profile_id: int) -> List[Experience]:
        """Récupère les expériences en cours."""
        return await self.repository.get_current(profile_id)

    async def get_by_company(self, profile_id: int, company: str) -> List[Experience]:
        """Récupère les expériences par entreprise."""
        return await self.repository.get_all(profile_id=profile_id, company=company, order_by="display_order")

    async def count_by_profile(self, profile_id: int) -> int:
        """Compte le nombre d'expériences d'un profil."""
        return await self.repository.count(profile_id=profile_id)

    async def get_timeline(self, profile_id: int) -> List[Experience]:
        """Récupère les expériences ordonnées par date (récent → ancien)."""
        return await self.repository.get_all(
            profile_id=profile_id, 
            order_by="-period_start"  # Si period_start est une chaîne, adaptation nécessaire
        )