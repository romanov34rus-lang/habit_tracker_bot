"""Задачи для планировщика"""

import logging
import requests
from datetime import datetime
from typing import List, Dict

from scheduler.config import config

logger = logging.getLogger(__name__)


def get_all_active_habits() -> List[Dict]:
    """Получение всех активных привычек"""
    try:
        # Получаем все привычки (без фильтрации по user_id, чтобы получить все)
        response = requests.get(f"{config.API_URL}/habits/all-active")
        if response.status_code == 200:
            return response.json()
        return []
    except requests.exceptions.RequestException as e:
        logger.error(f"Ошибка при получении активных привычек: {e}")
        return []


def get_user_info(user_id: int) -> Dict:
    """Получение информации о пользователе"""
    try:
        response = requests.get(f"{config.API_URL}/auth/users/{user_id}")
        if response.status_code == 200:
            return response.json()
        return {}
    except requests.exceptions.RequestException as e:
        logger.error(f"Ошибка при получении информации о пользователе {user_id}: {e}")
        return {}


def send_notification_to_user(telegram_id: str, message: str):
    """Отправка уведомления пользователю через Telegram бота"""
    from telebot import TeleBot

    if not config.BOT_TOKEN:
        logger.warning("BOT_TOKEN не установлен. Уведомление не отправлено.")
        return False

    try:
        bot = TeleBot(config.BOT_TOKEN)
        bot.send_message(telegram_id, message, parse_mode="Markdown")
        logger.info(f"Уведомление отправлено пользователю {telegram_id}")
        return True
    except Exception as e:
        logger.error(f"Ошибка при отправке уведомления пользователю {telegram_id}: {e}")
        return False


def check_and_send_reminders():
    """
    Главная задача: каждую минуту проверяет текущее время
    и отправляет уведомления тем, у кого reminder_time совпадает с текущим временем.
    """
    # Получаем текущее время в формате ЧЧ:ММ
    current_time = datetime.now().strftime("%H:%M")
    logger.info(f"⏰ Проверка напоминаний на {current_time}")

    # Получаем все активные привычки
    habits = get_all_active_habits()
    logger.info(f"Найдено {len(habits)} активных привычек")

    habits_to_remind = [
        habit for habit in habits
        if habit.get("reminder_time") == current_time
    ]

    if not habits_to_remind:
        logger.info(f"Нет привычек на {current_time}")
        return

    logger.info(f"Найдено {len(habits_to_remind)} привычек для напоминания на {current_time}")

    # Отправляем уведомления
    for habit in habits_to_remind:
        user_id = habit.get("user_id")
        habit_name = habit.get("name", "Без названия")
        habit_description = habit.get("description", "")

        # Получаем информацию о пользователе
        user = get_user_info(user_id)
        telegram_id = user.get("telegram_id")

        if not telegram_id:
            logger.warning(f"Пользователь {user_id} не имеет Telegram ID")
            continue

        # Формируем сообщение
        message = f"⏰ **Напоминание о привычке!**\n\n"
        message += f" **{habit_name}**\n"

        if habit_description:
            message += f" {habit_description}\n"

        message += f"\n⏰ Время: {current_time}\n"
        message += f"\n✅ Не забудьте отметить выполнение в боте!"

        # Отправляем уведомление
        send_notification_to_user(telegram_id, message)

    logger.info(f"✅ Напоминания на {current_time} отправлены")


def transfer_habits_task():
    """Задача переноса невыполненных привычек (каждый день в полночь)"""
    logger.info("Запуск задачи переноса привычек")

    logger.info("Задача переноса привычек завершена")


def cleanup_old_tracking_data():
    """Очистка старых данных отслеживания (раз в неделю)"""
    logger.info("Запуск задачи очистки старых данных")

    logger.info("Очистка старых данных завершена")


def health_check():
    """Проверка работоспособности API (каждые 5 минут)"""
    try:
        response = requests.get(f"{config.API_URL}/health")
        if response.status_code == 200:
            logger.info("✅ API доступен и работает корректно")
            return True
        else:
            logger.error(f"❌ API вернул статус {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ API недоступен: {e}")
        return False