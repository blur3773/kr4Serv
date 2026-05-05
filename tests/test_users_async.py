from __future__ import annotations

import pytest
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.main import app

faker = Faker("ru_RU")


@pytest.mark.asyncio
async def test_create_user_async_201():
    payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/users", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert set(body.keys()) == {"id", "username", "age"}
    assert body["username"] == payload["username"]
    assert body["age"] == payload["age"]


@pytest.mark.asyncio
async def test_get_user_async_200():
    payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        created = (await client.post("/users", json=payload)).json()
        response = await client.get(f"/users/{created['id']}")

    assert response.status_code == 200
    assert response.json() == created


@pytest.mark.asyncio
async def test_get_user_async_404():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/users/404404")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


@pytest.mark.asyncio
async def test_delete_user_async_204_and_repeat_404():
    payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        created = (await client.post("/users", json=payload)).json()
        first = await client.delete(f"/users/{created['id']}")
        second = await client.delete(f"/users/{created['id']}")

    assert first.status_code == 204
    assert second.status_code == 404
    assert second.json()["detail"] == "User not found"
