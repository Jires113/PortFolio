from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.repositories.base import BaseRepository
from app.repositories.project_technology_repository import ProjectTechnologyRepository
from app.models.project import Project
from app.models.technology import Technology


class ProjectRepository(BaseRepository[Project]):
    def __init__(self, db: AsyncSession):
        super().__init__(Project, db)
        self._project_tech_repo = ProjectTechnologyRepository(db)

    async def list_by_profile(
        self,
        profile_id: int,
        skip: int = 0,
        limit: int = 100,
        order_by: str = "display_order",
    ) -> List[Project]:
        """Liste tous les projets d'un profil."""
        return await self.get_all(
            profile_id=profile_id,
            skip=skip,
            limit=limit,
            order_by=order_by
        )

    async def get_with_technologies(self, project_id: int) -> Optional[Project]:
        """Récupère un projet avec ses technologies chargées."""
        query = (
            select(Project)
            .where(Project.id == project_id)
            .options(selectinload(Project.project_technologies))
        )
        result = await self.db.execute(query)
        return result.scalars().first()

    async def set_technologies(self, project_id: int, technology_ids: List[int]) -> None:
        """Remplace les technologies d'un projet."""
        await self._project_tech_repo.replace_links(project_id, technology_ids)

    async def create_with_technologies(
        self, 
        profile_id: int, 
        project_data: dict,
        technology_ids: List[int]
    ) -> Project:
        """Crée un projet avec ses technologies."""
        # Créer le projet
        project = await self.create(profile_id=profile_id, **project_data)
        
        # Ajouter les technologies
        if technology_ids:
            await self.set_technologies(project.id, technology_ids)
        
        # Recharger avec les technologies
        return await self.get_with_technologies(project.id)

    async def update_with_technologies(
        self,
        project_id: int,
        project_data: dict,
        technology_ids: Optional[List[int]] = None
    ) -> Optional[Project]:
        """Met à jour un projet et ses technologies."""
        project = await self.update(project_id, **project_data)
        
        if project and technology_ids is not None:
            await self.set_technologies(project_id, technology_ids)
        
        return project

    async def search_by_technology(self, technology_name: str) -> List[Project]:
        """Recherche des projets par nom de technologie."""
        query = (
            select(Project)
            .join(Project.technologies)
            .where(Technology.name.ilike(f"%{technology_name}%"))
            .distinct()
            .order_by(Project.display_order)
        )
        result = await self.db.execute(query)
        return result.scalars().all()