from api.base_api import BaseAPI
from config import CREATE_PATH, LOGIN_PATH, DELETE_PATH


class CourierAPI(BaseAPI):
    #Класс для создания, редактирования и удаления курьеров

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
        payload = {
            "courier_id": courier_id
        }
        return self._delete(self.DELETE_PATH, data=payload)
