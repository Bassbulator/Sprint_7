import allure

from api.courier_api import CourierAPI
from helpers.courier_helper import generate_random_string


@allure.feature("API Курьера")
@allure.story("Создание курьеров")
class TestCreateCourier:

    @allure.title("Проверка успешного создания курьера")
    def test_courier_create_success(self, courier_api, unique_courier_credentials):
        login, password, first_name = unique_courier_credentials
        response = courier_api.create_courier(login, password, first_name)
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        body = response.json()
        assert body.get("ok") is True, f"Expected ok: true, got {body}"

    @allure.title("Проверка боди и статуса ответа при успешном создании курьера")
    def test_successful_create_returns_ok_true(self, courier_api, unique_courier_credentials):
        login, password, first_name = unique_courier_credentials
        response = courier_api.create_courier(login, password, first_name)
        assert response.status_code == 201
        body = response.json()
        assert "ok" in body
        assert body["ok"] is True

    @allure.title("Проверка создания уже существующего курьера")
    def test_courier_dublicate_creation_get_error(self, courier_api, unique_courier_credentials):
        login, password, first_name = unique_courier_credentials
        first_response = courier_api.create_courier(login, password, first_name)
        assert first_response.status_code == 201
        second_response = courier_api.create_courier(login, password, first_name)
        assert second_response.status_code == 409, (
            f"Expected 409 for duplicate, got {second_response.status_code}"
        )

    @allure.title("Проверка необходимости логина для создания курьера")
    def test_courier_create_requires_login_get_error(self, courier_api):
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {"password": password, "firstName": first_name}
        response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        assert response.status_code in (400, 422), (
            f"Expected 400/422, got {response.status_code}"
        )

    @allure.title("Проверка необходимости пароля для создания курьера")
    def test_courier_create_requires_password_get_error(self, courier_api):
        login = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {"login": login, "firstName": first_name}
        response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        assert response.status_code in (400, 422), (
            f"Expected 400/422, got {response.status_code}"
        )

    @allure.title("Проверка обязательного поля для создания курьера")
    def test_courier_create_requires_first_name_get_error(self, courier_api, unique_courier_credentials):
        login, password, _ = unique_courier_credentials
        payload = {"login": login, "password": password}
        response = courier_api._post(courier_api.CREATE_PATH, data=payload)
        assert response.status_code in (400, 422), (
            f"Expected 400/422, got {response.status_code}"
        )


    @allure.title("Проверка создания курьера с уже зарегистрированным логином")
    def test_courier_create_existing_login_returns_error(self, courier_api, new_courier_data):
        login, password, first_name = new_courier_data
        duplicate_response = courier_api.create_courier(login, password, first_name)
        assert duplicate_response.status_code == 409, (
            f"Expected 409 for existing login, got {duplicate_response.status_code}"
        )
