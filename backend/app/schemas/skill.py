# app/schemas/skill.py
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class SkillBase(BaseModel):
    """DTO de base pour Skill"""
    name: str = Field(..., description="Nom de la compétence", min_length=1, max_length=50)
    category: Optional[str] = Field(None, description="Catégorie (Frontend, Backend, etc.)", max_length=50)
    level: Optional[str] = Field(None, description="Niveau (Débutant, Intermédiaire, Avancé)", max_length=20)
    order: Optional[int] = Field(None, description="Ordre d'affichage", ge=0)

class SkillCreate(SkillBase):
    """DTO pour la création d'une compétence"""
    profile_id: int = Field(..., description="ID du profil propriétaire")

class SkillUpdate(BaseModel):
    """DTO pour la mise à jour d'une compétence"""
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    category: Optional[str] = Field(None, max_length=50)
    level: Optional[str] = Field(None, max_length=20)
    order: Optional[int] = Field(None, ge=0)
    profile_id: Optional[int] = None

class Skill(SkillBase):
    """DTO pour la réponse"""
    id: int
    profile_id: int

    model_config = ConfigDict(from_attributes=True)