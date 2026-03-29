import uuid

from todo.models import TaskCreate, TaskResponse


class TaskStore:
    def __init__(self) -> None:
        self._tasks: list[TaskResponse] = []

    def add(self, task_create: TaskCreate) -> TaskResponse:
        task = TaskResponse(id=uuid.uuid4(), title=task_create.title)
        self._tasks = [*self._tasks, task]
        return task

    def list(self) -> list[TaskResponse]:
        return list(self._tasks)

    def delete(self, task_id: uuid.UUID) -> bool:
        original = self._tasks
        self._tasks = [t for t in self._tasks if t.id != task_id]
        return len(self._tasks) < len(original)
