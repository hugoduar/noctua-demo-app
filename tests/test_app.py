from fastapi.testclient import TestClient
from src.app import app


def test_root():
    c = TestClient(app)
    r = c.get("/")
    assert r.status_code == 200
