from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api import auth, habits
from backend.database.session import engine
from backend.database.base import Base
from backend.config import settings

import backend.models  # noqa: F401

# Создаем таблицы в базе данных
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Habit Tracker API",
    description="API для управления привычками через Telegram бот",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(habits.router, prefix="/habits", tags=["habits"])


@app.get("/")
def read_root():
    return {
        "message": "Habit Tracker API",
        "status": "online",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}