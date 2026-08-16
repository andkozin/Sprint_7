# tests/test_order_create.py
import pytest
import allure
import data
import data_order
from helpers.helper_order import HelperOrder


class TestCreateOrder:

    @allure.feature("Orders API")
    @allure.story("Создание заказа")
    @allure.title("Создание заказа: варианты цвета и наличие track (с очисткой стенда)")
    @pytest.mark.parametrize(
        "scenario,color_values,first_name,last_name",
        [
            ("один_цвет_BLACK", [data.COLOR_BLACK], "Андрей", "Петров"),
            ("оба_цвета_BLACK_GREY", [data.COLOR_BLACK, data.COLOR_GREY], "Елена", "Смирнова"),
            ("без_цвета", None, "Иван", "Кузнецов"),
        ],
        ids=[
            "color=BLACK",
            "color=[BLACK, GREY]",
            "no_color",
        ],
    )
    def test_create_order_color_and_track(
        self,
        scenario,
        color_values,
        first_name,
        last_name,
        cleanup_order_helper,
    ):
        payload = data_order.BASE_ORDER_PAYLOAD.copy()
        payload["firstName"] = first_name
        payload["lastName"] = last_name

        if color_values is not None:
            payload["color"] = color_values

        with allure.step(f"Сценарий: {scenario}"):
            # Параметры цвета
            if color_values:
                allure.attach(
                    f"Цвета: {', '.join(color_values)}",
                    "Параметры цвета",
                    allure.attachment_type.TEXT,
                )
            else:
                allure.attach(
                    "Цвета не указаны",
                    "Параметры цвета",
                    allure.attachment_type.TEXT,
                )


        success, status, body_dict, order_id, track = HelperOrder.create_order(payload)

        assert status == data.ORDER_CREATE_SUCCESS_STATUS, (
            f"[{scenario}] Ожидался статус {data.ORDER_CREATE_SUCCESS_STATUS}, получен {status}"
        )
        assert track is not None, (
            f"[{scenario}] В ответе отсутствует поле '{data.EXPECTED_TRACK_FIELD}'"
        )

        with allure.step("Очистка стенда: отмена заказа по track"):
            cleanup_order_helper(track)
