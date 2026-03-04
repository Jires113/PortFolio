from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List

# Import du schéma Message (pas le modèle)
from app.schemas.message import Message


class ChatSessionBase(BaseModel):
    """DTO de base pour ChatSession"""
    # Pas d'attributs car session anonyme sans visitor_id
    # Le client ne fournit rien pour créer une session
    pass


class ChatSessionCreate(ChatSessionBase):
    """DTO pour la création d'une session de chat"""
    # Rien à fournir - le serveur génère tout
    pass


class ChatSessionUpdate(BaseModel):
    """DTO pour mise à jour (rarement utilisé pour les sessions)"""
    # Si un jour on ajoute des champs modifiables
    pass


class ChatSession(ChatSessionBase):
    """DTO pour la réponse (sans messages)"""
    id: int
    created_at: datetime

 
class ChatSessionWithMessages(ChatSession):
    """DTO pour la réponse avec les messages inclus"""
    messages: List[Message] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)