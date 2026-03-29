# study-todo

学習用シンプルTodo API（FastAPI製）。

## API仕様

| Method | Path | 説明 |
|--------|------|------|
| POST | `/tasks` | タスク追加 |
| GET | `/tasks` | タスク一覧取得 |
| DELETE | `/tasks/{id}` | タスク削除 |

起動後、`http://localhost:8000/docs` でSwagger UIから試せます。

## セットアップ

```bash
python -m venv venv
venv\Scripts\activate
pip install -e ".[dev]"
```

## 起動

```bash
uvicorn src.todo.main:app --reload
```

## テスト

```bash
pytest --cov=src --cov-report=term-missing
```
