import requests
from config.hosts import BASE_URL
from data.booking import BookingData

class TestUpdateBookingPositive:

    def test_update_booking_with_auth(self, auth_session, created_booking):
        booking_id = created_booking['bookingid']

        updated_data = BookingData.creation_booking_data()

        update_response = auth_session.put(
            f"{BASE_URL}/booking/{booking_id}",
            json=updated_data
        )

        assert update_response.status_code == 200, \
            f"Не удалось обновить бронирование: {update_response.status_code}"

        updated_booking = update_response.json()
        assert updated_booking == updated_data, \
            f'Отправленные данные {updated_data}, не совпали с пришедшими {updated_booking}'

        get_response_data = auth_session.get(url=f'{BASE_URL}/booking/{booking_id}').json()
        assert updated_booking == updated_data, \
            f'Отправленные данные {updated_data}, не совпали с пришедшими {get_response_data}'


    def test_partial_update_booking_with_auth(self, auth_session, created_booking):

        booking_id = created_booking['bookingid']
        initial_booking = created_booking['booking']

        patch_data = {"firstname": "UpdatedName", "totalprice": 100}
        patch_response = auth_session.patch(f"{BASE_URL}/booking/{booking_id}", json=patch_data)
        assert patch_response.status_code == 200, f"Не удалось обновить бронирование: {patch_response.status_code}"

        updated_booking = patch_response.json()
        assert updated_booking["firstname"] == patch_data["firstname"]
        assert updated_booking["depositpaid"] == initial_booking["depositpaid"]
        assert updated_booking["bookingdates"] == initial_booking["bookingdates"]


class TestUpdateBookingNegative:

    def test_update_booking_without_auth(self, created_booking):

        booking_id = created_booking['bookingid']

        updated_data = BookingData.creation_booking_data()


        update_response = requests.put(
            f"{BASE_URL}/booking/{booking_id}",
            json=updated_data
        )

        print(f"Статус без авторизации: {update_response.status_code}")
        assert update_response.status_code == 403, \
            "Без токена обновление должно возвращать '403 Forbidden'"


    def test_partial_update_booking_without_auth(self, created_booking):

        booking_id = created_booking['bookingid']

        patch_response = requests.patch(f"{BASE_URL}/booking/{booking_id}",json={"firstname": "UpdatedName"})
        assert patch_response.status_code == 403,  \
            f"Ожидали статус 403 при PATCH без токена, получили {patch_response.status_code}"


    def test_update_non_existent_booking(self, auth_session):

        non_existent_id = 1000000000000000

        updated_data = BookingData.creation_booking_data()
        update_response = auth_session.put(f"{BASE_URL}/booking/{non_existent_id}", json=updated_data)
        assert update_response.status_code == 405, \
            f'Ожидали статус 404 или 405 при обновлении несуществующей брони, получили {update_response.status_code}'