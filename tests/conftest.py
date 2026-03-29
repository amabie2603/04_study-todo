import pytest
from fastapi.testclient import TestClient
from todo.main import app
from todo.router import get_store
from todo.store import TaskStore


@pytest.fixture
def client() -> TestClient:
    fresh_store = TaskStore()
    app.dependency_overrides[get_store] = lambda: fresh_store
    yield TestClient(app)
    app.dependency_overrides.clear()
