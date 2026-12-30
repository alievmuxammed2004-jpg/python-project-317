import pytest

from page_analyzer.urls import is_valid_url, normalize_url


@pytest.mark.parametrize(
    "value",
    [
        "https://example.com",
        "http://example.com/path?query=value",
        "http://localhost:8000",
        "https://[::1]:8443",
    ],
)
def test_is_valid_url_accepts_http_urls(value: str) -> None:
    assert is_valid_url(value)


@pytest.mark.parametrize(
    "value",
    [
        "",
        "example.com",
        "ftp://example.com",
        "https://",
        "https://example.com:invalid",
        "https://example.com:65536",
        "https://example.com/path with spaces",
        " https://example.com",
        f"https://example.com/{'a' * 250}",
    ],
)
def test_is_valid_url_rejects_invalid_values(value: str) -> None:
    assert not is_valid_url(value)


def test_normalize_url_removes_trailing_path_slashes() -> None:
    assert normalize_url("https://example.com/path///") == "https://example.com/path"


def test_normalize_url_preserves_query_and_fragment() -> None:
    assert normalize_url("https://example.com/path/?q=1#section") == (
        "https://example.com/path?q=1#section"
    )