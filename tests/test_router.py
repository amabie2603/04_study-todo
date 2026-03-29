from fastapi.testclient import TestClient


def test_create_task(client: TestClient):
    response = client.post("/tasks", json={"title": "買い物をする"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "買い物をする"
    assert "id" in data


def test_list_tasks(client: TestClient):
    client.post("/tasks", json={"title": "タスク1"})
    client.post("/tasks", json={"title": "タスク2"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_delete_task(client: TestClient):
    created = client.post("/tasks", json={"title": "削除するタスク"})
    task_id = created.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json() == {"detail": "deleted"}


def test_delete_nonexistent_task(client: TestClient):
    import uuid
    response = client.delete(f"/tasks/{uuid.uuid4()}")
    assert response.status_code == 404


def test_create_task_empty_title(client: TestClient):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
