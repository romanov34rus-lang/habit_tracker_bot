import logging
import sys
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from scheduler.config import config
from scheduler.tasks import (
    check_and_send_reminders,
    transfer_habits_task,
    cleanup_old_tracking_data,
    health_check
)

# Настройка логгирования
logging.basicConfig(
    level=logging.INFO if not config.DEBUG else logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('scheduler.log', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)


def create_scheduler() -> BlockingScheduler:
    """Создание и настройка планировщика"""
    scheduler = BlockingScheduler(timezone=config.TIMEZONE)

    # ГЛАВНАЯ ЗАДАЧА: Проверка напоминаний каждую минуту
    scheduler.add_job(
        check_and_send_reminders,
        IntervalTrigger(minutes=1),
        id='check_reminders',
        name='Проверка и отправка напоминаний (каждую минуту)',
        replace_existing=True
    )
    logger.info("✅ Задача 'check_reminders' запланирована с интервалом 1 минута")

    # Задача переноса привычек (каждый день в полночь)
    scheduler.add_job(
        transfer_habits_task,
        CronTrigger(hour=0, minute=0),
        id='transfer_habits',
        name='Перенос невыполненных привычек',
        replace_existing=True
    )
    logger.info("✅ Задача 'transfer_habits' запланирована на 00:00")

    # Задача очистки старых данных (раз в неделю в воскресенье в 3:00)
    scheduler.add_job(
        cleanup_old_tracking_data,
        CronTrigger(day_of_week='sun', hour=3, minute=0),
        id='cleanup_data',
        name='Очистка старых данных',
        replace_existing=True
    )
    logger.info("✅ Задача 'cleanup_data' запланирована на воскресенье 03:00")

    # Задача проверки здоровья API (каждые 5 минут)
    scheduler.add_job(
        health_check,
        IntervalTrigger(minutes=5),
        id='health_check',
        name='Проверка работоспособности API',
        replace_existing=True
    )
    logger.info("✅ Задача 'health_check' запланирована с интервалом 5 минут")

    return scheduler


def main():
    """Основная функция"""
    logger.info("=" * 60)
    logger.info("🕐 Запуск планировщика задач Habit Tracker")
    logger.info(f"🌍 Часовой пояс: {config.TIMEZONE}")
    logger.info("=" * 60)

    try:
        scheduler = create_scheduler()
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("👋 Планировщик остановлен пользователем")
    except Exception as e:
        logger.error(f"❌ Ошибка в планировщике: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()