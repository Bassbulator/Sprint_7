import pytest

from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from helpers.courier_helper import (
    generate_random_string,
    register_new_courier_and_return_login_password,
)

#Фикстура для создания курьера
@pytest.fixture
def courier_api():
    return CourierAPI()


#Фикстура для создания заказа
@pytest.fixture
def order_api():
    return OrderAPI()


# Фикстура: уникальные креды курьера + удаление курьера после теста (если он был создан)
@pytest.fixture
def unique_courier_credentials():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    yield login, password, first_name
    api = CourierAPI()
    resp = api.login_courier(login, password)
    if resp.status_code == 200:
        courier_id = resp.json().get("id")
        if courier_id is not None:
            api.delete_courier(courier_id)


#Фикстура для создания нового курьера перед тестом и возврата (login, password, first_name). Удаляет курьера после теста.
@pytest.fixture
def new_courier_data():
    result = register_new_courier_and_return_login_password()
    if not result:
        pytest.fail("Failed to create courier for test")
    login, password, first_name = result[0], result[1], result[2]
    yield login, password, first_name
    api = CourierAPI()
    resp = api.login_courier(login, password)
    if resp.status_code == 200:
        body = resp.json()
        courier_id = body.get("id")
        if courier_id:
            api.delete_courier(courier_id)
