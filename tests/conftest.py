from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_memory_state


@pytest.fixture(autouse=True)
def clean_memory_state():
    reset_memory_state()
    yield
    reset_memory_state()


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)
