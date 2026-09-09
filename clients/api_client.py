import requests
from config.config import BASE_URL


class ApiClient:
    def get(self, endpoint):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.get(full_url)
        return response

    def post(self, endpoint, json):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.post(full_url, json=json)
        return response

    def patch(self, endpoint, json):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.patch(full_url, json=json)
        return response

    def delete(self, endpoint):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.delete(full_url)
        return response
