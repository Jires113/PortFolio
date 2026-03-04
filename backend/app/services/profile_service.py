from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.profile_repository import ProfileRepository
from app.models.profile import Profile


class ProfileService:
    """Service pour la gestion du profil."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repository = ProfileRepository(db)

    # ==================== CRUD DE BASE ====================

    async def get_by_id(self, profile_id: int) -> Optional[Profile]:
        """Récupère un profil par son ID."""
        return await self.repository.get(profile_id)

    async def get_first(self) -> Optional[Profile]:
        """Récupère le premier profil (utile pour portfolio unique)."""
        return await self.repository.get_first_profile()

    async def get_full(self) -> Optional[Profile]:
        """Récupère le profil complet avec toutes ses relations."""
        return await self.repository.get_full_profile()

    async def get_with_relations(self, profile_id: int) -> Optional[Profile]:
        """Récupère un profil avec ses relations (skills, projects, etc.)."""
        return await self.repository.get_with_relations(profile_id)

    async def create(self, profile_data: dict) -> Profile:
        """Crée un nouveau profil."""
        return await self.repository.create(**profile_data)

    async def update(self, profile_id: int, profile_data: dict) -> Optional[Profile]:
        """Met à jour un profil."""
        return await self.repository.update(profile_id, **profile_data)

    async def update_or_create(self, profile_data: dict) -> Profile:
        """Met à jour le premier profil ou le crée s'il n'existe pas."""
        return await self.repository.update_profile(profile_data)

    async def delete(self, profile_id: int) -> bool:
        """Supprime un profil."""
        return await self.repository.delete(profile_id)

    # ==================== MÉTHODES SPÉCIFIQUES ==================== #

    async def exists(self, profile_id: int) -> bool:
        """Vérifie si un profil existe."""
        profile = await self.repository.get(profile_id)
        return profile is not None

    async def get_statistics(self) -> Dict[str, Any]:
        """Calcule des statistiques sur le profil."""
        profile = await self.repository.get_first_profile()
        if not profile:
            return {}

        # Compter les relations via les repositories (à injecter si besoin)
        # Ici on utilise simplement les lengths car relations chargées
        full_profile = await self.repository.get_full_profile()
        if not full_profile:
            return {}

        return {
            "profile_id": full_profile.id,
            "profile_name": full_profile.name,
            "profile_title": full_profile.title,
            "counts": {
                "skills": len(full_profile.skills),
                "projects": len(full_profile.projects),
                "experiences": len(full_profile.experiences),
                "educations": len(full_profile.educations),
                "total": len(full_profile.skills) + len(full_profile.projects) + 
                        len(full_profile.experiences) + len(full_profile.educations)
            }
        }

    async def update_contact_info(self, profile_id: int, email: str, linkedin: str = None, github: str = None) -> Optional[Profile]:
        """Met à jour uniquement les informations de contact."""
        update_data = {"email": email}
        if linkedin:
            update_data["linkedin_url"] = linkedin
        if github:
            update_data["github_url"] = github
        
        return await self.repository.update(profile_id, **update_data)