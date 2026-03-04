from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.profile import ProfileCreate, ProfileUpdate, Profile, ProfileContactUpdate
from app.services.profile_service import ProfileService
from typing import Optional, Dict, Any
router = APIRouter(prefix="/profiles", tags=["profiles"])

def get_profile_service(db : AsyncSession = Depends(get_db)):
    return ProfileService(db)


@router.get("/first", response_model=Optional[Profile])
async def get_first_profile(service: ProfileService = Depends(get_profile_service)):
    return await service.get_first()

@router.get("/{profile_id}", response_model=Optional[Profile])
async def get_profile_by_id(profile_id: int, service: ProfileService = Depends(get_profile_service)):
    profile = await service.get_by_id(profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

@router.post("", response_model = Profile)
async def create_profile(
    body : ProfileCreate,
    service : ProfileService = Depends(get_profile_service)
):
    return await service.create(body.model_dump(mode="json"))

@router.put("/{profile_id}", response_model = Profile)
async def update_profile(
    profile_id :  int,
    body : ProfileUpdate,
    service : ProfileService = Depends(get_profile_service)
):
    updated = await service.update(profile_id, body.model_dump())
    if not updated:
        raise HTTPException(status_code=404, detail="Profile not found")
    return updated

@router.delete("/{profile_id}", response_model = bool)
async def delete_profile(
    profile_id : int,
    service : ProfileService = Depends(get_profile_service)
):
    deleted = await service.delete(profile_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Profile not found")
    return deleted
    
@router.get("/statistics", response_model = Dict[str, Any])
async def get_statistics(service : ProfileService = Depends(get_profile_service)):
    return await service.get_statistics()
    
@router.put("/{profile_id}/contact", response_model = Profile)
async def update_contact_info(
    profile_id : int,
    body : ProfileContactUpdate,
    service : ProfileService = Depends(get_profile_service)
):
    if not body.email and not body.linkedin_url and not body.github_url:
        raise HTTPException(status_code=400, detail="At least one contact information must be provided")    
    updated = await service.update_contact_info(profile_id, body.email, body.linkedin_url, body.github_url)
    if not updated:
        raise HTTPException(status_code=404, detail="Profile not found")
    return updated
