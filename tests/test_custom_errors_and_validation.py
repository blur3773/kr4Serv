from __future__ import annotations


def test_custom_exception_a(client):
    response = client.get("/demo/exception-a")

    assert response.status_code == 409
    assert response.json() == {
        "error_type": "custom_exception_a",
        "message": "Condition for endpoint A was not met",
    }


def test_custom_exception_b(client):
    response = client.get("/demo/exception-b/999")

    assert response.status_code == 404
    assert response.json() == {
        "error_type": "custom_exception_b",
        "message": "Resource with id=999 not found",
    }


def test_validate_user_success(client):
    payload = {
        "username": "maxim",
        "age": 21,
        "email": "maxim@example.com",
        "password": "myPass123",
        "phone": "+79990000000",
    }

    response = client.post("/demo/validate-user", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["message"] == "User payload is valid"
    assert body["user"]["username"] == payload["username"]


def test_validate_user_error_has_custom_format(client):
    payload = {
        "username": "maxim",
        "age": 17,
        "email": "wrong-email",
        "password": "123",
    }

    response = client.post("/demo/validate-user", json=payload)

    assert response.status_code == 422
    body = response.json()
    assert body["error_type"] == "validation_error"
    assert body["message"] == "Request validation failed"
    assert isinstance(body["errors"], list)
    assert len(body["errors"]) >= 1
