import allure
import pytest

from api.courier_api import CourierAPI
from helpers.courier_helper import generate_random_string


@allure.feature("API Курьера")
@allure.story("Авторизация курьера")
class TestCourierLogin:

    @allure.title("Проверка авторизации курьера")
    def test_courier_login_success(self, courier_api, new_courier_data):
        login, password, _ = new_courier_data
        response = courier_api.login_courier(login, password)
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        body = response.json()
        assert "id" in body, f"Response should contain id, got {body}"

    @allure.title("Проверка авторизации курьера без логина")
    def test_login_courier_requires_login_field(self, courier_api):
        password = generate_random_string(10)
        payload = {"password": password}
        response = courier_api._post(courier_api.LOGIN_PATH, data=payload)
        assert response.status_code not in (200, 201), (
            f"Expected error when login is missing, got {response.status_code}"
        )

    @allure.title("Проверка авторизации без пароля")
    def test_login_courier_requires_password_field(self, courier_api):
        login = generate_random_string(10)
        payload = {"login": login}
        response = courier_api._post(courier_api.LOGIN_PATH, data=payload)
        assert response.status_code not in (200, 201), (
            f"Expected error when password is missing, got {response.status_code}"
        )

    @allure.title("Проверка авторизации с неправильным паролем")
    def test_login_courier_wrong_password_returns_error(self, courier_api, new_courier_data):
        login, _, _ = new_courier_data
        wrong_password = "wrong_password_123"
        response = courier_api.login_courier(login, wrong_password)
        assert response.status_code == 404, (
            f"Expected 404 for wrong password, got {response.status_code}"
        )

    @allure.title("Проверка авторизации с неправильным логином")
    def test_login_courier_wrong_login_error(self, courier_api, new_courier_data):
        _, password, _ = new_courier_data
        wrong_login = "nonexistent_login_xyz"
        response = courier_api.login_courier(wrong_login, password)
        assert response.status_code == 404, (
            f"Expected 404 for wrong login, got {response.status_code}"
        )

    @allure.title("Проверка авторизации с несуществующим пользователем")
    def test_login_courier_nonexistent_user_error(self, courier_api):
        """Login with non-existent user returns error."""
        login = "nonexistent_user_12345"
        password = "some_password"
        response = courier_api.login_courier(login, password)
        assert response.status_code == 404, (
            f"Expected 404 for non-existent user, got {response.status_code}"
        )

