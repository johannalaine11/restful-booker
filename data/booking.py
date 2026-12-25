from faker import Faker
from datetime import timedelta

fake = Faker(locale='en_US')


class BookingData:

    @staticmethod
    def creation_booking_data():
        checkin_date = fake.date_between(start_date='today', end_date='+30d')
        checkout_date = checkin_date + timedelta(days=fake.random_int(min=1, max=14))
        additional_needs_options = ["Breakfast", "Lunch", "Dinner", "Late checkout", "Extra bed", ""]
        return {
            "firstname": fake.first_name(),
            "lastname": fake.last_name(),
            "totalprice": fake.random_int(min=100, max=5000),
            "depositpaid": fake.boolean(),
            "bookingdates": {
                "checkin": checkin_date.strftime("%Y-%m-%d"),
                "checkout": checkout_date.strftime("%Y-%m-%d")
            },
            "additionalneeds": fake.random_element(elements=additional_needs_options)
        }

    @staticmethod
    def creation_booking_data_with_past_checkin():
        checkin_date = fake.date_between(start_date='-30d', end_date='-15d')
        checkout_date = checkin_date + timedelta(days=fake.random_int(min=1, max=14))
        additional_needs_options = ["Breakfast", "Lunch", "Dinner", "Late checkout", "Extra bed", ""]
        return {
            "firstname": fake.first_name(),
            "lastname": fake.last_name(),
            "totalprice": fake.random_int(min=100, max=5000),
            "depositpaid": fake.boolean(),
            "bookingdates": {
                "checkin": checkin_date.strftime("%Y-%m-%d"),
                "checkout": checkout_date.strftime("%Y-%m-%d")
            },
            "additionalneeds": fake.random_element(elements=additional_needs_options)
        }