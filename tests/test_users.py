import requests

def test_get_user_by_id():
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "username" in data
    assert "email" in data

# Send the GET request.
# Assert the status code is 200.
# Convert the response JSON into Python data.
# Assert that the returned data is a list.
# Assert that the list is not empty.
# Pick one user from the collection. The simplest choice is the first user.
# Verify that this user contains these keys:
#id, name, username, email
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
