from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.repositories.base import BaseRepository
from app.models.skill import Skill


class SkillRepository(BaseRepository[Skill]):
    def __init__(self, db: AsyncSession):
        super().__init__(Skill, db)

    async def list_by_profile(
        self,
        profile_id: int,
        category: Optional[str] = None,
        order_by: str = "display_order",
    ) -> List[Skill]:
        """Liste les compétences d'un profil, filtrées par catégorie si spécifié."""
        filters = {"profile_id": profile_id}
        if category:
            filters["category"] = category
        return await self.get_all(order_by=order_by, **filters)

    async def get_skills_grouped_by_category(self, profile_id: int) -> dict:
        """Retourne les compétences groupées par catégorie."""
        skills = await self.list_by_profile(profile_id)
        
        grouped = {}
        for skill in skills:
            category = skill.category or "Autres"
            if category not in grouped:
                grouped[category] = []
            grouped[category].append(skill)
        
        return grouped

    async def reorder_skills(self, profile_id: int, skill_orders: List[dict]) -> List[Skill]:
        """Met à jour l'ordre de plusieurs compétences."""
        updated_skills = []
        
        for item in skill_orders:
            skill_id = item.get("id")
            order = item.get("order")
            
            if skill_id and order is not None:
                skill = await self.update(skill_id, order=order)
                if skill:
                    updated_skills.append(skill)
        
        return updated_skills