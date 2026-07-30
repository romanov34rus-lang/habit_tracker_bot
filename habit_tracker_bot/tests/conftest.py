import os
import sys
import pytest
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.database.base import Base
from backend.database.session import get_db
from backend.main import app

TEST_DATABASE_URL = "sqlite:///:memory:"


@pytest.fixture(scope="session")
def test_engine():
    engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def test_db(test_engine) -> Generator[Session, None, None]:
    connection = test_engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection)

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture(scope="function")
def override_get_db(test_db):
    def _override_get_db():
        yield test_db

    return _override_get_db


@pytest.fixture(scope="function")
def client(test_db, override_get_db) -> Generator[TestClient, None, None]:
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def test_user_data():
    return {
        "telegram_id": "123456789",
        "username": "test_user",
        "password": "test1234",
        "full_name": "Test User"
    }


@pytest.fixture
def test_habit_data():
    return {
        "name": "Test Habit",
        "description": "This is a test habit",
        "reminder_time": "09:00",
        "period_days": 21
    }


@pytest.fixture
def registered_user(client, test_user_data) -> dict:
    response = client.post("/auth/register", json=test_user_data)
    assert response.status_code == 200, f"Регистрация не удалась: {response.json()}"
    return response.json()


@pytest.fixture
def auth_token(client, test_user_data, registered_user):
    response = client.post(
        "/auth/token",
        data={
            "username": test_user_data["telegram_id"],
            "password": test_user_data["password"]
        }
    )
    assert response.status_code == 200, f"Вход не удался: {response.json()}"
    token = response.json().get("access_token")
    assert token, "Токен отсутствует в ответе!"
    return token


@pytest.fixture
def authenticated_client(client, auth_token):
    client.headers["Authorization"] = f"Bearer {auth_token}"
    return client