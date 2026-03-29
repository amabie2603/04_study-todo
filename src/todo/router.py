import uuid

from fastapi import APIRouter, Depends, HTTPException
from todo.models import TaskCreate, TaskResponse
from todo.store import TaskStore

router = APIRouter()
_store = TaskStore()


def get_store() -> TaskStore:
    return _store


@router.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(
    task_create: TaskCreate, store: TaskStore = Depends(get_store)
) -> TaskResponse:
    return store.add(task_create)


@router.get("/tasks", response_model=list[TaskResponse])
def list_tasks(store: TaskStore = Depends(get_store)) -> list[TaskResponse]:
    return store.list()


@router.delete("/tasks/{task_id}")
def delete_task(task_id: uuid.UUID, store: TaskStore = Depends(get_store)) -> dict:
    if not store.delete(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"detail": "deleted"}
