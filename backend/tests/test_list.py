def test_list_after_delete(client):
    url = "/api/v1/users/"
    response = client.get(url)
    assert response.status_code == 200
    assert [u["id"] for u in response.json()] == [1]
    assert client.delete(url.rstrip("/"), params={"user_id": 1}).status_code == 204
    assert client.get(url).json() == []
