# tests/test_order_create.py
import pytest
import allure
import json
import data
from api.order_client import OrderClient
from helpers.helper_order import HelperOrder
from data_order import BASE_ORDER_TEMPLATE

class TestCreateOrder:

    @allure.feature("Orders API")
    @allure.story("Создание заказа")
    @allure.title("Создание заказа: варианты цвета и наличие track ({scenario})")
    @pytest.mark.parametrize(
        "scenario,color_values,first_name,last_name",
        [
            ("один_цвет_BLACK", [data.COLOR_BLACK], "Андрей", "Петров"),
            ("оба_цвета_BLACK_GREY", [data.COLOR_BLACK, data.COLOR_GREY], "Елена", "Смирнова"),
            ("без_цвета", None, "Иван", "Кузнецов"),
        ],
        ids=[
            "color=BLACK (Андрей Петров)",
            "color=[BLACK,GREY] (Елена Смирнова)",
            "no_color (Иван Кузнецов)",
        ],
    )
    def test_create_order_color_and_track(
        self,
        scenario,
        color_values,
        first_name,
        last_name,
        cleanup_order_by_track,
    ):
        # Подготовка через хелпер 
        payload = HelperOrder.prepare_order_payload(
            BASE_ORDER_TEMPLATE,
            first_name=first_name,
            last_name=last_name,
            colors=color_values,
        )

        # апрос 
        with allure.step(f"Сценарий: {scenario}"):
            resp = OrderClient.create_order(payload)
            status = resp["status_code"]
            body = resp["body"]
            url = resp["url"]
            method = resp["method"]

            allure.attach(
                json.dumps({"method": method,"url": url,"payload": payload, "response": {"status": status, "body": body}}, ensure_ascii=False),
                name=f"[{scenario}] req/resp",
                attachment_type=allure.attachment_type.JSON,
            )

        # Проверки
        with allure.step(f"Статус равен {data.ORDER_CREATE_SUCCESS_STATUS}"):
            assert status == data.ORDER_CREATE_SUCCESS_STATUS

        with allure.step("Поле 'track' присутствует и является числом"):
            track = body.get(data.EXPECTED_TRACK_FIELD)
            assert track is not None, f"Отсутствует поле '{data.EXPECTED_TRACK_FIELD}'"
            assert isinstance(track, int), f"'track' должен быть числом, получен {type(track)}"

        with allure.step(f"Регистрация track={track} для очистки стенда"):
            # техническа чистка
            cleanup_order_by_track(track)
        
 