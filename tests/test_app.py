from fastapi.testclient import TestClient

from page_analyzer.app import app


def test_index_renders_home_page_with_url_form() -> None:
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert '<form action="/urls" method="post"' in response.text
    assert 'id="url-name"' in response.text
    assert 'name="url"' in response.text
    assert 'value="Проверить"' in response.text
    assert "/static/css/main.css" in response.text

    css_response = client.get("/static/css/main.css")

    assert css_response.status_code == 200
    assert css_response.headers["content-type"].startswith("text/css")