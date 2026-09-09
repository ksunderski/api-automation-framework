import requests
import pytest
from config.config import BASE_URL

def test_get_user_by_id(api_client):
    response = api_client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "username" in data
    assert "email" in data

def test_get_users(api_client):
    response = api_client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    user = data[0]
    assert "id" in user
    assert "name" in user
    assert "username" in user
    assert "email" in user

def test_create_user(api_client):
    new_user = {
        "name": "Anna Smith",
        "username": "annasmith",
        "email": "anna.smith@test.com"
    }
    response = api_client.post("/users", json=new_user)
    data = response.json()
    assert response.status_code == 201
    assert "id" in data
    assert data["name"] == new_user["name"]
    assert data["username"] == new_user["username"]
    assert data["email"] == new_user["email"]

def test_update_user_email(api_client):
    new_email = "updated.user@test.com"
    user = {"email": new_email}
    response = api_client.patch("/users/1", json=user)
    data = response.json()
    assert response.status_code == 200
    assert data["email"] == new_email
    assert data["id"] == 1

def test_delete_user(api_client):
    response = api_client.delete("/users/1")
    data = response.json()
    assert response.status_code == 200
    assert data == {}

@pytest.mark.parametrize(
    "nonexistent_endpoint",
    [
        "/users/1000",
        "/posts/1000",
        "/comments/1000",
    ],
)
def test_get_nonexistent_resource(api_client, nonexistent_endpoint):
    response = api_client.get(nonexistent_endpoint)
    data = response.json()
    assert response.status_code == 404
    assert data == {}
