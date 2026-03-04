from typing import List
from app.db.base import base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Technology(base):
    __tablename__ = "technologies"

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)

    projects: Mapped[List["ProjectTechnology"]] = relationship(
        "ProjectTechnology",
        back_populates="technology",
        cascade="all, delete-orphan"
    )