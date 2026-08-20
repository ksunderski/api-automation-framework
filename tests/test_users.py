import requests

def test_get_user_by_id():
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "username" in data
    assert "email" in data

def test_get_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    user = data[0]
    assert "id" in user
    assert "name" in user
    assert "username" in user
    assert "email" in user

def test_create_user():
    new_user = {
        "name": "Anna Smith",
        "username": "annasmith",
        "email": "anna.smith@test.com"
    }
    response = requests.post("https://jsonplaceholder.typicode.com/users", json=new_user)
    data = response.json()
    assert response.status_code == 201
    assert "id" in data
    assert data["name"] == new_user["name"]
    assert data["username"] == new_user["username"]
    assert data["email"] == new_user["email"]

def test_update_user_email():
    new_email = "updated.user@test.com"
    user = {"email": new_email}
    response = requests.patch("https://jsonplaceholder.typicode.com/users/1", json=user)
    data = response.json()
    assert response.status_code == 200
    assert data["email"] == new_email
    assert data["id"] == 1

def test_delete_user():
    response = requests.delete("https://jsonplaceholder.typicode.com/users/1")
    data = response.json()
    assert response.status_code == 200
    assert data == {}