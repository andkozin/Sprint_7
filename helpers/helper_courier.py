# helpers/helper_courier.py

from api.courier_client import CourierClient

class CourierHelper:

# подмена полей логина пароля
    @staticmethod
    def prepare_login_payload(base_payload, login_override, password_override):
        
        if login_override is not None:
            login = login_override
        else:
            login = base_payload["login"]

        if password_override is not None:
            password = password_override
        else:
            password = base_payload["password"]
        return {
            "login": login,
            "password": password,
        }
    
    