"""Сценарии лабораторной №4 для API №6."""
URL = "/api/v1/users"
IVAN = {"id": 1, "name": "Ivan Ivanov", "age": 21, "male": True}


def test_get_existed_user(client):
    response = client.get(f"{URL}/1")
    assert response.status_code == 200
    assert response.json() == IVAN


def test_get_unexisted_user(client):
    response = client.get(f"{URL}/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_create_user(client):
    data = {"name": "Anna", "age": 24, "male": False}
    response = client.post(URL + "/", json=data)
    assert response.status_code == 201
    uid = response.json()
    assert isinstance(uid, int) and uid != 1
    assert client.get(f"{URL}/{uid}").json() == {"id": uid, **data}


def test_create_without_age(client):
    response = client.post(URL + "/", json={"name": "Anna"})
    assert response.status_code == 422
    assert any(e["loc"] == ["body", "age"] for e in response.json()["detail"])


def test_update_user_name(client):
    response = client.put(f"{URL}/1", json={"name": "Petr Petrov"})
    assert response.status_code == 204
    assert client.get(f"{URL}/1").json() == {**IVAN, "name": "Petr Petrov"}


def test_delete_user(client):
    response = client.delete(URL, params={"user_id": 1})
    assert response.status_code == 204
    assert client.get(f"{URL}/1").status_code == 404
