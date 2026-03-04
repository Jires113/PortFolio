from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.education_repository import EducationRepository
from app.models.education import Education


class EducationService:
    """Service pour la gestion des formations."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = EducationRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, education_id: int) -> Optional[Education]:
        """Récupère une formation par son ID."""
        return await self.repository.get(education_id)

    async def get_by_profile(self, profile_id: int, skip: int = 0, limit: int = 100) -> List[Education]:
        """Récupère toutes les formations d'un profil."""
        return await self.repository.list_by_profile(profile_id, skip=skip, limit=limit)

    async def create(self, profile_id: int, education_data: dict) -> Education:
        """Crée une nouvelle formation."""
        return await self.repository.create(profile_id=profile_id, **education_data)

    async def update(self, education_id: int, education_data: dict) -> Optional[Education]:
        """Met à jour une formation."""
        return await self.repository.update(education_id, **education_data)

    async def delete(self, education_id: int) -> bool:
        """Supprime une formation."""
        return await self.repository.delete(education_id)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def get_by_year(self, profile_id: int, year: str) -> List[Education]:
        """Récupère les formations par année."""
        return await self.repository.list_by_year(profile_id, year)

    async def get_by_school(self, profile_id: int, school: str) -> List[Education]:
        """Récupère les formations par établissement."""
        return await self.repository.get_all(profile_id=profile_id, school=school, order_by="display_order")

    async def count_by_profile(self, profile_id: int) -> int:
        """Compte le nombre de formations d'un profil."""
        return await self.repository.count(profile_id=profile_id)

    async def get_chronological(self, profile_id: int) -> List[Education]:
        """Récupère les formations par ordre chronologique."""
        return await self.repository.get_all(profile_id=profile_id, order_by="-year")