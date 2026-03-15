import allure

from api.courier_api import CourierAPI
from helpers.courier_helper import generate_random_string


@allure.feature("API Курьера")
@allure.story("Создание курьеров")
class TestCreateCourier:

    @allure.title("Проверка успешного создания курьера")
    def test_courier_create_success(self, courier_api, unique_courier_credentials):
        login, password, first_name = unique_courier_credentials
        
        with allure.step("Создание курьера"):
            response = courier_api.create_courier(login, password, first_name)
        body = response.json()
        
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        assert body.get("ok") is True, f"Expected ok: true, got {body}"


    @allure.title("Проверка создания уже существующего курьера")
    def test_courier_dublicate_creation_get_error(self, courier_api, unique_courier_credentials):
        login, password, first_name = unique_courier_credentials
        
        with allure.step("Создание первого курьера"):
            first_response = courier_api.create_courier(login, password, first_name)
        with allure.step("Создание второго курьера"):
            second_response = courier_api.create_courier(login, password, first_name)
        
        assert second_response.status_code == 409, (
            f"Expected 409 for duplicate, got {second_response.status_code}"
        )

    @allure.title("Проверка необходимости логина для создания курьера")
    def test_courier_create_requires_login_get_error(self, courier_api):
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {"password": password, "firstName": first_name}
        with allure.step("Создание курьера без логина"):
            response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        
        assert response.status_code == 400, (
            f"Expected 400, got {response.status_code}"
        )

    @allure.title("Проверка необходимости пароля для создания курьера")
    def test_courier_create_requires_password_get_error(self, courier_api):
        login = generate_random_string(10)
        first_name = generate_random_string(10)
        
        payload = {"login": login, "firstName": first_name}
        with allure.step("Создание курьера без пароля"):
            response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        
        assert response.status_code == 400, (
            f"Expected 400, got {response.status_code}"
        )

    @allure.title("Проверка обязательного поля для создания курьера")
    def test_courier_create_requires_first_name_get_error(self, courier_api, unique_courier_credentials):
        login, password, _ = unique_courier_credentials
        
        payload = {"login": login, "password": password}
        with allure.step("Создание курьера без firstName"):
            response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        
        assert response.status_code == 400, (
            f"Expected 400, got {response.status_code}"
        )
