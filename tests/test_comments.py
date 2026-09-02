def test_get_comments(api_client):
    response = api_client.get("/comments")
    assert response.status_code == 200
    comments = response.json()
    assert type(comments) == list
    assert len(comments) > 0
    assert "id" in comments[0]
    assert "postId" in comments[0]
    assert "name" in comments[0]
    assert "email" in comments[0]
    assert "body" in comments[0]

def test_get_comment_by_id(api_client):
    comment_id = 1
    response = api_client.get(f"/comments/{comment_id}")
    assert response.status_code == 200
    comment = response.json()
    assert isinstance(comment, dict)
    assert "id" in comment
    assert comment_id == comment["id"]
    assert "name" in comment
    assert "email" in comment
    assert "body" in comment
    assert "postId" in comment

def test_get_nonexistent_comment(api_client):
    response = api_client.get("/comments/1000")
    data = response.json()
    assert response.status_code == 404
    assert data == {}
