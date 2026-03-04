from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.repositories.base import BaseRepository
from app.models.technology import Technology
from app.models.project_technology import ProjectTechnology


class TechnologyRepository(BaseRepository[Technology]):
    def __init__(self, db: AsyncSession):
        super().__init__(Technology, db)

    async def search_by_name(self, q: str) -> List[Technology]:
        """Recherche des technologies par nom (insensible à la casse)."""
        if not q:
            return await self.get_all(order_by="name")
        
        query = select(Technology).where(
            Technology.name.ilike(f"%{q}%")
        ).order_by(Technology.name)
        
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_or_create_by_name(self, name: str) -> Technology:
        """Récupère une technologie par son nom ou la crée si elle n'existe pas."""
        result = await self.get_all(name=name, limit=1)
        if result:
            return result[0]
        return await self.create(name=name)

    async def get_most_used(self, limit: int = 10) -> List[Technology]:
        """Récupère les technologies les plus utilisées dans les projets."""
        query = (
            select(Technology)
            .join(ProjectTechnology, Technology.id == ProjectTechnology.technology_id)
            .group_by(Technology.id)
            .order_by(func.count(ProjectTechnology.project_id).desc())
            .limit(limit)
        )
        result = await self.db.execute(query)
        return result.scalars().all()