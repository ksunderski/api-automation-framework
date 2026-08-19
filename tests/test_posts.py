import requests

url = "https://jsonplaceholder.typicode.com/posts"
def test_create_post():
    new_post = {
        "title": "Learning API Automation",
        "body": "Python requests make more sense now",
        "userId": 3
    }
    response = requests.post(url, json = new_post)
    data = response.json()
    assert response.status_code == 201
    assert "id" in data
    assert data["title"] == new_post["title"]
    assert data["body"] == new_post["body"]
    assert data["userId"] == new_post["userId"]
