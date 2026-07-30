import os
from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import List, Optional

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(BASE_DIR, ".env")


class Settings(BaseSettings):
    # Настройки базы данных
    POSTGRES_USER: str = "habit_user"
    POSTGRES_PASSWORD: str = "secure_password_2024"
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: str = "5433"
    POSTGRES_DB: str = "habits_db"
    DATABASE_URL: Optional[str] = None

    # Настройки безопасности
    SECRET_KEY: str = "p1cKOeIMciFJlvgb7Eb9gO11TtiZKEQuQRCMO3i-Fwo"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Настройки CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000", "https://t.me"]

    # Настройки приложения
    HABIT_PERIOD_DAYS: int = 21

    model_config = ConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def get_database_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


settings = Settings()