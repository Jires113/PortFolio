from app.db.base import base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.project import Project
    from app.models.technology import Technology


class ProjectTechnology(base):
    __tablename__ = "project_technologies"

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE"),
        primary_key=True,
        index=True
    )
    technology_id: Mapped[int] = mapped_column(
        ForeignKey("technologies.id", ondelete="CASCADE"),
        primary_key=True,
        index=True
    )

    project: Mapped["Project"] = relationship(
        "Project",
        back_populates="project_technologies"
    )
    technology: Mapped["Technology"] = relationship(
        "Technology",
        back_populates="projects"
    )