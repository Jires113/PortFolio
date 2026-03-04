from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.schemas.experience import ExperienceCreate, ExperienceUpdate, Experience
from app.services.experience_service import ExperienceService

router = APIRouter(prefix="/experiences", tags=["experiences"])


def get_experience_service(db: AsyncSession = Depends(get_db)):
    return ExperienceService(db)


def _experience_payload_from_schema(data: dict) -> dict:
    """
    Adapte DTO -> modèle:
    - DTO `period_start` + `period_end` -> modèle `period` (ex: "2022 - Présent")
    """
    payload = dict(data)
    period_start = payload.pop("period_start", None)
    period_end = payload.pop("period_end", None)

    # Si period déjà fourni (cas futur), on ne le touche pas.
    if "period" not in payload:
        if period_start or period_end:
            if period_start and period_end:
                payload["period"] = f"{period_start} - {period_end}"
            elif period_start:
                payload["period"] = str(period_start)
            else:
                payload["period"] = str(period_end)
    return payload


@router.get("/{experience_id}", response_model=Experience)
async def get_experience_by_id(
    experience_id: int,
    service: ExperienceService = Depends(get_experience_service),
):
    exp = await service.get_by_id(experience_id)
    if not exp:
        raise HTTPException(status_code=404, detail="Experience not found")
    return exp


@router.get("/by-profile/{profile_id}", response_model=List[Experience])
async def get_experiences_by_profile(
    profile_id: int,
    skip: int = 0,
    limit: int = 100,
    service: ExperienceService = Depends(get_experience_service),
):
    return await service.get_by_profile(profile_id, skip=skip, limit=limit)


@router.get("/by-profile/{profile_id}/current", response_model=List[Experience])
async def get_current_experiences(
    profile_id: int,
    service: ExperienceService = Depends(get_experience_service),
):
    return await service.get_current(profile_id)


@router.post("", response_model=Experience)
async def create_experience(
    body: ExperienceCreate,
    service: ExperienceService = Depends(get_experience_service),
):
    data = body.model_dump()
    profile_id = data.pop("profile_id")
    payload = _experience_payload_from_schema(data)
    return await service.create(profile_id, payload)


@router.put("/{experience_id}", response_model=Experience)
async def update_experience(
    experience_id: int,
    body: ExperienceUpdate,
    service: ExperienceService = Depends(get_experience_service),
):
    payload = _experience_payload_from_schema(body.model_dump(exclude_unset=True))
    updated = await service.update(experience_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Experience not found")
    return updated


@router.delete("/{experience_id}", response_model=bool)
async def delete_experience(
    experience_id: int,
    service: ExperienceService = Depends(get_experience_service),
):
    deleted = await service.delete(experience_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Experience not found")
    return deleted
