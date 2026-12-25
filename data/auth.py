from config.credentials import ADMIN_USERNAME, ADMIN_PASSWORD

class AuthData:

    @staticmethod
    def admin_credentials() -> dict:
        return {"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD}