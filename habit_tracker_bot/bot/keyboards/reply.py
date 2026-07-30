"""Reply клавиатуры"""

from telebot import types
from bot.utils.messages import Messages


def get_auth_keyboard() -> types.ReplyKeyboardMarkup:
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    keyboard.add(
        types.KeyboardButton(Messages.BUTTON_LOGIN),
        types.KeyboardButton(Messages.BUTTON_REGISTER)
    )
    return keyboard

def get_main_keyboard() -> types.ReplyKeyboardMarkup:
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row(
        types.KeyboardButton(Messages.BUTTON_MY_HABITS),
        types.KeyboardButton(Messages.BUTTON_CREATE_HABIT)
    )
    keyboard.row(
        types.KeyboardButton(Messages.BUTTON_STATS),
        types.KeyboardButton(Messages.BUTTON_LOGOUT)
    )
    return keyboard

def get_cancel_keyboard() -> types.ReplyKeyboardMarkup:
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    keyboard.add(types.KeyboardButton(Messages.BUTTON_CANCEL))
    return keyboard