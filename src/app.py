from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"app": "noctua-demo"}


@app.get("/health")
def health():
    return {"status": "ok"}
