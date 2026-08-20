
# tests/test_courier_create.py

import pytest
import allure
import data
import urls
from api.courier_client import CourierClient
from helpers.allure_helper import attach_api_call
from helpers.data_generator import modify_payload_for_field

class TestCourierApi:
    @allure.feature("Couriers API")
    @allure.story("Регистрация курьера")
    @allure.title("Проверка ручки регистрации")
    def test_registration_contract(self,courier_payload_only):

        payload = courier_payload_only
        login = payload["login"]
        password = payload["password"]

        url = urls.COURIER_CREATE

        with allure.step(f"Создание курьера: POST {url}"):
            resp = CourierClient.create(payload)
           
            attach_api_call( payload=payload, response=resp, url=resp["url"], prefix="Create", )

        with allure.step("Проверяем, что статус ответа — 201 Created"):
            assert resp["status_code"] == data.COURIER_CREATE_SUCCESS_STATUS
        with allure.step(f"Проверяем поле '{data.COURIER_CREATE_RESPONSE_OK_FIELD}' и поле '{data.COURIER_CREATE_RESPONSE_OK_VALUE}' в ответе"):
            assert (resp["body"].get(data.COURIER_CREATE_RESPONSE_OK_FIELD)== data.COURIER_CREATE_RESPONSE_OK_VALUE)

# технич. чиска стенда
        login_payload = {"login": login, "password": password}

        with allure.step(f"Авторизация для получения ID: POST {urls.COURIER_LOGIN} для очистки стенда"):

            login_resp = CourierClient.login(login_payload)
            attach_api_call(login_payload, login_resp, login_resp["url"], prefix="Login")
            
            courier_id = login_resp["body"].get("id")

        with allure.step(f"Очистка стенда: DELETE /couriers/{courier_id}"):
            delete_resp = CourierClient.delete(courier_id)
            
            attach_api_call({"courier_id": courier_id}, delete_resp, delete_resp["url"], prefix="Delete")


    @allure.feature("Couriers API")
    @allure.story("Уникальность логина")
    @allure.title("Нельзя создать курьера с занятым логином")
    def test_cannot_create_duplicate_login(self, registered_courier_full):
        login = registered_courier_full["login"]
        courier_id = registered_courier_full.get("id", "?")

        duplicate_payload = {
            "login": login,
            "password": "password_123",
            "firstName": "Andrey",
        }
        
        step_name = f"Попытка дублировать логин '{login}' (id={courier_id}). ждем ошибку 409."

        with allure.step(step_name):
            resp = CourierClient.create(duplicate_payload)  # простая регистрация
            attach_api_call( payload=duplicate_payload, response=resp, url=resp["url"], prefix="duplicate_payload", )

        with allure.step(f"Проверяем, что статус ответа код дублирования: {data.COURIER_DUPLICATE_STATUS_CODE}"):
            assert resp["status_code"] == data.COURIER_DUPLICATE_STATUS_CODE

        with allure.step(f"Проверяем сообщение об ошибке дублирования логина '{data.COURIER_DUPLICATE_MESSAGE}'"):
            assert resp["body"].get("message") == data.COURIER_DUPLICATE_MESSAGE

   
    @allure.feature("Couriers API")
    @allure.story("Валидация поля firstName: пустое и отсутствующее поле")
    @pytest.mark.parametrize(
        "field_name,field_value,description",
        [
            ("firstName", "", "firstName пустое"),
            ("firstName", None, "firstName отсутствует"),
        ],
        ids=[
            "first_name_empty_allowed",
            "first_name_missing_allowed",
        ],
    )
    def test_missing_field_success_case(
        self,
        field_name,
        field_value,
        description,
        courier_payload_only,
    ):
        #  Подготовка данных 
        payload = modify_payload_for_field(courier_payload_only, field_name, field_value)

        login = payload["login"]
        password = payload["password"]

        #  Отправка ручки
        with allure.step("Отправка POST-запроса на создание курьера"):
            resp = CourierClient.create(payload)

            attach_api_call( payload=payload, response=resp, url=resp["url"], prefix=f"[SUCCESS] {description}", )
    
        # проверки
        with allure.step("Проверяем, что статус ответа — 201 Created"):
            assert resp["status_code"] == data.COURIER_CREATE_SUCCESS_STATUS
        with allure.step(f"Проверяем поле '{data.COURIER_CREATE_RESPONSE_OK_FIELD}' и поле '{data.COURIER_CREATE_RESPONSE_OK_VALUE}' в ответе"):
            assert (resp["body"].get(data.COURIER_CREATE_RESPONSE_OK_FIELD)== data.COURIER_CREATE_RESPONSE_OK_VALUE)

        login_payload = {"login": login, "password": password}

        with allure.step(f"Авторизация для получения ID: POST {urls.COURIER_LOGIN} для очистки стенда"):

            login_resp = CourierClient.login(login_payload)
            attach_api_call(login_payload, login_resp, login_resp["url"], prefix="Login")
            
            courier_id = login_resp["body"].get("id")

        with allure.step(f"Очистка стенда: DELETE /couriers/{courier_id}"):
            delete_resp = CourierClient.delete(courier_id)
            
            attach_api_call({"courier_id": courier_id}, delete_resp, delete_resp["url"], prefix="Delete")
        

            
    @allure.feature("Couriers API")
    @allure.story("Валидация обязательных полей: login и password")
    @pytest.mark.parametrize(
        "field_name,field_value,expected_message,description",
        [
            ("login", "", data.COURIER_MISSING_LOGIN_MSG, "login пустое"),
            ("login", None, data.COURIER_MISSING_LOGIN_MSG, "login отсутствует"),
            ("password", "", data.COURIER_MISSING_PASSWORD_MSG, "password пустое"),
            ("password", None, data.COURIER_MISSING_PASSWORD_MSG, "password отсутствует"),
        ],
        ids=[
            "login_empty",
            "login_missing",
            "password_empty",
            "password_missing",
        ],
    )
    def test_missing_field_error_case(
        self,
        field_name,
        field_value,
        expected_message,
        description,
        courier_payload_only,
    ):
        #  Подготовка данных 
        payload = modify_payload_for_field(courier_payload_only, field_name, field_value)

        #  Отправка ручки
        with allure.step("Отправка POST-запроса на создание курьера"):
            resp = CourierClient.create(payload)

            attach_api_call(payload=payload, response=resp, url=resp["url"], prefix=f"[SUCCESS] {description}", )

        # проверки
        with allure.step("Проверка: появления ошибки валидации (400)"):
            assert resp["status_code"]== data.COURIER_CREATE_ERROR_STATUS
        with allure.step("Проверка: на появление корректного сообщения"):
            assert resp["body"].get("message") == expected_message
    
