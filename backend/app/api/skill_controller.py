from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List, Dict

from app.db.session import get_db
from app.schemas.skill import SkillCreate, SkillUpdate, Skill
from app.services.skill_service import SkillService

router = APIRouter(prefix="/skills", tags=["skills"])


def get_skill_service(db: AsyncSession = Depends(get_db)):
    return SkillService(db)


def _skill_payload_from_schema(data: dict) -> dict:
    """
    Adapte DTO -> modèle:
    - DTO `order` -> modèle `display_order`
    """
    payload = dict(data)
    if "order" in payload and payload["order"] is not None:
        payload["display_order"] = payload.pop("order")
    else:
        payload.pop("order", None)
    return payload


@router.get("/{skill_id}", response_model=Skill)
async def get_skill_by_id(skill_id: int, service: SkillService = Depends(get_skill_service)):
    skill = await service.get_by_id(skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    return skill


@router.get("/by-profile/{profile_id}", response_model=List[Skill])
async def get_skills_by_profile(
    profile_id: int,
    category: Optional[str] = None,
    service: SkillService = Depends(get_skill_service),
):
    return await service.get_by_profile(profile_id, category=category)


@router.get("/by-profile/{profile_id}/grouped", response_model=Dict[str, List[Skill]])
async def get_skills_grouped_by_category(
    profile_id: int,
    service: SkillService = Depends(get_skill_service),
):
    return await service.get_grouped_by_category(profile_id)


@router.post("", response_model=Skill)
async def create_skill(body: SkillCreate, service: SkillService = Depends(get_skill_service)):
    data = body.model_dump()
    profile_id = data.pop("profile_id")
    payload = _skill_payload_from_schema(data)
    return await service.create(profile_id, payload)


@router.put("/{skill_id}", response_model=Skill)
async def update_skill(
    skill_id: int,
    body: SkillUpdate,
    service: SkillService = Depends(get_skill_service),
):
    payload = _skill_payload_from_schema(body.model_dump(exclude_unset=True))
    updated = await service.update(skill_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Skill not found")
    return updated


@router.delete("/{skill_id}", response_model=bool)
async def delete_skill(skill_id: int, service: SkillService = Depends(get_skill_service)):
    deleted = await service.delete(skill_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Skill not found")
    return deleted


@router.put("/by-profile/{profile_id}/reorder", response_model=List[Skill])
async def reorder_skills(
    profile_id: int,
    skill_orders: List[Dict[str, int]],
    service: SkillService = Depends(get_skill_service),
):
    # On laisse la structure attendue par le repo: [{"id": 1, "order": 0}, ...]
    return await service.reorder(profile_id, skill_orders)
