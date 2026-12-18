# Stack Playbook: Python (Django / FastAPI)

## Recommended Folder Structure
```text
src/
├── app/
│   ├── main.py          # App factory + /health
│   ├── core/            # Settings (pydantic-settings), logging, security
│   ├── api/             # Routers / endpoints
│   ├── models/          # SQLAlchemy / Django ORM models
│   ├── schemas/         # Pydantic request/response schemas
│   └── services/        # Business logic
migrations/              # Alembic or Django migrations
tests/
├── unit/
└── integration/
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** `ruff check .` + `ruff format --check .`
- **Typecheck:** `mypy src`
- **Test & Coverage:** `pytest --cov=src --cov-report=xml --cov-fail-under=80`

## CI Snippet
```yaml
- uses: actions/setup-python@v5
  with: { python-version: "3.12" }
- run: pip install -r requirements.txt && ruff check . && mypy src && pytest --cov=src --cov-report=xml
```

## Common Pitfalls
- Blocking the async event loop in FastAPI with synchronous DB/HTTP calls.
- Using `DEBUG=True` or weak `SECRET_KEY` defaults in production.
- Editing DB tables manually instead of generating Alembic / Django migrations.
