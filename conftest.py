import pytest
import requests
from config.hosts import BASE_URL
from data.auth import AuthData
from data.booking import BookingData

@pytest.fixture
def auth_session():
    session = requests.Session()

    auth_data = AuthData.admin_credentials()
    auth_response = session.post(f"{BASE_URL}/auth", json=auth_data)
    token = auth_response.json()["token"]
    session.headers.update({"Cookie": f"token={token}"})

    return session

@pytest.fixture
def created_booking(auth_session):

    booking_data = BookingData.creation_booking_data()
    response_data = requests.post(f"{BASE_URL}/booking", json=booking_data).json()
    booking_id = response_data['bookingid']
    yield response_data
    auth_session.delete(url=f'{BASE_URL}/booking/{booking_id}')
