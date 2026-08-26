import requests
from config.config import BASE_URL

def test_create_post():
    new_post = {
        "title": "Learning API Automation",
        "body": "Python requests make more sense now",
        "userId": 3
    }
    response = requests.post(BASE_URL + "/posts", json=new_post)
    data = response.json()
    assert response.status_code == 201
    assert "id" in data
    assert data["title"] == new_post["title"]
    assert data["body"] == new_post["body"]
    assert data["userId"] == new_post["userId"]

def test_create_post_with_id():
    new_post = {
        "title": "Learning API Automation",
        "body": "Practicing Python requests and pytest",
        "userId": 5
    }

    response = requests.post(BASE_URL + "/posts", json=new_post)
    data = response.json()
    assert response.status_code == 201
    assert data["title"] == new_post["title"]
    assert data["body"] == new_post["body"]
    assert data["userId"] == new_post["userId"]
    assert "id" in data