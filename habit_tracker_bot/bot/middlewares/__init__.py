"""Middleware для бота (заглушка для совместимости)"""

# В данной версии проекта авторизация проверяется на уровне API запросов
# и FSM состояний. Сложная middleware логика пока не используется,
# чтобы избежать проблем совместимости версий pyTelegramBotAPI 4.x.

class AuthMiddleware:

    def __init__(self):
        pass

    def pre_process(self, message, data):
        pass

    def post_process(self, message, data, exception):
        pass