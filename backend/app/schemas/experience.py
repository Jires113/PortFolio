# app/schemas/experience.py
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class ExperienceBase(BaseModel):
    """DTO de base pour Experience"""
    title: str = Field(..., description="Intitulé du poste", min_length=1, max_length=100)
    company: Optional[str] = Field(None, description="Nom de l'entreprise", max_length=100)
    period_start: Optional[str] = Field(None, description="Date de début (ex: 2022)", max_length=20)
    period_end: Optional[str] = Field(None, description="Date de fin (ex: Présent)", max_length=20)
    description: Optional[str] = Field(None, description="Description des missions", max_length=2000)
    display_order: Optional[int] = Field(None, description="Ordre d'affichage", ge=0)

class ExperienceCreate(ExperienceBase):
    """DTO pour la création d'une expérience"""
    profile_id: int = Field(..., description="ID du profil propriétaire")

class ExperienceUpdate(BaseModel):
    """DTO pour la mise à jour d'une expérience"""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    company: Optional[str] = Field(None, max_length=100)
    period_start: Optional[str] = Field(None, max_length=20)
    period_end: Optional[str] = Field(None, max_length=20)
    description: Optional[str] = Field(None, max_length=2000)
    display_order: Optional[int] = Field(None, ge=0)
    profile_id: Optional[int] = None

class Experience(ExperienceBase):
    """DTO pour la réponse"""
    id: int
    profile_id: int

    model_config = ConfigDict(from_attributes=True)