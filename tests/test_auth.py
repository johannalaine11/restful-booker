import requests
from config.hosts import BASE_URL
from config.credentials import ADMIN_USERNAME, ADMIN_PASSWORD

class TestAuthPositive():

    def test_auth_successful(self):
        auth_data = {
            "username": ADMIN_USERNAME,
            "password": ADMIN_PASSWORD
        }

        response = requests.post(url=f"{BASE_URL}/auth", json=auth_data)
        assert response.status_code == 200, \
            f"Ожидали статус 200, получили {response.status_code}"

        response_data = response.json()
        assert "token" in response_data, "В ответе отсутствует поле 'token'"

        token = response_data.get("token", '')
        assert token, "Токен пустой"


class TestAuthNegative():

    def test_auth_invalid_password(self):
        auth_data = {
            "username": ADMIN_USERNAME,
            "password": "invalid_password"
        }

        response = requests.post(url=f"{BASE_URL}/auth", json=auth_data)
        assert response.status_code == 200, \
            f"Ожидали статус 200, получили {response.status_code}"

        response_data = response.json()
        assert "token" not in response_data, "При неверных данных не должен возвращаться 'token'"
        assert "Bad credentials" in response.text, "В ответе отсутствует сообщение об ошибке 'Bad credentials'"


