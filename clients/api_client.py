import requests
from config.config import BASE_URL


class ApiClient:
    def get(self, endpoint):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.get(full_url)
        return response