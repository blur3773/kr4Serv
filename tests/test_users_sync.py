from __future__ import annotations


def test_create_user_201(client):
    response = client.post("/users", json={"username": "alice", "age": 28})

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["username"] == "alice"
    assert body["age"] == 28


def test_get_existing_user_200(client):
    created = client.post("/users", json={"username": "bob", "age": 30}).json()

    response = client.get(f"/users/{created['id']}")

    assert response.status_code == 200
    assert response.json() == created


def test_get_missing_user_404(client):
    response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_delete_existing_user_204(client):
    created = client.post("/users", json={"username": "carol", "age": 22}).json()

    response = client.delete(f"/users/{created['id']}")

    assert response.status_code == 204
    assert response.content == b""


def test_delete_same_user_twice_second_is_404(client):
    created = client.post("/users", json={"username": "dave", "age": 25}).json()

    first = client.delete(f"/users/{created['id']}")
    second = client.delete(f"/users/{created['id']}")

    assert first.status_code == 204
    assert second.status_code == 404
    assert second.json()["detail"] == "User not found"
