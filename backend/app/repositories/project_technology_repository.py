from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from app.repositories.base import BaseRepository
from app.models.project_technology import ProjectTechnology
from app.models.technology import Technology


class ProjectTechnologyRepository(BaseRepository[ProjectTechnology]):
    def __init__(self, db: AsyncSession):
        super().__init__(ProjectTechnology, db)

    async def list_technologies_for_project(self, project_id: int) -> List[Technology]:
        """Liste toutes les technologies d'un projet."""
        query = (
            select(Technology)
            .join(ProjectTechnology, ProjectTechnology.technology_id == Technology.id)
            .where(ProjectTechnology.project_id == project_id)
            .order_by(Technology.name)
        )
        result = await self.db.execute(query)
        return result.scalars().all()

    async def list_projects_for_technology(self, technology_id: int) -> List[ProjectTechnology]:
        """Liste tous les projets utilisant une technologie."""
        return await self.get_all(technology_id=technology_id)

    async def replace_links(self, project_id: int, technology_ids: List[int]) -> None:
        """Remplace complètement les liens technologies d'un projet."""
        # Supprimer tous les liens existants
        await self.db.execute(
            delete(ProjectTechnology).where(ProjectTechnology.project_id == project_id)
        )
        
        # Créer les nouveaux liens
        for tech_id in technology_ids:
            await self.create(project_id=project_id, technology_id=tech_id)

    async def add_technology_to_project(self, project_id: int, technology_id: int) -> ProjectTechnology:
        """Ajoute une technologie à un projet (sans supprimer les existantes)."""
        # Vérifier si le lien existe déjà
        existing = await self.get_all(project_id=project_id, technology_id=technology_id, limit=1)
        if existing:
            return existing[0]
        
        return await self.create(project_id=project_id, technology_id=technology_id)

    async def remove_technology_from_project(self, project_id: int, technology_id: int) -> bool:
        """Supprime une technologie d'un projet."""
        result = await self.db.execute(
            delete(ProjectTechnology)
            .where(
                ProjectTechnology.project_id == project_id,
                ProjectTechnology.technology_id == technology_id
            )
        )
        await self.db.flush()
        return result.rowcount > 0