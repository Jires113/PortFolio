from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.schemas.education import EducationCreate, EducationUpdate, Education
from app.services.education_service import EducationService

router = APIRouter(prefix="/educations", tags=["educations"])


def get_education_service(db: AsyncSession = Depends(get_db)):
    return EducationService(db)


@router.get("/{education_id}", response_model=Education)
async def get_education_by_id(
    education_id: int,
    service: EducationService = Depends(get_education_service),
):
    edu = await service.get_by_id(education_id)
    if not edu:
        raise HTTPException(status_code=404, detail="Education not found")
    return edu


@router.get("/by-profile/{profile_id}", response_model=List[Education])
async def get_educations_by_profile(
    profile_id: int,
    skip: int = 0,
    limit: int = 100,
    service: EducationService = Depends(get_education_service),
):
    return await service.get_by_profile(profile_id, skip=skip, limit=limit)


@router.get("/by-profile/{profile_id}/by-year/{year}", response_model=List[Education])
async def get_educations_by_year(
    profile_id: int,
    year: str,
    service: EducationService = Depends(get_education_service),
):
    return await service.get_by_year(profile_id, year)


@router.post("", response_model=Education)
async def create_education(
    body: EducationCreate,
    service: EducationService = Depends(get_education_service),
):
    data = body.model_dump()
    profile_id = data.pop("profile_id")
    return await service.create(profile_id, data)


@router.put("/{education_id}", response_model=Education)
async def update_education(
    education_id: int,
    body: EducationUpdate,
    service: EducationService = Depends(get_education_service),
):
    updated = await service.update(education_id, body.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Education not found")
    return updated


@router.delete("/{education_id}", response_model=bool)
async def delete_education(
    education_id: int,
    service: EducationService = Depends(get_education_service),
):
    deleted = await service.delete(education_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Education not found")
    return deleted
