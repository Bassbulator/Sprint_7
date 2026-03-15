import allure

from api.order_api import OrderAPI


@allure.feature("Заказы")
@allure.story("Список заказов")
class TestOrdersList:

    @allure.title("Проверка ответа на содержание списка заказов")
    def test_orders_list_returns_list(self, order_api):
        with allure.step("Получение списка заказов"):
            response = order_api.get_orders_list()
        body = response.json()

        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}"
        )
        assert (
            isinstance(body.get("orders"), list)
        ), "Response body must contain a list of orders"
