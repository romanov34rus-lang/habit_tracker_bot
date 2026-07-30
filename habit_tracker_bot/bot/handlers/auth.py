from telebot import types
import requests

from bot.bot_instance import bot
from bot.config import config
from bot.utils.messages import Messages
from bot.keyboards.reply import get_auth_keyboard, get_main_keyboard
from bot.states import set_state, get_state, clear_state, UserState


def handle_login_button(message: types.Message):
    """Обработчик кнопки 'Войти'"""
    set_state(message.from_user.id, UserState.WAITING_LOGIN)
    bot.send_message(
        message.chat.id,
        Messages.LOGIN_PROMPT,
        reply_markup=types.ReplyKeyboardRemove(),
        parse_mode="Markdown"
    )


def handle_register_button(message: types.Message):
    """Обработчик кнопки 'Зарегистрироваться'"""
    set_state(message.from_user.id, UserState.WAITING_REGISTER)
    bot.send_message(
        message.chat.id,
        Messages.REGISTER_PROMPT,
        reply_markup=types.ReplyKeyboardRemove(),
        parse_mode="Markdown"
    )


def handle_login(message: types.Message):
    """Обработчик входа в систему"""
    password = message.text.strip()
    telegram_id = str(message.from_user.id)

    try:
        response = requests.post(
            f"{config.API_URL}/auth/token",
            data={
                "username": telegram_id,
                "password": password
            }
        )

        if response.status_code == 200:
            clear_state(message.from_user.id)
            bot.send_message(
                message.chat.id,
                Messages.LOGIN_SUCCESS,
                reply_markup=get_main_keyboard()
            )
        else:
            bot.send_message(
                message.chat.id,
                " Неверный пароль. Попробуйте еще раз.",
                reply_markup=get_auth_keyboard()
            )
            clear_state(message.from_user.id)
    except requests.exceptions.RequestException:
        bot.send_message(
            message.chat.id,
            Messages.ERROR,
            reply_markup=get_auth_keyboard()
        )
        clear_state(message.from_user.id)


def handle_register(message: types.Message):
    """Обработчик регистрации"""
    text = message.text.strip()
    parts = text.split(':')

    if len(parts) != 2:
        bot.send_message(
            message.chat.id,
            "❌ Неверный формат. Введите: `username:password`",
            reply_markup=get_auth_keyboard(),
            parse_mode="Markdown"
        )
        clear_state(message.from_user.id)
        return

    username, password = parts[0].strip(), parts[1].strip()
    telegram_id = str(message.from_user.id)

    if len(password) < 8:
        bot.send_message(
            message.chat.id,
            "❌ Пароль должен содержать минимум 8 символов.",
            reply_markup=get_auth_keyboard()
        )
        clear_state(message.from_user.id)
        return

    try:
        response = requests.post(
            f"{config.API_URL}/auth/register",
            json={
                "telegram_id": telegram_id,
                "username": username,
                "password": password
            }
        )

        if response.status_code == 200:
            bot.send_message(
                message.chat.id,
                f"✅ Регистрация прошла успешно!\n\nВаш Telegram ID: `{telegram_id}`\nТеперь нажмите 'Войти' чтобы продолжить.",
                reply_markup=get_auth_keyboard(),
                parse_mode="Markdown"
            )
        else:
            error_detail = response.json().get("detail", "Ошибка регистрации")
            bot.send_message(
                message.chat.id,
                f"❌ {error_detail}",
                reply_markup=get_auth_keyboard()
            )
        clear_state(message.from_user.id)
    except requests.exceptions.RequestException as e:
        bot.send_message(
            message.chat.id,
            Messages.ERROR,
            reply_markup=get_auth_keyboard()
        )
        clear_state(message.from_user.id)


def handle_logout(message: types.Message):
    """Обработчик выхода из системы"""
    clear_state(message.from_user.id)
    bot.send_message(
        message.chat.id,
        "👋 Вы вышли из системы.",
        reply_markup=get_auth_keyboard()
    )


def register(bot_instance):
    """Регистрация обработчиков"""

    # Обработчик кнопки "Войти" - проверяем ТОЧНОЕ совпадение текста
    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_LOGIN)
    def login_button_handler(message: types.Message):
        handle_login_button(message)

    # Обработчик кнопки "Зарегистрироваться"
    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_REGISTER)
    def register_button_handler(message: types.Message):
        handle_register_button(message)

    # Обработчик состояния ожидания логина (когда пользователь вводит пароль)
    @bot_instance.message_handler(func=lambda message: get_state(message.from_user.id) == UserState.WAITING_LOGIN)
    def login_handler(message: types.Message):
        handle_login(message)

    # Обработчик состояния ожидания регистрации
    @bot_instance.message_handler(func=lambda message: get_state(message.from_user.id) == UserState.WAITING_REGISTER)
    def register_handler(message: types.Message):
        handle_register(message)

    # Обработчик кнопки "Выйти"
    @bot_instance.message_handler(func=lambda message: message.text == Messages.BUTTON_LOGOUT)
    def logout_handler(message: types.Message):
        handle_logout(message)