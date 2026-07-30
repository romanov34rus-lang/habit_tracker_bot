from datetime import datetime
from typing import List, Dict


def format_habit_list(habits: List[Dict]) -> str:
    """Форматирование списка привычек"""
    if not habits:
        return "📭 У вас пока нет привычек."

    result = "📋 **Ваши привычки:**\n\n"

    for idx, habit in enumerate(habits, 1):
        name = habit.get("name", "Без названия")
        streak = habit.get("streak", 0)
        completed = habit.get("total_completed", 0)
        rate = habit.get("completion_rate", 0) * 100

        result += f"{idx}. **{name}**\n"
        result += f"    Серия: {streak} дней\n"
        result += f"   ✅ Выполнено: {completed} раз\n"
        result += f"    Успешность: {rate:.1f}%\n\n"

    return result


def format_habit_detail(habit: Dict) -> str:
    """Форматирование детальной информации о привычке"""
    name = habit.get("name", "Без названия")
    description = habit.get("description", "Нет описания")
    streak = habit.get("streak", 0)
    completed = habit.get("total_completed", 0)
    rate = habit.get("completion_rate", 0) * 100
    reminder = habit.get("reminder_time", "Не установлено")
    period = habit.get("period_days", 21)

    text = f"📝 **{name}**\n\n"
    text += f"📄 Описание: {description}\n\n"
    text += f"🔥 Текущая серия: {streak} дней\n"
    text += f"✅ Всего выполнено: {completed} раз\n"
    text += f"📈 Успешность: {rate:.1f}%\n"
    text += f"⏰ Напоминание: {reminder}\n"
    text += f"📅 Период формирования: {period} дней\n"

    return text


def format_stats(habits: List[Dict]) -> str:
    """Форматирование статистики"""
    if not habits:
        return "📊 Статистика недоступна. Создайте привычки."

    total_habits = len(habits)
    active_habits = sum(1 for h in habits if h.get("is_active", False))
    total_completed = sum(h.get("total_completed", 0) for h in habits)
    avg_rate = sum(h.get("completion_rate", 0) for h in habits) / total_habits * 100
    best_streak = max((h.get("streak", 0) for h in habits), default=0)

    text = "📊 **Ваша статистика:**\n\n"
    text += f"📋 Всего привычек: {total_habits}\n"
    text += f"✅ Активных: {active_habits}\n"
    text += f" Всего выполнений: {total_completed}\n"
    text += f"📈 Средняя успешность: {avg_rate:.1f}%\n"
    text += f" Лучшая серия: {best_streak} дней\n"

    return text


def validate_time_format(time_str: str) -> bool:
    """Проверка формата времени ЧЧ:ММ (строго 5 символов)"""
    # Строка должна быть ровно 5 символов (например, "09:00")
    if not isinstance(time_str, str) or len(time_str) != 5:
        return False

    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False


def truncate_text(text: str, max_length: int) -> str:
    """Обрезка текста до максимальной длины"""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def escape_markdown(text: str) -> str:
    """Экранирование специальных символов Markdown"""
    special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for char in special_chars:
        text = text.replace(char, f"\\{char}")
    return text