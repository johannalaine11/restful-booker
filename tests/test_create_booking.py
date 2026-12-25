import requests
from config.hosts import BASE_URL
from faker import Faker
from datetime import timedelta

fake = Faker(locale='en_US')
...
from data.booking import BookingData  # добавляем импорт

class TestCreateBookingPositive:

    def test_create_and_get_booking(self):

        booking_data = BookingData.creation_booking_data()

        # ШАГ 2: Создаем бронирование
        create_response = requests.post(f"{BASE_URL}/booking", json=booking_data)

        # Проверяем успешное создание
        assert create_response.status_code == 200, \
            f"Ожидали статус 200, получили {create_response.status_code}"

        # Получаем ответ
        create_result = create_response.json()

        # Проверяем наличие bookingid
        assert "bookingid" in create_result, "В ответе отсутствует bookingid"
        booking_id = create_result["bookingid"]
        assert booking_id > 0, "bookingid должен быть положительным числом"

        # Проверяем, что данные в ответе совпадают с отправленными
        created_booking = create_result["booking"]
        assert created_booking["firstname"] == booking_data["firstname"]
        assert created_booking["lastname"] == booking_data["lastname"]
        assert created_booking["totalprice"] == booking_data["totalprice"]

        # ШАГ 3: Получаем созданное бронирование по ID
        get_response = requests.get(f"{BASE_URL}/booking/{booking_id}")

        assert get_response.status_code == 200, \
            f"Не удалось получить бронирование {booking_id}"

        # ШАГ 4: Проверяем, что данные совпадают
        retrieved_booking = get_response.json()

        assert retrieved_booking["firstname"] == booking_data["firstname"]
        assert retrieved_booking["lastname"] == booking_data["lastname"]
        assert retrieved_booking["totalprice"] == booking_data["totalprice"]
        assert retrieved_booking["depositpaid"] == booking_data["depositpaid"]
        assert retrieved_booking["bookingdates"]["checkin"] == booking_data["bookingdates"]["checkin"]
        assert retrieved_booking["bookingdates"]["checkout"] == booking_data["bookingdates"]["checkout"]
        assert retrieved_booking["additionalneeds"] == booking_data["additionalneeds"]


    def test_create_booking_data_with_past_checkin(self):
        booking_data = BookingData.creation_booking_data_with_past_checkin()

        create_response = requests.post(f"{BASE_URL}/booking", json=booking_data)

        assert create_response.status_code == 200, \
            f"Ожидали статус 200, получили {create_response.status_code}"

        create_result = create_response.json()
        assert "bookingid" in create_result, "В ответе отсутствует bookingid"
        assert create_result["bookingid"] > 0, "bookingid должен быть положительным числом"

        created_booking = create_result["booking"]
        assert created_booking["bookingdates"]["checkin"] == booking_data["bookingdates"][
            "checkin"], "Дата заезда в ответе не совпадает с отправленной"


class TestCreateBookingNegative:

    def test_create_booking_without_bookingdates(self):

        booking_data = BookingData.creation_booking_data()
        del booking_data["bookingdates"]

        create_response = requests.post(f"{BASE_URL}/booking", json=booking_data)

        assert create_response.status_code == 500, \
            f"Ожидали статус 500, получили {create_response.status_code}"


    def test_get_non_existent_booking(self):
            non_existent_id =0

            get_response = requests.get(f"{BASE_URL}/booking/{non_existent_id}")

            assert get_response.status_code == 404, \
                f"Ожидали статус 404 для несуществующей брони, получили {get_response.status_code}"