from utils.data_generator import DataGenerator


class BookingData:

    @staticmethod
    def creation_booking_data() -> dict:
        checkin = DataGenerator.generate_checkin_date()
        return {
            "firstname":     DataGenerator.generate_firstname(),
            "lastname":      DataGenerator.generate_lastname(),
            "totalprice":    DataGenerator.generate_total_price(),
            "depositpaid":   DataGenerator.generate_deposit_paid(),
            "bookingdates": {
                "checkin":  checkin.strftime("%Y-%m-%d"),
                "checkout": DataGenerator.generate_checkout_date(checkin).strftime("%Y-%m-%d")
            },
            "additionalneeds": DataGenerator.generate_additional_needs()
        }

    @staticmethod
    def creation_booking_data_with_past_checkin()-> dict:
        checkin = DataGenerator.generate_past_checkin_date()
        return {
            "firstname": DataGenerator.generate_firstname(),
            "lastname": DataGenerator.generate_lastname(),
            "totalprice": DataGenerator.generate_total_price(),
            "depositpaid": DataGenerator.generate_deposit_paid(),
            "bookingdates": {
                "checkin": checkin.strftime("%Y-%m-%d"),
                "checkout": DataGenerator.generate_checkout_date(checkin).strftime("%Y-%m-%d")
            },
            "additionalneeds": DataGenerator.generate_additional_needs()
        }