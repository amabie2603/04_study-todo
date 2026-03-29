import pytest
from todo.models import TaskCreate


def test_task_create_valid():
    # 正常系: title があれば作成できる
    task = TaskCreate(title="買い物をする")
    assert task.title == "買い物をする"


def test_task_create_empty_title():
    # 異常系: title が空文字はバリデーションエラー
    with pytest.raises(Exception):
        TaskCreate(title="")


def test_task_create_missing_title():
    # 異常系: title がない場合もバリデーションエラー
    with pytest.raises(Exception):
        TaskCreate()
