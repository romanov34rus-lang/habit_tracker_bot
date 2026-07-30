from bot.bot_instance import bot
from bot.handlers import start, auth, habits, callbacks
from bot.middlewares import AuthMiddleware

bot.setup_middleware(AuthMiddleware())

start.register(bot)
auth.register(bot)
habits.register(bot)
callbacks.register(bot)

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Обработчик всех остальных сообщений"""
    bot.send_message(
        message.chat.id,
        "Я вас не понимаю. Используйте /start для начала работы."
    )

def run_bot():
    """Запуск бота"""
    print("🤖 Бот запущен и слушает обновления...")
    bot.infinity_polling(timeout=60, long_polling_timeout=60)

if __name__ == "__main__":
    run_bot()