def main() -> None:
    import uvicorn

    uvicorn.run("page_analyzer.app:app", host="0.0.0.0", port=8000)