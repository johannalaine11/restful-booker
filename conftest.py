import pytest
import requests
from config.hosts import BASE_URL
from config.credentials import ADMIN_USERNAME, ADMIN_PASSWORD
from data.booking import BookingData

@pytest.fixture
def auth_session():
    session = requests.Session()  # Создаем сессию

    auth_data = {
        "username": ADMIN_USERNAME,
        "password": ADMIN_PASSWORD
    }
    auth_response = session.post(f"{BASE_URL}/auth", json=auth_data)  # через session шлем запрос
    token = auth_response.json()["token"]  # Забираем токен из ответа

    session.headers.update({"Cookie": f"token={token}"})  # добавляем токен в Cookie header

    return session  # Возвращаем объект session в тест!

@pytest.fixture
def created_booking(auth_session):
    # создаем бронирование
    booking_data = BookingData.creation_booking_data()
    response_data = requests.post(f"{BASE_URL}/booking", json=booking_data).json()
    booking_id = response_data['bookingid']
    yield response_data
    auth_session.delete(url=f'{BASE_URL}/booking/{booking_id}')
