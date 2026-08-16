# conftest.py
import pytest

from helpers.data_generator import get_courier_payload
from helpers.helper_courier import CourierHelper
from helpers.helper_order import HelperOrder

# для полей
@pytest.fixture
def courier_for_registration_test():
    payload = get_courier_payload()
    if not payload:
        pytest.skip("Не удалось сгенерировать курьера")
    return payload

# явная очистка курьера
@pytest.fixture
def courier_cleaner(courier_for_registration_test):
    
    courier_data = courier_for_registration_test

    yield  

    login_payload = {
        "login": courier_data["login"],
        "password": courier_data["password"]
    }
    cid = CourierHelper.login(login_payload)

    if cid is not None:
        CourierHelper.delete(cid)


# готовый курьер + удаление
@pytest.fixture
def registered_courier():
    data = CourierHelper.register_via_generator()
    if not data:
        pytest.skip("Не удалось получить данные курьера")

    cid = CourierHelper.login({"login": data["login"], "password": data["password"]})
    data["id"] = cid
    yield data
    CourierHelper.delete(data["id"])

# отмена заказа по track
@pytest.fixture
def cleanup_order_helper():
    def cancel_order(track):

        success, status, body = HelperOrder.cancel_order_by_track(track)
        return success, status, body

    yield cancel_order

