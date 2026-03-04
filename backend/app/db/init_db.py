import asyncio

from app.db.session import engine
from app.db.base import base

# Import des modèles pour enregistrer les tables dans metadata
from app.models.chat_session import ChatSession  # noqa: F401
from app.models.education import Education  # noqa: F401
from app.models.experience import Experience  # noqa: F401
from app.models.message import Message  # noqa: F401
from app.models.profile import Profile  # noqa: F401
from app.models.project import Project  # noqa: F401
from app.models.skill import Skill  # noqa: F401
from app.models.technology import Technology  # noqa: F401
from app.models.project_technology import ProjectTechnology  # noqa: F401


async def init_db(drop_all: bool = False) -> None:
    async with engine.begin() as conn:
        if drop_all:
            await conn.run_sync(base.metadata.drop_all)
        await conn.run_sync(base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(init_db(drop_all=True))
    print("Tables créées avec succès")
