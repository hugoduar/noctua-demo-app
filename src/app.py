from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"app": "noctua-demo"}


@app.get("/healthz")
def healthz():
    """Liveness probe endpoint."""
    return {"ok": True}
