class TestCreateHabit:
    def test_create_habit_success(self, authenticated_client, test_habit_data):
        response = authenticated_client.post("/habits/", json=test_habit_data)
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        data = response.json()
        assert data["name"] == test_habit_data["name"]
        assert "id" in data

    def test_create_habit_unauthorized(self, client, test_habit_data):
        response = client.post("/habits/", json=test_habit_data)
        assert response.status_code == 401

    def test_create_habit_invalid_name(self, authenticated_client):
        response = authenticated_client.post("/habits/", json={
            "name": "AB",
            "description": "Test"
        })
        assert response.status_code == 422, f"Ошибка валидации: {response.json()}"

    def test_create_habit_missing_name(self, authenticated_client):
        response = authenticated_client.post("/habits/", json={
            "description": "Test"
        })
        assert response.status_code == 422, f"Ошибка валидации: {response.json()}"


class TestReadHabits:
    def test_read_habits_success(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"

        response = authenticated_client.get("/habits/")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        data = response.json()
        assert isinstance(data, list)
        assert len(data) >= 1

    def test_read_habits_pagination(self, authenticated_client, test_habit_data):
        for i in range(5):
            habit = test_habit_data.copy()
            habit["name"] = f"Test Habit {i}"
            authenticated_client.post("/habits/", json=habit)

        response = authenticated_client.get("/habits/?skip=0&limit=3")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        data = response.json()
        assert len(data) <= 3

    def test_read_single_habit(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        response = authenticated_client.get(f"/habits/{habit_id}")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert response.json()["id"] == habit_id

    def test_read_nonexistent_habit(self, authenticated_client):
        response = authenticated_client.get("/habits/99999")
        assert response.status_code == 404, f"Ожидался 404, получено: {response.json()}"


class TestUpdateHabit:
    def test_update_habit_success(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        update_data = {"name": "Updated Habit", "description": "Updated"}
        response = authenticated_client.put(f"/habits/{habit_id}", json=update_data)
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert response.json()["name"] == update_data["name"]

    def test_update_habit_partial(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        response = authenticated_client.put(f"/habits/{habit_id}", json={"name": "New Name"})
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert response.json()["name"] == "New Name"

    def test_update_nonexistent_habit(self, authenticated_client):
        response = authenticated_client.put("/habits/99999", json={"name": "Test"})
        assert response.status_code == 404, f"Ожидался 404, получено: {response.json()}"


class TestDeleteHabit:
    def test_delete_habit_success(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        response = authenticated_client.delete(f"/habits/{habit_id}")
        assert response.status_code == 200, f"Ошибка: {response.json()}"

        get_response = authenticated_client.get(f"/habits/{habit_id}")
        assert get_response.status_code == 404

    def test_delete_nonexistent_habit(self, authenticated_client):
        response = authenticated_client.delete("/habits/99999")
        assert response.status_code == 404, f"Ожидался 404, получено: {response.json()}"


class TestTrackHabit:
    def test_track_habit_completed(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        response = authenticated_client.post(f"/habits/{habit_id}/track?is_completed=true")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert response.json()["total_completed"] == 1
        assert response.json()["streak"] == 1

    def test_track_habit_not_completed(self, authenticated_client, test_habit_data):
        create_response = authenticated_client.post("/habits/", json=test_habit_data)
        assert create_response.status_code == 200, f"Не удалось создать: {create_response.json()}"
        habit_id = create_response.json()["id"]

        response = authenticated_client.post(f"/habits/{habit_id}/track?is_completed=false")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert response.json()["streak"] == 0

    def test_track_nonexistent_habit(self, authenticated_client):
        response = authenticated_client.post("/habits/99999/track?is_completed=true")
        assert response.status_code == 404, f"Ожидался 404, получено: {response.json()}"


class TestTodaysHabits:
    def test_get_todays_habits(self, authenticated_client, test_habit_data):
        authenticated_client.post("/habits/", json=test_habit_data)
        response = authenticated_client.get("/habits/today")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert isinstance(response.json(), list)


class TestTransferHabits:
    def test_transfer_habits(self, authenticated_client, test_habit_data):
        authenticated_client.post("/habits/", json=test_habit_data)
        response = authenticated_client.post("/habits/transfer")
        assert response.status_code == 200, f"Ошибка: {response.json()}"
        assert isinstance(response.json(), list)