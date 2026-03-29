import uuid

import pytest
from todo.models import TaskCreate
from todo.store import TaskStore


@pytest.fixture
def store() -> TaskStore:
    return TaskStore()


def test_add_task(store: TaskStore):
    task = store.add(TaskCreate(title="買い物をする"))
    assert task.title == "買い物をする"
    assert task.id is not None


def test_list_tasks_empty(store: TaskStore):
    assert store.list() == []


def test_list_tasks_after_add(store: TaskStore):
    store.add(TaskCreate(title="タスク1"))
    store.add(TaskCreate(title="タスク2"))
    tasks = store.list()
    assert len(tasks) == 2
    assert tasks[0].title == "タスク1"
    assert tasks[1].title == "タスク2"


def test_delete_task(store: TaskStore):
    task = store.add(TaskCreate(title="削除するタスク"))
    result = store.delete(task.id)
    assert result is True
    assert store.list() == []


def test_delete_nonexistent_task(store: TaskStore):
    result = store.delete(uuid.uuid4())
    assert result is False
