from pydantic import BaseModel, EmailStr, HttpUrl, Field, ConfigDict
from datetime import datetime
from typing import Optional, List
from app.schemas.skill import Skill
from app.schemas.project import Project
from app.schemas.experience import Experience
from app.schemas.education import Education


class ProfileBase(BaseModel):
    """DTO de base pour Profile"""
    name: str = Field(..., description="Nom complet", min_length=2, max_length=100)
    title: Optional[str] = Field(None, description="Titre professionnel", max_length=100)
    bio: Optional[str] = Field(None, description="Biographie", max_length=2000)
    email: Optional[EmailStr] = Field(None, description="Email de contact")
    linkedin_url: Optional[HttpUrl] = Field(None, description="URL LinkedIn")
    github_url: Optional[HttpUrl] = Field(None, description="URL GitHub")
    avatar_url: Optional[HttpUrl] = Field(None, description="URL de l'avatar")


class ProfileCreate(ProfileBase):
    """DTO pour la création d'un profil"""
    pass


class ProfileUpdate(BaseModel):
    """DTO pour la mise à jour d'un profil"""
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    title: Optional[str] = Field(None, max_length=100)
    bio: Optional[str] = Field(None, max_length=2000)
    email: Optional[EmailStr] = None
    linkedin_url: Optional[HttpUrl] = None
    github_url: Optional[HttpUrl] = None
    avatar_url: Optional[HttpUrl] = None


class Profile(ProfileBase):
    """DTO pour la réponse"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class ProfileContactUpdate(BaseModel):
    """DTO pour la mise à jour des informations de contact"""
    email: Optional[EmailStr] = None
    linkedin_url: Optional[HttpUrl] = None
    github_url: Optional[HttpUrl] = None

class ProfileWithRelations(Profile):
    """DTO avec relations"""
    skills: List[Skill] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    experiences: List[Experience] = Field(default_factory=list)
    educations: List[Education] = Field(default_factory=list)