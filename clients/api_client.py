import logging

import requests

from config.config import BASE_URL

logger = logging.getLogger(__name__)


class ApiClient:
    def get(self, endpoint):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.get(full_url)
        logger.info(f"Method: GET | URL: {full_url} | Status: {response.status_code}")
        return response

    def post(self, endpoint, json):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.post(full_url, json=json)
        logger.info(f"Method: POST | URL: {full_url} | Status: {response.status_code}")
        return response

    def patch(self, endpoint, json):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.patch(full_url, json=json)
        logger.info(f"Method: PATCH | URL: {full_url} | Status: {response.status_code}")
        return response

    def delete(self, endpoint):
        full_url = f"{BASE_URL}{endpoint}"
        response = requests.delete(full_url)
        logger.info(f"Method: DELETE | URL: {full_url} | Status: {response.status_code}")
        return response
