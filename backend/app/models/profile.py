from sqlalchemy import String, Text, DateTime
from sqlalchemy.sql import func
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import base
#from app.models.skill import Skill
# from app.models.project import Project
# from app.models.experience import Experience
# from app.models.education import Education
# from app.models.message import Message
# from app.models.chat_session import ChatSession

class Profile(base):
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    title: Mapped[str] = mapped_column(String(100), nullable=True)
    bio: Mapped[str] = mapped_column(Text, nullable=True)
    email: Mapped[str] = mapped_column(String(120), nullable=True)
    linkedin_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    github_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(onupdate=func.now(), nullable=True)

    skills : Mapped[list["Skill"]] = relationship(back_populates="profile", cascade="all, delete-orphan")
#skills: Mapped[list["Skill"]] = relationship("Skill", back_populates="profile", cascade="all, delete-orphan")
    projects: Mapped[list["Project"]] = relationship(back_populates="profile", cascade="all, delete-orphan")
    experiences: Mapped[list["Experience"]] = relationship( back_populates="profile", cascade="all, delete-orphan")
    educations: Mapped[list["Education"]] = relationship(back_populates="profile", cascade="all, delete-orphan")
    

