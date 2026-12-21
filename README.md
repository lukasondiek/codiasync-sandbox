# codiasync-sandbox

Practice repository for CodiaSync. A small FastAPI calculator backend with tests and CI.

## Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Checks (run before opening a PR)

```bash
cd backend
ruff check .
pytest
```

CI runs the same two commands on every push and pull request (`.github/workflows/ci.yml`).

## API

`POST /calculate` with `{"expression": "2 + 3 * 4"}` returns `{"result": 14.0}`.
Invalid input returns HTTP 400 with `{"detail": "..."}`.
