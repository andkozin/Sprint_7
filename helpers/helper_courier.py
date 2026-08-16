# helpers/helper_courier.py
import allure
import json
import requests
import urls
from helpers.courier_generator import register_new_courier_and_return_login_password


class CourierHelper:

    # Создаёт курьера (POST)
    @staticmethod
    def create(payload):
        url = urls.COURIER_CREATE

        with allure.step(f"Создание курьера: POST {url}"):
            allure.attach(
                json.dumps(payload, ensure_ascii=False, indent=2),
                name="Payload (создание курьера)",
                attachment_type=allure.attachment_type.JSON,
            )

        resp = requests.post(url, json=payload)

        body = resp.text if not resp.content else resp.json()
        allure.attach(
            json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
            name=f"Response (status={resp.status_code})",
            attachment_type=allure.attachment_type.JSON,
        )

        return resp

    
# получение курьера через генератор
    @staticmethod
    def register_via_generator():
        result = register_new_courier_and_return_login_password()
        if not result:
            return None

        data_dict = {
            "login": result["login"],
            "password": result["password"],
            "first_name": result["first_name"],
        }

        allure.attach(
            json.dumps(data_dict, ensure_ascii=False, indent=2),
            name="Сгенерированные данные курьера",
            attachment_type=allure.attachment_type.JSON,
        )

        return data_dict
    

# сценарий валидации поля
    @staticmethod
    def validate_field_scenario(base_payload, field_name, field_value):
        payload = base_payload.copy()

        if field_value is None:
            payload.pop(field_name, None)
        else:
            payload[field_name] = field_value

        url = urls.COURIER_CREATE
        with allure.step(f"Валидация поля: {field_name} = {field_value} (POST {url})"):
            allure.attach(
                json.dumps(payload, ensure_ascii=False, indent=2),
                name="Payload (валидация поля)",
                attachment_type=allure.attachment_type.JSON,
                )
        resp = requests.post(url, json=payload)

        body = resp.json()
        allure.attach(
                json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
                name=f"Response (статус={resp.status_code})",
                attachment_type=allure.attachment_type.JSON,
            )
        return resp, body, payload


    @staticmethod
    def login_raw(payload):
        resp = requests.post(urls.COURIER_LOGIN, json=payload)
        body = resp.json()
        allure.attach(
            json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
            name=f"Login raw response (status={resp.status_code})",
            attachment_type=allure.attachment_type.JSON,
        )
        return resp, body

# логин курьера: возвращает ID
    @staticmethod
    def login(payload):
        with allure.step("Выполняем авторизацию курьера"):
            allure.attach(
                json.dumps(payload, ensure_ascii=False, indent=2),
                "Payload (данные для логина)",
                attachment_type=allure.attachment_type.JSON,
            )
            resp, body = CourierHelper.login_raw(payload)
        courier_id = body.get("id")
        
        allure.attach(
            str(courier_id),
            "Полученный courier_id",
            attachment_type=allure.attachment_type.TEXT,
        )
                
        return body.get("id")
    

# удаление курьера по ID

    @staticmethod
    def delete(courier_id):
        url = f"{urls.COURIER_DELETE_BASE}/{courier_id}"

        with allure.step(f"Удаление курьера по ID: DELETE {url}"):
            allure.attach(url, name="URL запроса на удаление", attachment_type=allure.attachment_type.TEXT)

            resp = requests.delete(url)
            body = resp.text if not resp.content else resp.json()

            allure.attach(
                json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
                name=f"Response (статус={resp.status_code})",
                attachment_type=allure.attachment_type.JSON,
            )

        return resp
    



