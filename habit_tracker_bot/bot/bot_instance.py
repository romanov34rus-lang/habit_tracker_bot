import os
import telebot
from bot.config import config

proxy_url = os.getenv("TELEGRAM_PROXY")

if proxy_url:
    print(f"🔗 Подключение через прокси: {proxy_url}")
    bot = telebot.TeleBot(config.BOT_TOKEN, use_class_middlewares=True, proxy=proxy_url)
else:
    bot = telebot.TeleBot(config.BOT_TOKEN, use_class_middlewares=True)