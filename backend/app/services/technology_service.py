from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.technology_repository import TechnologyRepository
from app.models.technology import Technology


class TechnologyService:
    """Service pour la gestion des technologies."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = TechnologyRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, technology_id: int) -> Optional[Technology]:
        """Récupère une technologie par son ID."""
        return await self.repository.get(technology_id)

    async def get_all(self) -> List[Technology]:
        """Récupère toutes les technologies."""
        return await self.repository.get_all(order_by="name")

    async def create(self, name: str) -> Technology:
        """Crée une nouvelle technologie."""
        return await self.repository.create(name=name)

    async def update(self, technology_id: int, name: str) -> Optional[Technology]:
        """Met à jour une technologie."""
        return await self.repository.update(technology_id, name=name)

    async def delete(self, technology_id: int) -> bool:
        """Supprime une technologie."""
        return await self.repository.delete(technology_id)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def search(self, query: str) -> List[Technology]:
        """Recherche des technologies par nom."""
        return await self.repository.search_by_name(query)

    async def get_or_create(self, name: str) -> Technology:
        """Récupère ou crée une technologie."""
        return await self.repository.get_or_create_by_name(name)

    async def get_most_used(self, limit: int = 10) -> List[Technology]:
        """Récupère les technologies les plus utilisées."""
        return await self.repository.get_most_used(limit)

    async def get_by_names(self, names: List[str]) -> List[Technology]:
        """Récupère plusieurs technologies par leurs noms."""
        technologies = []
        for name in names:
            tech = await self.repository.get_or_create_by_name(name)
            technologies.append(tech)
        return technologies

    async def exists_by_name(self, name: str) -> bool:
        """Vérifie si une technologie existe par son nom."""
        technologies = await self.repository.get_all(name=name, limit=1)
        return len(technologies) > 0