# study-todo

学習用のシンプルなTodo API。

## 技術スタック

- Python 3.11+
- FastAPI
- データはメモリ上に保持（再起動でリセット）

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
