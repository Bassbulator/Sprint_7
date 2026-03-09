import allure
import pytest

from api.order_api import OrderAPI


def get_base_order_data():
    return {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
    }


@allure.feature("Orders")
@allure.story("Create order")
class TestCreateOrder:

    @pytest.mark.parametrize(
        "color",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None,
        ],
        ids=["color_black", "color_grey", "color_both", "color_none"],
    )
    @allure.title("Проверка создания заказа с цветом: {color}")
    def test_create_order_with_color_option(self, order_api, color):
        order_data = get_base_order_data().copy()
        if color is not None:
            order_data["color"] = color

        response = order_api.create_order(order_data)

        assert response.status_code == 201, (
            f"Expected 201, got {response.status_code}, body: {response.text}"
        )
        body = response.json()
        assert "track" in body, f"Response must contain 'track', got: {body}"
        assert body["track"] is not None
