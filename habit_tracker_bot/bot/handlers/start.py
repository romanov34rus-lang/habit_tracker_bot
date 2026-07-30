from telebot import types

from bot.bot_instance import bot
from bot.utils.messages import Messages
from bot.keyboards.reply import get_auth_keyboard, get_main_keyboard
from bot.states import clear_state


def handle_start(message: types.Message):
    """Обработчик команды /start"""
    clear_state(message.from_user.id)
    bot.send_message(
        message.chat.id,
        Messages.WELCOME,
        reply_markup=get_auth_keyboard(),
        parse_mode="Markdown"
    )


def handle_help(message: types.Message):
    """Обработчик команды /help"""
    help_text = (
        "📖 **Справка:**\n\n"
        "/start - Начать работу с ботом\n"
        "/help - Показать справку\n"
        "/cancel - Отменить текущее действие\n\n"
        "**Команды для работы с привычками:**\n"
        "• Создание привычки - кнопка '➕ Создать привычку'\n"
        "• Просмотр списка - кнопка '📋 Мои привычки'\n"
        "• Статистика - кнопка '📊 Статистика'"
    )
    bot.send_message(message.chat.id, help_text, parse_mode="Markdown")


def handle_cancel(message: types.Message):
    """Обработчик команды /cancel"""
    clear_state(message.from_user.id)
    bot.send_message(
        message.chat.id,
        "❌ Действие отменено.",
        reply_markup=get_main_keyboard()
    )


def register(bot_instance):
    """Регистрация обработчиков"""

    @bot_instance.message_handler(commands=['start'])
    def start_command(message: types.Message):
        handle_start(message)

    @bot_instance.message_handler(commands=['help'])
    def help_command(message: types.Message):
        handle_help(message)

    @bot_instance.message_handler(commands=['cancel'])
    def cancel_command(message: types.Message):
        handle_cancel(message)