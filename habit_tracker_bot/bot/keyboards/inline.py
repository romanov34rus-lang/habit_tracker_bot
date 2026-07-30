"""Inline клавиатуры"""

from telebot import types
from typing import List, Dict


def get_habits_list_keyboard(habits: List[Dict]) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    for habit in habits:
        habit_id = habit.get("id")
        name = habit.get("name", "Без названия")
        streak = habit.get("streak", 0)
        keyboard.add(
            types.InlineKeyboardButton(
                text=f"{'✅' if streak > 0 else '⬜'} {name} (🔥{streak})",
                callback_data=f"habit_{habit_id}"
            )
        )
    keyboard.add(types.InlineKeyboardButton(text="➕ Создать привычку", callback_data="create_habit"))
    keyboard.add(types.InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_menu"))
    return keyboard


def get_habit_actions_keyboard(habit_id: int) -> types.InlineKeyboardMarkup:
    """Клавиатура действий с привычкой"""
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            text="✅ Выполнено",
            callback_data=f"track_done_{habit_id}"
        ),
        types.InlineKeyboardButton(
            text=" Не выполнено",
            callback_data=f"track_not_done_{habit_id}"
        )
    )
    keyboard.add(
        types.InlineKeyboardButton(
            text="✏️ Изменить",
            callback_data=f"edit_habit_{habit_id}"
        ),
        types.InlineKeyboardButton(
            text="🗑️ Удалить",
            callback_data=f"delete_habit_{habit_id}"
        )
    )
    keyboard.add(
        types.InlineKeyboardButton(
            text="◀️ Назад к списку",
            callback_data="back_to_habits"
        )
    )

    return keyboard


def get_edit_habit_keyboard(habit_id: int) -> types.InlineKeyboardMarkup:
    """Клавиатура редактирования привычки"""
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            text="✏️ Название",
            callback_data=f"edit_name_{habit_id}"
        )
    )
    keyboard.add(
        types.InlineKeyboardButton(
            text="📝 Описание",
            callback_data=f"edit_description_{habit_id}"
        )
    )
    keyboard.add(
        types.InlineKeyboardButton(
            text="⏰ Напоминание",
            callback_data=f"edit_reminder_{habit_id}"
        )
    )
    keyboard.add(
        types.InlineKeyboardButton(
            text="◀️ Назад",
            callback_data=f"habit_{habit_id}"
        )
    )

    return keyboard


def get_confirm_delete_keyboard(habit_id: int) -> types.InlineKeyboardMarkup:
    """Клавиатура подтверждения удаления"""
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            text="✅ Да, удалить",
            callback_data=f"confirm_delete_{habit_id}"
        ),
        types.InlineKeyboardButton(
            text="❌ Отмена",
            callback_data=f"habit_{habit_id}"
        )
    )

    return keyboard


def get_yes_no_keyboard(yes_callback: str, no_callback: str) -> types.InlineKeyboardMarkup:
    """Универсальная клавиатура Да/Нет"""
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(text="✅ Да", callback_data=yes_callback),
        types.InlineKeyboardButton(text=" Нет", callback_data=no_callback)
    )

    return keyboard