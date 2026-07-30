from telebot import types
import requests

from bot.bot_instance import bot
from bot.config import config
from bot.utils.messages import Messages
from bot.utils.formatter import format_habit_detail
from bot.keyboards.inline import (
    get_habits_list_keyboard,
    get_habit_actions_keyboard,
    get_edit_habit_keyboard,
    get_confirm_delete_keyboard
)
from bot.keyboards.reply import get_main_keyboard
from bot.states import set_state, UserState


def handle_callback(call: types.CallbackQuery):
    callback_data = call.data

    if callback_data == "back_to_menu":
        bot.edit_message_text(Messages.MAIN_MENU, call.message.chat.id, call.message.message_id,
                              reply_markup=get_main_keyboard())
        return

    if callback_data == "back_to_habits":
        try:
            response = requests.get(f"{config.API_URL}/habits/", params={"user_id": 1})
            if response.status_code == 200:
                habits = response.json()
                text = Messages.HABITS_LIST if habits else Messages.NO_HABITS
                keyboard = get_habits_list_keyboard(habits) if habits else get_main_keyboard()
                bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=keyboard,
                                      parse_mode="Markdown")
            else:
                bot.answer_callback_query(call.id, Messages.ERROR)
        except requests.exceptions.RequestException:
            bot.answer_callback_query(call.id, Messages.ERROR)
        return

    if callback_data == "create_habit":
        set_state(call.from_user.id, UserState.WAITING_HABIT_NAME)
        bot.send_message(call.message.chat.id, Messages.CREATE_HABIT_PROMPT, reply_markup=types.ReplyKeyboardRemove())
        return

    if callback_data.startswith("habit_"):
        habit_id = int(callback_data.split("_")[1])
        try:
            response = requests.get(f"{config.API_URL}/habits/{habit_id}", params={"user_id": 1})
            if response.status_code == 200:
                habit = response.json()
                text = format_habit_detail(habit)
                keyboard = get_habit_actions_keyboard(habit_id)
                bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=keyboard,
                                      parse_mode="Markdown")
            else:
                bot.answer_callback_query(call.id, "Привычка не найдена")
        except requests.exceptions.RequestException:
            bot.answer_callback_query(call.id, Messages.ERROR)
        return

    if callback_data.startswith("track_done_"):
        habit_id = int(callback_data.split("_")[2])
        try:
            response = requests.post(f"{config.API_URL}/habits/{habit_id}/track",
                                     params={"user_id": 1, "is_completed": True})
            if response.status_code == 200:
                bot.answer_callback_query(call.id, Messages.TRACK_SUCCESS, show_alert=True)
                res = requests.get(f"{config.API_URL}/habits/{habit_id}", params={"user_id": 1})
                if res.status_code == 200:
                    bot.edit_message_text(format_habit_detail(res.json()), call.message.chat.id,
                                          call.message.message_id, reply_markup=get_habit_actions_keyboard(habit_id),
                                          parse_mode="Markdown")
            else:
                bot.answer_callback_query(call.id, Messages.ERROR)
        except requests.exceptions.RequestException:
            bot.answer_callback_query(call.id, Messages.ERROR)
        return

    if callback_data.startswith("track_not_done_"):
        habit_id = int(callback_data.split("_")[3])
        try:
            response = requests.post(f"{config.API_URL}/habits/{habit_id}/track",
                                     params={"user_id": 1, "is_completed": False})
            if response.status_code == 200:
                bot.answer_callback_query(call.id, Messages.TRACK_FAIL, show_alert=True)
                res = requests.get(f"{config.API_URL}/habits/{habit_id}", params={"user_id": 1})
                if res.status_code == 200:
                    bot.edit_message_text(format_habit_detail(res.json()), call.message.chat.id,
                                          call.message.message_id, reply_markup=get_habit_actions_keyboard(habit_id),
                                          parse_mode="Markdown")
            else:
                bot.answer_callback_query(call.id, Messages.ERROR)
        except requests.exceptions.RequestException:
            bot.answer_callback_query(call.id, Messages.ERROR)
        return

    if callback_data.startswith("edit_habit_"):
        habit_id = int(callback_data.split("_")[2])
        bot.edit_message_text("✏️ Выберите что изменить:", call.message.chat.id, call.message.message_id,
                              reply_markup=get_edit_habit_keyboard(habit_id))
        return

    if callback_data.startswith("delete_habit_"):
        habit_id = int(callback_data.split("_")[2])
        bot.edit_message_text("🗑️ Вы уверены, что хотите удалить эту привычку?", call.message.chat.id,
                              call.message.message_id, reply_markup=get_confirm_delete_keyboard(habit_id))
        return

    if callback_data.startswith("confirm_delete_"):
        habit_id = int(callback_data.split("_")[2])
        try:
            response = requests.delete(f"{config.API_URL}/habits/{habit_id}", params={"user_id": 1})
            if response.status_code == 200:
                bot.answer_callback_query(call.id, Messages.HABIT_DELETED, show_alert=True)
                res = requests.get(f"{config.API_URL}/habits/", params={"user_id": 1})
                if res.status_code == 200:
                    habits = res.json()
                    text = Messages.HABITS_LIST if habits else Messages.NO_HABITS
                    keyboard = get_habits_list_keyboard(habits) if habits else get_main_keyboard()
                    bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=keyboard,
                                          parse_mode="Markdown")
            else:
                bot.answer_callback_query(call.id, Messages.ERROR)
        except requests.exceptions.RequestException:
            bot.answer_callback_query(call.id, Messages.ERROR)
        return

    if callback_data.startswith("edit_name_"):
        habit_id = int(callback_data.split("_")[2])
        set_state(call.from_user.id, UserState.EDITING_HABIT_NAME)
        call.from_user.editing_habit_id = habit_id
        bot.send_message(call.message.chat.id, "✏️ Введите новое название привычки:",
                         reply_markup=types.ReplyKeyboardRemove())
        return

    if callback_data.startswith("edit_description_"):
        habit_id = int(callback_data.split("_")[2])
        set_state(call.from_user.id, UserState.EDITING_HABIT_DESCRIPTION)
        call.from_user.editing_habit_id = habit_id
        bot.send_message(call.message.chat.id, "📝 Введите новое описание (или '-' чтобы удалить):",
                         reply_markup=types.ReplyKeyboardRemove())
        return

    if callback_data.startswith("edit_reminder_"):
        habit_id = int(callback_data.split("_")[2])
        set_state(call.from_user.id, UserState.EDITING_HABIT_REMINDER)
        call.from_user.editing_habit_id = habit_id
        bot.send_message(call.message.chat.id, "⏰ Введите новое время напоминания (ЧЧ:ММ):",
                         reply_markup=types.ReplyKeyboardRemove())
        return


def register(bot_instance):
    @bot_instance.callback_query_handler(func=lambda call: True)
    def callback_handler(call: types.CallbackQuery):
        handle_callback(call)