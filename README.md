# noctua-demo-app

Tiny FastAPI fixture used by Noctua during development and tests.

- `src/app.py` — `GET /` returns `{"app": "noctua-demo"}`.
- `tests/test_app.py` — pytest test for the root endpoint.

## Local

```bash
pip install -e ".[dev]"
pytest -q
uvicorn src.app:app --reload
```
