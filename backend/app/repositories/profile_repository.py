from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.repositories.base import BaseRepository
from app.models.profile import Profile
from app.models.skill import Skill
from app.models.project import Project
from app.models.experience import Experience
from app.models.education import Education


class ProfileRepository(BaseRepository[Profile]):
    def __init__(self, db: AsyncSession):
        super().__init__(Profile, db)

    async def get_first_profile(self) -> Optional[Profile]:
        """Retourne le premier profil (utile si 1 seul portfolio)."""
        query = select(Profile).order_by(Profile.id.asc()).limit(1)
        result = await self.db.execute(query)
        return result.scalars().first()

    async def get_with_relations(self, profile_id: int) -> Optional[Profile]:
        """Profil avec skills, projects, experiences, educations chargés."""
        query = (
            select(Profile)
            .where(Profile.id == profile_id)
            .options(
                selectinload(Profile.skills),
                selectinload(Profile.projects),
                selectinload(Profile.experiences),
                selectinload(Profile.educations),
            )
        )
        result = await self.db.execute(query)
        return result.scalars().first()

    async def get_full_profile(self) -> Optional[Profile]:
        """Récupère le premier profil avec toutes ses relations (pour portfolio unique)."""
        query = (
            select(Profile)
            .options(
                selectinload(Profile.skills),
                selectinload(Profile.projects).selectinload(Project.technologies),
                selectinload(Profile.experiences),
                selectinload(Profile.educations),
            )
            .limit(1)
        )
        result = await self.db.execute(query)
        return result.scalars().first()

    async def update_profile(self, profile_data: dict) -> Optional[Profile]:
        """Met à jour le premier profil ou le crée s'il n'existe pas."""
        profile = await self.get_first_profile()
        
        if not profile:
            return await self.create(**profile_data)
        
        for key, value in profile_data.items():
            if hasattr(profile, key) and value is not None:
                setattr(profile, key, value)
        
        if hasattr(profile, 'updated_at'):
            profile.updated_at = func.now()
        
        await self.db.flush()
        await self.db.refresh(profile)
        return profile