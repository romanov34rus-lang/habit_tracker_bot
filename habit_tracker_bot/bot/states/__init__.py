"""FSM состояния для диалогов бота"""

from enum import Enum


class UserState(Enum):
    """Состояния пользователя"""

    # Состояния по умолчанию
    IDLE = "idle"  # Бездействие

    # Состояния аутентификации
    WAITING_LOGIN = "waiting_login"  # Ожидание данных для входа
    WAITING_REGISTER = "waiting_register"  # Ожидание данных для регистрации

    # Состояния создания привычки
    WAITING_HABIT_NAME = "waiting_habit_name"  # Ожидание названия привычки
    WAITING_HABIT_DESCRIPTION = "waiting_habit_description"  # Ожидание описания
    WAITING_HABIT_REMINDER = "waiting_habit_reminder"  # Ожидание времени напоминания

    # Состояния редактирования привычки
    EDITING_HABIT_NAME = "editing_habit_name"  # Редактирование названия
    EDITING_HABIT_DESCRIPTION = "editing_habit_description"  # Редактирование описания
    EDITING_HABIT_REMINDER = "editing_habit_reminder"  # Редактирование напоминания


user_states = {}


def set_state(user_id: int, state: UserState):
    """Установка состояния пользователя"""
    user_states[user_id] = state


def get_state(user_id: int) -> UserState:
    """Получение состояния пользователя"""
    return user_states.get(user_id, UserState.IDLE)


def clear_state(user_id: int):
    """Очистка состояния пользователя"""
    if user_id in user_states:
        del user_states[user_id]


def is_state(user_id: int, state: UserState) -> bool:
    """Проверка состояния пользователя"""
    return get_state(user_id) == state