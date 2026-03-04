from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import base
#from app.models.profile import Profile

class Skill(base):
    __tablename__ = "skills"#

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    profile_id: Mapped[int] = mapped_column(ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=True)
    level: Mapped[str] = mapped_column(String(50), nullable=True)
    display_order: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # profile: Mapped["Profile"] = relationship("Profile", back_populates="skills")
    profile : Mapped["Profile"] = relationship(back_populates="skills")