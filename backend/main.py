from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.profile_controller import router as profile_router
from app.api.skill_controller import router as skill_router
from app.api.technology_controller import router as technology_router
from app.api.project_controller import router as project_router
#from app.api.project_technology_controller import router as project_technology_router
from app.api.experience__controller import router as experience_router
from app.api.education_controller import router as education_router
from app.api.chat_controller import router as chat_session_router
from app.api.message_controller import router as message_router

app = FastAPI(
    title="Portfolio API",
    description="API du portfolio avec chatbot guidant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Controllers CRUD (DB)
app.include_router(profile_router, prefix="/api")
app.include_router(skill_router, prefix="/api")
app.include_router(technology_router, prefix="/api")
app.include_router(project_router, prefix="/api")
#app.include_router(project_technology_router, prefix="/api")
app.include_router(experience_router, prefix="/api")
app.include_router(education_router, prefix="/api")
app.include_router(chat_session_router, prefix="/api")
app.include_router(message_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Portfolio API", "docs": "/docs"}
