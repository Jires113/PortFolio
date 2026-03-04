# app/schemas/technology.py
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class TechnologyBase(BaseModel):
    """DTO de base pour Technology"""
    name: str = Field(..., description="Nom de la technologie", min_length=1, max_length=50)

class TechnologyCreate(TechnologyBase):
    """DTO pour la création d'une technologie"""
    pass

class TechnologyUpdate(BaseModel):
    """DTO pour la mise à jour d'une technologie"""
    name: Optional[str] = Field(None, min_length=1, max_length=50)

class Technology(TechnologyBase):
    """DTO pour la réponse"""
    id: int

    model_config = ConfigDict(from_attributes=True)