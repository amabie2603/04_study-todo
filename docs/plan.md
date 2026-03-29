# Implementation Plan: study-todo (FastAPI ToDo API)

## Overview

Python + FastAPI でタスクの追加・一覧取得・削除の3機能を持つ REST API を構築する。データはメモリ上(リスト)で保持し、DB は使用しない。学習用プロジェクトとしてシンプルな構成を保ちつつ、TDD・型アノテーション・Pydantic バリデーションといった基本的なベストプラクティスに従う。

## Requirements

- タスクの追加 (POST)
- タスクの一覧取得 (GET)
- タスクの削除 (DELETE)
- データはメモリ上で保持 (アプリ再起動でリセット)
- DB 不使用

## Architecture

```
projects/04_study-todo/
├── docs/
│   └── plan.md            # この計画書
├── CLAUDE.md              # プロジェクト個別の指示
├── README.md              # プロジェクトの説明
├── pyproject.toml         # 依存関係・ツール設定
├── .gitignore
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── main.py        # FastAPI アプリ起動・ルーター登録
│       ├── models.py      # Pydantic モデル (リクエスト/レスポンス)
│       ├── store.py       # インメモリデータストア
│       └── router.py      # API エンドポイント定義
└── tests/
    ├── __init__.py
    ├── conftest.py        # pytest fixture
    ├── test_models.py     # モデルのバリデーションテスト
    ├── test_store.py      # ストアの単体テスト
    └── test_router.py     # API エンドポイントの統合テスト
```

## API Design

| Method | Path | Request Body | Response | Status |
|--------|------|-------------|----------|--------|
| POST | `/tasks` | `{"title": "string"}` | `{"id": "uuid", "title": "string"}` | 201 |
| GET | `/tasks` | - | `[{"id": "uuid", "title": "string"}, ...]` | 200 |
| DELETE | `/tasks/{task_id}` | - | `{"detail": "deleted"}` | 200 |
| DELETE | `/tasks/{task_id}` (存在しない場合) | - | `{"detail": "Task not found"}` | 404 |

## Data Model

- **Task**: `id` (UUID, 自動生成), `title` (str, 1文字以上)
- **TaskCreate** (リクエスト): `title` (str, min_length=1)
- **TaskResponse** (レスポンス): `id` (UUID), `title` (str)

## Implementation Steps

### Phase 1: プロジェクト基盤

1. `pyproject.toml` - 依存関係定義
2. `.gitignore`
3. `CLAUDE.md` / `README.md`

### Phase 2: モデル定義 (TDD)

4. `tests/test_models.py` を先に書く (RED)
5. `src/todo/models.py` を実装して通す (GREEN)

### Phase 3: データストア (TDD)

6. `tests/test_store.py` を先に書く (RED)
7. `src/todo/store.py` を実装して通す (GREEN)

### Phase 4: API エンドポイント (TDD)

8. `tests/conftest.py` - TestClient fixture
9. `tests/test_router.py` を先に書く (RED)
10. `src/todo/router.py` を実装して通す (GREEN)
11. `src/todo/main.py` - アプリ起動

### Phase 5: 品質確認

12. `pytest --cov=src` でカバレッジ 80%+ を確認
13. `ruff` / `black` でコード品質チェック
14. `uvicorn` で起動して `/docs` を手動確認

## Testing Strategy

- **Unit tests**: `test_models.py`, `test_store.py`
- **Integration tests**: `test_router.py` (FastAPI TestClient 経由)
- **Coverage target**: 80% 以上

## Success Criteria

- [ ] `POST /tasks` でタスクが追加でき、UUID 付きのレスポンスが返る
- [ ] `GET /tasks` で全タスクの一覧が取得できる
- [ ] `DELETE /tasks/{id}` で指定タスクが削除できる
- [ ] 存在しない ID の削除で 404 が返る
- [ ] 空文字の title で 422 バリデーションエラーが返る
- [ ] 全テストが通り、カバレッジ 80% 以上
- [ ] `/docs` で Swagger UI が表示され、API を試せる
