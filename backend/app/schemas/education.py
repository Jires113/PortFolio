# app/schemas/education.py
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class EducationBase(BaseModel):
    """DTO de base pour Education"""
    degree: Optional[str] = Field(None, description="Diplôme obtenu", max_length=100)
    school: Optional[str] = Field(None, description="Établissement", max_length=100)
    year: Optional[str] = Field(None, description="Année d'obtention", max_length=20)
    display_order: Optional[int] = Field(None, description="Ordre d'affichage", ge=0)

class EducationCreate(EducationBase):
    """DTO pour la création d'une formation"""
    profile_id: int = Field(..., description="ID du profil propriétaire")

class EducationUpdate(BaseModel):
    """DTO pour la mise à jour d'une formation"""
    degree: Optional[str] = Field(None, max_length=100)
    school: Optional[str] = Field(None, max_length=100)
    year: Optional[str] = Field(None, max_length=20)
    display_order: Optional[int] = Field(None, ge=0)
    profile_id: Optional[int] = None

class Education(EducationBase):
    """DTO pour la réponse"""
    id: int
    profile_id: int

    model_config = ConfigDict(from_attributes=True)