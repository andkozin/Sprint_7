
# helpers/helper_order.py

import json
import allure
import requests
import urls
import data

class HelperOrder:

# список заказов
    @staticmethod
    def get_orders_response(url, params=None):
        with allure.step(f"Запрос списка заказов: GET {url}"):

            resp = requests.get(url, params=params)
            body = resp.json()
           
            allure.attach(
                json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
                name=f"Response (status={resp.status_code})",
                attachment_type=allure.attachment_type.JSON,
            )

            return resp, body
    
 # создание заказа
    @staticmethod
    def create_order(payload):
        url = urls.ORDERS_CREATE

        with allure.step(f"Создание заказа: POST {url}"):
            allure.attach(json.dumps(payload, ensure_ascii=False, indent=2),
                        name="Payload", attachment_type=allure.attachment_type.JSON)

        resp = requests.post(url, json=payload)
        body = resp.json() 
        order_id = body.get("id")
        track = body.get(data.EXPECTED_TRACK_FIELD)
        success = resp.status_code == data.ORDER_CREATE_SUCCESS_STATUS
        allure.attach(json.dumps({"success": success, "order_id": order_id, "track": track}, ensure_ascii=False),
                      name="Ключевые результаты создания",
                      attachment_type=allure.attachment_type.JSON)
        return success, resp.status_code, body, body.get("id"), body.get(data.EXPECTED_TRACK_FIELD)
    
# отмена заказа по трек‑номеру
    @staticmethod
    def cancel_order_by_track(track):
        url = urls.ORDERS_CANCEL
        params = {"track": track}

        with allure.step(f"Отмена заказа по track={track}: PUT {url}"):
            allure.attach(
                json.dumps(params, ensure_ascii=False),
                name="Query-параметры (track)",
                attachment_type=allure.attachment_type.JSON,
            )

            resp = requests.put(url, params=params)

            body = resp.json()
            body = resp.text

            allure.attach(
                json.dumps({"status_code": resp.status_code, "body": body}, ensure_ascii=False, indent=2),
                name=f"Response (status={resp.status_code})",
                attachment_type=allure.attachment_type.JSON,
            )

            success = resp.status_code == data.ORDER_CANCEL_SUCCESS_STATUS

        return success, resp.status_code, body


    # шаблон payload для заказа 
    @staticmethod
    def get_default_order_payload():
        return {
            "firstName": "Naruto",
            "lastName": "Uzumaki",
            "address": "Kanoha, 142 apt.",
            "metroStation": "1",
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06T00:00:00.000Z",
            "color": ["BLACK"],
            "comment": "Saske, come back to Kanoha"
        }





