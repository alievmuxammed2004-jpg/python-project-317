from fastapi import FastAPI

app = FastAPI(title="Page Analyzer")


@app.get("/")
def index() -> dict[str, str]:
    return {"status": "ok"}