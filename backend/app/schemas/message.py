# app/schemas/message.py
from pydantic import BaseModel, Field, ConfigDict 
from datetime import datetime
from typing import Optional

class MessageBase(BaseModel):
    """DTO de base pour Message"""
    role: str = Field(..., description="Rôle de l'émetteur (user ou bot)", pattern="^(user|bot)$")
    content: str = Field(..., description="Contenu du message", min_length=1, max_length=5000)

class MessageCreate(MessageBase):
    """DTO pour la création d'un message"""
    chat_session_id: int = Field(..., description="ID de la session de chat")

class MessageUpdate(BaseModel):
    """DTO pour la mise à jour d'un message (rarement utilisé)"""
    content: Optional[str] = Field(None, min_length=1, max_length=5000)

class Message(MessageBase):
    """DTO pour la réponse"""
    id: int
    chat_session_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
        
         