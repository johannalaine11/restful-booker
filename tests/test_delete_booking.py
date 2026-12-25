from config.hosts import BASE_URL
import requests

class TestDeleteBookingPositive:
    def test_delete_booking(self, created_booking, auth_session):

        booking_id = created_booking['bookingid']

        delete_response = auth_session.delete(f"{BASE_URL}/booking/{booking_id}")
        assert delete_response.status_code == 201, \
            f"Не удалось удалить бронирование: {delete_response.status_code}"

        get_response = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_response.status_code == 404, \
            f"Удаленное бронирование всё еще доступно! Статус: {get_response.status_code}"

class TestDeleteBookingNegative:
    def test_delete_booking_without_auth(self, created_booking):

        booking_id = created_booking['bookingid']

        delete_response = requests.delete(f"{BASE_URL}/booking/{booking_id}")
        assert delete_response.status_code == 403, \
            f"Удаление без токена возвращает ошибку!"