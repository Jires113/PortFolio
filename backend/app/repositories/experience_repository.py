from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.base import BaseRepository
from app.models.experience import Experience


class ExperienceRepository(BaseRepository[Experience]):
    def __init__(self, db: AsyncSession):
        super().__init__(Experience, db)

    async def list_by_profile(
        self,
        profile_id: int,
        skip: int = 0,
        limit: int = 100,
        order_by: str = "display_order",
    ) -> List[Experience]:
        """Liste toutes les expériences d'un profil."""
        return await self.get_all(
            profile_id=profile_id,
            skip=skip,
            limit=limit,
            order_by=order_by
        )

