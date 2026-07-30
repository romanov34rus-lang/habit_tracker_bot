from unittest.mock import Mock, patch


class TestStartHandler:
    """Тесты обработчика /start"""

    @patch('bot.handlers.start.telebot.TeleBot')
    def test_start_command(self, mock_telebot):
        """Обработка команды /start"""
        from bot.handlers.start import handle_start

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_start(message)

        mock_telebot.assert_called_once_with("")
        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.start.telebot.TeleBot')
    def test_help_command(self, mock_telebot):
        """Обработка команды /help"""
        from bot.handlers.start import handle_help

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456

        handle_help(message)

        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.start.telebot.TeleBot')
    def test_cancel_command(self, mock_telebot):
        """Обработка команды /cancel"""
        from bot.handlers.start import handle_cancel

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_cancel(message)

        mock_bot_instance.send_message.assert_called_once()


class TestAuthHandler:
    """Тесты обработчиков аутентификации"""

    @patch('bot.handlers.auth.requests.post')
    @patch('bot.handlers.auth.telebot.TeleBot')
    def test_login_success(self, mock_telebot, mock_post):
        """Успешный вход"""
        from bot.handlers.auth import handle_login

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "test_token", "token_type": "bearer"}
        mock_post.return_value = mock_response

        message = Mock()
        message.text = "123456789:testpassword"
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_login(message)

        mock_post.assert_called_once()
        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.auth.requests.post')
    @patch('bot.handlers.auth.telebot.TeleBot')
    def test_login_wrong_password(self, mock_telebot, mock_post):
        """Неверный пароль при входе"""
        from bot.handlers.auth import handle_login

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        mock_response = Mock()
        mock_response.status_code = 401
        mock_post.return_value = mock_response

        message = Mock()
        message.text = "123456789:wrongpassword"
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_login(message)

        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.auth.telebot.TeleBot')
    def test_login_invalid_format(self, mock_telebot):
        """Неверный формат данных для входа"""
        from bot.handlers.auth import handle_login

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.text = "invalid_format"
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_login(message)

        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.auth.requests.post')
    @patch('bot.handlers.auth.telebot.TeleBot')
    def test_register_success(self, mock_telebot, mock_post):
        """Успешная регистрация"""
        from bot.handlers.auth import handle_register

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        message = Mock()
        message.text = "123456789:test_user:testpassword123"
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_register(message)

        mock_post.assert_called_once()
        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.auth.telebot.TeleBot')
    def test_register_short_password(self, mock_telebot):
        """Регистрация с коротким паролем"""
        from bot.handlers.auth import handle_register

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.text = "123456789:test_user:short"
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_register(message)

        mock_bot_instance.send_message.assert_called_once()


class TestHabitsHandler:
    """Тесты обработчиков привычек"""

    @patch('bot.handlers.habits.requests.get')
    @patch('bot.handlers.habits.telebot.TeleBot')
    def test_my_habits_success(self, mock_telebot, mock_get):
        """Получение списка привычек"""
        from bot.handlers.habits import handle_my_habits

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 1, "name": "Test Habit", "streak": 5, "total_completed": 10, "completion_rate": 0.8}]
        mock_get.return_value = mock_response

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_my_habits(message)

        mock_get.assert_called_once()
        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.habits.requests.get')
    @patch('bot.handlers.habits.telebot.TeleBot')
    def test_my_habits_empty(self, mock_telebot, mock_get):
        """Пустой список привычек"""
        from bot.handlers.habits import handle_my_habits

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = []
        mock_get.return_value = mock_response

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_my_habits(message)

        mock_bot_instance.send_message.assert_called_once()

    @patch('bot.handlers.habits.telebot.TeleBot')
    def test_create_habit_button(self, mock_telebot):
        """Нажатие кнопки создания привычки"""
        from bot.handlers.habits import handle_create_habit_button

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        message = Mock()
        message.chat = Mock()
        message.chat.id = 123456
        message.from_user = Mock()
        message.from_user.id = 123456

        handle_create_habit_button(message)

        mock_bot_instance.send_message.assert_called_once()


class TestCallbackHandler:
    """Тесты обработчиков callback запросов"""

    @patch('bot.handlers.callbacks.telebot.TeleBot')
    def test_callback_back_to_menu(self, mock_telebot):
        """Callback возврата в меню"""
        from bot.handlers.callbacks import handle_callback

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        call = Mock()
        call.data = "back_to_menu"
        call.message = Mock()
        call.message.chat = Mock()
        call.message.chat.id = 123456
        call.message.message_id = 789

        handle_callback(call)

        mock_bot_instance.edit_message_text.assert_called_once()

    @patch('bot.handlers.callbacks.telebot.TeleBot')
    def test_callback_create_habit(self, mock_telebot):
        """Callback создания привычки"""
        from bot.handlers.callbacks import handle_callback

        mock_bot_instance = Mock()
        mock_telebot.return_value = mock_bot_instance

        call = Mock()
        call.data = "create_habit"
        call.from_user = Mock()
        call.from_user.id = 123456
        call.message = Mock()
        call.message.chat = Mock()
        call.message.chat.id = 123456

        handle_callback(call)

        mock_bot_instance.send_message.assert_called_once()


class TestFormatter:
    """Тесты утилит форматирования"""

    def test_format_habit_list(self):
        """Форматирование списка привычек"""
        from bot.utils.formatter import format_habit_list

        habits = [{"id": 1, "name": "Morning Run", "streak": 5, "total_completed": 10, "completion_rate": 0.8,
                   "is_active": True}]
        result = format_habit_list(habits)

        assert "Morning Run" in result
        assert "5" in result

    def test_format_habit_list_empty(self):
        """Форматирование пустого списка"""
        from bot.utils.formatter import format_habit_list

        result = format_habit_list([])
        assert "нет привычек" in result.lower()

    def test_validate_time_format(self):
        """Проверка формата времени"""
        from bot.utils.formatter import validate_time_format

        assert validate_time_format("09:00") is True
        assert validate_time_format("23:59") is True
        assert validate_time_format("9:00") is False
        assert validate_time_format("25:00") is False
        assert validate_time_format("invalid") is False

    def test_truncate_text(self):
        """Обрезка текста"""
        from bot.utils.formatter import truncate_text

        assert len(truncate_text("This is a long text", 10)) <= 10
        assert truncate_text("This is a long text", 10).endswith("...")
        assert truncate_text("Short", 100) == "Short"


class TestStates:
    """Тесты состояний"""

    def test_set_and_get_state(self):
        """Установка и получение состояния"""
        from bot.states import set_state, get_state, UserState

        user_id = 123456
        set_state(user_id, UserState.WAITING_LOGIN)
        assert get_state(user_id) == UserState.WAITING_LOGIN

    def test_clear_state(self):
        """Очистка состояния"""
        from bot.states import set_state, get_state, clear_state, UserState

        user_id = 123456
        set_state(user_id, UserState.WAITING_LOGIN)
        clear_state(user_id)

        assert get_state(user_id) == UserState.IDLE

    def test_is_state(self):
        """Проверка состояния"""
        from bot.states import set_state, is_state, UserState

        user_id = 123456
        set_state(user_id, UserState.WAITING_LOGIN)

        assert is_state(user_id, UserState.WAITING_LOGIN) is True
        assert is_state(user_id, UserState.IDLE) is False