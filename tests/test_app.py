from fastapi.testclient import TestClient

from page_analyzer.app import app


def test_index_returns_ok_status() -> None:
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}