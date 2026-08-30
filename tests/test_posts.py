import requests

from clients.api_client import ApiClient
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

def test_get_posts():
    client = ApiClient()
    response = client.get("/posts")
    posts = response.json()
    assert response.status_code == 200
    assert isinstance(posts, list)
    assert len(posts) > 0

    first_post = posts[0]
    assert "userId" in first_post
    assert "id" in first_post
    assert "title" in first_post
    assert "body" in first_post

def test_get_post_by_id():
    post_id = 1
    client = ApiClient()
    response = client.get(f"/posts/{post_id}")
    post = response.json()
    assert response.status_code == 200
    assert isinstance(post, dict)
    assert "id" in post
    assert post["id"] == post_id
    assert "title" in post
    assert "body" in post
    assert "userId" in post

def test_get_non_existent_post():
    client = ApiClient()
    response = client.get("/posts/1000")
    data = response.json()
    assert response.status_code == 404
    assert data == {}