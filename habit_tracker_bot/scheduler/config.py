import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE)


class SchedulerConfig:
    """Конфигурация планировщика задач"""

    # URL backend API
    API_URL: str = os.getenv("API_URL", "http://localhost:8000")

    # Время отправки уведомлений (по умолчанию 9:00)
    NOTIFICATION_TIME: str = os.getenv("NOTIFICATION_TIME", "09:00")

    # Часовой пояс
    TIMEZONE: str = os.getenv("TIMEZONE", "Europe/Moscow")

    # Интервал проверки задач (в секундах)
    CHECK_INTERVAL: int = int(os.getenv("CHECK_INTERVAL", "60"))

    # Включить отладку
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

    # Токен бота для отправки уведомлений
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")


config = SchedulerConfig()