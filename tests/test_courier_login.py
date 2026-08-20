# tests/test_courier_login.py
import pytest
import allure
from api.courier_client import CourierClient
import data
from helpers.allure_helper import attach_api_call
from helpers.helper_courier import CourierHelper

class TestCourierLogin:
    @allure.feature("Couriers API")
    @allure.story("Авторизация курьера")
    @allure.title("Успешный логин существующего курьера")
    def test_login_existing_courier_returns_id(self, registered_courier_full):
        payload = registered_courier_full
        login = payload["login"]
        password = payload["password"]

        with allure.step("Отправляем логин и проверяем ответ"):
            resp = CourierClient.login(payload)
            
            attach_api_call( payload={"login": login, "password": password}, response=resp, url=resp["url"] , prefix="[Успешный логин]", )

        with allure.step("Проверка: статус ответа равен 200 OK"):
            assert resp["status_code"] == data.COURIER_LOGIN_SUCCESS_STATUS
        with allure.step(f"Проверка: в теле ответа есть поле '{data.COURIER_LOGIN_RESPONSE_ID_FIELD}'"):   
            assert data.COURIER_LOGIN_RESPONSE_ID_FIELD in resp["body"]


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
        registered_courier_full,
        field_name,
        expected_status,
        expected_message_const,
    ):
        # Подготовка
        payload = {
        "login": registered_courier_full["login"],
        "password": registered_courier_full["password"],
        }
    
        payload[field_name] = ""
        courier_id = registered_courier_full.get("id")
        with allure.step(f"Запрос: поле '{field_name}' = пустая строка (курьер ID={courier_id})"):
            resp = CourierClient.login(payload)
            
            attach_api_call( payload=payload, response=resp, url=resp["url"], prefix=f"[ошибка при пустом поле '{field_name}']", )

        with allure.step(f"Проверка: статус ответа равен {expected_status}"):
            assert resp["status_code"] == expected_status, \
                f"Неверный статус. Ожидался {expected_status}, получен {resp["status_code"]}"

        with allure.step("Проверка: сообщение об ошибке совпадает с ожидаемым"):
            actual_message = resp["body"].get("message")
            assert actual_message == expected_message_const, \
                f"Сообщение не совпадает. Ожидалось '{expected_message_const}', получено '{actual_message}'"


    @pytest.mark.parametrize(
        "test_id,login_override,password_override,expected_status,expected_message_const",
        [
            # Несуществующий логин
            ( "login_not_found", "abracadabra_999", None, data.COURIER_LOGIN_NOT_FOUND_STATUS, data.COURIER_LOGIN_ACCOUNT_NOT_FOUND_MSG, ),
            # Неверный пароль теперь отдаёт 404
            ( "password_wrong", None, "wrong_password_999", data.COURIER_LOGIN_NOT_FOUND_STATUS, data.COURIER_LOGIN_ACCOUNT_NOT_FOUND_MSG, ),
        ],
        ids=["login_not_found", "password_wrong"],
    )
    @allure.feature("Couriers API")
    @allure.story("Авторизация курьера")
    @allure.title("Авторизация: отказ при некорректной паре логин/пароль ({test_id})")
    def test_login_invalid_credentials(
        self,
        registered_courier_full,
        test_id,
        login_override,
        password_override,
        expected_status,
        expected_message_const,
    ):
        # подмена в тесте нет if
        payload = CourierHelper.prepare_login_payload(
            registered_courier_full,
            login_override=login_override,
            password_override=password_override,
        )

        courier_id = registered_courier_full.get("id")
        login_in_request = payload["login"]

        # Запрос
        with allure.step(f"Запрос для '{test_id}' логин '{login_in_request}'(курьер ID={courier_id})"):
            resp = CourierClient.login(payload)  

            attach_api_call( payload=payload, response=resp, url=resp["url"], prefix=f"[{test_id}, курьер ID={courier_id}]", )

        # Проверки
        with allure.step(f"Статус равен {expected_status}"):
            assert resp["status_code"] == expected_status

        with allure.step("Сообщение совпадает с ожидаемым"):
            assert resp["body"].get("message") == expected_message_const
