
import allure
import requests
import json  
import data
import urls
from helpers.helper_order import HelperOrder

@allure.feature("Заказы")
class TestOrdersList:

    @allure.story("Статус и поля в ответе")
    def test_orders_top_level_fields(self):

        with allure.step("Выполняем запрос списка заказов"):
            resp_obj, response_body = HelperOrder.get_orders_response(urls.ORDERS_LIST)

        with allure.step(f"Проверяем статус ответа: ожидаем {data.ORDERS_LIST_SUCCESS_STATUS}"):
            assert resp_obj.status_code == data.ORDERS_LIST_SUCCESS_STATUS, (
                f"Ожидался статус {data.ORDERS_LIST_SUCCESS_STATUS}, получен {resp_obj.status_code}"
            )
        with allure.step("Проверяем наличие обязательных полей "):
            missing_fields = data.REQUIRED_RESPONSE_FIELDS - set(response_body.keys())
            assert not missing_fields, f"Отсутствуют обязательные поля: {missing_fields}"

    @allure.title("Запрос списка заказов по несуществующему courierId: должен вернуть 404")
    def test_get_orders_by_nonexistent_courier(self):
        nonexistent_courier_id = 99999999
        params = {"courierId": nonexistent_courier_id}

        with allure.step(f"GET {urls.ORDERS_LIST}?courierId={nonexistent_courier_id}"):

            resp, body = HelperOrder.get_orders_response(urls.ORDERS_LIST, params)
            
            allure.attach(
                json.dumps(params, ensure_ascii=False, indent=2),
                "Query-параметры",
                allure.attachment_type.JSON
            )

            body = resp.json()

            allure.attach(
                json.dumps(body, ensure_ascii=False, indent=2),
                "Тело ответа (ошибка)",
                allure.attachment_type.JSON
            )
        with allure.step("Проверяем код ошибки в теле ответа"):
            assert body.get("code") == data.COURIER_NOT_FOUND_CODE, (
                f"Ожидался code={data.COURIER_NOT_FOUND_CODE}, получен {body.get('code')}"
            )
        with allure.step("Проверяем подстроку в сообщении об ошибке"):
            assert data.COURIER_NOT_FOUND_MESSAGE_SUBSTRING in body.get("message", ""), (
                f"В сообщении не найдена подстрока '{data.COURIER_NOT_FOUND_MESSAGE_SUBSTRING}'. Полный ответ: {body}"
            )

    @allure.title("Получение заказа по track-номеру: GET /orders/track?t={track} очистка")
    def test_get_order_by_track(self):
        # Подготовка (доверяем хелперу)
        payload = HelperOrder.get_default_order_payload()
        success, status, body, order_id, track = HelperOrder.create_order(payload)

        
        endpoint = urls.ORDERS_TRACK
        params = {"t": track}

        with allure.step(f"GET {endpoint}?t={track}"):
            resp = requests.get(endpoint, params=params)
            body = resp.json()

            allure.attach(resp.url, "URL запроса", allure.attachment_type.TEXT)
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "Query-параметры", allure.attachment_type.JSON)
            allure.attach(json.dumps(body, ensure_ascii=False, indent=2), "Тело ответа", allure.attachment_type.JSON)

        with allure.step("Проверка статуса ответа"):
            assert resp.status_code == data.ORDER_TRACK_GET_SUCCESS_STATUS
            
        with allure.step("Проверка обязательных полей в объекте order"):
            assert not (data.REQUIRED_ORDER_FIELDS - set(body.get("order", {}).keys()))

        # Очистка 
        with allure.step("Очистка стенда: отмена заказа"):
            success, status, body_cancel = HelperOrder.cancel_order_by_track(track)
            allure.attach(
                json.dumps({"success": success, "status_code": status, "response_body": body_cancel}, ensure_ascii=False, indent=2),
                "Результат отмены заказа",
                allure.attachment_type.JSON
            )
           

    @allure.title("GET /orders/track без параметра t: 400 + сообщение об ошибке")
    def test_get_order_without_track_param(self):
        endpoint = urls.ORDERS_TRACK
        params = {}  #  нет параметра t

        with allure.step(f"Запрос без параметра t"):
            resp = requests.get(endpoint, params=params)
            
            body = resp.json()
            
            body = {}

            allure.attach(resp.url, "URL запроса", allure.attachment_type.TEXT)
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "Query параметры", allure.attachment_type.JSON)
            allure.attach(json.dumps(body, ensure_ascii=False, indent=2), "Тело ответа", allure.attachment_type.JSON)

        with allure.step("Проверяем, что статус ответа — 400 Bad Request"):
            assert resp.status_code == data.ORDER_TRACK_GET_BAD_REQUEST_STATUS

        with allure.step("Проверяем наличие сообщения об ошибке в теле ответа"):
            assert (
                data.INSUFFICIENT_DATA_MESSAGE in str(body) 
                or data.INSUFFICIENT_DATA_MESSAGE in str(resp.text)
            )







