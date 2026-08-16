# tests/test_order_create.py

import pytest
import allure

import data
from helpers.helper_courier import CourierHelper

class TestCourierApi:
    @allure.feature("Couriers API")
    @allure.story("Регистрация курьера")
    @allure.title("Проверка ручки регистрации")
    def test_registration_contract(self, courier_for_registration_test,courier_cleaner):
        payload = courier_for_registration_test

        resp = CourierHelper.create(payload)
        body = resp.json()

        with allure.step("Проверяем, что статус ответа — 201 Created"):
            assert resp.status_code == data.COURIER_CREATE_SUCCESS_STATUS

        with allure.step(f"Проверяем поле '{data.COURIER_CREATE_RESPONSE_OK_FIELD}' и поле '{data.COURIER_CREATE_RESPONSE_OK_VALUE}' в ответе"):
            assert body.get(data.COURIER_CREATE_RESPONSE_OK_FIELD) == data.COURIER_CREATE_RESPONSE_OK_VALUE


    @allure.feature("Couriers API")
    @allure.story("Уникальность логина")
    @allure.title("Нельзя создать курьера с занятым логином")
    def test_cannot_create_duplicate_login(self, registered_courier):
        login = registered_courier["login"]
        courier_id = registered_courier.get("id", "?")

        duplicate_payload = {
            "login": login,
            "password": "password_123",
            "firstName": "Andrey",
        }

        step_name = f"Попытка дублировать логин '{login}' (id={courier_id}). Ожидаем ошибку 409."

        with allure.step(step_name):
            resp = CourierHelper.create(duplicate_payload)  #  метод в хелпере простая регистрация
            body = resp.json()

        with allure.step(f"Проверяем, что статус ответа входит в список кодов дублирования: {data.COURIER_DUPLICATE_STATUS_CODES}"):
            assert resp.status_code in data.COURIER_DUPLICATE_STATUS_CODES

        with allure.step(f"Проверяем сообщение об ошибке дублирования логина '{data.COURIER_DUPLICATE_MESSAGE}'"):
            assert body.get("message") == data.COURIER_DUPLICATE_MESSAGE

    @allure.feature("Couriers API")
    @allure.story("Валидация полей")
    @pytest.mark.parametrize(
        "field_name,field_value,expect_success,expected_message,description",
        [
            ("login", "", False, data.COURIER_MISSING_LOGIN_MSG, "login пустое"),
            ("login", None, False, data.COURIER_MISSING_LOGIN_MSG, "login отсутствует"),
            ("password", "", False, data.COURIER_MISSING_PASSWORD_MSG, "password пустое"),
            ("password", None, False, data.COURIER_MISSING_PASSWORD_MSG, "password отсутствует"),
            ("firstName", "", True, None, "firstName пустое (бэкенд допускает)"),
            ("firstName", None, True, None, "firstName отсутствует (бэкенд допускает)"),
        ],
        ids=[
            "login_empty",
            "login_missing",
            "password_empty",
            "password_missing",
            "first_name_empty_allowed",
            "first_name_missing_allowed",
        ],
    )
    def test_missing_field(
        self,
        field_name,
        field_value,
        expect_success,
        expected_message,
        description,
        courier_for_registration_test,
        courier_cleaner,
    ):
        base_payload = courier_for_registration_test

        with allure.step(f"Валидация: {description}"):
            resp, body, payload = CourierHelper.validate_field_scenario(
                base_payload=base_payload,
                field_name=field_name,
                field_value=field_value,
            )

        if expect_success:
            with allure.step(f"Сценарий: успешное создание курьера {data.COURIER_CREATE_SUCCESS_STATUS} и {data.COURIER_CREATE_RESPONSE_OK_FIELD}"):
                assert resp.status_code == data.COURIER_CREATE_SUCCESS_STATUS
                assert body.get(data.COURIER_CREATE_RESPONSE_OK_FIELD) is True
        else:
            with allure.step(f"Сценарий: ошибка создания курьера (ожидается НЕ статус {data.COURIER_CREATE_SUCCESS_STATUS})"):
                assert resp.status_code != data.COURIER_CREATE_SUCCESS_STATUS
                assert body.get("message") == expected_message


    
    
