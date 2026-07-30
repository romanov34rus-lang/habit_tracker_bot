class TestUserRegistration:
    """Тесты регистрации пользователя"""

    def test_register_user_success(self, client, test_user_data):
        """Успешная регистрация пользователя"""
        response = client.post("/auth/register", json=test_user_data)

        assert response.status_code == 200
        data = response.json()
        assert data["telegram_id"] == test_user_data["telegram_id"]
        assert data["username"] == test_user_data["username"]
        assert "id" in data
        assert "hashed_password" not in data

    def test_register_user_duplicate(self, client, test_user_data, registered_user):
        """Регистрация существующего пользователя"""
        response = client.post("/auth/register", json=test_user_data)

        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()

    def test_register_user_short_password(self, client, test_user_data):
        """Регистрация с коротким паролем"""
        test_user_data["password"] = "shrt"
        response = client.post("/auth/register", json=test_user_data)

        assert response.status_code in [400, 422]

    def test_register_user_missing_fields(self, client):
        """Регистрация с отсутствующими полями"""
        response = client.post("/auth/register", json={
            "telegram_id": "987654321"
        })
        assert response.status_code == 422


class TestGetCurrentUser:
    """Тесты получения текущего пользователя"""

    def test_get_current_user_success(self, authenticated_client):
        """Получение данных текущего пользователя"""
        response = authenticated_client.get("/auth/me")
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert "telegram_id" in data

    def test_get_current_user_unauthorized(self, client):
        """Получение данных без авторизации"""
        response = client.get("/auth/me")
        assert response.status_code == 401


class TestPasswordHashing:
    """Тесты хеширования паролей"""

    def test_password_not_stored_plain(self, test_db, test_user_data):
        from backend.models.user import User
        from backend.security import get_password_hash

        unique_id = f"unique_{test_user_data['telegram_id']}"

        user = User(
            telegram_id=unique_id,
            username=test_user_data["username"],
            hashed_password=get_password_hash(test_user_data["password"])
        )

        test_db.add(user)
        test_db.commit()
        test_db.refresh(user)

        assert user.hashed_password != test_user_data["password"]
        assert len(user.hashed_password) > len(test_user_data["password"])