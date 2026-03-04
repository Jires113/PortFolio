from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.db.session import get_db
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectWithTechnologies, Project
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["projects"])


def get_project_service(db: AsyncSession = Depends(get_db)):
    return ProjectService(db)


@router.get("/{project_id}", response_model=ProjectWithTechnologies)
async def get_project_with_technologies(
    project_id: int,
    service: ProjectService = Depends(get_project_service),
):
    project = await service.get_with_technologies(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.get("/by-profile/{profile_id}", response_model=List[Project])
async def get_projects_by_profile(
    profile_id: int,
    skip: int = 0,
    limit: int = 100,
    service: ProjectService = Depends(get_project_service),
):
    return await service.get_by_profile(profile_id, skip=skip, limit=limit)


@router.post("", response_model=ProjectWithTechnologies)
async def create_project(
    body: ProjectCreate,
    service: ProjectService = Depends(get_project_service),
):
    data = body.model_dump()
    profile_id = data.pop("profile_id")
    technology_ids = data.pop("technology_ids", [])
    return await service.create_with_technologies(profile_id, data, technology_ids)


@router.put("/{project_id}", response_model=Project)
async def update_project(
    project_id: int,
    body: ProjectUpdate,
    service: ProjectService = Depends(get_project_service),
):
    data = body.model_dump(exclude_unset=True)
    updated = await service.update(project_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found")
    return updated


@router.put("/{project_id}/technologies", response_model=Project)
async def update_project_with_technologies(
    project_id: int,
    body: ProjectUpdate,
    service: ProjectService = Depends(get_project_service),
):
    data = body.model_dump(exclude_unset=True)
    technology_ids = data.pop("technology_ids", None)
    updated = await service.update_with_technologies(project_id, data, technology_ids=technology_ids)
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found")
    return updated


@router.delete("/{project_id}", response_model=bool)
async def delete_project(project_id: int, service: ProjectService = Depends(get_project_service)):
    deleted = await service.delete(project_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Project not found")
    return deleted


@router.get("/search/by-technology", response_model=List[Project])
async def search_projects_by_technology(
    technology_name: str,
    service: ProjectService = Depends(get_project_service),
):
    return await service.search_by_technology(technology_name)
