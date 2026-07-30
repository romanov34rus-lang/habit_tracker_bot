import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class BotConfig(BaseSettings):
    """Конфигурация Telegram бота"""

    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    API_URL: str = os.getenv("API_URL", "http://localhost:8000")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    TOKEN_TIMEOUT: int = 300
    DATE_FORMAT: str = "%d.%m.%Y"
    MAX_HABIT_NAME_LENGTH: int = 100
    MAX_HABIT_DESCRIPTION_LENGTH: int = 500

    # ✅ Игнорируем переменные backend и scheduler
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


config = BotConfig()