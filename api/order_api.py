from api.base_api import BaseAPI
from config import ORDERS_PATH


class OrderAPI(BaseAPI):
    #Класс для создания и получения списка заказов

    def create_order(self, order_data):
        return self._post(self.ORDERS_PATH, json=order_data)

    def get_orders_list(self, params=None):
        return self._get(self.ORDERS_PATH, params=params)
