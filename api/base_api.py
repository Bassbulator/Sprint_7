import requests

from config import BASE_URL


class BaseAPI:
    #Базовый класс для API клиентов. Хранит базовый URL и общую логику запросов. От него наследуются все API клиенты.

    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    def _post(self, path, data=None, json=None):
        url = f"{self.base_url}{path}"
        return requests.post(url, data=data, json=json)

    def _get(self, path, params=None):
        url = f"{self.base_url}{path}"
        return requests.get(url, params=params)

    def _delete(self, path):
        url = f"{self.base_url}{path}"
        return requests.delete(url)
