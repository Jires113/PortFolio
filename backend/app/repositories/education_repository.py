from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.base import BaseRepository
from app.models.education import Education


class EducationRepository(BaseRepository[Education]):
    def __init__(self, db: AsyncSession):
        super().__init__(Education, db)

    async def list_by_profile(
        self,
        profile_id: int,
        skip: int = 0,
        limit: int = 100,
        order_by: str = "display_order",
    ) -> List[Education]:
        """Liste toutes les formations d'un profil."""
        return await self.get_all(
            profile_id=profile_id,
            skip=skip,
            limit=limit,
            order_by=order_by
        )

    async def list_by_year(self, profile_id: int, year: str) -> List[Education]:
        """Liste les formations par année."""
        return await self.get_all(profile_id=profile_id, year=year, order_by="display_order")