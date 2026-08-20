import allure

import data
import data_order
from helpers.allure_helper import attach_api_call
import urls
from api.order_client import OrderClient

@allure.feature("Заказы")
class TestOrdersList:

    @allure.story("Статус и поля в ответе")
    def test_orders_top_level_fields(self):
        scenario = "Проверка полей списка заказов"
        url = urls.ORDERS_LIST

        with allure.step("Выполняем запрос списка заказов"):
            resp, body = OrderClient.get_orders_response(url)

            response_dict = {
                "status_code": resp.status_code,
                "body": body,
            }

            attach_api_call( payload=None, response=response_dict, url=url, prefix=f"[{scenario}]", )

        with allure.step(f"Проверяем статус ответа: ожидаем {data.ORDERS_LIST_SUCCESS_STATUS}"):
            assert resp.status_code == data.ORDERS_LIST_SUCCESS_STATUS

        with allure.step("Проверяем наличие обязательных полей"):
            missing_fields = data.REQUIRED_RESPONSE_FIELDS - set(body.keys())
            assert not missing_fields, f"Отсутствуют обязательные поля: {missing_fields}"

    @allure.title("Запрос списка заказов по несуществующему courierId: должен вернуть 404")
    def test_get_orders_by_nonexistent_courier(self):
        nonexistent_courier_id = 99999999
        params = {"courierId": nonexistent_courier_id}
        url = urls.ORDERS_LIST

        with allure.step(f"GET {url}?courierId={nonexistent_courier_id}"):
            resp, body = OrderClient.get_orders_response(url, params)
            response_dict = {
                "status_code": resp.status_code,
                "body": body,
            }
            attach_api_call( payload=None, response=response_dict, url=url, prefix="[Nonexistent courierId]", )

        with allure.step("Проверяем код ошибки в теле ответа"):
            assert body.get("code") == data.COURIER_NOT_FOUND_CODE, (
                f"Ожидался code={data.COURIER_NOT_FOUND_CODE}, получен {body.get('code')}"
            )
            message = body.get("message", "")
        with allure.step("Проверяем строку в сообщении об ошибке"):
            assert data.COURIER_NOT_FOUND_PART_1 in message
            assert data.COURIER_NOT_FOUND_PART_2 in message


    @allure.title("Получение заказа по track-номеру: GET /orders/track?t={track}")
    def test_get_order_by_track(self,cleanup_order_by_track):
        # Подготовка данных
        payload = data_order.DEFAULT_PAYLOAD

        create_result = OrderClient.create_order(payload)

        body = create_result["body"]
        track = body.get("track")

        endpoint = urls.ORDERS_TRACK
        params = {"t": track}

        with allure.step(f"GET {endpoint}?t={track}"):
            resp, body = OrderClient.get_orders_response(endpoint, params=params)
            response_dict = {
                "status_code": resp.status_code,
                "body": body,
            }
            attach_api_call( payload=None, response=response_dict, url=resp.url, prefix="[Get order by track]", )

        with allure.step("Проверка статуса ответа"):
            assert resp.status_code == data.ORDER_TRACK_GET_SUCCESS_STATUS

        with allure.step("Проверка обязательных полей в объекте order"):
            order_obj = body.get("order", {})
            missing_fields = data.REQUIRED_ORDER_FIELDS - set(order_obj.keys())
            assert not missing_fields, f"Отсутствуют обязательные поля в order: {missing_fields}"

        # Очистка  отмена заказа
        with allure.step(f"Регистрация track={track} для очистки стенда"):
        
            cleanup_order_by_track(track)
       

    @allure.title("GET /orders/track без параметра t: 400 + сообщение об ошибке")
    def test_get_order_without_track_param(self):
        endpoint = urls.ORDERS_TRACK
        params = {}  # нет параметра t

        with allure.step(f"Запрос без параметра t: GET {endpoint}"):
            resp, body = OrderClient.get_orders_response(endpoint, params=params)
            response_dict = { "status_code": resp.status_code, "body": body, }

            attach_api_call( payload=None, response=response_dict, url=resp.url, prefix="[Get order by track]", )

        with allure.step("Проверяем, что статус ответа — 400 Bad Request"):
            assert resp.status_code == data.ORDER_TRACK_GET_BAD_REQUEST_STATUS, (
                f"Ожидался статус {data.ORDER_TRACK_GET_BAD_REQUEST_STATUS}, "
                f"получен {resp.status_code}"
            )

        with allure.step("Проверяем наличие сообщения об ошибке в теле ответа"):
            
            error_message_found = (
                data.INSUFFICIENT_DATA_MESSAGE in str(body)
                or data.INSUFFICIENT_DATA_MESSAGE in str(resp.text)
            )
            assert error_message_found, (
                f"Не найдено сообщение '{data.INSUFFICIENT_DATA_MESSAGE}' "
                f"в ответе. Полный ответ: {body}"
            )
