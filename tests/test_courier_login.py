# test_courier_login.py
import pytest
import allure
import data
from helpers.helper_courier import CourierHelper




class TestCourierLogin:
    @allure.feature("Couriers API")
    @allure.story("Авторизация курьера")
    @allure.title("Успешный логин существующего курьера")
    def test_login_existing_courier_returns_id(self, registered_courier):
        payload = registered_courier
        login = payload["login"]
        password = payload["password"]

        with allure.step("Отправляем логин и проверяем ответ"):
            resp, body = CourierHelper.login_raw(payload)

        assert resp.status_code == data.COURIER_LOGIN_SUCCESS_STATUS
        assert data.COURIER_LOGIN_RESPONSE_ID_FIELD in body


    @pytest.mark.parametrize(
        "field_name,expected_status,expected_message_const",
        [
            ("login", data.COURIER_LOGIN_INVALID_STATUS, data.COURIER_LOGIN_INVALID_MSG),
            ("password", data.COURIER_LOGIN_INVALID_STATUS, data.COURIER_LOGIN_INVALID_MSG),
        ],
        ids=["login_empty", "password_empty"],
    )

    @allure.feature("Couriers API")
    @allure.story("Авторизация курьера")
    @allure.title("Авторизация: ошибка при пустом поле '{field_name}'")
    def test_login_empty_field(
        self,
        registered_courier,
        field_name,
        expected_status,
        expected_message_const,
    ):
        
        payload = registered_courier.copy()  
        login = payload["login"]
        password = payload["password"]

        payload[field_name] = ""
        
        with allure.step(f"Запрос: поле '{field_name}' = пустая строка"):
            resp, body = CourierHelper.login_raw(payload)

        assert payload[field_name] == ""
        assert resp.status_code == expected_status
        assert body.get("message") == expected_message_const


    @pytest.mark.parametrize(
        "test_id,login_override,password_override,expected_status,expected_message_const",
        [
            ("login_not_found", "abracadabra_999", None, data.COURIER_LOGIN_NOT_FOUND_STATUS, data.COURIER_LOGIN_ACCOUNT_NOT_FOUND_MSG),
            ("password_wrong", None, "wrong_password_999", data.COURIER_LOGIN_NOT_FOUND_STATUS, data.COURIER_LOGIN_ACCOUNT_NOT_FOUND_MSG),
        ],
        ids=["login_not_found", "password_wrong"],
    )
    @allure.feature("Couriers API")
    @allure.story("Авторизация курьера")
    @allure.title("Авторизация: отказ при некорректных учётных данных ({test_id})")
    def test_login_invalid_credentials(
        self,
        registered_courier,
        test_id,
        login_override,
        password_override,
        expected_status,
        expected_message_const,
    ):
        payload = registered_courier.copy()
        login = payload["login"]
        password = payload["password"]

        if login_override is not None:
            payload["login"] = login_override
        if password_override is not None:
            payload["password"] = password_override

        with allure.step(f"Запрос с некорректной парой ({test_id})"):
            resp, body = CourierHelper.login_raw(payload)
            msg = body.get("message", "")

        assert resp.status_code == expected_status
        assert msg == expected_message_const
