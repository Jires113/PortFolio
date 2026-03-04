from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import HttpUrl

from app.repositories.project_repository import ProjectRepository
from app.models.project import Project


class ProjectService:
    """Service pour la gestion des projets."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = ProjectRepository(db)

    # ==================== UTILITAIRES ====================

    def _prepare_project_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Prépare les données pour la DB (convertit les HttpUrl en str)."""
        prepared = data.copy()
        for field in ['link', 'image_url']:
            if field in prepared and prepared[field] is not None:
                if isinstance(prepared[field], HttpUrl):
                    prepared[field] = str(prepared[field])
        return prepared

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, project_id: int) -> Optional[Project]:
        """Récupère un projet par son ID."""
        return await self.repository.get(project_id)

    async def get_by_profile(self, profile_id: int, skip: int = 0, limit: int = 100) -> List[Project]:
        """Récupère tous les projets d'un profil."""
        return await self.repository.list_by_profile(profile_id, skip=skip, limit=limit)

    async def create(self, profile_id: int, project_data: dict) -> Project:
        """Crée un nouveau projet."""
        prepared_data = self._prepare_project_data(project_data)
        return await self.repository.create(profile_id=profile_id, **prepared_data)

    async def update(self, project_id: int, project_data: dict) -> Optional[Project]:
        """Met à jour un projet."""
        prepared_data = self._prepare_project_data(project_data)
        return await self.repository.update(project_id, **prepared_data)

    async def delete(self, project_id: int) -> bool:
        """Supprime un projet."""
        return await self.repository.delete(project_id)

    # ==================== MÉTHODES AVEC TECHNOLOGIES ====================

    async def get_with_technologies(self, project_id: int) -> Optional[Project]:
        """Récupère un projet avec ses technologies."""
        return await self.repository.get_with_technologies(project_id)

    async def create_with_technologies(
        self, 
        profile_id: int, 
        project_data: dict, 
        technology_ids: List[int]
    ) -> Project:
        """Crée un projet avec ses technologies."""
        prepared_data = self._prepare_project_data(project_data)
        return await self.repository.create_with_technologies(
            profile_id=profile_id,
            project_data=prepared_data,
            technology_ids=technology_ids
        )

    async def update_with_technologies(
        self, 
        project_id: int, 
        project_data: dict, 
        technology_ids: Optional[List[int]] = None
    ) -> Optional[Project]:
        """Met à jour un projet et ses technologies."""
        prepared_data = self._prepare_project_data(project_data)
        return await self.repository.update_with_technologies(
            project_id=project_id,
            project_data=prepared_data,
            technology_ids=technology_ids
        )

    async def set_technologies(self, project_id: int, technology_ids: List[int]) -> None:
        """Remplace les technologies d'un projet."""
        await self.repository.set_technologies(project_id, technology_ids)

    # ==================== MÉTHODES SPÉCIFIQUES ====================

    async def search_by_technology(self, technology_name: str) -> List[Project]:
        """Recherche des projets par technologie."""
        return await self.repository.search_by_technology(technology_name)

    async def count_by_profile(self, profile_id: int) -> int:
        """Compte le nombre de projets d'un profil."""
        return await self.repository.count(profile_id=profile_id)

    async def get_featured(self, profile_id: int, limit: int = 3) -> List[Project]:
        """Récupère les projets mis en avant (les premiers par ordre d'affichage)."""
        return await self.repository.list_by_profile(profile_id, limit=limit)