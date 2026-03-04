from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.skill_repository import SkillRepository
from app.models.skill import Skill


class SkillService:
    """Service pour la gestion des compétences."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = SkillRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, skill_id: int) -> Optional[Skill]:
        """Récupère une compétence par son ID."""
        return await self.repository.get(skill_id)

    async def get_by_profile(self, profile_id: int, category: Optional[str] = None) -> List[Skill]:
        """Récupère toutes les compétences d'un profil."""
        return await self.repository.list_by_profile(profile_id, category=category)

    async def create(self, profile_id: int, skill_data: dict) -> Skill:
        """Crée une nouvelle compétence."""
        return await self.repository.create(profile_id=profile_id, **skill_data)

    async def update(self, skill_id: int, skill_data: dict) -> Optional[Skill]:
        """Met à jour une compétence."""
        return await self.repository.update(skill_id, **skill_data)

    async def delete(self, skill_id: int) -> bool:
        """Supprime une compétence."""
        return await self.repository.delete(skill_id)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def get_grouped_by_category(self, profile_id: int) -> Dict[str, List[Skill]]:
        """Récupère les compétences groupées par catégorie."""
        return await self.repository.get_skills_grouped_by_category(profile_id)

    async def reorder(self, profile_id: int, skill_orders: List[Dict[str, int]]) -> List[Skill]:
        """Réordonne les compétences d'un profil."""
        return await self.repository.reorder_skills(profile_id, skill_orders)

    async def get_categories(self, profile_id: int) -> List[str]:
        """Récupère toutes les catégories de compétences distinctes."""
        skills = await self.repository.list_by_profile(profile_id)
        categories = set(s.category for s in skills if s.category)
        return sorted(list(categories))

    async def count_by_profile(self, profile_id: int) -> int:
        """Compte le nombre de compétences d'un profil."""
        return await self.repository.count(profile_id=profile_id)

    async def get_by_level(self, profile_id: int, level: str) -> List[Skill]:
        """Récupère les compétences par niveau."""
        return await self.repository.get_all(profile_id=profile_id, level=level, order_by="order")