import allure
import pytest

from api.order_api import OrderAPI
from test_data import (
    ORDER_BOTH_COLORS_PAYLOAD,
    ORDER_NO_COLOR_PAYLOAD,
    ORDER_ONE_COLOR_IDS,
    ORDER_ONE_COLOR_PAYLOADS,
)


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize(
        "order_data",
        ORDER_ONE_COLOR_PAYLOADS,
        ids=ORDER_ONE_COLOR_IDS,
    )
    @allure.title("Создание заказа с одним цветом (BLACK или GREY): статус 201, в ответе есть track")
    def test_create_order_with_one_color_returns_201_and_track(self, order_api, order_data):
        with allure.step("Создание заказа с одним цветом"):
            response = order_api.create_order(order_data)
        body = response.json()
        
        assert response.status_code == 201
        assert "track" in body and body["track"] is not None

    @allure.title("Создание заказа с обоими цветами: статус 201, в ответе есть track")
    def test_create_order_with_both_colors_returns_201_and_track(self, order_api):
        with allure.step("Создание заказа с обоими цветами"):
            response = order_api.create_order(ORDER_BOTH_COLORS_PAYLOAD)
        body = response.json()
        
        assert response.status_code == 201
        assert "track" in body and body["track"] is not None

    @allure.title("Создание заказа без цвета (пустой массив): статус 201, в ответе есть track")
    def test_create_order_without_color_returns_201_and_track(self, order_api):
        with allure.step("Создание заказа без цвета"):
            response = order_api.create_order(ORDER_NO_COLOR_PAYLOAD)
        body = response.json()
        
        assert response.status_code == 201
        assert "track" in body and body["track"] is not None
