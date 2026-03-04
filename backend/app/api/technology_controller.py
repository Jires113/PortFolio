from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List

from app.db.session import get_db
from app.schemas.technology import TechnologyCreate, TechnologyUpdate, Technology
from app.services.technology_service import TechnologyService

router = APIRouter(prefix="/technologies", tags=["technologies"])


def get_technology_service(db: AsyncSession = Depends(get_db)):
    return TechnologyService(db)


@router.get("", response_model=List[Technology])
async def list_technologies(
    q: Optional[str] = None,
    service: TechnologyService = Depends(get_technology_service),
):
    if q:
        return await service.search(q)
    return await service.get_all()


@router.get("/{technology_id}", response_model=Technology)
async def get_technology_by_id(
    technology_id: int,
    service: TechnologyService = Depends(get_technology_service),
):
    tech = await service.get_by_id(technology_id)
    if not tech:
        raise HTTPException(status_code=404, detail="Technology not found")
    return tech


@router.post("", response_model=Technology)
async def create_technology(
    body: TechnologyCreate,
    service: TechnologyService = Depends(get_technology_service),
):
    return await service.create(body.name)


@router.put("/{technology_id}", response_model=Technology)
async def update_technology(
    technology_id: int,
    body: TechnologyUpdate,
    service: TechnologyService = Depends(get_technology_service),
):
    if body.name is None:
        raise HTTPException(status_code=400, detail="name is required")
    updated = await service.update(technology_id, body.name)
    if not updated:
        raise HTTPException(status_code=404, detail="Technology not found")
    return updated


@router.delete("/{technology_id}", response_model=bool)
async def delete_technology(
    technology_id: int,
    service: TechnologyService = Depends(get_technology_service),
):
    deleted = await service.delete(technology_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Technology not found")
    return deleted


@router.get("/most-used", response_model=List[Technology])
async def most_used_technologies(
    limit: int = 10,
    service: TechnologyService = Depends(get_technology_service),
):
    return await service.get_most_used(limit=limit)
