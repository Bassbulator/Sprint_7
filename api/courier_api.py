from api.base_api import BaseAPI


class CourierAPI(BaseAPI):
    #Класс для создания, редактирования и удаления курьеров

    CREATE_PATH = "/api/v1/courier"
    LOGIN_PATH = "/api/v1/courier/login"

    def create_courier(self, login, password, first_name):
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        return self._post(self.CREATE_PATH, data=payload)

    def login_courier(self, login, password):
        payload = {
            "login": login,
            "password": password
        }
        return self._post(self.LOGIN_PATH, data=payload)

    def delete_courier(self, courier_id):
        return self._delete(f"/api/v1/courier/{courier_id}")
