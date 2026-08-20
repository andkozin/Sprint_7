import pytest
import allure
import json
from helpers.data_generator import get_courier_payload
from api.courier_client import CourierClient
from api.order_client import OrderClient
import data

# только генерирует данные
@pytest.fixture
def courier_payload_only():
    
    payload = get_courier_payload() # из data_generator.py
    if not payload:
        pytest.skip("Не удалось сгенерировать данные для курьера")
    return payload

# фикстура полный цепочка генерит регистристр логин удаление
@pytest.fixture
def registered_courier_full():
    # Регистрация через клиент генератор  уже используется - get_courier_payload из data_generator.py
    reg = CourierClient.register_new_courier_and_return_login_password()

    if reg.get("status_code") != data.COURIER_CREATE_SUCCESS_STATUS:
        pytest.skip("Не удалось зарегистрировать курьера")

    # Логин для получения ID
    login_resp = CourierClient.login(reg["payload"])
    if login_resp.get("status_code") != data.COURIER_LOGIN_SUCCESS_STATUS:
        pytest.skip("Не удалось залогиниться для получения ID")
    
    courier_id = login_resp["body"].get("id")
    if not courier_id:
        pytest.skip("В ответе логина не найден ID курьера")

    date = {
        "id": courier_id,
        "login": reg["payload"]["login"],
        "password": reg["payload"]["password"],
        "reg_payload": reg["payload"],
        "reg_response": reg["body"],
        "login_response": login_resp["body"],
    }
    yield date

    delete_resp = CourierClient.delete(courier_id)
    allure.attach(
        f"Курьер успешно удалён, ID={courier_id}, статус={delete_resp['status_code']}",
        name="Очистка",
        attachment_type=allure.attachment_type.TEXT,
    )
    allure.attach(
        json.dumps(delete_resp, indent=2, ensure_ascii=False),
        name=f"Ответ DELETE при очистке (id={courier_id})",
        attachment_type=allure.attachment_type.JSON,
    )
# на несколько заказов !!! потом еслти дойду
@pytest.fixture
def cleanup_order_by_track():
    tracks = []
    yield tracks.append

    with allure.step("Cleanup: отмена всех заказов "):
        results = []
    for t in tracks:
        response = OrderClient.cancel_order_by_track(t)
        results.append({"track": t, "response": response})
        
        allure.attach(
            json.dumps(results, indent=2, ensure_ascii=False),
            name="Все ответы очистки (track + response)",
            attachment_type=allure.attachment_type.JSON
        )
