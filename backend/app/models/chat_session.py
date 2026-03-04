from sqlalchemy import DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import List, Optional

from app.db.base import base

class ChatSession(base):
    __tablename__ = "chat_sessions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    # Pas de visitor_id - session complètement anonyme

    # Relation vers Message
    messages: Mapped[List["Message"]] = relationship(
        "Message", 
        back_populates="chat_session",
        cascade="all, delete-orphan"
    )