from fastapi.testclient import TestClient
from src.app import app


def test_root():
    c = TestClient(app)
    r = c.get("/")
    assert r.status_code == 200


def test_healthz():
    c = TestClient(app)
    r = c.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"ok": True}
