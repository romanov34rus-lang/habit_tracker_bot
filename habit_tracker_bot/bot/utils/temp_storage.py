"""
Глобальное хранилище временных данных для FSM состояний.
Используется для хранения данных создаваемой привычки.
"""

# Словарь для хранения временных данных пользователей
# Ключ: user_id (int), Значение: dict с данными привычки
user_temp_data = {}


def set_user_temp_data(user_id: int, data: dict):
    """Установить временные данные для пользователя"""
    user_temp_data[user_id] = data


def get_user_temp_data(user_id: int) -> dict:
    """Получить временные данные пользователя"""
    return user_temp_data.get(user_id, {})


def clear_user_temp_data(user_id: int):
    """Очистить временные данные пользователя"""
    if user_id in user_temp_data:
        del user_temp_data[user_id]


def get_user_temp_value(user_id: int, key: str, default=None):
    """Получить конкретное значение из временных данных"""
    return user_temp_data.get(user_id, {}).get(key, default)


def set_user_temp_value(user_id: int, key: str, value):
    """Установить конкретное значение во временные данные"""
    if user_id not in user_temp_data:
        user_temp_data[user_id] = {}
    user_temp_data[user_id][key] = value