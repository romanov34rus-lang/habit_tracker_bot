from telebot import types
import requests

from bot.bot_instance import bot
from bot.config import config
from bot.utils.messages import Messages
from bot.utils.formatter import format_habit_list, format_stats, validate_time_format
from bot.utils.temp_storage import set_user_temp_value, clear_user_temp_data, get_user_temp_data
from bot.keyboards.reply import get_main_keyboard, get_cancel_keyboard
from bot.keyboards.inline import get_habits_list_keyboard
from bot.states import set_state, get_state, clear_state, UserState


def handle_my_habits(message: types.Message):
    try:
        response = requests.get(f"{config.API_URL}/habits/", params={"user_id": 1})

        if response.status_code == 200:
            habits = response.json()
            if habits:
                text = format_habit_list(habits)
                keyboard = get_habits_list_keyboard(habits)
            else:
                text = Messages.NO_HABITS
                keyboard = get_main_keyboard()
            bot.send_message(message.chat.id, text, reply_markup=keyboard, parse_mode="Markdown")
        else:
            bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())
    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())


def handle_create_habit_button(message: types.Message):
    set_state(message.from_user.id, UserState.WAITING_HABIT_NAME)
    bot.send_message(message.chat.id, Messages.CREATE_HABIT_PROMPT, reply_markup=get_cancel_keyboard())


def handle_habit_name(message: types.Message):
    if message.text == Messages.BUTTON_CANCEL:
        clear_state(message.from_user.id)
        clear_user_temp_data(message.from_user.id)
        bot.send_message(message.chat.id, "❌ Создание привычки отменено.", reply_markup=get_main_keyboard())
        return

    name = message.text.strip()
    if len(name) < 3 or len(name) > config.MAX_HABIT_NAME_LENGTH:
        bot.send_message(message.chat.id, Messages.HABIT_NAME_ERROR, reply_markup=get_cancel_keyboard())
        return

    # СОХРАНЯЕМ НАЗВАНИЕ ВО ВРЕМЕННОЕ ХРАНИЛИЩЕ
    set_user_temp_value(message.from_user.id, 'name', name)

    set_state(message.from_user.id, UserState.WAITING_HABIT_DESCRIPTION)
    bot.send_message(message.chat.id, Messages.HABIT_DESCRIPTION_PROMPT, reply_markup=get_cancel_keyboard(),
                     parse_mode="Markdown")


def handle_habit_description(message: types.Message):
    if message.text == Messages.BUTTON_CANCEL:
        clear_state(message.from_user.id)
        clear_user_temp_data(message.from_user.id)
        bot.send_message(message.chat.id, "❌ Создание привычки отменено.", reply_markup=get_main_keyboard())
        return

    description = None if message.text.strip() == '-' else message.text.strip()
    if description and len(description) > config.MAX_HABIT_DESCRIPTION_LENGTH:
        bot.send_message(message.chat.id,
                         f"❌ Описание слишком длинное. Максимум {config.MAX_HABIT_DESCRIPTION_LENGTH} символов.",
                         reply_markup=get_cancel_keyboard())
        return

    # СОХРАНЯЕМ ОПИСАНИЕ ВО ВРЕМЕННОЕ ХРАНИЛИЩЕ
    set_user_temp_value(message.from_user.id, 'description', description)

    set_state(message.from_user.id, UserState.WAITING_HABIT_REMINDER)
    bot.send_message(message.chat.id, Messages.HABIT_REMINDER_PROMPT, reply_markup=get_cancel_keyboard(),
                     parse_mode="Markdown")


def handle_habit_reminder(message: types.Message):
    if message.text == Messages.BUTTON_CANCEL:
        clear_state(message.from_user.id)
        clear_user_temp_data(message.from_user.id)
        bot.send_message(message.chat.id, "❌ Создание привычки отменено.", reply_markup=get_main_keyboard())
        return

    reminder_time = message.text.strip()
    if not validate_time_format(reminder_time):
        bot.send_message(message.chat.id, "❌ Неверный формат времени. Используйте ЧЧ:ММ (например, 09:00).",
                         reply_markup=get_cancel_keyboard())
        return

    # ПОЛУЧАЕМ ВСЕ ВРЕМЕННЫЕ ДАННЫЕ
    habit_data = get_user_temp_data(message.from_user.id)
    habit_data['reminder_time'] = reminder_time

    try:
        response = requests.post(
            f"{config.API_URL}/habits/",
            json={
                "name": habit_data.get('name'),
                "description": habit_data.get('description'),
                "reminder_time": reminder_time,
                "period_days": 21
            },
            params={"user_id": 1}
        )

        if response.status_code == 200:
            bot.send_message(message.chat.id, Messages.HABIT_CREATED, reply_markup=get_main_keyboard())
        else:
            bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())
    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())

    # ОЧИЩАЕМ СОСТОЯНИЕ И ВРЕМЕННЫЕ ДАННЫЕ
    clear_state(message.from_user.id)
    clear_user_temp_data(message.from_user.id)


def handle_stats(message: types.Message):
    try:
        response = requests.get(f"{config.API_URL}/habits/", params={"user_id": 1})
        if response.status_code == 200:
            habits = response.json()
            text = format_stats(habits)
            bot.send_message(message.chat.id, text, reply_markup=get_main_keyboard(), parse_mode="Markdown")
        else:
            bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())
    except requests.exceptions.RequestException:
        bot.send_message(message.chat.id, Messages.ERROR, reply_markup=get_main_keyboard())


def register(bot_instance):
    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_MY_HABITS)
    def my_habits_handler(message: types.Message):
        handle_my_habits(message)

    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_CREATE_HABIT)
    def create_habit_button_handler(message: types.Message):
        handle_create_habit_button(message)

    @bot_instance.message_handler(func=lambda message: get_state(message.from_user.id) == UserState.WAITING_HABIT_NAME)
    def habit_name_handler(message: types.Message):
        handle_habit_name(message)

    @bot_instance.message_handler(
        func=lambda message: get_state(message.from_user.id) == UserState.WAITING_HABIT_DESCRIPTION)
    def habit_description_handler(message: types.Message):
        handle_habit_description(message)

    @bot_instance.message_handler(
        func=lambda message: get_state(message.from_user.id) == UserState.WAITING_HABIT_REMINDER)
    def habit_reminder_handler(message: types.Message):
        handle_habit_reminder(message)

    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_STATS)
    def stats_handler(message: types.Message):
        handle_stats(message)