# app/schemas/project.py
from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from datetime import datetime
from typing import Optional, List
from app.schemas.technology import Technology


class ProjectBase(BaseModel):
    """DTO de base pour Project"""
    title: str = Field(..., description="Titre du projet", min_length=1, max_length=100)
    description: Optional[str] = Field(None, description="Description du projet", max_length=5000)
    link: Optional[HttpUrl] = Field(None, description="Lien vers le projet (démo, repo)")
    image_url: Optional[HttpUrl] = Field(None, description="URL de l'image du projet")
    display_order: Optional[int] = Field(None, description="Ordre d'affichage", ge=0)


class ProjectCreate(ProjectBase):
    """DTO pour la création d'un projet"""
    profile_id: int = Field(..., description="ID du profil propriétaire")
    technology_ids: List[int] = Field(default=[], description="IDs des technologies utilisées")


class ProjectUpdate(BaseModel):
    """DTO pour la mise à jour d'un projet"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=5000)
    link: Optional[HttpUrl] = None
    image_url: Optional[HttpUrl] = None
    display_order: Optional[int] = Field(None, ge=0)
    profile_id: Optional[int] = None
    technology_ids: Optional[List[int]] = None
    
    model_config = ConfigDict(from_attributes=True)  # ← Ajouté


class Project(ProjectBase):
    """DTO pour la réponse (sans technologies)"""
    id: int
    profile_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)  # ← AJOUTÉ !


class ProjectWithTechnologies(Project):
    """DTO avec les technologies imbriquées"""
    technologies: List[Technology] = []

    # Pas besoin de répéter model_config, il est hérité de Project